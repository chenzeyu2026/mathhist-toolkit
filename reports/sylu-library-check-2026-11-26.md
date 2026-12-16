# 沈阳理工大学图书馆：5 种综述载体能否拿到

- 日期：2026-11-26
- 核查对象：Oxford Handbook of the History of Mathematics (2008)；Cambridge History of Science Vol. 2、Vol. 4；The History of Continua (2020)；Development of Mathematics 1950–2000 (2000)
- 核查方式：图书馆官网公开页面＋OPAC 入口探测；**未登录**，未使用任何账号
- 纪律：查不到就写 unknown；不写「应该有」

---

## 一、先给结论

| 书 | 纸本馆藏 | 电子版 | 能直接拿到吗 |
|---|---|---|---|
| Oxford Handbook of the History of Mathematics (OUP, 2008) | **unknown**（OPAC 需登录） | **无**：公开资源清单里没有 Oxford Academic | 不能 |
| Cambridge History of Science Vol. 2 (CUP, 2013) | **unknown** | **无**：只有「剑桥电子期刊回溯数据库」，是期刊回溯，不含该书 | 不能 |
| Cambridge History of Science Vol. 4 (CUP, 2003) | **unknown** | 同上 | 不能 |
| The History of Continua (OUP, 2020) | **unknown** | **无**：OUP 未订 | 不能 |
| Development of Mathematics 1950–2000 (Birkhäuser, 2000) | **unknown** | **存疑**：有 SpringerLink，但清单写的是「期刊数据库」；电子书是否在权限内 unknown | 不能确认 |

一句话：**这 5 种，电子版一条都确认拿不到；纸本因为 OPAC 要登录，我没查到，不能替你说有或没有。**

---

## 二、纸本：卡在 OPAC 登录

### 2.1 实际路径

- 图书馆首页「馆藏书目」指向 `https://findsylu.libsp.cn/#/searchListExternal/01/`；
- 打开后是「统一检索」单页应用，随即要求**学号／工号＋密码**登录；
- 「我的图书馆」走 `https://tyrzfw.chaoxing.com/auth3/sylu/cas/init?...`，同样是智慧理工 CAS 登录。

### 2.2 卡在哪

- 没有智慧理工账号，进不了检索界面；
- 试过公共 OPAC 常见地址（`opac.sylu.edu.cn`、`:8080/opac/search` 等）：均 404 或不响应；
- `findsylu.libsp.cn/api/search` 返回的是 SPA 外壳，不是数据接口；未登录拿不到书目 JSON。

**所以：纸本馆藏、馆区、索书号、是否在架，全部 unknown。** 不是「没有」，是我查不了。

### 2.3 你登录后怎么查（一步到位）

1. 进 `https://findsylu.libsp.cn/`，用智慧理工账号登录；
2. 检索框输入英文原题（不要输中文译名），逐本查：
   - `Oxford Handbook of the History of Mathematics`
   - `Cambridge History of Science`（看卷 2、卷 4 是否分编）
   - `History of Continua`
   - `Development of Mathematics 1950-2000`
3. 记录三项：**馆藏地（哪个阅览室）／索书号／状态（在架/借出）**；
4. 若显示「无馆藏」，直接走第四节的传递或荐购。

---

## 三、电子版：订了什么、没订什么

### 3.1 公开清单核对（外文电子资源页）

| 平台 | 是否列出 | 说明 |
|---|---|---|
| Elsevier ScienceDirect | **有** | 入口 `sciencedirect.com`；具体学科包未知 |
| SpringerLink | **有**，标为「期刊数据库」 | 入口 `link.springer.com`；**电子书权限 unknown**，按字面只覆盖期刊 |
| Cambridge | **只有「剑桥电子期刊回溯数据库」**（NSTL 免费开通） | 是期刊回溯，不是 Cambridge Core，**不含 Cambridge History of Science 这套书** |
| Oxford Academic | **未列出** | 公开清单里没有；按现有证据判断未订 |
| Web of Science、EBSCO、T&F 回溯、Emerald、Royal Society 等 | 有 | 与这 5 种书无关 |
| 百链、读秀、CALIS E读、CADAL | 有 | 可用于**文献传递**，不是直接全文 |

### 3.2 逐本判断

- **Oxford Handbook**：OUP 平台未订 → 无电子版。
- **Cambridge History of Science Vol. 2/4**：只有剑桥期刊回溯 → 无电子版。
- **The History of Continua**：OUP 2020 → 无电子版。
- **Development of Mathematics 1950–2000**：Birkhäuser＝Springer 系；学校有 SpringerLink，但标注为期刊库 → **电子书是否可用 unknown**。若 SpringerLink 页面显示「You do not have access」，就是没订电子书。

### 3.3 校内 IP 能不能直接取 PDF

**unknown。** 原因：

1. 我不在校园网 IP 内，无法验证权限；
2. 「订了平台」不等于「订了这 5 种书」——尤其 Cambridge 只有期刊回溯、Oxford 根本没列；
3. 即便在校园网，这 5 种里至少 4 种（OUP×2、CUP×2）不会因为 IP 而解锁。

### 3.4 校外访问方式（已确认）

- **CARSI**：`https://ds.carsi.edu.cn/login/index.html`，搜「沈阳理工大学」，用**智慧理工账号**登录；校内校外均可用，已对接 14 种资源；
- 也可从图书馆主页「校外远程访问 → CARSI 登录」进入；
- 另有「易瑞」远程访问（校外访问攻略页并列提到），具体入口需登录后看。

CARSI 只能访问**已购**资源；它不会把未订的 OUP/CUP 书包变成可下载。

---

## 四、拿不到时的三条实际路径

1. **百链／读秀文献传递**：图书馆已购；按章节申请，通常发邮箱。先试 `百链`（`blyun.com`）搜书名，看能否传递目录/章节。
2. **CALIS E读／馆际互借**：图书馆有「CALIS E读」入口；这 5 种属常见学术书，国内有馆藏的概率不低，但**具体哪家有藏，需登录后查联合目录**，我未查，unknown。
3. **荐购**：图书馆有「图书荐购」服务，登录 OPAC →「我的图书馆」→「读者荐购」。Oxford Handbook 与 Cambridge History of Science 属长期有用工具书，适合荐购；The History of Continua 单价高，先走传递。

---

## 五、unknown 清单

| 项 | 状态 |
|---|---|
| 5 种书的纸本馆藏与馆区 | unknown（OPAC 登录墙） |
| SpringerLink 是否含电子书 | unknown（清单写「期刊数据库」） |
| Elsevier 学科包是否含相关书 | unknown（与这 5 种关系不大） |
| 校内 IP 实际 PDF 权限 | unknown（无法从校外验证） |
| CALIS 联合目录中哪家馆有藏 | unknown（未登录） |
| CARSI 已对接的 14 种资源完整名单 | unknown（页面只给截图，未列文字） |

## 来源

- [沈阳理工大学图书馆首页](https://tsg.sylu.edu.cn/index.htm)
- [外文电子资源（含更多外文电子资源清单）](https://tsg.sylu.edu.cn/info/1132/1076.htm)
- [CARSI 平台使用说明](https://tsg.sylu.edu.cn/yc/CARSIpt.htm)
- [图书馆电子资源校外访问攻略](https://tsg.sylu.edu.cn/info/1136/1341.htm)
- [图书荐购服务](https://tsg.sylu.edu.cn/info/1208/1320.htm)
- [本馆概况（馆藏与数据库数量）](https://tsg.sylu.edu.cn/info/1117/1001.htm)
- [OPAC 入口（需登录）](https://findsylu.libsp.cn/)
