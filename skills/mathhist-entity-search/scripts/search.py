#!/usr/bin/env python3
"""Keyword search over the local math-history CSV tables.

Pure standard library: no install, no network, no index files on disk. Ranking
is a hand-written BM25 over latin words and CJK character bigrams, so a
two-character Chinese query such as 阿克曼 still hits, while SQLite's default
FTS5 tokenizer would treat a whole Chinese run as one token.

    py skills/mathhist-entity-search/scripts/search.py 阿克曼
    py skills/mathhist-entity-search/scripts/search.py 原始递归 --table theorems
    py skills/mathhist-entity-search/scripts/search.py primitive --json
    py skills/mathhist-entity-search/scripts/search.py --list
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[1] / "data"

TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._\-]*|[\u3400-\u4dbf\u4e00-\u9fff]+")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")

K1 = 1.2
B = 0.75

# id / label / search / show name the CSV columns the script understands.
TABLES = {
    "persons": {
        "file": "persons.csv",
        "id": "person_id",
        "label": ("name_zh", "name_en"),
        "search": ("name_zh", "name_en", "branch", "note"),
        "show": ("birth_year", "death_year", "branch", "evidence_grade", "note"),
    },
    "theorems": {
        "file": "theorems.csv",
        "id": "theorem_id",
        "label": ("name_zh", "name_en"),
        "search": ("name_zh", "name_en", "statement", "branch", "proof_status"),
        "show": ("year", "proof_status", "branch", "proposer_id", "evidence_grade", "statement"),
    },
    "relations": {
        "file": "relations.csv",
        "id": "relation_id",
        "label": ("from_id", "rel_type", "to_id"),
        "search": ("from_id", "rel_type", "to_id", "note"),
        "show": ("year", "evidence_grade", "note"),
    },
}


@dataclass
class Doc:
    table: str
    row: dict
    tf: Counter = field(default_factory=Counter)
    length: int = 0
    text: str = ""


def tokenize(text: str) -> list[str]:
    """Latin words as-is; CJK runs split into overlapping bigrams."""
    out: list[str] = []
    for match in TOKEN_RE.finditer(text or ""):
        chunk = match.group(0).lower()
        if CJK_RE.match(chunk):
            if len(chunk) == 1:
                out.append(chunk)
            else:
                out.extend(chunk[i:i + 2] for i in range(len(chunk) - 1))
        else:
            out.append(chunk)
            parts = [p for p in re.split(r"[._\-]", chunk) if p]
            if len(parts) > 1:
                out.extend(parts)
    return out


def load(data_dir: Path) -> tuple[list[Doc], list[tuple[str, Path, int]]]:
    docs: list[Doc] = []
    inventory: list[tuple[str, Path, int]] = []
    for name, spec in TABLES.items():
        path = data_dir / spec["file"]
        if not path.is_file():
            inventory.append((name, path, 0))
            continue
        rows = 0
        with path.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                if not any((v or "").strip() for v in row.values()):
                    continue
                text = " ".join((row.get(col) or "").strip() for col in spec["search"])
                tokens = tokenize(text)
                docs.append(Doc(table=name, row=row, tf=Counter(tokens),
                                length=len(tokens), text=text))
                rows += 1
        inventory.append((name, path, rows))
    return docs, inventory


def rank(docs: list[Doc], query: str) -> tuple[list[tuple[float, Doc]], list[str]]:
    terms = list(dict.fromkeys(tokenize(query)))
    if not terms or not docs:
        return [], terms
    total = len(docs)
    avgdl = (sum(d.length for d in docs) / total) or 1.0
    df = Counter()
    for doc in docs:
        for term in set(doc.tf) & set(terms):
            df[term] += 1
    scored: list[tuple[float, Doc]] = []
    for doc in docs:
        score = 0.0
        for term in terms:
            tf = doc.tf.get(term, 0)
            if not tf:
                continue
            idf = math.log(1 + (total - df[term] + 0.5) / (df[term] + 0.5))
            score += idf * tf * (K1 + 1) / (tf + K1 * (1 - B + B * doc.length / avgdl))
        if score > 0:
            scored.append((score, doc))
    scored.sort(key=lambda pair: (-pair[0], pair[1].table,
                                  pair[1].row.get(TABLES[pair[1].table]["id"], "")))
    return scored, terms


def snippet(doc: Doc, terms: list[str], width: int = 28) -> str:
    low = doc.text.lower()
    positions = [pos for pos in (low.find(t) for t in terms) if pos >= 0]
    if not positions:
        return doc.text[: width * 2]
    start = max(0, min(positions) - width)
    end = min(len(doc.text), min(positions) + width)
    body = " ".join(doc.text[start:end].split())
    return ("…" if start else "") + body + ("…" if end < len(doc.text) else "")


def render(score: float, doc: Doc, terms: list[str], rank_no: int) -> str:
    spec = TABLES[doc.table]
    row = doc.row
    ident = row.get(spec["id"], "")
    label = " / ".join(v for v in ((row.get(c) or "").strip() for c in spec["label"]) if v)
    detail = " | ".join(f"{v}" for v in ((row.get(c) or "").strip() for c in spec["show"]) if v)
    if len(detail) > 150:
        detail = detail[:150] + "…"
    lines = [f"[{rank_no}] {doc.table}/{ident}  score={score:.2f}"]
    if label:
        lines.append(f"    {label}")
    if detail:
        lines.append(f"    {detail}")
    lines.append(f"    … {snippet(doc, terms)}")
    lines.append(f"    src {row.get('source', '') or '-'}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="BM25 keyword search over local math-history CSVs.")
    ap.add_argument("query", nargs="*", help="keywords (Chinese or latin)")
    ap.add_argument("--data-dir", default=str(DEFAULT_DATA), help="CSV directory")
    ap.add_argument("--table", action="append", choices=sorted(TABLES), help="limit to a table")
    ap.add_argument("--limit", type=int, default=5, help="max hits (default 5)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--list", action="store_true", help="list tables and row counts")
    args = ap.parse_args()

    data_dir = Path(args.data_dir)
    if not data_dir.is_dir():
        print(f"error: data dir not found: {data_dir}", file=sys.stderr)
        return 2

    docs, inventory = load(data_dir)
    if args.list:
        for name, path, rows in inventory:
            print(f"{name:10s} rows={rows:<4d} file={path}")
        print(f"total docs={len(docs)}")
        return 0

    tables = set(args.table) if args.table else set(TABLES)
    docs = [doc for doc in docs if doc.table in tables]
    query = " ".join(args.query).strip()
    if not query:
        ap.print_help()
        return 2

    scored, terms = rank(docs, query)
    hits = scored[: max(0, args.limit)]

    if args.json:
        payload = {
            "query": query,
            "terms": terms,
            "docs_indexed": len(docs),
            "hits": [
                {
                    "table": doc.table,
                    "id": doc.row.get(TABLES[doc.table]["id"], ""),
                    "score": round(score, 4),
                    "source": doc.row.get("source", ""),
                    "snippet": snippet(doc, terms),
                    "row": doc.row,
                }
                for score, doc in hits
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if not docs:
        print(f"0 docs indexed — no rows found in {data_dir}")
        return 0
    if not hits:
        print(f"0 hits for {query!r} (docs={len(docs)} terms={terms})")
        return 0

    print(f"query={query!r} docs={len(docs)} hits={len(scored)} shown={len(hits)}")
    for i, (score, doc) in enumerate(hits, 1):
        print(render(score, doc, terms, i))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
