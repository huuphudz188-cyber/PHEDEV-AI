"""Shared zero-dependency search intelligence: Vietnamese folding, code tokenization, BM25 & synonyms."""
from __future__ import annotations

import difflib
import math
import re
import unicodedata
from collections import Counter

# Bilingual EN <-> VI developer synonym groups for query expansion.
SYNONYM_GROUPS: tuple[tuple[str, ...], ...] = (
    ("bug", "error", "crash", "fix", "exception", "traceback", "loi", "sua", "hong", "treo"),
    ("build", "compile", "bundle", "package", "xay", "bien dich", "dong goi"),
    ("test", "pytest", "unittest", "spec", "check", "kiem thu", "thu nghiem"),
    ("search", "find", "lookup", "grep", "locate", "tim", "tim kiem", "tra cuu"),
    ("security", "audit", "vuln", "vulnerability", "xss", "sqli", "csrf", "bao mat", "lo hong"),
    ("auth", "login", "jwt", "token", "oauth", "permission", "xac thuc", "dang nhap", "quyen"),
    ("perf", "performance", "slow", "optimize", "latency", "benchmark", "hieu nang", "cham", "toi uu"),
    ("memory", "ram", "leak", "oom", "heap", "bo nho", "ro ri"),
    ("async", "concurrency", "thread", "mutex", "deadlock", "race", "dong bo", "da luong"),
    ("database", "db", "sql", "sqlite", "query", "migration", "schema", "co so du lieu", "truy van"),
    ("network", "http", "tcp", "dns", "tls", "ssl", "cors", "proxy", "socket", "mang"),
    ("architecture", "arch", "design", "refactor", "module", "kien truc", "thiet ke", "tai cau truc"),
    ("android", "apk", "smali", "jadx", "dex", "manifest", "gradle", "jni", "ndk"),
    ("docker", "container", "dockerfile", "deploy", "ci", "pipeline", "trien khai"),
    ("git", "branch", "merge", "conflict", "commit", "reflog", "rebase", "xung dot"),
    ("api", "rest", "endpoint", "sse", "stream", "openapi", "swagger"),
    ("log", "logging", "trace", "monitor", "health", "nhat ky", "giam sat"),
    ("cache", "caching", "redis", "lru", "bo nho dem"),
    ("config", "env", "dotenv", "settings", "cau hinh"),
    ("doc", "docs", "readme", "comment", "docstring", "tai lieu"),
    ("ui", "frontend", "react", "compose", "css", "render", "giao dien"),
    ("prompt", "agent", "tool", "llm", "gguf", "rag", "embedding", "model"),
    ("python", "pip", "venv", "pyproject", "mypy", "ruff", "fastapi"),
    ("rust", "cargo", "crate", "borrow", "lifetime", "tokio"),
    ("javascript", "js", "node", "npm", "pnpm", "express"),
    ("typescript", "ts", "tsconfig", "tsc"),
    ("cpp", "c++", "cmake", "segfault", "asan", "ubsan", "pointer"),
    ("php", "pdo", "laravel", "composer"),
    ("reverse", "reversing", "decompile", "obfuscated", "elf", "dich nguoc"),
    ("backup", "restore", "recovery", "sao luu", "khoi phuc"),
    ("upload", "file", "path", "traversal", "tai len", "duong dan"),
    ("fuzz", "property", "mock", "stub", "coverage", "do phu"),
)

_SYNONYM_INDEX: dict[str, set[str]] = {}
for _group in SYNONYM_GROUPS:
    _norm_group = {t.strip().lower() for t in _group}
    for _term in _norm_group:
        _SYNONYM_INDEX.setdefault(_term, set()).update(_norm_group - {_term})

_CAMEL_RE = re.compile(r"([a-z0-9])([A-Z])|([A-Z]+)([A-Z][a-z])")
_WORD_RE = re.compile(r"[a-z0-9+#_]+")
_VI_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "your", "have", "how",
    "what", "why", "when", "where", "are", "was", "were", "can", "will", "not", "all",
    "cua", "cho", "voi", "cac", "nhung", "mot", "trong", "khi", "nhu", "lam", "giup",
    "toi", "minh", "ban", "nay", "kia", "hay", "hoac", "va", "la", "o", "bi", "duoc",
    "ve", "ra", "len", "xuong", "den", "tu", "bang", "rat", "qua", "hon", "nhat",
}


def fold_vietnamese(text: str) -> str:
    """Lowercase and strip Vietnamese diacritics (including đ -> d) for accent-insensitive search."""
    if not text:
        return ""
    text = text.replace("đ", "d").replace("Đ", "D")
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return stripped.casefold()


def tokenize(text: str, *, drop_stopwords: bool = False, split_identifiers: bool = True) -> list[str]:
    """Tokenize mixed natural-language (EN/VI) and code identifiers (camelCase, snake_case, kebab)."""
    if not text:
        return []
    folded = fold_vietnamese(text)
    tokens: list[str] = []
    # Also split original camelCase before lowercasing
    raw_expanded = _CAMEL_RE.sub(lambda m: (m.group(1) + " " + m.group(2)) if m.group(1)
                                 else (m.group(3) + " " + m.group(4)), text)
    folded_exp = fold_vietnamese(raw_expanded)
    seen_parts: list[str] = []
    for raw in _WORD_RE.findall(folded_exp):
        if len(raw) < 2 and raw not in ("c", "r"):
            continue
        if drop_stopwords and raw in _VI_STOPWORDS:
            continue
        tokens.append(raw)
        if split_identifiers and ("_" in raw):
            for part in raw.split("_"):
                if len(part) >= 2 and (not drop_stopwords or part not in _VI_STOPWORDS):
                    seen_parts.append(part)
    # Preserve compact unsplit tokens from folded text (e.g. "unsatisfiedlinkerror")
    for raw in _WORD_RE.findall(folded):
        if len(raw) >= 3 and "_" not in raw and raw not in tokens:
            if not drop_stopwords or raw not in _VI_STOPWORDS:
                seen_parts.append(raw)
    tokens.extend(seen_parts)
    return tokens


def expand_query(query: str) -> tuple[list[str], list[str]]:
    """Return (primary_tokens, expanded_synonym_tokens) from a query string."""
    folded = fold_vietnamese(query)
    primary = list(dict.fromkeys(tokenize(query, drop_stopwords=True)))
    if not primary:
        primary = list(dict.fromkeys(tokenize(query, drop_stopwords=False)))
    expanded: list[str] = []
    seen = set(primary)
    # Match both single tokens and multi-word Vietnamese/English phrases
    candidates = set(primary)
    for phrase in _SYNONYM_INDEX:
        if " " in phrase and phrase in folded:
            candidates.add(phrase)
    for tok in candidates:
        for syn in _SYNONYM_INDEX.get(tok, ()):
            for part in tokenize(syn, drop_stopwords=True):
                if part not in seen:
                    seen.add(part)
                    expanded.append(part)
    return primary, expanded


def bm25_scores(query_terms: list[str], docs: list[list[str]],
                k1: float = 1.5, b: float = 0.75) -> list[float]:
    """Compute Okapi BM25 scores for a list of tokenized documents."""
    n = len(docs)
    if n == 0 or not query_terms:
        return [0.0] * n
    df: Counter[str] = Counter()
    doc_tfs: list[Counter[str]] = []
    lengths: list[int] = []
    for doc in docs:
        tf = Counter(doc)
        doc_tfs.append(tf)
        lengths.append(len(doc))
        for term in tf:
            df[term] += 1
    avgdl = (sum(lengths) / n) or 1.0
    scores = [0.0] * n
    unique_terms = list(dict.fromkeys(query_terms))
    for term in unique_terms:
        freq = df.get(term, 0)
        if not freq:
            continue
        idf = math.log(1.0 + (n - freq + 0.5) / (freq + 0.5))
        for i, tf in enumerate(doc_tfs):
            f = tf.get(term, 0)
            if not f:
                continue
            denom = f + k1 * (1.0 - b + b * lengths[i] / avgdl)
            scores[i] += idf * (f * (k1 + 1.0)) / denom
    return scores


def fuzzy_token_match(term: str, vocab: set[str], cutoff: float = 0.78) -> float:
    """Return best similarity score if a token closely matches any term in vocab."""
    if len(term) < 4 or term in vocab:
        return 0.0
    best = 0.0
    for cand in vocab:
        if len(cand) < 4 or abs(len(cand) - len(term)) > 2:
            continue
        if cand[0] != term[0] and cand[:2] != term[:2]:
            continue
        ratio = difflib.SequenceMatcher(None, term, cand).ratio()
        if ratio >= cutoff and ratio > best:
            best = ratio
    return best
