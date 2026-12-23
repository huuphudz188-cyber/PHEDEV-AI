"""Hybrid skill routing: exact phrase + Vietnamese folding + BM25 + bilingual synonyms + fuzzy."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from phedev.search import bm25_scores, expand_query, fold_vietnamese, fuzzy_token_match, tokenize


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    category: str
    keywords: tuple[str, ...]
    path: Path
    aliases: tuple[str, ...] = ()
    tools: tuple[str, ...] = ()
    risk: str = "low"

    def body(self) -> str:
        return self.path.read_text("utf-8").split("---", 2)[2].strip()

    def compact_body(self, max_chars: int = 700) -> str:
        """High-signal condensed instructions tailored for small local GGUF context windows."""
        text = self.body()
        wanted = ("## Workflow", "## Steps", "## Watch out", "## Verify", "## Guardrails")
        chunks: list[str] = []
        current_head = ""
        buf: list[str] = []
        for line in text.splitlines():
            if line.startswith("## "):
                if current_head in wanted and buf:
                    chunks.append(current_head + "\n" + "\n".join(buf).strip())
                current_head = line.strip()
                buf = []
            elif current_head in wanted:
                buf.append(line)
        if current_head in wanted and buf:
            chunks.append(current_head + "\n" + "\n".join(buf).strip())
        out = "\n\n".join(chunks) if chunks else text
        return out[:max_chars] + ("..." if len(out) > max_chars else "")

    def dict(self) -> dict:
        return {
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "tools": list(self.tools),
            "risk": self.risk,
        }


def _split_csv(value: str) -> tuple[str, ...]:
    return tuple(k.strip().lower() for k in value.split(",") if k.strip())


def _parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    meta: dict[str, str] = {}
    for line in parts[1].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta


class SkillRegistry:
    def __init__(self, root: Path):
        self.skills: dict[str, Skill] = {}
        self._ordered: list[Skill] = []
        self._primary_docs: list[list[str]] = []
        self._body_docs: list[list[str]] = []
        self._vocab: list[set[str]] = []

        for path in sorted(root.glob("*/SKILL.md")):
            text = path.read_text("utf-8")
            meta = _parse_frontmatter(text)
            if not meta:
                continue
            name = meta.get("name", path.parent.name)
            skill = Skill(
                name=name,
                description=meta.get("description", ""),
                category=meta.get("category", "general"),
                keywords=_split_csv(meta.get("keywords", "")),
                path=path,
                aliases=_split_csv(meta.get("aliases", "")),
                tools=_split_csv(meta.get("tools", "")),
                risk=meta.get("risk", "low") or "low",
            )
            self.skills[name] = skill
            self._ordered.append(skill)

            # Weighted primary index: keywords x3, name x2, category, aliases
            p_text = " ".join([
                " ".join(skill.keywords) + " " + " ".join(skill.keywords) + " " + " ".join(skill.keywords),
                name.replace("-", " "), name.replace("-", " "),
                skill.category,
                " ".join(skill.aliases),
            ])
            p_tokens = tokenize(p_text, drop_stopwords=True)
            b_tokens = tokenize(skill.description + " " + skill.compact_body(500), drop_stopwords=True)
            self._primary_docs.append(p_tokens)
            self._body_docs.append(b_tokens)
            self._vocab.append(set(tokenize(" ".join(skill.keywords) + " " + name.replace("-", " "))))

    def search(self, task: str, limit: int = 10) -> list[tuple[Skill, float, list[str]]]:
        """Return ranked (Skill, score, matched_reasons) tuples using hybrid retrieval."""
        if not task or not task.strip() or not self._ordered:
            return []
        folded = fold_vietnamese(task)
        primary_terms, expanded_terms = expand_query(task)
        all_words = set(primary_terms)

        bm25_primary = bm25_scores(primary_terms, self._primary_docs)
        bm25_body = bm25_scores(primary_terms, self._body_docs)
        bm25_syn = bm25_scores(expanded_terms, self._primary_docs) if expanded_terms else [0.0] * len(self._ordered)

        ranked: list[tuple[float, str, Skill, list[str]]] = []
        for idx, skill in enumerate(self._ordered):
            score = 0.0
            reasons: list[str] = []

            # 1. Exact keyword phrase matches (highest precision signal)
            for kw in skill.keywords:
                kw_f = fold_vietnamese(kw)
                if kw_f and re.search(rf"(?<![a-z0-9+#]){re.escape(kw_f)}(?![a-z0-9+#])", folded):
                    score += 5.0 + kw_f.count(" ") * 3.0
                    if kw not in reasons:
                        reasons.append(f"kw:{kw}")

            # 2. Secondary bilingual/domain aliases (lighter boost)
            alias_hits = 0
            for alias in skill.aliases:
                al_f = fold_vietnamese(alias)
                if al_f and re.search(rf"(?<![a-z0-9+#]){re.escape(al_f)}(?![a-z0-9+#])", folded):
                    score += 1.6 + al_f.count(" ") * 1.2
                    alias_hits += 1
                    if alias_hits <= 2 and f"alias:{alias}" not in reasons:
                        reasons.append(f"alias:{alias}")

            # 3. Direct skill name part hits
            name_parts = [p for p in fold_vietnamese(skill.name).split("-") if len(p) > 2]
            name_hits = sum(1 for p in name_parts if p in all_words)
            if name_hits:
                score += name_hits * 1.8
                reasons.append(f"name:{name_hits}")

            # 4. BM25 primary + body + synonym expansion
            bm_p = bm25_primary[idx]
            bm_b = bm25_body[idx]
            bm_s = bm25_syn[idx]
            if bm_p > 0:
                score += bm_p * 1.4
                if not reasons:
                    reasons.append("bm25")
            if bm_b > 0:
                score += bm_b * 0.45
            if bm_s > 0:
                score += min(bm_s * 0.35, 3.0)
                if not reasons:
                    reasons.append("synonym")

            # 5. Typo tolerance only when direct score is weak
            if score < 2.2:
                fuzzy_best = 0.0
                for term in primary_terms[:6]:
                    fuzzy_best = max(fuzzy_best, fuzzy_token_match(term, self._vocab[idx], cutoff=0.80))
                if fuzzy_best > 0:
                    score += fuzzy_best * 3.0
                    reasons.append("fuzzy")

            if score >= 2.0:
                ranked.append((score, skill.name, skill, reasons[:4]))

        ranked.sort(key=lambda x: (-x[0], x[1]))
        return [(skill, round(sc, 2), reasons) for sc, _, skill, reasons in ranked[:limit]]

    def route(self, task: str, limit: int = 3) -> list[Skill]:
        """Return top matching skills for an agent task."""
        return [skill for skill, _score, _reasons in self.search(task, limit=limit)]
