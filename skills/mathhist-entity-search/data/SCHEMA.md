# 数据目录字段说明

三张表，用人物—定理—关系表达数学史实体。UTF-8、首行表头、逗号分隔；字段内含逗号时加双引号。

ID 前缀沿用 `spec/object-model.md` §1：`PE:` 人物、`TH:` 定理、`E:` 边（`E:<from>><type>><to>`，由端点与类型派生）。

## 数据来源与分级

- 条目取自 `research/ackermann-1928/note.md` 的 M1–M11、E1–E19、U1–U22 与 `ontology.md` §1–§2 的节点/边骨架，不在此另做史学判断。
- `evidence_grade` 按 `research/ackermann-1928/ontology.md` §2 的折算：`A` = 已核原件或原文；`S` = 已核书目或二手研究；`F` = 教材/课程/社区材料；`U` = 未核到。字母与 `spec/evidence-tags.md` 的四级一致。
- 降级纪律：只见书目、未见正文的条目写 `S`；经他人转述、未接触原件的写 `S` 或 `F`，**不写 `A`**。单条记录内部的不确定写进 `note`（如「正文未通读（U1）」）。
- 人物生卒年：本仓库材料未核实，一律写 `unknown`，不按记忆补年份；`name_zh` 无通行译名时留空，检索走 `name_en`。

## persons.csv

| 字段 | 必/选 | 说明 |
|---|---|---|
| `person_id` | 必 | `PE:<slug>`，全库唯一 |
| `name_zh` | 选 | 中文名；无通行译名留空 |
| `name_en` | 必 | 拉丁字母名，英文查询入口 |
| `birth_year` | 选 | 整数，公元前为负；未核实写 `unknown` |
| `death_year` | 选 | 同上 |
| `branch` | 选 | 分支 ID：`BR-LOG-REC`（递归论）、`BR-CS-TCS`（理论计算机科学） |
| `note` | 选 | 一句话定位（做了什么、哪一年），不写生平轶事 |
| `source` | 必 | 见「来源写法」 |
| `evidence_grade` | 必 | `A` / `S` / `F` / `U` |

## theorems.csv

| 字段 | 必/选 | 说明 |
|---|---|---|
| `theorem_id` | 必 | `TH:<slug>` |
| `name_zh` / `name_en` | 必 | 定理名；无通行中文名时 `name_zh` 留空 |
| `year` | 选 | 整数，公元前为负；未核实写 `unknown` |
| `proof_status` | 必 | `proved` / `conjectured` / `disproved` / `invalid` / `unknown` |
| `branch` | 选 | 分支 ID |
| `statement` | 必 | 一句话陈述，条件与结论在句内可辨 |
| `proposer_id` | 选 | `PE:` ID；多人用 `;` 分隔 |
| `source` | 必 | 见「来源写法」 |
| `evidence_grade` | 必 | 同上 |
| `note` | 选 | 证据缺口（U 编号）、卷页、刊出信息等 |

## relations.csv

| 字段 | 必/选 | 说明 |
|---|---|---|
| `relation_id` | 必 | `E:<from>><rel_type>><to>`，与端点一致 |
| `from_id` | 必 | `PE:` 或 `TH:` |
| `rel_type` | 必 | 见词表 |
| `to_id` | 必 | `PE:` 或 `TH:` |
| `year` | 选 | 关系成立年份；不确定留空 |
| `note` | 选 | 该关系的具体依据与缺口 |
| `source` | 必 | 见「来源写法」 |
| `evidence_grade` | 必 | 同上 |

`rel_type` 词表（可扩展，扩展时同步改本文件与本表）：`stated` 陈述、`proved` 证明、`refuted` 反驳、`reformulated` 改写、`reported` 转述、`influenced` 影响、`introduced` 引入、`depends_on` 依赖、`generalizes` 推广、`specializes` 特例、`applied` 应用、`benchmarked` 基准测量、`taught` 传授。

区分 `stated` 与 `reported`：本人提出该主张用 `stated`；转述他人主张、未接触原始表述用 `reported`。

## 来源写法

`TX:<slug>#<locator>`，例如 `TX:ackermann-1928#pp.118-133`、`TX:meyer-ritchie-1967#Theorem-7`。`TX:` 是书目实体，`#` 后为卷页/定理号等定位符；无定位符只写 `TX:<slug>`。`TX:` 键与 `research/ackermann-1928/ontology.md` §1.2 的文本节点一致，新增文献沿用同一命名。

## 加字段或加表

1. 新增可检索字段：改 `scripts/search.py` 的 `TABLES[<表>]["search"]`；只展示不参与检索的字段加进 `["show"]`。
2. 新增表：在 `TABLES` 里加一项（`file` / `id` / `label` / `search` / `show`），`source` 列名保持不变；脚本按列名取值，无需改其它代码。
3. 改完跑 `py scripts/search.py --list` 确认行数，再跑一条已知命中的查询。
