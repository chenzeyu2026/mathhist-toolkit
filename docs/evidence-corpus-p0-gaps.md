# P0 元数据缺口清单

- 日期：2026-11-27
- 对应产物：`corpus/p0/catalog.yaml`（50 条）
- 依据：`docs/evidence-corpus-design.md` §2（manifest 字段）、§14.5（DEC-1：点校本只收元数据）、§15.2（P0：中国古籍 20＋17–18 世纪期刊/原刊 15＋19–20 世纪专著 15）
- 纪律：未核实的字段一律 `null` / `[]`。本目录**没有**任何页码、ISBN、URL、哈希、卷期；`source` 段全空，`license.status` 全为 `unknown`、`public_copy_allowed` 全为 `false`。

## 0. 结论

**50 条里 0 条已达 A 级；全部是 S/U 级书目线索，未见原件。**

- 50/50 的 `verification_status` 为 `unverified`，`visibility` 为 `public-metadata`。
- 50/50 没有 `source.url`、`retrieved`、`sha256`、`bytes`、`page_count`、`page_map`——证据库的核心（页码映射＋清单哈希）一条都还没有。
- 20 条中国古籍全部按 DEC-1 记为 `is_scholarly_edition: true`、`editor: null`、`witness_note: 点校本，仅元数据，原文页码待核`。这批条目**即使以后拿到整理本，也只能停在 A（编订本）或 S**，不能当原文影像引。
- 17–20 世纪 30 条记的是原刊/原书，`is_contemporary_publication: true`（Riemann 1854 讲稿为身后刊行，记 `false`）。它们**有潜力**支撑 A 级，但前提是先见到可核的同一版影像；现在一条都没见。

一句话：这批是"要去找什么"的清单，不是"已经读到什么"的证据。

---

## A. 每条都缺的字段

按出现次数排序（对 50 条全部成立的排前面）：

| 字段 | 缺的条数 | 现在为什么不能填 | 去哪查 |
|---|---|---|---|
| `source.page_map` | 50（全为空数组） | 没有扫描件就没有"扫描页→印刷页"的对应关系；凭书目推页码等于编造 | 拿到影像后逐页对：卷端、版心、叶码；无页码件改记 `#s<n>`/`#f<n>` 并在 notes 说明定位法 |
| `source.url` | 50 | 未选定提供方；同一著作常有多个数字化入口，先定"以哪一件为准"再记 | B 节列的馆藏/数据库；记入前先核该件是否确为同一版 |
| `source.sha256` | 50 | 没有本地 `source/`，无文件可算；清单哈希必须对实体文件算 | 下载/自扫后按 §2 规则算（按文件名排序逐件哈希再拼算一次） |
| `source.bytes` | 50 | 同上，无文件 | 同上 |
| `source.page_count` | 50 | 无影像，扫描页数未知；不能拿印刷叶数代替 | 影像到手后按实际扫描页计数 |
| `provenance.edition_statement` | 50 | 这一项要写"刊名+年月+页"或"出版社+版次+页"，其中页码/卷期按本次纪律不得填；只写刊名等于半条书目，宁缺 | 原刊卷期页查 B 节期刊库；古籍查馆藏目录与卷端；专著查版权页 |
| `license.status` | 50 | 作品版权期与"数字化件提供方条款"是两件事。作品多为公版，但影像条款未核，按 §14.1 三项判据一项都没走完 | 逐件看提供方条款页并记判定日期（§14.1）；1990 年后刊本先按在版处理 |
| `license.basis` | 50 | 没有 `status` 就没有依据可写 | 同上；写清"作者卒年＋辖区＋提供方条款" |
| `provenance.editor` | 50（其中 22 条已列入 missing_fields） | 20 条古籍是点校本，点校者必须查到版权页才能写；30 条原刊理论上无编订者，但 1711 Newton、1713 Bernoulli、1871 Dedekind 是身后编印，编印者待核 | 版权页/卷端/序跋；身后刊本查编印者署名与书信 |
| `provenance.translation` | 18 条已列入（`null` 共 48 条） | 《几何原本》《同文算指》的译者与所据西文底本要核到具体版本；其余 30 条非译本，留空 | 译本序跋、底本比对；西文底本查克拉维乌斯著作版本 |
| `date` | 11 条为 `null` | 中国古籍成书年多存争议（周髀、九章、孙子、夏侯阳、数术记遗、数理精蕴等），不选一个说法硬填 | 传世文献目录、出土材料、成书年讨论；以"通行系年＋争议说明"记入 needs |
| `creator` | 7 条为 `null` | 撰人不详或旧题（周髀旧题周公、九章佚名、孙子、夏侯阳、五曹、数术记遗、数理精蕴敕撰） | 卷端题署、史志目录；不确定就保留 `null`，不要用"旧题"冒充作者 |
| `title` | 1 条为 `null`（Dedekind 1871） | 该件是 Dirichlet《数论讲义》第二版补编，确切篇题/编号未核，不凭印象写标题 | Dirichlet 原书 1871 年版目录；Dedekind 全集 |

> 说明：`provenance` 四问本身**没有空项**——`is_contemporary_publication`、`is_scholarly_edition` 每条都给了布尔值，`editor`/`witness_note` 每条都有值（`editor: null` 是"无编订者/待核"，不是未回答）。这是 §2 的硬要求，先满足"自陈身份"，再谈补细节。

---

## B. 按三类来源列入口（只写机构/数据库名，不写 URL）

### B1 中国古籍（对应 20 条）

| 类型 | 入口 | 用途 |
|---|---|---|
| 国家级古籍影像 | 中国国家图书馆·中华古籍资源库；中国国家图书馆善本阅览室 | 宋元明清刻、钞本影像；优先查原刻 |
| 海外汉籍 | 日本国立公文书馆（内阁文库）；日本静嘉堂文库；东京大学东洋文化研究所；京都大学人文科学研究所；哈佛燕京图书馆；美国国会图书馆；大英图书馆；法国国家图书馆（Gallica） | 《算学启蒙》《详解九章算法》等中土失传或残本多在日本 |
| 台港 | 台湾国家图书馆；台湾中研院傅斯年图书馆 | 四库系统与明清刻本 |
| 专题馆藏 | 中国科学院自然科学史研究所图书馆 | 数学古籍与整理本集中 |
| 影印丛书 | 文渊阁/文津阁《四库全书》影印本；《中国古代数学文献集成》（王远弟主编，影印，126 册） | 四库本可作参校本，不作唯一定本 |
| 检索入口（不作引据） | 中国哲学书电子化计划（ctext）；中国基本古籍库（爱如生）；殆知阁 | 只能定位，校勘差、无版本信息，不得据以引原文 |
| 整理本（只作书目，DEC-1） | 《中华大典·数学典》（山东教育出版社，4 卷 9 册）；《中国数学典籍集成》（在建，已出《算学启蒙》）；各家点校本 | 记卷页与点校者，不进全文库 |

### B2 17–18 世纪期刊/原刊（对应 15 条，含 2 条期刊论文、13 种原刊书）

| 类型 | 入口 | 用途 |
|---|---|---|
| Acta Eruditorum 系统 | 德国巴伐利亚州立图书馆（MDZ）；哥廷根大学图书馆；哈雷大学图书馆；萨克森州立图书馆（SBB） | Leibniz 1684/1686 原刊卷期页 |
| 法国期刊 | 法国国家图书馆（Gallica）；Journal des sçavans 相关数字化库 | 法文原刊与译本 |
| 英国期刊 | 英国皇家学会（Philosophical Transactions）；JSTOR | Newton 相关系目 |
| 奥地利/德国旧刊 | 奥地利国家图书馆（ÖNB）；Wolfenbüttel 赫尔佐格·奥古斯特图书馆 | 拉丁文期刊补缺 |
| 大字本与专著 | 剑桥大学图书馆；牛津 Bodleian 图书馆；大英图书馆 | Newton 1687/1704/1711、l'Hôpital 1696 等初版 |
| 全集影印（仅作对照） | 莱布尼茨全集（Akademie 版）；欧拉全集（Opera omnia）；Newton 全集（Whiteside 编） | 核原刊页码与原刊/全集对应关系；全集页≠原刊页 |

### B3 19–20 世纪专著/论文（对应 15 条）

| 类型 | 入口 | 用途 |
|---|---|---|
| 大规模公版书库 | HathiTrust；Internet Archive；Google Books；Gallica | 19 世纪刊本影像；先核版次再下载 |
| 德国数字化中心 | 哥廷根大学数字化中心（GDZ）；MDZ；SBB | Riemann 1854/1857（哥廷根学会刊物）、Dedekind、Cantor |
| 法国数学期刊库 | Numdam | Cauchy、Lebesgue 所载期刊（Journal de mathématiques pures et appliquées、Annales scientifiques de l'ENS 等） |
| 出版社平台 | Springer Link；Cambridge Core；Oxford Academic；EMS Press | van der Waerden 1930、Hardy–Wright 1938、Bourbaki 各分册的再版与影印 |
| 书目核对 | zbMATH；MathSciNet；WorldCat；KVK（德国联合目录） | 核版次、卷次、丛书号；仅书目，不作证据 |
| 馆际互借 | 中国国家图书馆 OPAC；CALIS；CASHL | 20 世纪在版权内条目只走借阅/文献传递 |
| 专门收藏 | 法国国家图书馆（BnF）；巴黎高等师范学院图书馆 | Bourbaki 分册原版 |

> 只写机构与数据库名，不写链接：链接会失效、会变权重定向，写进 manifest 之前必须先人工打开确认是同一件（§3 的"入口存在≠同一页"）。

> **zbMATH / MathSciNet 的定位（2026-11-29 补）**：本表把 zbMATH（以及 MathSciNet、MR Lookup）列为**书目核对入口**，不列入证据来源。命中只用于填 `provenance.edition_statement`、卷次、页、译本与丛书号；数据库著录不等于同一版，每条仍须对原件的**版权页或目次页**核。核对前 `verification_status` 不得因"库里有记录"而升级，`source` 段（`url` / `sha256` / `bytes` / `page_map`）一律不写数据库链接或 Zbl / MR 编号。评论（review）的分级另见 `spec/evidence-tags.md` 判例 C1：默认 `S`，只有论断是"某年学界如何评价此文"时才可作 `A`。只读检索脚本见 `tools/scripts/zbmath_lookup.py`（输出候选书目，不写任何文件）。

---

## C. 必须人工核的项

| 项 | 涉及条数 | 为什么机器不能代劳 | 判定动作（可复核） |
|---|---|---|---|
| 作者/编者 | 全部 50 | 旧题作者、身后编印、集体笔名（Bourbaki）、口译笔受（徐光启/利玛窦）都不是字符串匹配能定的 | 看卷端题署与版权页；把"题署"与"实际撰人"分开记；不确定留 `null` |
| 版次 | 专著 24 条中的多数（Newton 1687、Euler 各书、l'Hôpital、Legendre、Hilbert、Hardy–Wright、van der Waerden 等均有再版） | 同一著作不同版次页码不同；`edition_statement` 写错，后面 `#p<n>` 全废 | 对版权页与序言年份；影印本要区分"影印底本版次"与"影印本版次" |
| 卷期 | 6 条非书类（Leibniz 1684/1686、Riemann 1854 讲稿、Riemann 1857、Cantor 1874、Lebesgue 1902） | 卷/期/页三者互相校验，猜一个就会连锁错 | 查原刊目次页与年度索引；Acta Eruditorum 按年按月，不按卷号 |
| 页码映射 | 全部 50（P1 的 10 条尤其） | 扫描页序号与印刷叶码的偏移、缺页、双叶合拍，只能眼看 | 逐页读版心/叶码建 `page_map`；缺页写 `page_map_gaps`；无页码件改 `#s<n>` |
| 版权状态 | 全部 50；重点 5 条 20 世纪（van der Waerden 1930、Hardy–Wright 1938、Bourbaki 1939 起） | 作品公版≠影像可再分发（§14.1 三项）；Bridgeman 之争各国不同 | 按最保守辖区判；提供方有条款即 `local-only`；记判定日期 |
| 点校本边界 | 20 条中国古籍 | 底本公版、点校/校注/导言另有版权；影印页的再分发权另判（DEC-1 第 3、5 条） | 只记书目与卷页；manifest 固定 `is_scholarly_edition: true`；引用注明"据点校本，原文页码待核" |

---

## D. P0 验收清单与优先级

### D1 验收清单（对照 §15.2 P0 行）

| 验收项 | 状态 | 说明 |
|---|---|---|
| 50 条齐全（20/15/15） | 通过 | 分类计数 20＋15＋15＝50，id 无重复 |
| `visibility` 全部有值 | 通过 | 50/50 `public-metadata` |
| 无 `source/` 进 git | 通过 | 未创建任何 `source/`；`*.pdf` 已在 `.gitignore` |
| manifest 字段完整 | **部分通过** | §2 顶层字段与 `provenance` 四问齐全；`source`/`license` 细节按纪律留空，已登记在 `missing_fields` |
| 通过 schema 校验 | **未做** | 仓库尚无 manifest JSON Schema（§9 第 1 步未实现）；本次只做 YAML 可解析性检查，未改 schema |

### D2 先补哪 10 条，为什么

选 10 条＝古籍 3＋17–18 世纪 4＋19 世纪 3，先跑通"有页码/无页码"两种 `page_map` 形态。

| 序 | id | 为什么先补 |
|---|---|---|
| 1 | `leibniz-1684-nova-methodus` | 全库锚点条目；篇幅短（7 页级）、公版确定、数字化入口多，最容易先跑通"哈希＋page_map"全流程 |
| 2 | `newton-1687-principia-1st` | 引用频率最高；初版三编页码体系必须一次定死，否则后面所有引文都要返工 |
| 3 | `lhopital-1696-analyse` | 1696 初版与 1715 增订版页码差异大，正好验证"版次先于页码"的规则 |
| 4 | `euler-1748-introductio` | 两卷本，可先试 §8 T-10 未决的多卷页码写法，不必等定论就能记清"引的是哪一卷" |
| 5 | `gauss-1801-disquisitiones` | 有稳定的 art. 编号体系，可与页码互为校验，是检验 `page_map` 准确性的最好样本 |
| 6 | `cauchy-1821-cours-analyse` | 分析法严格化的关键件；同作者 1823 讲义相邻，两条可共用一次馆际互借 |
| 7 | `riemann-1854-habilitationsvortrag` | 无页码/身后刊行件，用来验证 `#s<n>` 与 `witness_note` 对"讲稿—刊本"关系的表述 |
| 8 | `jiuzhang-suanshu-nd-jiuzhang` | 中国古籍代表；四库本、影印本、点校本三种底本并存，先定"引哪一层"再谈页码 |
| 9 | `suanfa-tongzong-1592-tongzong` | 明刻存世多、版次系统清楚，适合练"原刻叶码＋整理本页"双坐标（规则二） |
| 10 | `jihe-yuanben-1607-xuguangqi` | 译本条目，检验 `translation` 与"底本版次"两个字段怎么写才不留歧义 |

**排在最后、P0 阶段不再投入的**：`vanderwaerden-1930`、`hardy-wright-1938`、`bourbaki-1939`（及 Lebesgue 1902/1904 的再版）。理由：版权状态未核，且多半只能 `public-metadata`，补了也进不了 P1 全文库，收益最低。

### D3 排序原则

1. **先公版、后可疑**：版权判断一次做完，避免补完页码才发现不能公开。
2. **先短篇、后多卷**：短篇能最快验证 `page_map` 与哈希流程，多卷要等 T-10 定论。
3. **一馆多件**：Cauchy 1821/1823、Euler 三书尽量同批走馆际互借，降低单件成本。
4. **不跳级**：补完的条目仍须人判等级；`corpus/` 只保证可解析，不自动升 A（§3、§5）。

---

## 附：本次未做的事

- 未建 manifest JSON Schema，未改 `tools/`、`spec/`（任务边界）。
- 未创建任何 `source/`，未下载任何文件。
- 未提交 git。
