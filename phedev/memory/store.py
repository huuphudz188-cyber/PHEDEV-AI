"""SQLite memory: conversations, project notes, preferences, knowledge index, audit log."""
from __future__ import annotations

import json
import re
import sqlite3
import threading
import time
from pathlib import Path

from phedev.search import bm25_scores, expand_query, fold_vietnamese, tokenize

SECRET_PATTERNS = [
    re.compile(r"(?is)-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,})"),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{16,}"),
    re.compile(r"(?i)((?:api[_-]?key|secret|token|passw(?:or)?d|mật khẩu|mat khau)\w*[\"']?\s*(?:[:=]|là|la )\s*)[\"']?[^\s\"',;]+"),
]
KINDS = ("project", "decision", "preference", "knowledge", "summary")


def redact(text: str) -> str:
    """Best effort: known secret shapes only. It cannot recognise every secret."""
    for pattern in SECRET_PATTERNS:
        text = pattern.sub(lambda m: (m.group(1) if m.groups() else "") + "[REDACTED]", text)
    return text


class Memory:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.Lock()
        with self.lock, self.db:
            self.db.executescript("""
            CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY, session TEXT, role TEXT,
                content TEXT, created REAL);
            CREATE INDEX IF NOT EXISTS messages_session ON messages(session, id);
            CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, kind TEXT, project TEXT,
                content TEXT, created REAL);
            CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, action TEXT, detail TEXT,
                created REAL);
            CREATE TABLE IF NOT EXISTS prompt_profiles(
                name TEXT PRIMARY KEY,
                intent TEXT NOT NULL DEFAULT 'chat',
                description TEXT NOT NULL DEFAULT '',
                active_version INTEGER NOT NULL DEFAULT 1,
                created REAL NOT NULL,
                updated REAL NOT NULL
            );
            CREATE TABLE IF NOT EXISTS prompt_versions(
                id INTEGER PRIMARY KEY,
                profile_name TEXT NOT NULL,
                version INTEGER NOT NULL,
                content TEXT NOT NULL,
                score REAL NOT NULL DEFAULT 0,
                breakdown_json TEXT NOT NULL DEFAULT '{}',
                source TEXT NOT NULL DEFAULT 'seed',
                notes TEXT NOT NULL DEFAULT '',
                runs INTEGER NOT NULL DEFAULT 0,
                successes INTEGER NOT NULL DEFAULT 0,
                rating_sum REAL NOT NULL DEFAULT 0,
                rating_count INTEGER NOT NULL DEFAULT 0,
                created REAL NOT NULL,
                UNIQUE(profile_name, version)
            );
            CREATE INDEX IF NOT EXISTS prompt_versions_profile ON prompt_versions(profile_name, version);
            CREATE TABLE IF NOT EXISTS prompt_feedback(
                id INTEGER PRIMARY KEY,
                profile_name TEXT NOT NULL,
                version INTEGER NOT NULL,
                task TEXT NOT NULL DEFAULT '',
                outcome TEXT NOT NULL DEFAULT '',
                rating REAL,
                signals_json TEXT NOT NULL DEFAULT '[]',
                lesson TEXT NOT NULL DEFAULT '',
                created REAL NOT NULL
            );
            CREATE INDEX IF NOT EXISTS prompt_feedback_profile ON prompt_feedback(profile_name, id);
            """)

    def close(self) -> None:
        with self.lock:
            self.db.close()

    def _run(self, sql: str, args: tuple = ()) -> list[dict]:
        with self.lock, self.db:
            return [dict(r) for r in self.db.execute(sql, args).fetchall()]

    def add_message(self, session: str, role: str, content: str) -> None:
        self._run("INSERT INTO messages(session,role,content,created) VALUES(?,?,?,?)",
                  (session, role, redact(content), time.time()))

    def history(self, session: str, limit: int = 20) -> list[dict]:
        rows = self._run("SELECT role,content FROM messages WHERE session=? ORDER BY id DESC LIMIT ?",
                         (session, limit))
        return rows[::-1]

    def sessions(self) -> list[dict]:
        return self._run("SELECT session, COUNT(*) AS messages, MAX(created) AS updated "
                         "FROM messages GROUP BY session ORDER BY updated DESC")

    def add_note(self, kind: str, content: str, project: str = "") -> None:
        if kind not in KINDS:
            raise ValueError(f"kind must be one of {KINDS}")
        self._run("INSERT INTO notes(kind,project,content,created) VALUES(?,?,?,?)",
                  (kind, project, redact(content), time.time()))

    def notes(self, project: str | None = None) -> list[dict]:
        if project is None:
            return self._run("SELECT * FROM notes ORDER BY id DESC LIMIT 500")
        return self._run("SELECT * FROM notes WHERE project IN (?, '') ORDER BY id DESC LIMIT 500",
                         (project,))

    def search(self, query: str, limit: int = 8, project: str | None = None) -> list[dict]:
        """Hybrid BM25 + Vietnamese diacritic folding + phrase boost + recency ranking."""
        if not query or not query.strip():
            return []
        primary, expanded = expand_query(query)
        if not primary:
            return []
        q_fold = fold_vietnamese(query.strip())
        now = time.time()
        rows = [{"source": "note", "id": n["id"], "kind": n.get("kind", "note"),
                 "content": n["content"], "created": n.get("created") or 0.0}
                for n in self.notes(project)]
        if project is None:
            rows += [{"source": "message", "id": m["id"], "kind": "message",
                      "content": m["content"], "created": m.get("created") or 0.0}
                     for m in self._run("SELECT id,content,created FROM messages ORDER BY id DESC LIMIT 2000")]
        if not rows:
            return []
        docs = [tokenize(r["content"], drop_stopwords=True) for r in rows]
        bm_p = bm25_scores(primary, docs)
        bm_s = bm25_scores(expanded, docs) if expanded else [0.0] * len(rows)
        scored: list[tuple[float, dict]] = []
        for idx, r in enumerate(rows):
            score = bm_p[idx] * 2.0 + bm_s[idx] * 0.45
            if q_fold and len(q_fold) >= 3 and q_fold in fold_vietnamese(r["content"]):
                score += 2.5
            if score <= 0:
                continue
            # Gentle recency boost for newer notes/messages (decays over 30 days)
            age_days = max(0.0, (now - float(r.get("created") or 0.0)) / 86400.0)
            score += 0.35 / (1.0 + age_days / 7.0)
            if r["source"] == "note":
                score += 0.4
            scored.append((score, r))
        scored.sort(key=lambda item: -item[0])
        return [r for _, r in scored[:limit]]

    def delete_session(self, session: str) -> None:
        self._run("DELETE FROM messages WHERE session=?", (session,))

    def delete_note(self, note_id: int) -> None:
        self._run("DELETE FROM notes WHERE id=?", (note_id,))

    def wipe(self) -> None:
        self._run("DELETE FROM messages")
        self._run("DELETE FROM notes")

    def audit(self, action: str, detail: str) -> None:
        self._run("INSERT INTO audit(action,detail,created) VALUES(?,?,?)",
                  (action, redact(detail)[:2000], time.time()))

    def audit_log(self, limit: int = 100) -> list[dict]:
        return self._run("SELECT * FROM audit ORDER BY id DESC LIMIT ?", (limit,))

    # --- Self-improving prompt profiles, versions & feedback ---

    def _hydrate_version(self, row: dict) -> dict:
        item = dict(row)
        try:
            item["breakdown"] = json.loads(item.pop("breakdown_json", "{}") or "{}")
        except json.JSONDecodeError:
            item["breakdown"] = {}
        runs = int(item.get("runs") or 0)
        succ = int(item.get("successes") or 0)
        rc = int(item.get("rating_count") or 0)
        # Bayesian smoothed success rate (Beta(1, 1) prior) to avoid small-sample noise
        item["success_rate"] = round((succ + 1.0) / (runs + 2.0), 3) if runs > 0 else None
        item["avg_rating"] = round(float(item.get("rating_sum") or 0) / rc, 2) if rc > 0 else None
        return item

    def upsert_prompt_version(
        self,
        profile_name: str,
        content: str,
        *,
        intent: str = "chat",
        description: str = "",
        score: float = 0.0,
        breakdown: dict | None = None,
        source: str = "manual",
        notes: str = "",
        activate: bool = True,
    ) -> dict:
        now = time.time()
        safe_content = redact(content)
        safe_notes = redact(notes)[:1000]
        b_json = json.dumps(breakdown or {}, ensure_ascii=False)
        with self.lock, self.db:
            prof = self.db.execute(
                "SELECT * FROM prompt_profiles WHERE name=?", (profile_name,)
            ).fetchone()
            row_max = self.db.execute(
                "SELECT COALESCE(MAX(version), 0) AS v FROM prompt_versions WHERE profile_name=?",
                (profile_name,),
            ).fetchone()
            next_ver = int(row_max["v"]) + 1
            self.db.execute(
                "INSERT INTO prompt_versions(profile_name,version,content,score,breakdown_json,"
                "source,notes,created) VALUES(?,?,?,?,?,?,?,?)",
                (profile_name, next_ver, safe_content, float(score), b_json, source, safe_notes, now),
            )
            if prof is None:
                self.db.execute(
                    "INSERT INTO prompt_profiles(name,intent,description,active_version,created,updated)"
                    " VALUES(?,?,?,?,?,?)",
                    (profile_name, intent, redact(description)[:500], next_ver, now, now),
                )
            else:
                active = next_ver if activate else int(prof["active_version"])
                new_desc = redact(description)[:500] if description else prof["description"]
                self.db.execute(
                    "UPDATE prompt_profiles SET intent=?, description=?, active_version=?, updated=?"
                    " WHERE name=?",
                    (intent or prof["intent"], new_desc, active, now, profile_name),
                )
            created = self.db.execute(
                "SELECT * FROM prompt_versions WHERE profile_name=? AND version=?",
                (profile_name, next_ver),
            ).fetchone()
        return self._hydrate_version(dict(created))

    def list_prompt_profiles(self) -> list[dict]:
        rows = self._run(
            """
            SELECT p.name, p.intent, p.description, p.active_version, p.created, p.updated,
                   v.score AS active_score, v.source AS active_source,
                   v.runs AS active_runs, v.successes AS active_successes,
                   v.rating_sum AS active_rating_sum, v.rating_count AS active_rating_count,
                   (SELECT COUNT(*) FROM prompt_versions pv WHERE pv.profile_name=p.name) AS version_count,
                   (SELECT COUNT(*) FROM prompt_feedback pf WHERE pf.profile_name=p.name) AS feedback_count
            FROM prompt_profiles p
            LEFT JOIN prompt_versions v
              ON v.profile_name=p.name AND v.version=p.active_version
            ORDER BY p.updated DESC, p.name ASC
            """
        )
        out: list[dict] = []
        for r in rows:
            runs = int(r.get("active_runs") or 0)
            succ = int(r.get("active_successes") or 0)
            rc = int(r.get("active_rating_count") or 0)
            item = dict(r)
            item["success_rate"] = round((succ + 1.0) / (runs + 2.0), 3) if runs > 0 else None
            item["avg_rating"] = round(float(r.get("active_rating_sum") or 0) / rc, 2) if rc > 0 else None
            out.append(item)
        return out

    def get_prompt_versions(self, profile_name: str) -> list[dict]:
        rows = self._run(
            "SELECT * FROM prompt_versions WHERE profile_name=? ORDER BY version DESC",
            (profile_name,),
        )
        return [self._hydrate_version(r) for r in rows]

    def get_active_prompt(self, profile_name: str) -> dict | None:
        rows = self._run(
            """
            SELECT v.*, p.intent, p.description, p.active_version
            FROM prompt_profiles p
            JOIN prompt_versions v
              ON v.profile_name=p.name AND v.version=p.active_version
            WHERE p.name=?
            """,
            (profile_name,),
        )
        return self._hydrate_version(rows[0]) if rows else None

    def activate_prompt_version(self, profile_name: str, version: int) -> dict | None:
        with self.lock, self.db:
            exists = self.db.execute(
                "SELECT * FROM prompt_versions WHERE profile_name=? AND version=?",
                (profile_name, int(version)),
            ).fetchone()
            if not exists:
                return None
            self.db.execute(
                "UPDATE prompt_profiles SET active_version=?, updated=? WHERE name=?",
                (int(version), time.time(), profile_name),
            )
        return self._hydrate_version(dict(exists))

    def record_prompt_feedback(
        self,
        profile_name: str,
        version: int,
        *,
        task: str = "",
        outcome: str = "",
        success: bool | None = None,
        rating: float | None = None,
        signals: list[str] | None = None,
        lesson: str = "",
    ) -> dict:
        now = time.time()
        safe_task = redact(task)[:500]
        safe_lesson = redact(lesson)[:600]
        sig_json = json.dumps(list(signals or []), ensure_ascii=False)
        with self.lock, self.db:
            self.db.execute(
                "INSERT INTO prompt_feedback(profile_name,version,task,outcome,rating,signals_json,lesson,created)"
                " VALUES(?,?,?,?,?,?,?,?)",
                (profile_name, int(version), safe_task, outcome[:60], rating, sig_json, safe_lesson, now),
            )
            if success is not None:
                self.db.execute(
                    "UPDATE prompt_versions SET runs=runs+1, successes=successes+? "
                    "WHERE profile_name=? AND version=?",
                    (1 if success else 0, profile_name, int(version)),
                )
            if rating is not None:
                clamped = max(1.0, min(5.0, float(rating)))
                self.db.execute(
                    "UPDATE prompt_versions SET rating_sum=rating_sum+?, rating_count=rating_count+1 "
                    "WHERE profile_name=? AND version=?",
                    (clamped, profile_name, int(version)),
                )
        return {"recorded": True, "profile": profile_name, "version": int(version)}

    def recent_lessons(self, profile_name: str | None = None, limit: int = 8) -> list[dict]:
        if profile_name:
            rows = self._run(
                "SELECT * FROM prompt_feedback WHERE profile_name=? AND lesson != '' "
                "ORDER BY id DESC LIMIT ?",
                (profile_name, limit),
            )
        else:
            rows = self._run(
                "SELECT * FROM prompt_feedback WHERE lesson != '' ORDER BY id DESC LIMIT ?",
                (limit,),
            )
        out = []
        for r in rows:
            item = dict(r)
            try:
                item["signals"] = json.loads(item.pop("signals_json", "[]") or "[]")
            except json.JSONDecodeError:
                item["signals"] = []
            out.append(item)
        return out

    def delete_prompt_profile(self, profile_name: str) -> bool:
        with self.lock, self.db:
            cur = self.db.execute("DELETE FROM prompt_profiles WHERE name=?", (profile_name,))
            self.db.execute("DELETE FROM prompt_versions WHERE profile_name=?", (profile_name,))
            self.db.execute("DELETE FROM prompt_feedback WHERE profile_name=?", (profile_name,))
            return cur.rowcount > 0
