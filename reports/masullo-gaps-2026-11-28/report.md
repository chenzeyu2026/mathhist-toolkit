# Masullo《The Music of the Primes》三处断点：用 mathhist 框架编码“每一步凭什么”

- 生成时间：2026-11-28（Asia/Shanghai）
- 分析对象：Alessandro Maria Masullo, *The Music of the Primes*，940 页 PDF
- 本地文件：`corpus/masullo-music-of-primes/source/the-music-of-the-primes.pdf`
- SHA256：`E039D3F6CF0A4B14F03C7EDB85097752DD65C0A2FE543C76FE992BE234F97BF5`
- 框架：`mathhist-toolkit-public`，`graphlint 0.2.0` / `edge-signatures v1`
- 机器可读编码：同目录 [`graph.json`](graph.json)；`graphlint check` 结果 **0 error / 0 warning，14 nodes / 17 edges**
- 性质：只分析用户指定的三处；不评价全稿其余 900 余页，也不主张 GRH 为假。

---

## 0. 结论摘要

三处断点**不是同一种数学错误**，但共享同一种论证习惯。

| 断点 | 原文位置 | 断在哪 | 失败类型 |
|---|---|---|---|
| 1. 第 13 章占位符 | p.521–522 | 本该把迹公式接到零点位置的那一章，没有定理陈述、没有显式公式、没有全纯族、没有证明 | **前提缺失**：不是错步，是论证不在 |
| 2. (11.3.2.3) 在 p=2 处极限为 0 | pp.495–496 | 截断 `α_{k1}` 乘在壳层同一个变量上；p=2 壳层上它恒为 0，极限是 0 而不是 log 2 | **错误极限**：把递减滤过当成递增穷举 |
| 3. p.444 把 Schauder 基性质移到 Markushevich 基 | p.444 | 由 `{x_m}` 离开 0 推出 `{f_m}` 有界；这一步只在 Schauder 基（部分和投影一致有界）下成立 | **错误蕴含**：把定理用在假设不成立的对象上 |

三处的共同点不在代数层，而在**论证接口**：作者在章节交接处用一句“留给后面”“当 k1→∞”“In particular”把局部义务挂起，而没有核对这句话成立所需要的条件。第 1 处是挂起的义务根本没有兑现；第 2、3 处是兑现时用错了条件。

三处也不是彼此独立的：按手稿的依赖顺序，**第 3 处（归一化）→ 第 2 处（轨道迹）→ 第 1 处（GRH 推导）** 构成一条链。第 3 处可能削弱第 2 处的迹计算；第 2 处直接破坏第 12 章迹公式的 p=2 项；第 1 处则是最后一跳根本没有写。因此“GRH 未被手稿建立”至少有这三个理由，且前两个在上游。

---

## 1. 方法与字段口径

框架里与本任务直接相关的字段：

| 层 | 字段 | 在本报告中的用法 |
|---|---|---|
| `theorem` | `statement` / `assumptions` / `proof_status` / `proofs[]` / `counterexamples[]` | 记录定理陈述、成立条件、证明状态；`invalid` 表示证明无效，不表示命题为假 |
| `failure` | `failure_kind` / `target` / `flawed_step` / `why_accepted` / `current_status` / `residue` | 记录“错在哪一步、当时为什么没被发现、留下了什么” |
| `statement` | `claim_text` / `claimant` / `claimed_in` / `about` / `stance` / `status` | 记录“作者在某处主张了什么”，不直接承担真假 |
| `claim` | `statement` / `grade` / `attestation` / `source{text,witness,locator}` | 记录“这句话凭什么”：原文直引、转述、未核实 |
| 边 | `depends_on` / `uses_method` / `targets` / `about` / `claimed_in` / `supports` | 记录定理之间的依赖、方法与失败指向、观点与出处 |

三个口径必须先说清，否则会把“文本里写了”误当成“数学上成立”：

1. **`grade` 是证据距离，不是证明有效性。** 我们亲见 PDF 原页，所以“原文如此写”可以是 `A｜direct`；但这只证明文本存在，不证明文本里的数学正确。数学有效性由 `proof_status` 与 `counterexamples` 承担。
2. **`confidence` 是“这条边成立”的判断，不是“这个定理为真”的概率。** 例如“第 13 章意图解决 GRH”这条边可以很确定（文本意图明确），但定理本身仍是 `unknown`。
3. **框架的 `failure_kind` 只有三类**：`false_proof` / `superseded_theory` / `unadopted_unfalsified`。它没有“证明未完成”这一类。因此第 1 处不能诚实地塞进任何一个 `failure` 节点；我们只把它编码为 `theorem.proof_status: unknown` + `statement.status: contested`，并在 §5 说明这是框架的表达缺口。

---

## 2. 第 1 处：第 13 章只有占位符

### 2.1 原文实际内容

第 13 章从 p.521 开始，到 p.522 结束，共 2 页。p.521 是章标题与三节目录：

> CHAPTER 13 — Zeros of Hecke L-functions
> 13.1. Recollections on the Explicit Formulas — 522
> 13.2. Holomorphic families of test functions — 522
> 13.3. Main Theorems on the location of the zeros — 522

p.522 上，13.1 与 13.2 只有标题，没有正文。13.3 开头说“我们将展示如何用定理 12.5.1.1 的迹公式推出零点信息”，随后重述了一个带 `Nspec(c) := min{N(c), [F:Q]}` 的迹公式（定理 13.3.1.1），然后：

> Upon combining Theorem 13.3.1.1 and Theorem ??, we obtain the following:
> **Theorem 13.3.1.2 (Divisor of L(s, χ)).** ² ³

脚注是：

> ¹ Correct statement.
> ² Insert statement.
> ³ State and prove the Main Theorems, also explaining how to deduce them by approximation φ → e^{−s|log(t)|} as Re(s) > 1.

也就是说：**主定理没有陈述；引用的 `Theorem ??` 不存在；证明被脚注明确延期。** 连定理 13.3.1.1 都被标了 “Correct statement”，说明作者自己知道当前陈述需要改。

### 2.2 这一章本该承担什么

导言 pp.29–30 把整条推导说得很完整：

1. 取全纯族 `φ_z(t)=t^{−z}`（t>1），用光滑紧支撑函数逼近；
2. 迹公式的几何侧给出有界/全纯的积分；
3. 谱侧写成零点上的和；
4. 得到 `L′_f(s+1/2,χ)/L_f(s+1/2,χ)` 在 `C_{>0}−{1/2}` 全纯；
5. 因而 `L(s,χ)` 在 `Re(s)>1/2` 无零点，再由函数方程得到 `Re(s)<1/2` 无零点。

第 13 章标题里的三节，正好对应这条链上缺的三块：显式公式、全纯族、主定理。三块都没有正文。于是“GRH 由迹公式推出”这句话在文本里只剩一个**指向不存在定理的引用**。

### 2.3 编码

| 步骤 | 原文/对象 | 框架字段 | 凭什么 | 缺什么 |
|---|---|---|---|---|
| 1.1 | 第 12 章迹公式 | `TH:masullo-trace-formula`；`proof_status: unknown` | 原文 pp.519–520 有陈述与证明 | 证明依赖 `TH:masullo-orbital-trace`；后者证明无效 |
| 1.2 | 第 13 章主定理 | `TH:masullo-divisor`；`statement` 写明“原文未陈述”；`proof_status: unknown`；`proofs: []` | 原文 p.522 只有标题与 “Insert statement” | 定理陈述、假设、证明 |
| 1.3 | “由 13.3.1.1 与 `Theorem ??` 推出 13.3.1.2” | 边 `TH:masullo-divisor → depends_on → TH:masullo-trace-formula`；另一条 `resolves → PR:grh`，`grade: U`、`confidence: 0.3` | 文本意图明确 | `Theorem ??` 不存在；`resolves` 只是意图，不是已建立的解决 |
| 1.4 | “GRH 由此推出” | `ST:masullo-grh-claim`；`status: contested`；`claimant: PE:masullo`；`about: PR:grh` | 导言 pp.29–30 直引 | 第 13 章的证明 |

### 2.4 诊断

这是**前提缺失**，不是**错步**。用框架的话说：

- `TH:masullo-divisor.proof_status = unknown`；
- `ST:masullo-grh-claim.status = contested`；
- 没有 `FA:` 节点，因为 `failure_kind` 没有 “incomplete_proof” 这一项。硬塞进 `false_proof` 会把“没写”说成“写错了”，不诚实。

它对 GRH  claim 的影响是直接的：**结论没有被建立**，但也没有被反驳。报告不能说“GRH 是错的”，只能说“这份手稿没有给出 GRH 的证明”。

---

## 3. 第 2 处：(11.3.2.3) 在 p=2 处极限为 0

### 3.1 定义：`α_k` 是递减的

p.493：

> `GL1(A_F)_{P_k} = {g ∈ GL1(A_F) : g_v ∈ O^×_{F_v} for all v ∈ ∪_{p∈T_k} S_p}`
> `α_k := 1_{GL1(A_F)_{P_k}}`

其中 `T_k` 是前 k 个有理素数。`k` 越大，要求“单位”的位越多，所以

```
α_0 = 1  ≥  α_1  ≥  α_2  ≥ …  ≥  0
```

`α_0 − α_1` 是 **p=2 壳层**：在 2 上非单位（更一般地，在 2 的某个位非单位；`P_0=∅`，所以其它位不受限制）。原文在 (11.3.1.4) 写的是

```
k_{p_k}(x,y) := (α_{k+1} − α_k) k_{geom,I,φ}(x,y)
```

按字面定义，`α_{k+1} − α_k ≤ 0`，这是壳层的**负号**。原文没有解释这个符号；它在导言 p.27 又说“剩下的 remnant 是 α_∞ k_geom”，说明作者心里的分解其实是

```
k_geom = α_∞ k_geom + Σ_k (α_k − α_{k+1}) k_geom
```

也就是 `α_k − α_{k+1}`，不是 `α_{k+1} − α_k`。这是同一段的第二个不一致：**符号与“successive differences”的直觉相反**。

### 3.2 证明里的极限

p.495 定义 (11.3.2.3)：

```
Σ_{ξ∈F^×} ∫_{g∈E^1_F} ρ(τ(t)) ((α_{k+1}−α_k) k^Δ_{geom,a,I,s,φ})(τ(t), ξgτ(t))
                              · α_{k1}(ξgτ(t)) dμ_1(g) dt/t
```

p.495–496 接着说，这个值等于某个核算子的迹；并断言

> “the indicator function of `GL1(A_{F,S′}) × Π_{v∉S′} O^×` is the limit of the `α_{k1}`”

于是令 `k1 → ∞`，就得到定理 11.3.2.1 的右端：

```
log(q_v)/μ_v(O^×_{F_v}) · Σ_{k∈Z} φ(π_v^k)
```

### 3.3 在 p=2 处代入

取 `F=Q`、`v=2`，取一个光滑紧支撑的 `φ`，支撑在 `(1,3)` 内、在 2 附近等于 1（例如把 `1_{(1,3)}` 磨光；这不影响下面的非零性）。按标准归一化 `μ_2(O_2^×)=1−1/2=1/2`：

| 侧 | 计算 | 值 |
|---|---|---|
| 右端 | `log 2 / (1/2) · Σ_k φ(2^k)`；只有 `k=1` 时 `2^1=2∈(1,3)`，其余为 0 | `2 log 2 ≈ 1.386` |
| 左端 (11.3.2.3) 的极限 | p=2 壳层上的点对 2 非单位；`α_{k1}` 要求对 2 单位，故对一切 `k1≥1` 有 `α_{k1}=0` | `0` |

**左端恒为 0，右端非零。** 这不是“差一个常数”，是极限把要算的那一项整个消掉了。

### 3.4 为什么会这样

`α_{k1}` 被乘在**第二个变量** `ξgτ(t)` 上，而壳层 `(α_{k+1}−α_k)` 也作用在同一个变量上。于是：

- 对 p=2 壳层，`k1=1` 时 `α_1` 已经要求 2 上是单位；
- 壳层上的点恰好 2 上非单位；
- 所以 `α_{k1}` 在壳层上**从第一项起就是 0**，`k1` 再大也不会“逐渐逼近 1”。

原文的写法读起来像“递增穷举”：`α_{k1}` 随 `k1` 增大而逼近全局指示函数。但按 p.493 的定义，`α_k` 是**递减**的；“逼近”方向反了。正确做法应是乘 `1−α_{k1}`，或者把截断放在壳层之外；但那样就不是原文声称的“global → S-local degeneration”。

还有一层：原文说“for all but finitely many v，壳层迹为 0”。这句话本身没错，但**有限多个例外正是小素数**；p=2 是第一个例外。定理 11.3.2.1 是对固定 `v` 陈述的，v=2 在定理范围内；把 p=2 的壳层消掉，等于把 S-局部项要承接的那一项丢了。换句话说，**“例外”不是被绕开，而是被证明步骤误杀了**。

### 3.5 编码

| 步骤 | 原文/对象 | 框架字段 | 凭什么 | 缺什么 |
|---|---|---|---|---|
| 2.1 | `α_k = 1_{GL1(A_F)_{P_k}}`，`P_k` 前 k 个素数 | `claim` grade A，`attestation: direct`，`locator: p.493` | 原文定义 | 未说明 `α_k` 递减 |
| 2.2 | `k_{p_k} = (α_{k+1}−α_k)k_geom` | `claim` grade A；`note: 符号与壳层方向相反` | 原文引用 | 未检查 `α_{k+1}−α_k ≤ 0` |
| 2.3 | 乘 `α_{k1}` 并令 `k1→∞` | `ST:masullo-alpha-limit`；`status: contested` | 原文 p.496 断言 | 在 p=2 壳层上极限为 0 |
| 2.4 | 定理 11.3.2.1 右端 | `TH:masullo-orbital-trace`；`proof_status: invalid`；`counterexamples[]` 写明 p=2 代入 | 原文 pp.495–496 | 极限互换错误 |
| 2.5 | “The Theorem follows…” | `FA:masullo-alpha-limit`；`failure_kind: false_proof`；`current_status: still_unresolved` | 失败步骤 | 没有纠正；作者未撤回 |

### 3.6 诊断

这是**错误极限 / 量词互换**：证明需要 `α_{k1} → 1` 在壳层上逐点成立；实际成立的是 `α_{k1} = 0`。它和第 3 处不同：第 3 处是“定义层的错误蕴含”，这里是“分析层的错误极限”。它也不是第 1 处那种“没写”：这里写了，而且写得很具体，只是极限方向反了。

---

## 4. 第 3 处：p.444 把 Schauder 基性质移到 Markushevich 基

### 4.1 原文

p.444，Terminology 10.2.1.2：

> We extend the concepts of boundedness, regularities and normalization, to Markushevich bases, as follows.
> Let E be Banach space, and `{(x_m, f_m)}_{m≥0} ⊂ E × E′_β` a Markushevich basis. We say it is:
> (1) Bounded, iff `{x_m}` is a bounded subset.
> (2) Regular, iff `{x_m}` is strictly bounded away from 0. **In particular, `{f_m}` is bounded.**
> (3) Normalized, iff it is both bounded and regular.

紧接着的 Remark 10.2.1.5 又说：

> They also satisfy a close analog of the “simplicity” condition: `{x_m}` is not a Schauder basis, and so the basis projections, all finite rank idempotent operators, do not converge strongly to the identity.

### 4.2 为什么“In particular”不成立

对 **Schauder 基**，标准论证是：

1. 部分和投影 `P_N` 逐点收敛到恒等；
2. 由 Banach–Steinhaus，`sup_N ||P_N|| < ∞`；
3. `f_k = P_k − P_{k−1}`（`P_{−1}=0`），所以 `||f_k|| ≤ ||P_k|| + ||P_{k−1}|| ≤ 2M`。

对 **Markushevich 基**，第 1 步没有：M-基只要求双正交、`span{x_m}` 稠密、`{f_m}` 分离点；它没有“部分和投影”这套东西。原文自己在上一条 Remark 里说这些投影不强收敛——这正是第 2 步失效的地方。

能得到的只有反向不等式：

```
1 = |f_m(x_m)| ≤ ||f_m|| · ||x_m||
⇒ ||f_m|| ≥ 1/||x_m|| ≥ 1/C
```

这是**下界**，不是上界。`{x_m}` 离开 0 越远，这个下界越弱；它完全不排除 `||f_m|| → ∞`。所以 “regular ⇒ `{f_m}` bounded” 是一个非 sequitur：它把 Schauder 基的结论搬到了没有相应假设的 M-基上。

### 4.3 它是否“承重”

原文随后用 `normalized` 标签做了几件事：

- 推论 10.2.1.4、10.2.2.3、11.2.0.x 都声称谱函数是 normalized M-基；
- 定理 10.3.1.1 用基展开写有限秩算子，并声称在 Schatten 范数下收敛；
- 定理 11.3.2.1 用基把核写成有限秩极限，再取迹。

如果 `{f_m}` 无界，这些“有限秩算子”不一定一致有界，Schatten 收敛与迹计算就缺一个估计。原文在 Remark 10.2.1.5 里提出用正交投影 `Q_{χ,N}` 替代基投影——**这可能就是真正的补救**，但它不是 p.444 的证明；p.444 的证明仍然是“In particular”。所以第 3 处是**可能承重**，不是必然致命：若 `Q_{χ,N}` 路线能独立补齐估计，p.444 的错误可以降为“定义写错、后续不用”；若不能，它会向上污染第 2 处。

我们在图里把 `ME:masullo-mbasis-trace → depends_on → TH:masullo-normalized-mbasis` 的 `confidence` 标为 **0.7**，就是为了保留这个不确定性。

### 4.4 编码

| 步骤 | 原文/对象 | 框架字段 | 凭什么 | 缺什么 |
|---|---|---|---|---|
| 3.1 | `regular` 定义为 `{x_m}` 离开 0 | `claim` grade A，`locator: p.444` | 原文定义 | 未说明这与 Schauder 的 regular 是否同义 |
| 3.2 | “In particular, `{f_m}` is bounded” | `ST:masullo-mbasis-normalized`；`status: contested` | 原文断言 | 缺部分和投影一致有界 |
| 3.3 | 推论 10.2.1.4 的 normalized 结论 | `TH:masullo-normalized-mbasis`；`proof_status: invalid`；`counterexamples[]` 写明只有下界 | 原文 p.444 | 错误蕴含 |
| 3.4 | 用 M-基算迹 | `ME:masullo-mbasis-trace`；`depends_on` 指向 3.3 | 原文 pp.444–448、487 | 若 3.3 不成立，需另给 Schatten 估计 |

### 4.5 诊断

这是**错误蕴含 / 范畴错误**：把一个在 Schauder 基范畴内成立的定理，用到了 M-基范畴。它和第 2 处的共同点是“把强设置下的性质搬到弱设置”，区别是第 2 处发生在极限，第 3 处发生在定义。

---

## 5. 三处能不能归为同一类失败模式

分三层看，答案不同。

### 5.1 数学错误层：不是同一类

| | 第 1 处 | 第 2 处 | 第 3 处 |
|---|---|---|---|
| 错在哪 | 没有证明 | 极限方向反了 | 蕴含不成立 |
| 失败类型 | 前提缺失 | 错误极限 | 错误推广 |
| 能否局部修 | 不能；要补整章 | 能；改截断/极限 | 能；删 “In particular” 或补假设 |
| 对结论的影响 | GRH 未被建立 | 迹公式丢 p=2 项 | 归一化标签失效，可能污染迹计算 |

第 1 处是“**没写**”，第 2 处是“**写错**”，第 3 处是“**用错**”。三者不是同一种数学错误。

### 5.2 论证习惯层：是同一种

三处都出现同一个句式：

- 第 1 处：`Theorem ??` + “Insert statement” + “State and prove”；
- 第 2 处：`as k1 → ∞` + “the indicator … is the limit of the α_{k1}”；
- 第 3 处：`In particular, {f_m} is bounded`。

它们都是**用一句指涉把局部义务挂起**：指向一个不存在的定理、一个方向反了的极限、一个没有假设的类比。共同点不是“算错”，而是**没有核对这句话成立所需的 enabling condition**：

- 第 1 处缺的是“定理本身”；
- 第 2 处缺的是“`α_k` 的方向”；
- 第 3 处缺的是“部分和投影的一致有界性”。

用一句话概括：**三处都是“凭指涉成立”，而不是“凭条件成立”。**

### 5.3 依赖层：不是独立的三处，而是一条链

按手稿章节顺序：

```
第10章 归一化 M-基（第3处）
        ↓
第11章 轨道迹（第2处）
        ↓
第12章 迹公式
        ↓
第13章 GRH 推导（第1处）
```

- 第 3 处若承重，第 2 处的“用基算迹”就缺估计；
- 第 2 处已确认在 p=2 失效，第 12 章迹公式的几何侧就丢项；
- 第 1 处即使前两处都修好，也还需要整章推导。

所以更准确的说法是：**一条证明链，三个不同环节的断点；其中两个是错误，一个是空缺。** 说“同一类失败模式”会掩盖它们在数学上的差异；说“各有各的原因”又会漏掉它们共享的论证习惯和依赖关系。

### 5.4 对人类一侧的判断

如果把这当成“人类 vs. 机器”的对照，差异不在于人类会算错更多代数，而在于：

- 人类可以在叙述里同时携带**任意多个未兑现的证明义务**，只要句子读起来顺；
- 证明助手（或形式化检查器）没有地方存“以后再说”，每个接口义务必须在当前步骤关闭；
- 这三处正好是三个被挂起的接口义务：一个说“以后写”，一个说“极限显然”，一个说“同理可得”。

作者在 p.494 甚至把这种选择写明了：

> “(here I am omitting several items… We are going to omit all of this from this overview. These elements are not difficult, and they are quite natural: they only make for a very long story).”

“not difficult” 是一个**关于未来的断言**，不是证明。第 13 章的脚注 “State and prove the Main Theorems” 也是同一类。人类文本允许这种“叙事性欠账”；机器检查不允许。这不是说人类更差，而是说**人类的欠账在文本里不可见，机器的欠账在检查器里可见**。本报告做的，就是把这三笔欠账写成框架字段，让它们可见。

---

## 6. 框架能做什么、不能做什么

### 6.1 有效的部分

- `failure` 节点强制填写 `flawed_step` / `why_accepted` / `current_status`，这正好逼出了第 2、3 处的“错在哪一步”和“为什么没被发现”。
- `theorem.proof_status` 能区分“命题为假”（`disproved`）与“证明无效”（`invalid`）。第 2、3 处都是 `invalid`，不是 `disproved`；这个区分很重要。
- `depends_on` 的 DAG 能把第 3 → 2 → 1 的链显式化；`graphlint` 也能检查端点与环。
- `grade` + `attestation` 能区分“原文直引”（A/direct）与“我们的推导”（本报告在 `note` 里注明）。第 2 处的 p=2 代入是后者，不能伪装成原文断言。

### 6.2 不够的部分

1. **没有 `incomplete_proof` 失败类型。** 第 1 处只能写成 `proof_status: unknown`；`failure_kind` 三选一都不合适。若以后要系统分析“草稿/占位符”，需要第四类，或允许 `failure_kind: gap`。
2. **`grade` 不表达数学有效性。** 原文写“In particular”是 `A/direct` 的文本事实，但它数学上是错的。框架需要读者自己用 `proof_status` / `counterexamples` 补这一层；只看 `grade` 会误判。
3. **没有“在未验证假设下使用引理”的边。** 第 3 处对第 2 处的污染，只能用 `depends_on` + `note` + `confidence: 0.7` 近似；边类型本身不区分“已证明的依赖”与“待验证的依赖”。
4. **`resembles` 还是 provisional。** “三处是不是同一种失败模式”本来正是 `resembles` 要回答的问题，但该边当前 gate 0/3，`graphlint` 遇到实例直接报 `EDGE_PROVISIONAL`。所以本报告没有把它编码成边，而是用 §5 的人工比较。这是框架目前的一个真实边界：它能记录局部步骤，还不能机器判定“同一失败模式”。

### 6.3 本次实跑

```
graphlint 0.2.0 · edge-signatures v1 · files=1
== error（0）==
== warning（0）==
汇总：error 0 / warning 0 · files 1 / nodes 14 / edges 17
```

图包只覆盖三处断点，不是全稿图；0 warning 是因为节点字段按 schema 补齐，不代表史学判断已被机器验证。

---

## 7. 结论

1. **第 13 章**：不是“证错了”，是“没证”。`Theorem 13.3.1.2` 只有标题与 “Insert statement”，`Theorem ??` 不存在；GRH  claim 因此是 `contested`，不是 `proved`。
2. **第 2 处**：`(11.3.2.3)` 的截断 `α_{k1}` 在 p=2 壳层上恒为 0，极限是 0；定理右端是 `log 2` 的非零倍数。证明在第一个壳层就失效，`proof_status: invalid`。
3. **第 3 处**：`regular ⇒ {f_m} bounded` 是 Schauder 基的结论；M-基没有部分和投影的一致有界性，只能得到 `||f_m|| ≥ 1/||x_m||` 的下界。`proof_status: invalid`。
4. **三处的关系**：数学上不同类（缺失 / 错误极限 / 错误蕴含），论证习惯上同类（凭指涉成立），依赖上同链（归一化 → 轨道迹 → GRH）。因此既不能说“同一类失败模式”，也不能说“彼此无关”。
5. **对人类一侧的判断**：断点集中在章节接口，而不是局部计算。人类作者用“以后写”“极限显然”“In particular”把接口义务挂起；机器检查器不允许挂起。这三处就是三笔可见的欠账。把它们写成 `proof_status` / `flawed_step` / `counterexample`，比争论“人类是否更聪明”更有用。

---

## 附：复现

```powershell
# PDF 已放在 corpus/masullo-music-of-primes/source/
Get-FileHash corpus\masullo-music-of-primes\source\the-music-of-primes.pdf -Algorithm SHA256

# 校验本报告的编码图
cd tools
py -3 -m graphlint check ..\reports\masullo-gaps-2026-11-28\graph.json --max-items 0
```

页码均为 PDF 物理页，亦等于印刷页（p.430 的页眉即 “430”）。
