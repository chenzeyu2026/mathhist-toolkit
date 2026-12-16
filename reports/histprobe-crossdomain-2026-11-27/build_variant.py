# -*- coding: utf-8 -*-
"""由 probe_em_fits.json 生成含 proposed 边的变体，用于测试 P0 修复的实跑效果。"""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
data = json.loads((here / "probe_em_fits.json").read_text(encoding="utf-8"))

data["meta"]["title"] = "跨领域探针 2 · 加 proposed 边后的变体"
data["meta"]["scope"] = "在 probe_em_fits 基础上只加 PE→TH / PE→TY 两条 proposed 边，其余不变。"
data["meta"]["note"] = "HEAD 中 proposed 未登记，应报 EDGE_TYPE_UNKNOWN；工作区已登记，应放行。"

data["edges"].extend([
    {
        "id": "E:PE:maxwell>proposed>TY:maxwell-electromagnetic-theory",
        "from": "PE:maxwell",
        "to": "TY:maxwell-electromagnetic-theory",
        "type": "proposed",
        "directed": True,
        "time": {"from": 1865, "to": 1865, "precision": "year"},
        "claimant": "PE:maxwell",
        "grade": "F",
        "attestation": "textbook_simplification",
        "confidence": 0.8,
        "note": "1865 年论文给出成熟表述",
    },
    {
        "id": "E:PE:faraday>proposed>TH:faraday-law",
        "from": "PE:faraday",
        "to": "TH:faraday-law",
        "type": "proposed",
        "directed": True,
        "time": {"from": 1831, "to": None, "precision": "year"},
        "claimant": "PE:faraday",
        "grade": "F",
        "attestation": "textbook_simplification",
        "confidence": 0.7,
        "note": "定律以法拉第命名；严格数学表述通常归于后世，此处按'提出定律'测试",
    },
])

(here / "probe_em_with_proposed.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("nodes", len(data["nodes"]), "edges", len(data["edges"]))
