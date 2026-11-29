#!/usr/bin/env python3
"""只读 zbMATH Open 书目检索：打印候选书目，不改任何文件。

用法（在仓库根目录；PowerShell 里带空格的短语查询用 --%）：
    py -3 tools/scripts/zbmath_lookup.py --% "au:Riemann ti:\"Ueber die Hypothesen\"" --limit 5
    py -3 tools/scripts/zbmath_lookup.py --json "cc:01A55 py:2024"

输出：检索式、查询时间、候选书目（库 / 年 / 作者 / 题名 / 出处 / MSC / 评论 / 链接）。

边界：命中只是书目线索。回填前必须对原件版权页或目次页核；不得把数据库链接
或 Zbl / MR 编号写进 source；评论分级见 spec/evidence-tags.md 判例 C1。
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

API = "https://api.zbmath.org/v1/document/_search"
USER_AGENT = "mathhist-toolkit-zbmath-lookup/0.1 (read-only; manual verification)"
BLOCKED_MARK = "unavailable due to conflicting licenses"


def fetch(query: str, limit: int, timeout: float) -> tuple[str, dict]:
    """请求一页结果；zbMATH 用 404 表示零命中，这里按 0 条处理。"""
    url = API + "?" + urllib.parse.urlencode(
        {"search_string": query, "results_per_page": str(limit)},
        quote_via=urllib.parse.quote,
    )
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return url, {"result": [], "status": {"nr_total_results": 0, "nr_request_results": 0}}
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"HTTP {exc.code}：{detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"网络错误：{exc.reason}") from exc
    except TimeoutError as exc:
        raise RuntimeError("连接超时") from exc
    try:
        payload = json.loads(body)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"返回不是 JSON：{exc}") from exc
    if not isinstance(payload, dict) or "result" not in payload:
        raise RuntimeError("返回结构异常：缺少 result")
    return url, payload


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _authors(record: dict) -> list[str]:
    contributors = record.get("contributors") or {}
    authors = contributors.get("authors") or []
    names: list[str] = []
    for item in authors:
        if isinstance(item, dict):
            name = _text(item.get("name"))
            if name:
                names.append(name)
    return names


def _titles(record: dict) -> tuple[str, str]:
    title = record.get("title") or {}
    return _text(title.get("title")), _text(title.get("original"))


def _review_summary(record: dict) -> tuple[str, list[dict]]:
    reviews: list[dict] = []
    blocked = 0
    for contribution in record.get("editorial_contributions") or []:
        if not isinstance(contribution, dict):
            continue
        text = _text(contribution.get("text"))
        if BLOCKED_MARK in text.lower():
            blocked += 1
            continue
        if contribution.get("contribution_type") != "review":
            continue
        reviewer = contribution.get("reviewer") or {}
        name = _text(reviewer.get("name")) or _text(reviewer.get("sign"))
        reviews.append({"reviewer": name or "未署名", "blocked": False})

    parts: list[str] = []
    if reviews:
        parts.append("有：" + "、".join(item["reviewer"] for item in reviews))
    if blocked:
        parts.append(f"{blocked} 条正文因版权屏蔽")
    return ("；".join(parts) if parts else "—"), reviews


def _msc(record: dict) -> list[dict]:
    entries: list[dict] = []
    for item in record.get("msc") or []:
        if isinstance(item, dict) and item.get("code"):
            entries.append({"code": str(item["code"]), "text": _text(item.get("text"))})
    return entries


def _languages(record: dict) -> list[str]:
    language = record.get("language") or {}
    return [str(item) for item in (language.get("languages") or []) if item]


def normalize(record: dict) -> dict:
    title, original = _titles(record)
    review_summary, reviews = _review_summary(record)
    return {
        "database": _text(record.get("database")),
        "identifier": _text(record.get("identifier")),
        "year": _text(record.get("year")),
        "authors": _authors(record),
        "title": title,
        "original_title": original,
        "source": _text((record.get("source") or {}).get("source")),
        "document_type": _text((record.get("document_type") or {}).get("description")),
        "languages": _languages(record),
        "msc": _msc(record),
        "review_summary": review_summary,
        "reviews": reviews,
        "zbmath_url": _text(record.get("zbmath_url")),
    }


def _cell(value: str) -> str:
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ").strip()


def render_markdown(query: str, queried_at: str, payload: dict) -> str:
    status = payload.get("status") or {}
    total = status.get("nr_total_results", 0)
    results = [normalize(item) for item in (payload.get("result") or []) if isinstance(item, dict)]

    lines = [
        "# zbMATH 候选书目（只读）",
        "",
        f"- 检索式：`{query}`",
        f"- 查询时间：{queried_at}",
        f"- 接口：`{API}`",
        f"- 命中：{total} 条；本页 {len(results)} 条",
        "- 说明：候选仅供人工核对；数据库命中不等于见到同一版；脚本不写入任何文件。",
        "",
    ]

    if not results:
        lines += ["（无命中。zbMATH 对零结果返回 404，本脚本按 0 条处理。）", ""]
    else:
        lines += [
            "| # | 库 | 年 | 作者 | 题名 | 出处 | MSC | 评论 | 链接 |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for index, item in enumerate(results, 1):
            title = item["title"]
            if item["original_title"] and item["original_title"] != title:
                title = f"{title} / 原题：{item['original_title']}"
            msc = "、".join(entry["code"] for entry in item["msc"])
            link = item["zbmath_url"]
            if item["identifier"]:
                link = f"{link}（{item['identifier']}）" if link else item["identifier"]
            lines.append(
                "| {0} | {1} | {2} | {3} | {4} | {5} | {6} | {7} | {8} |".format(
                    index,
                    _cell(item["database"]),
                    _cell(item["year"]),
                    _cell("；".join(item["authors"])),
                    _cell(title),
                    _cell(item["source"]),
                    _cell(msc),
                    _cell(item["review_summary"]),
                    _cell(link),
                )
            )
        lines.append("")

    lines += [
        "## 回填前必须做",
        "",
        "1. 对原件的版权页或目次页核版次、卷期、页；核对前 `verification_status` 不变。",
        "2. 不把数据库链接或 Zbl / MR 编号写进 `source`。",
        "3. 评论按 `spec/evidence-tags.md` 判例 C1：默认 `S`；只有「某年学界如何评价此文」可作 `A`。",
        "",
    ]
    return "\n".join(lines)


def render_json(query: str, url: str, queried_at: str, payload: dict) -> str:
    status = payload.get("status") or {}
    results = [normalize(item) for item in (payload.get("result") or []) if isinstance(item, dict)]
    body = {
        "query": query,
        "queried_at": queried_at,
        "endpoint": API,
        "request_url": url,
        "total": status.get("nr_total_results", 0),
        "returned": len(results),
        "results": results,
        "note": "候选书目，仅供人工核对；命中不等于同一版；本脚本不写任何文件。",
    }
    return json.dumps(body, ensure_ascii=False, indent=2)


def main() -> int:
    parser = argparse.ArgumentParser(description="只读 zbMATH Open 书目检索（输出候选，不回写）")
    parser.add_argument(
        "query",
        help='zbMATH 检索式，例如 au:Riemann ti:"Ueber die Hypothesen"',
    )
    parser.add_argument("--limit", type=int, default=5, help="返回条数，1–50，默认 5")
    parser.add_argument("--json", action="store_true", help="输出 JSON 而不是 Markdown")
    parser.add_argument("--timeout", type=float, default=20.0, help="超时秒数，默认 20")
    args = parser.parse_args()

    if not 1 <= args.limit <= 50:
        parser.error("--limit 必须在 1–50 之间")
    if args.timeout <= 0:
        parser.error("--timeout 必须大于 0")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    queried_at = datetime.now().astimezone().isoformat(timespec="seconds")
    try:
        url, payload = fetch(args.query, args.limit, args.timeout)
    except RuntimeError as exc:
        print(f"zbMATH 查询失败：{exc}", file=sys.stderr)
        return 2

    if args.json:
        print(render_json(args.query, url, queried_at, payload))
    else:
        print(render_markdown(args.query, queried_at, payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
