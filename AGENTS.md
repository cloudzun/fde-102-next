# AGENTS.md — FDE-102 一体化仓库编写与迭代约定

> 本文档面向后续参与本仓库维护与迭代的协作者（含 AI 代理），明确**统一目录结构、唯一权威源、设计系统、写作体例与自动化检查规范**。

---

## 1. 仓库概况与主线

- **内容**：《FDE 实战：Echo 与 Delta 的交付之道》（FDE-102），以单一仓库统一交付教科书、实验手册、交互向导与随书资源。
- **定位**：**独立成书**，不依赖《AI 时代的 FDE》（FDE-101）。与课程紧密相关的方法论直接写入本书；扩展内容仅给出 **FDE-101** 链接。
- **FDE-101（方法论大全，仅作链接）**：https://www.cloudzun.com/fde-course/ （CC BY-NC-ND 4.0——同源不同书，**禁止复制原文**）。
- **核心主线**：Echo（主责判断）↔ Delta（主责施工）双角色分工，西岭市民服务平台单案例贯穿；五个实操形成**总分总闭环**（Ch6 实操一【总】→ Ch8/10/12 实操二三四【分】→ Ch14 Delta 生产化·工程 Scale → Ch15 Echo 价值化·业务 Scale → Ch16 实操五【总】）；另有**无编号实操四B（Lab4B）**（受控协同 Agent 桥梁）与**无编号可选“复盘真实项目”**（课后迁移出口）。
- **后续路线**：**Batch 4** 计划深化实操二 / 三 / 四 / 四B 实验设计、评估集与端到端实操体验。

---

## 2. 目录与唯一权威源（Single Source of Truth）

| 位置 | 内容 | 权威性与边界 |
| :--- | :--- | :--- |
| `textbook/` | 教科书正文（`00_导读与体例说明.md` + `第01章`–`第16章` + `assets/`） | **正文唯一权威源**；承载方法、判断、契约与验收标准 |
| `labs/` | 实验手册正式册（实操一~五、实操四B、迁移复盘、gstack 流程、`lab3-policy-docs/` 含 `Lab3-policy-docs.zip`） | **实验步骤与素材唯一权威源**；正文引用统一用“见《实验手册》`labs/<文件名>`” |
| `wizards/` | 交互向导中心（`index.md` + 7 个离线可用 `*.html`） | **交互向导唯一权威源**；支持浏览器 `localStorage` 草稿保存与 JSON 导入导出 |
| `resources/` | 随书资源包（`environment/`、`templates/`、`certification/`、`index/`、`README.md`） | **模板、环境与认证量规唯一权威源** |
| `assets/` / `javascripts/` | 统一主题样式 `extra.css`、本地 vendor、GA4 与 Mermaid/KaTeX 脚本 | 站点渲染基础设施 |
| `scripts/` | `build_docs.py`（同步到 `docs/`）、`style-lint.py`（体例与渲染检查）、`mermaid-dark-node-check.js`（深底白字回归） | 构建与自动化质量闸门 |
| `index.md` / `CHANGELOG.md` | 统一站点首页 / 全书修订记录 | 面向读者的入口与维护者变更日志（导读正文只保留简洁版本说明） |
| `mkdocs.yml` / `.github/workflows/pages.yml` | 统一导航配置 / CI 自动构建部署 | `main` 推送触发检查→构建→发布 `gh-pages` |

> **严禁讲师版泄漏**：公开仓库与公开站点**不得包含任何 `讲师版` 文件**（如讲师手册、讲师点评私密稿、参考答案内部版）。`scripts/build_docs.py` 已内置跳过规则与构建后复检作为安全网。

**文件命名纪律**：`textbook/` 下章节文件固定 `第NN章_<主题>.md`（两位序号），导读为 `00_导读与体例说明.md`；文件名确定后不随意改名。

---

## 3. 设计系统（Editorial Slate & Deep Teal + Warm Copper）

站点与 7 个交互向导共享同一套视觉令牌：

| 语义 | 浅色模式（Light） | 深色模式（Slate） |
| :--- | :--- | :--- |
| 画布 / 表面 | `#FFFFFF` / `#F8FAFC` | `#0B1120` / `#131C31` |
| 边框 | `#E2E8F0` | `#1E293B` |
| 主文字 / 辅文字 | `#0F172A` / `#334155` | `#E2E8F0` / `#CBD5E1` |
| 主品牌色（Deep Teal） | `#0F766E`（悬停 `#0D9488`） | `#2DD4BF`（悬停 `#5EEAD4`） |
| 强调/警示色（Warm Copper） | `#C2410C`（悬停 `#EA580C`） | `#FB923C`（悬停 `#FDBA74`） |
| 代码块底色 | `#0F172A`（字 `#E2E8F0`） | `#070C17`（字 `#E2E8F0`） |
| 顶部 Header | `#0F172A → #115E59` | `#0B1120 → #115E59` |

- **字体栈**：正文 `"Inter", "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif`；代码 `"JetBrains Mono", "Cascadia Mono", "Consolas", monospace`。
- **首页与向导卡片组件**：复用 `assets/extra.css` 中的 `.fde-hero`、`.fde-grid`、`.fde-card`、`.fde-badge`、`.fde-loop`、`.fde-redline`。

---

## 4. 写作与格式规范（Markdown 约定）

### 4.1 标题层级与章节体例
- `#` 章标题（`# 第 N 章  <标题>`），`## N.x` 节，`### N.x.y` 子节，禁止跳级。
- 章首保留引用块（`**本章定位：**` / 建议读者 / 前置等）+ `**本章学习目标：**` 编号列表；不设已废弃的 `## 本章导学`、`**本章产出：**`、`**前置知识：**`、`**章节地图：**`。
- 固定尾部四节及顺序：`反模式与红线` → `本章小结` → `练习与思考` → `延伸阅读`（末条为 `下一章` 导航，第 16 章豁免）。
- 实操章节序（Ch06/08/10/12/16）：演练背景 → 知识背景 → 任务书 → 课前准备 → 演练流程 → 产出物清单与验收标准（DoD）→ Echo Prototype 检查单（Ch06 与 Ch16 保留既有例外）。

### 4.2 引用块与 GitHub Alerts
- `> [!NOTE]` 一般提示 / 口径说明；`> [!TIP]` 操作建议；`> [!IMPORTANT]` 关键结论 / 红线；`> [!CAUTION]` 风险 / 反模式。
- 短标签直接升格为标题（如 `> [!NOTE] 注意`），避免裸引用块 `> **注意：** …`。
- 禁止连续两个 `> [!X]` 空标记、禁止嵌套 Alert。

### 4.3 引号与标点口径（已更新为弯引号标准）
- **中文散文引号**：一律使用标准中文弯引号 **`“”`**（嵌套用 `‘’`）。**禁止**在中文散文中混用裸半角 ASCII 双引号 `"`。
- **半角 `"` 仅允许出现在**：围栏代码块、行内代码（`` `...` ``）、HTML 标签与属性、Markdown 链接标题/URL、CSV 样本数据与 Mermaid 语法（Mermaid 节点文本内如需引号，用 `&quot;` 或省略）。
- **PPT 导出说明**：如后续将正文导出至 PPT（pptxgenjs），**在构建/导出阶段统一按目标端需求转换引号**，不再要求正文源稿牺牲中文出版排版可读性。
- **并列分隔**：` / `（斜杠两侧半角空格）；单位（`699元/月`）、路径（`labs/lab2.md`）、比例（`6/6`）、复合词（`本地/微调`）保持紧凑。
- **序列与区间**：流程时序用 `→`；业务实体关系链用 `—`；数值区间用 `–`（如 `20–30 分钟`）。

### 4.4 代码块与渲染安全
- **禁止裸代码块**：所有围栏代码块（```` ``` ```` / `~~~`）必须显式标注语言（如 `bash`、`python`、`text`、`csv`、`markdown`、`mermaid`）。
- **渲染后零裸露 `**`**：留意中文引号、行内代码紧贴 `**` 时的 Python-Markdown 侧翼解析规则；`style-lint.py` 会实际渲染 HTML 校验。
- **复选框与嵌套列表**：`- [ ]` 列表前必须空行；嵌套子列表统一缩进 4 空格。

### 4.5 Mermaid 布局与深底白字纪律
- **节点数 > 4 一律垂直布局**（`flowchart TB` / `TD`）；节点数 ≤ 4 才允许 `flowchart LR` / `RL`。
- 教科书章节每张 Mermaid 图必须配图题 `*图 N-x：标题*`，且图数与图题数一致。
- **深底白字**：`javascripts/mermaid-themefix.js` 在 `DARK_FILLS` 中同时维护历史 FDECore 深色与新 Slate/Teal/Copper 深色（`#0f766e`、`#115e59`、`#0f172a`、`#1e293b`、`#c2410c`）。新增深色节点色或新形状时必须同步更新该文件并跑回归脚本。

### 4.6 gstack 与角色术语
- gstack 八环节标准流程中第 4 步统一用 **`build`**（禁用 `→ 施工` 或 `环节四：施工`）。
- 严格区分开发期 **`coding agent`** 与交付给客户的运行时业务 **`Agent`**。
- 统一口径：`Echo 主责判断、Delta 主责施工`；`Python 3.11+`；四条红线（数据不出域 / 答案可追溯 / 敏感件零漏判 / 人做判断，AI 负责执行）。

---

## 5. 内容纪律与跨章引用

- **无内部解释性表述**：不写“按主编意见 / 脚本事故 / 我们改过方案”等过程痕迹；全书修订明细统一归档至 `CHANGELOG.md`。
- **教科书与实验手册错位分工**：正文写“类”（方法、判据、边界），手册写“例”（步骤、命令、参考答案、素材）。
- **跨章小节引用校验**：凡写 `第 N 章 N.x / N.x.y`，目标标题必须真实存在于 `textbook/第NN章_*.md`（由 `style-lint.py` 自动核验）。
- **溯源纪律**：外部事实性引用保留 URL；不复制 FDE-101 原文；不编造官方报价或不可核验参数。

---

## 6. 自动化检查与发布流程

每次提交或发布前执行：

```bash
pip install mkdocs-material mkdocs-callouts jieba markdown
python scripts/style-lint.py          # 退出码 0 才算过
python scripts/build_docs.py          # 同步源目录到 docs/（自动过滤讲师版）
mkdocs build                          # 确认构建零报错
node scripts/mermaid-dark-node-check.js   # 改动 Mermaid 样式或主题后运行
```

CI（`.github/workflows/pages.yml`）会在推送 `main` 时自动执行 `style-lint.py` → `build_docs.py` → `mkdocs build` → 部署 `./site` 至 `gh-pages`。
