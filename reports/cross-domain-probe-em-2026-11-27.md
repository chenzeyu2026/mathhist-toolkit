# 跨领域探针 2：电磁史（法拉第—麦克斯韦—赫兹）能否落入同一框架

- 生成时间：2026-11-27（Asia/Shanghai），在核物理探针之后
- 对照报告：`reports/cross-domain-probe-2026-11-27.md`（核物理/元素周期表讲座，13 节点 / 7 边 / 3 孤立）
- 框架：`d:\AI本地\mathhist-toolkit-public\`，edge-signatures v1，graphlint 0.2.0
- 性质：**只做探针，不改仓库**。`spec\` 与 `tools\` 一律未改；本次产出只在 `_tmp_histprobe\` 与 `reports\`。

## 0. 快照与并发改动

仓库里另一个会话正在改 schema 与测试。为避免结果随对方编辑漂移，先冻结两份快照，全部实跑都在快照里完成：

| 快照 | 位置 | 边类型 | 分支目录 | 用途 |
|---|---|---|---|---|
| `_baseline` | `_tmp_histprobe\_baseline\`（`git archive HEAD`） | **36** | 62 + 8 proposed，无领域轴 | 与核物理探针同一版本，作正式对照 |
| `_worktree` | `_tmp_histprobe\_worktree\`（当时工作区拷贝） | **37**（含 `proposed`） | 62 + 8 + **5 领域根**（DM-PHYS 等 6 域） | 实测对方正在落地的 P0 是否真的解决问题 |

结论里凡涉及 `proposed`、领域轴，都会标明是哪份快照的结果。核物理探针的图包仍在仓库外 `d:\AI本地\_tmp_histprobe\`，未移动、未覆盖。

## 一、探针对象

同一条线取三段，正好覆盖概念—数学化—实验三个环节：

1. **1831**：法拉第电磁感应实验；力线（lines of force）作为表征手段。
2. **1861–65**：麦克斯韦引入位移电流，给出电磁场方程组的成熟表述。
3. **1887**：赫兹用火花隙实验产生并接收电磁波，测驻波波长。

图包 `probe_em_fits.json`：**13 节点 / 8 边**。比核物理多 1 条边，因为把失败路线 `FA:luminiferous-ether —targets→ TY` 也纳入实测（核物理报告只在正文提到 FA，未入图）。

- 节点：3 人物（法拉第、麦克斯韦、赫兹）、2 概念（电磁感应、位移电流）、1 记号（力线）、1 定理（法拉第定律）、1 理论（麦克斯韦理论）、2 事件（1831 实验、1887 实验）、1 机构（皇家研究院）、1 问题（电磁波是否存在）、1 失败（以太说）。
- 边只用现有类型：`participates_in`、`part_of`、`introduced`、`denotes`、`exemplifies`、`targets`。

## 二、实跑结果

### 2.1 主图：能安放的部分

```
probe_em_fits.json（HEAD，36 边）
汇总：error 3 / warning 0 · nodes 13 / edges 8
ISOLATED_NODE：TH:faraday-law
ISOLATED_NODE：ORG:royal-institution
ISOLATED_NODE：PR:electromagnetic-wave-existence
```

10 个节点全部挂上，零端点错误；3 个孤立节点恰好是「没有合法边可连」的三处。工作区快照（37 边）跑同一图，结果完全一致——新增的 `proposed` 是加边类型，不会自动把孤立节点接上。

### 2.2 反面样本：安不进去的实体

```
probe_em_gaps.json（HEAD）
汇总：error 9 / warning 0 · nodes 4 / edges 6
NODE_TYPE_UNKNOWN   ×3  instrument / phenomenon / dataset
EDGE_TYPE_UNKNOWN   ×4  uses_instrument / confirms / predicts / hosted_by
ENDPOINT_TYPE       ×2  supports 从 dataset 出发；concerns 指向 phenomenon
```

比核物理反面样本多 5 条，因为这次把「supports 从数据出发」和「分支 concerns 指向现象」也单独测了——这两条边**类型是登记的**，错在端点，属于比「类型不存在」更隐蔽的一层。

### 2.3 三个补充实验

| 实验 | 文件 | 快照 | 结果 | 说明 |
|---|---|---|---|---|
| 加 `proposed` 边 | `probe_em_with_proposed.json`（13/10） | HEAD | 4 error：`EDGE_TYPE_UNKNOWN`×2 + 孤立×2 | `proposed` 未登记 |
| 同一文件 | 同上 | 工作区 | 2 error：只剩 ORG、PR 孤立 | `proposed` 已生效，TH 被接上 |
| 实验→理论写成 `part_of` | `probe_em_partof.json`（3/2） | HEAD | **0 error / 0 warning** | `note` 留空也放行 |
| 分支归属 | `probe_em_branch.json`（2/0） | HEAD / 工作区 | **0 error / 0 warning** | 含目录里没有的 `BR-X-ELECTROMAGNETISM` 与 `BR-DOM-PHYS` |
| 把上一文件放进快照 `samples/` 跑 `check-all` | — | HEAD / 工作区 | 两份均 0 error；全局 11 files / 266 nodes / 417 edges / 0 error / 60 warning | 全局检查也不拦 |

最后一行很重要，见 §4.1：**它推翻了核物理报告 5.1 的一个说法**。

## 三、能安放的层（与核物理逐项对齐）

| 层 | 核物理探针 | 电磁探针 | 判断 |
|---|---|---|---|
| 人物 | 门捷列夫、卢瑟福、查德威克 | 法拉第、麦克斯韦、赫兹 | 完全可用 |
| 事件 | α 散射实验 | 1831 感应实验、1887 火花实验 | 完全可用 |
| 概念 | 原子核、中子、幻数 | 电磁感应、位移电流 | 完全可用 |
| 记号 | 核素记号 `{}^{A}_{Z}X` | 力线 `NO:field-lines` + `denotes` | 完全可用；`kind: term` 落位 |
| 定理 | 周期律（勉强） | 法拉第定律 | 类型可用，但「提出者」边缺失（§4.2） |
| 理论 | 核壳模型 | 麦克斯韦理论 | 可用；`CO —exemplifies→ TY` 两域都顺 |
| 失败 | （正文提到，未入图） | 以太说 `superseded_theory` | 可用；与 `object-model.md` 自带的 `FA:euclid-a-priori → TY` 例子同型 |
| 问题 | 合成 119 号元素 | 电磁波是否存在 | 类型可用，但「实验解决」无合法边（§4.3） |
| 机构 | 近代物理所（孤立） | 皇家研究院（孤立） | 类型可用，缺机构—事件/装置边（§4.7） |
| 文本/期刊/观点 | 报告称可用，未入图 | 本次未入图 | 未测，不下结论 |

一个总体判断：**电磁史比核物理更「数学原生」**。麦克斯韦这一段的产物本来就是概念、记号、定理、理论，16 类节点里能直接接住的更多；真正卡住的是实验侧四件套（装置、现象、数据、证实），而不是整个领域错位。

## 四、卡住的例子（按核物理报告编号对齐）

### 4.1 分支轴：不是「报错拒收」，而是「静默通过」（对应 5.1，并修正其结论）

核物理报告 5.1 说：硬造 `BR-X-NUCPHYS` 时，「schema 层不报错，但 graphlint 的 `check-all` 会用 `branches.json` 做全局 ID 校验（`load_branch_ids`），该 ID 不在目录，会被判非法」。

实测**不成立**：

- `probe_em_branch.json`（含目录里没有的 `BR-X-ELECTROMAGNETISM`，以及工作区才有的 `BR-DOM-PHYS`）放入两份快照的 `spec/framework/samples/`，跑 `check-all`，该文件均为 **0 error / 0 warning**。
- 代码路径：`check_global_ids` 拿着 `catalog_ids` 只做一件事——**目录内的 ID 豁免重复检查**（`checks.py` 里 `if not nid or nid in catalog_ids: continue`），从不检查「ID 是否在目录里」。`load_branch_ids` 的返回值只用于这个豁免。测试文件 `tests/test_graphlint.py:343-365` 也印证：它测的是「目录投影不算重复」，不是「非目录 ID 非法」。

所以分支轴的缺口比核物理报告描述的**更危险**：`BR-X-ELECTROMAGNETISM` 可以带着 `view_classes: ["物理学"]` 静默进入图包，lint 一声不响。这不是「扩展槽不够」，也不是「会被拒收」，而是**取景轴没有执行机构**。

工作区的 `domain_axis`（6 域 / 5 个 `BR-DOM-*` 根）已经写进 `branches.json`，`signatures.py` 也新增了 `load_domains`；但 graphlint 仍不校验 `domain` 字段，也不校验分支是否属于某域。即使挂了领域根，`concerns` 的 `to` 仍不含 `phenomenon`——实测 `BR-X-ELECTROMAGNETISM —concerns→ PH:electromagnetic-wave` 报 `ENDPOINT_TYPE`。**领域轴目前只是目录与 loader 能力，不是校验能力。**

### 4.2 「某人提出某定律/理论」没有边（对应 5.2）

- HEAD：`TH:faraday-law` 孤立；`PE:maxwell —proposed→ TY` 也无法写。
- 工作区：`proposed` 已登记（`person → theorem/theory`）。同一变体文件从 4 个 error 降到 2 个，法拉第定律被接上。
- 结论：这是**共性缺口**，且已被正在进行的 P0 修掉一半。注意 `proposed` 只覆盖 `person → TH/TY`：麦克斯韦提出理论、法拉第提出定律都能写，但「赫兹实验解决存在问题」仍无处安放（见 4.3）。

### 4.3 实验「证实」理论没有边（对应 5.3，但比核物理更隐蔽）

- `confirms` 未登记，`EV —confirms→ TY` 直接 `EDGE_TYPE_UNKNOWN`。
- 更值得注意的是：把同一句话写成 `EV —part_of→ TY`，**0 error / 0 warning，即使 `note` 为空**（`probe_em_partof.json`）。
- 对照核物理 5.3：`EV —part_of→ CO` 会触发 `NOTE_REQUIRED`（`part_of` 的 `require_note_when_to: [concept, method]`）；指向 `TY/TH` 时反而没有任何提示。也就是说，**同一语义失真，核物理至少被强制写 note，电磁线可以完全静默**。
- 这是本次最值得记的一条：缺口是共性的，但 lint 的「可见度」取决于目标节点类型，不能把「零报错」当成「语义合法」。

### 4.4 装置/仪器没有节点类型（对应 5.4）

- `instrument`、`uses_instrument` 未登记；火花隙谐振器、感应圈无处安放。
- 与核物理的差别：HIRFL 还牵涉「机构—国家立项—工程史」，火花隙只是台式仪器。**类型缺口相同，核物理多一层工程/建制史**。

### 4.5 现象/效应没有节点类型（对应 5.5）

- `phenomenon` 未登记；电磁波作为「被观测到的现象」既不能进 `TH`（不是可证命题），也不能进 `CO`（不是定义单元）。
- 新增实测：即使分支轴可用，`branch —concerns→ phenomenon` 也报 `ENDPOINT_TYPE`。**领域轴解决了「分支放哪」，没解决「分支能索引什么」。**

### 4.6 观测数据/图表没有载体类型（对应 5.6）

- `dataset` 未登记；`supports` 虽已登记，但 `from` 只接受 `witness/text`，从数据集出发报 `ENDPOINT_TYPE`。
- 电磁线比核物理更痛：赫兹的驻波波长数据是「电磁波存在」的**首要证据**，不是边角论据；写不进 `supports` 就等于把核心证据降级成 note。

### 4.7 机构 ↔ 事件/装置 无连接（对应 5.7）

- `hosted_by` 未登记，`ORG:royal-institution` 孤立。
- 但电磁线有一条核物理没有的退路：`PE —employed_by→ ORG` 是合法的。法拉第长期任职皇家研究院，可以硬连；核物理的近代物理所没有对应人物节点。
- 所以这里要分清：**「ORG 孤立」在电磁线是建模选择，不是无路可走**；真正缺的是「机构承办/资助了某实验或装置」这条语义。核物理的 5.7 比电磁线更硬。

### 4.8 方程/基本定律无独立位置（对应 5.8）

- `TH:faraday-law` 只能塞 `theorem` + `proof_status: proved`；麦克斯韦方程组没有独立位置，只能拆进 `TY.assumptions` 与 `TY.core_concepts`。
- 与核物理 5.8 完全同构。电磁线更刺眼：1861–65 的主对象就是「方程组」，却在图里只能做理论节点的附属。

### 4.9 长时段背景与学派（对应 5.9）

本次电磁探针**没有建**长时段分期与学派节点，因此不下结论。列为未测项：如果要做，应另建一张含「二战前后电磁研究停滞/转移」与「卡文迪许学派」的图，不能拿这张 13 节点图外推。

### 4.10 电磁线特有的两处

1. **理论预言现象**：`TY —predicts→ PH` 无登记边。麦克斯韦「预言电磁波」是这条线的主句，核物理里对应句式弱得多。
2. **力线图示的载体**：`NO.kind` 的文档口径只有 `symbol/term/unit/name`，力线作为「术语」能进（本次 `kind: term` 通过），但力线**图示**没有位置；graphlint 不校验 `kind` 取值，所以就算写 `diagram` 也会静默通过——又一处「文档层缺、校验层不响」。

## 五、逐条对照：共性 / 核物理特有 / 电磁特有

| # | 缺口 | 核物理表现 | 电磁表现 | 归类 |
|---|---|---|---|---|
| 1 | 分支轴无执行机构 | 报告称会被 check-all 判非法 | 实测 check-all 0 报错，静默通过 | **共性**（并修正核物理结论） |
| 2 | 人物→定律/理论（提出） | 门捷列夫、周期律孤立 | 法拉第定律孤立；工作区 `proposed` 修复 | **共性** |
| 3 | 实验→理论（证实） | `confirms` 缺失；`EV→CO` 强制 note | `confirms` 缺失；`EV→TY` 的 `part_of` 完全静默 | **共性**，电磁更隐蔽 |
| 4 | 装置/instrument | HIRFL 无类型 | 火花隙无类型 | **共性** |
| 5 | 现象/phenomenon | 光电效应、幻数 | 电磁波；“分支索引现象”也失败 | **共性** |
| 6 | 数据/dataset | 比结合能曲线 | 赫兹驻波数据（首要证据） | **共性**，电磁更痛 |
| 7 | 机构↔事件/装置 | IMPCAS 孤立，无退路 | 皇家研究院孤立，但有 `employed_by` 退路 | **共性**，核物理更硬 |
| 8 | 方程/定律无独立位置 | 薛定谔方程、周期律 | 麦克斯韦方程组、法拉第定律 | **共性** |
| 9 | 长时段/学派 | 二战停滞、哥本哈根学派 | 本次未测 | 不下结论 |
| 10 | 理论预言现象 `predicts` | 弱 | 麦克斯韦预言电磁波（主句） | **电磁特有**（高频） |
| 11 | 力线图示载体 | 无对应 | 力线图只有 term 位，没有 diagram 位 | **电磁特有** |

**核物理特有**（不是非数学领域的共性）：大科学装置—国家立项—工程史这一层（HIRFL/HIAF）；长时段停滞与学派（本次未测，但对象本身是核物理/冷战史）；核素记号与超重核合成（电磁线没有对应物，但这不是缺口，只是领域差异）。

**共性**：1–8。可以概括成一句话——**框架的证据层与关系层够用，领域轴与实验侧实体不够用**。

## 六、对 P0/P1 建议的实测

| 建议 | 工作区现状 | 实测效果 | 判断 |
|---|---|---|---|
| P0 `proposed`（person→TH/TY） | 已加，37 类边 | 变体 4 error → 2 error；法拉第定律接上 | **有效**，建议保留 |
| P0 分支领域轴 | `branches.json` 已加 6 域 / 5 根；`load_branch_ids/load_domains` 可读 | 对 graphlint 判定**零影响**；BR-X 仍静默通过；`concerns` 仍不能指现象 | **只完成目录与 loader，未完成校验** |
| P1 `instrument/phenomenon` + `uses_instrument/confirms` | 未加 | 反面样本 9 error 不变 | 仍缺 |
| P1 `EV → ORG`（`hosted_by`） | 未加 | 皇家研究院仍孤立 | 仍缺 |
| P2 `dataset` + `supports` 从数据出发 | 未加 | `supports` 从 dataset 出发仍 `ENDPOINT_TYPE` | 仍缺 |
| 新增建议 | — | `predicts` 在电磁线是主句；建议与 `confirms` 一起评估 | 待定 |

## 七、结论

1. **电磁史的可安放率高于核物理**：13 节点里 10 个能挂上边，且用的是同一套 36 类边；这不是因为电磁史更简单，而是因为它本来就长在概念—记号—定理—理论上。
2. **共性缺口 8 条**：分支轴无执行机构、提出关系、实验证实、装置、现象、数据、机构—事件、方程/定律。它们不是核物理特有，第二份探针逐条复现了。
3. **核物理特有**的是大科学装置—国家立项—工程史，以及长时段/学派（后者本次未测）；**电磁特有**的是「理论预言现象」与「力线图示」。
4. **修正核物理报告 5.1**：`check-all` 不校验分支 ID 是否在目录，`BR-X` 会静默通过。分支轴的问题是「没有执行机构」，不是「会被判非法」。这一点比原报告更严重，因为错误不会在 CI 里暴露。
5. **`proposed` 已实测有效**，但它只解决「人提出定律/理论」；「实验解决存在问题」仍无解——核物理的 119 号元素可以靠 `ME —resolves→ PR` 接上，电磁的「电磁波是否存在」只能靠实验判定，于是 `PR` 在电磁线孤立。这是两份探针最有信息量的差异。
6. 仍然**不建议**把非数学内容硬迁到现有 16 类里：`part_of` 静默吸收「证实」的实测已经说明，硬迁会把语义失真藏进零报错。

## 八、文件与复跑

产出（均在 `d:\AI本地\mathhist-toolkit-public\` 内）：

| 文件 | 内容 |
|---|---|
| `_tmp_histprobe\probe_em_fits.json` | 主图，13 节点 / 8 边，3 孤立 |
| `_tmp_histprobe\probe_em_gaps.json` | 反面样本，4 节点 / 6 边，9 error |
| `_tmp_histprobe\probe_em_with_proposed.json` | 主图 + 2 条 `proposed` 边，13 / 10 |
| `_tmp_histprobe\probe_em_partof.json` | `EV —part_of→ TY` 静默测试，3 / 2 |
| `_tmp_histprobe\probe_em_branch.json` | 分支归属测试，2 / 0 |
| `_tmp_histprobe\log_head_*.txt` | HEAD 快照全部实跑输出 |
| `_tmp_histprobe\log_worktree_*.txt` | 工作区快照全部实跑输出 |
| `_tmp_histprobe\log_*_checkall.json` | 两份快照的 `check-all --json` 原始输出 |
| `_tmp_histprobe\_baseline\` / `_worktree\` | 两份冻结快照（只读用途，可整体删除） |
| `_tmp_histprobe\build_variant.py` | 由主图生成 `proposed` 变体的小脚本 |

复跑（HEAD 基线）：

```
cd d:\AI本地\mathhist-toolkit-public\_tmp_histprobe\_baseline\tools
D:\Python312\python.exe -m graphlint check ..\..\probe_em_fits.json --strict --max-items 0
D:\Python312\python.exe -m graphlint check ..\..\probe_em_gaps.json --strict --max-items 0
D:\Python312\python.exe -m graphlint check ..\..\probe_em_with_proposed.json --strict --max-items 0
D:\Python312\python.exe -m graphlint check ..\..\probe_em_partof.json --strict --max-items 0
```

复跑（工作区快照，含 `proposed` 与领域轴）：

```
cd d:\AI本地\mathhist-toolkit-public\_tmp_histprobe\_worktree\tools
D:\Python312\python.exe -m graphlint check ..\..\probe_em_with_proposed.json --strict --max-items 0
```

`check-all` 的分支归属测试需要把 `probe_em_branch.json` 复制进快照的 `spec/framework/samples/`（快照是一次性副本，不影响仓库本体）；原始输出已存为 `log_head_checkall.json` / `log_worktree_checkall.json`。
