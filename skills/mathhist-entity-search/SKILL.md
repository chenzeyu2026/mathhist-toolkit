---
name: mathhist-entity-search
description: "数学史实体关系检索：在本地 CSV（人物 / 定理 / 关系）上按关键词检索，返回命中行与来源定位符。当需要查某位数学家的贡献与生卒、某定理的提出者/年份/证明状态/出处、或两人两定理之间的证明与影响关系时使用。纯标准库脚本，不联网、不装依赖。"
---

# 数学史实体检索

薄技能：规则在本文，数据在 `data/`，检索逻辑在 `scripts/search.py`。回答「谁在哪一年因哪份文本提出/证明了什么、依据在哪」时先查这里，再去读原文。

## 数据

| 表 | 文件 | 表达什么 |
|---|---|---|
| persons | `data/persons.csv` | 人物、生卒年（未核实写 `unknown`）、所属分支 |
| theorems | `data/theorems.csv` | 定理、年份、证明状态、陈述、提出者 |
| relations | `data/relations.csv` | 边：谁证明/陈述/改写/影响了谁 |

数据是从 `research/ackermann-1928/`（note 的 M/E/U 条目、ontology 的节点与边骨架）抽取的阿克曼函数线实录，每条带 `source` 定位符与 `evidence_grade`（A/S/F/U）。字段、分级口径、ID 前缀、扩展方式见 `data/SCHEMA.md`。

## 检索

```powershell
# 默认查全部表，返回前 5 条
py scripts/search.py 阿克曼

# 限定表、放宽条数
py scripts/search.py 原始递归 --table theorems --limit 3

# 机器可读（含整行与 snippet）
py scripts/search.py primitive --json

# 先看数据规模
py scripts/search.py --list
```

中文按字符二元组切分、拉丁按词切分，打分是手写 BM25；因此 `阿克曼`、`原始递归`、`primitive` 都能命中，无需分词库。每条命中给出：表/ID、名称、关键字段（含证据等级）、原文片段、`src` 来源定位符。

## 边界

- 空库（CSV 无数据行）返回 `0 docs indexed`；无命中返回 `0 hits`，两者都以退出码 0 结束，便于脚本串联。
- 只做关键词与实体关系检索。证据分级规则、时间模型、失败路线的判定标准在 `spec/`，本技能只搬运 `research/` 已标注的等级，不重新判级。
- 新语料先按 `data/SCHEMA.md` 的字段与分级口径落表再检索；不要为了迁就脚本改字段语义，也不要把二手转述标成 `A`。
