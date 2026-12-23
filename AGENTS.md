# AGENTS.md — FDE-102 一体化仓库编写与迭代约定

> 本文档面向后续参与本仓库维护与迭代的协作者（含 AI 代理），明确**17 章 / 六大主实操单一权威结构、工具链与运行底座、设计系统、写作体例与自动化检查规范**。

---

## 1. 仓库概况与主线

- **内容**：《FDE 实战：Echo 与 Delta 的交付之道》（FDE-102），以单一仓库统一交付 **17 章教科书（含六大主实操单一权威）**、实验中心与只读数据包、7 个交互向导和随书资源。
- **定位**：**独立成书**，不依赖《AI 时代的 FDE》（FDE-101）。扩展内容仅给出 **FDE-101** 链接：https://www.cloudzun.com/fde-course/ （CC BY-NC-ND 4.0——同源不同书，**禁止复制原文**）。
- **核心主线与六大主实操**（西岭市民服务平台单案例贯穿，Echo 主责判断 ↔ Delta 主责施工）：
  - **第 06 章 · 实操一**：需求调研与解决方案框架（Echo · 【总】）
  - **第 08 章 · 实操二**：市民诉求智能分类器（Delta · 场景 A · 【分】）
  - **第 10 章 · 实操三**：政策法规 RAG 问答系统（Delta · 场景 B · 【分】）
  - **第 12 章 · 实操四**：工单智能分级路由工作流（Delta · 场景 C · 【分】）
  - **第 13 章 · 实操五**：西岭市民服务协同 Agent（Delta · A/B/C 综合 · 【合】，原实操四B扶正）
  - **第 14 章**：从公网到本地 · 私有化部署与模型微调
  - **第 15 章**：Delta 生产化 · 工程 Scale（生产落地与客户接管）
  - **第 16 章**：Echo 价值化 · 业务 Scale（价值落地、组织采纳与能力回注）
  - **第 17 章 · 实操六**：综合证据评审与决策层汇报（全团队 · 【总】）
  - 另附无编号可选课后迁移实验：`labs/migration-review-real-project.md`。

---

## 2. 目录与唯一权威源（Single Source of Truth）

| 位置 | 内容 | 权威性与边界 |
| :--- | :--- | :--- |
| `textbook/` | 教科书正文（`00_导读与体例说明.md` + `第01章`–`第17章` + `assets/`） | **正文与六大主实操完整手册唯一权威源**（含参考提示词与灵魂追问，收拢在 `??? note` 折叠块内） |
| `labs/` | `README.md`（总览路线图）、`source-client-requirements.md`、`gstack-standard-flow.md`、`migration-review-real-project.md` | **实验公共资料与迁移实验权威源**（不再重复维护各主实操手册副本） |
| `labs/lab-datasets/` | 4 个只读冻结数据包（`lab2-classifier/`、`lab3-policy-rag/`、`lab4-routing-workflow/`、`lab5-cooperative-agent/`）+ 4 个 `.zip` + `CHECKSUMS.sha256` + `.env.example` + `README.md` | **实验测试数据与校验权威源**；严格**零代码规则**（禁止 `.py`/`.js`/`.html`/`.sh`） |
| `wizards/` | `index.md` + 7 个离线 `*.html`（`lab1`、`lab2`、`lab3`、`lab4`、`lab5`、`lab6-project-workbench`、`migrate-review-wizard`） | **交互向导唯一权威源**；`localStorage` 自动保存 + JSON 导入导出 |
| `resources/` | `environment/`、`templates/`、`certification/`（含 `lab1~lab6-rubric.md`）、`index/`、`README.md` | **环境、模板与认证量规唯一权威源** |
| `assets/` / `javascripts/` | 统一主题 `extra.css`、本地 vendor、GA4 与 Mermaid 对比度脚本 | 站点渲染基础设施 |
| `scripts/` | `build_docs.py`、`style-lint.py`、`mermaid-dark-node-check.js` | 构建与自动化质量闸门 |
| `index.md` / `CHANGELOG.md` | 统一站点首页 / 全书修订记录 | 面向读者的入口与维护者变更日志 |
| `mkdocs.yml` / `.github/workflows/pages.yml` | 统一导航配置 / CI 自动构建部署 | `main` 推送触发检查→构建→发布 `gh-pages` |

> **严禁讲师版泄漏与数据集零代码**：公开仓库与公开站点不得包含任何 `讲师版` 文件；`labs/lab-datasets/` 不得放入 `.py`/`.js`/`.html`/`.sh`。`scripts/build_docs.py` 已内置自动跳过与构建复检。

**文件命名纪律**：`textbook/` 下章节文件固定 `第NN章_<主题>.md`（两位序号），导读为 `00_导读与体例说明.md`；文件名确定后不随意改名。

---

## 3. 工具链、统一 API 与 `eval_summary.json` 契约

- **开发期 Coding Agent（国产优先、工具自由）**：课堂主推 **DSH（DeepSeek Harness）**（`npx @deepseek-ai/dsh web`）与 **WorkBuddy（腾讯）**；同时明确声明 **Claude Code / Codex / Cursor / opencode / Trae / Qoder 等主流工具均完全兼容**——FDE 方法论与 gstack 八环节纪律与工具无关。
- **统一运行时 API**：默认采用**硅基流动（SiliconFlow）**单一密钥：
  - `SILICONFLOW_API_KEY`
  - `SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1`
  - `SILICONFLOW_CHAT_MODEL=deepseek-ai/DeepSeek-V3.2`（可按硅基流动实际可用型号替换）
  - `SILICONFLOW_EMBEDDING_MODEL=BAAI/bge-m3`
  - `# SILICONFLOW_RERANK_MODEL=BAAI/bge-reranker-v2-m3`（可选）
- **统一评测摘要 `eval_summary.json`**：实操二至五统一导出供实操六工作台一键汇总，固定字段：
  `lab`（`lab2|lab3|lab4|lab5`）、`scenario`、`timestamp`（ISO-8601）、`provider`（`siliconflow|local`）、`chat_model`、`embedding_model`、`dataset_sha256_verified`（bool）、`sample_count`、`metrics`（对象，含主/辅指标）、`passed_dod`（bool）、`failed_cases`（`[{id, reason}]`）、`notes`。

---

## 4. 设计系统（Warm Ivory Paper + Steel Blue + Forest Green + Warm Amber）

站点与 7 个交互向导共享同一套视觉令牌（灵感参考 `fde.huaqloud.com` —— 克制、耐读、工程化出版物气质）：

| 语义 | 浅色模式（Default） | 深色模式（Slate / Dark） |
| :--- | :--- | :--- |
| 画布 / 卡片 / 浅底 | `#f7f6f2` / `#ffffff` / `#eef1f5` | `#0c1118` / `#111924` / `#16202d` |
| 代码 / 表头 / 边框 | `#eceff4` / `#eef2f7` / `#dce2ea` | `#0a0f16` / `#16202d` / `#1f2b3b` |
| 主文字 / 辅文字 / 正文 | `#0f1822` / `#364657` / `#223040` | `#e6ecf3` / `#a9b5c3` / `#c6d2df` |
| 主品牌蓝（Steel Blue） | `#0d5ea6`（悬停 `#094b86`） | `#5fb0d6` |
| 成功绿（Forest Green） | `#186f43`（底 `rgba(24,111,67,.09)`） | `#7db38e`（底 `rgba(125,179,142,.12)`） |
| 警示琥珀（Warm Amber） | `#924d04`（底 `rgba(146,77,4,.09)`） | `#d6a04a`（底 `rgba(214,160,74,.12)`） |
| 顶部毛玻璃 Header | `rgba(247,246,242,.94)` + `blur(12px)` | `rgba(12,17,24,.94)` + `blur(12px)` |

- **字体栈**：正文 `-apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", "PingFang SC", "Noto Sans SC", sans-serif`；代码 `"Cascadia Mono", "Consolas", "SFMono-Regular", "Courier New", monospace`。
- **排版节奏**：正文 `15.3px / 1.85`；`h2` 左侧 `3px` 蓝色竖线，`h3` 左侧 `2px` 灰蓝竖线；提示框采用扁平左缘 3px 色条 + 9%/12% 淡底；画布叠 `34×34px` 极淡工程网格。
- **行文克制纪律**：**克制加粗**（正文散文段不加粗整句，仅加粗核心术语或关键判据）；**短段落呼吸感**（正文段落控制在约 70–130 字、2–4 行为宜，避免 >180 字大段文字墙）。
- **首页与向导卡片组件**：复用 `assets/extra.css` 中的 `.fde-hero`（浅色双栏编辑风）、`.fde-grid`、`.fde-card`、`.fde-badge`、`.fde-redline`。

---

## 5. 写作与格式规范（Markdown 约定）

### 5.1 标题层级与章节体例
- `#` 章标题（`# 第 N 章  <标题>`），`## N.x` 节，`### N.x.y` 子节，禁止跳级。
- 章首保留引用块（`**本章定位：**` / 建议读者 / 前置等）+ `**本章学习目标：**` 编号列表；不设已废弃的 `## 本章导学`、`**本章产出：**`、`**前置知识：**`、`**章节地图：**`。
- 固定尾部四节及顺序：`反模式与红线` → `本章小结` → `练习与思考` → `延伸阅读`（末条为 `下一章` 导航，末章**第 17 章**豁免）。
- 实操章参考提示词、讲师/灵魂追问等延伸内容统一放入 `??? note "标题"` 折叠块（内部严格 **4 空格缩进**，避免裸代码围栏）。

### 5.2 引用块与 GitHub Alerts
- `> [!NOTE]` 一般提示 / 口径说明；`> [!TIP]` 操作建议；`> [!IMPORTANT]` 关键结论 / 红线；`> [!CAUTION]` 风险 / 反模式。
- 禁止连续两个 `> [!X]` 空标记、禁止嵌套 Alert、**禁止嵌套引用块（`> >`）**、避免多个引用块/Alert 紧贴堆叠。

### 5.3 引号与标点口径
- **中文散文引号**：一律使用标准中文弯引号 **`“”`**（嵌套用 `‘’`）。**禁止**在中文散文中混用裸半角 ASCII 双引号 `"`。
- **半角 `"` 仅允许出现在**：围栏代码块、行内代码（`` `...` ``）、HTML 标签与属性、Markdown 链接标题/URL、折叠块标题语法、CSV 样本数据与 Mermaid 语法（Mermaid 节点文本内如需引号，用 `&quot;` 或省略）。
- **并列分隔**：` / `（斜杠两侧半角空格）；单位（`699元/月`）、路径（`labs/README.md`）、比例（`6/6`）、复合词（`本地/微调`）保持紧凑。
- **序列与区间**：流程时序用 `→`；业务实体关系链用 `—`；数值区间用 `–`（如 `20–30 分钟`）。

### 5.4 代码块与渲染安全
- **禁止裸代码块**：所有围栏代码块（```` ``` ```` / `~~~`）必须显式标注语言（含 `??? note` 折叠块内）。
- **渲染后零裸露 `**`**：`style-lint.py` 启用 `pymdownx.details` 实际渲染 HTML 校验。
- **复选框与嵌套列表**：`- [ ]` 列表前必须空行；嵌套子列表统一缩进 4 空格。

### 5.5 Mermaid 布局与深浅节点对比度纪律
- **节点数 > 4 一律垂直布局**（`flowchart TB` / `TD`）；节点数 ≤ 4 才允许 `flowchart LR` / `RL`。
- 教科书章节每张 Mermaid 图必须配图题 `*图 N-x：标题*`，且图数与图题数一致。
- **深底白字 / 浅底深字**：`javascripts/mermaid-themefix.js` 同步维护 19 个 `DARK_FILLS`（强制白字）与 12 个 `LIGHT_FILLS`（强制 `#0f1822` 深字），覆盖全部 5 类节点形状（`rect`/`polygon`/`circle`/`ellipse`/`path`）。新增填充色或形状时同步更新该文件及 `assets/extra.css` 并跑回归脚本。

### 5.6 gstack 与角色术语
- gstack 八环节标准流程中第 4 步统一用 **`build`**（禁用 `→ 施工` 或 `环节四：施工`），坚持一环节一停顿。
- 严格区分开发期 **`coding agent`** 与交付给客户的运行时业务 **`Agent`**。
- 统一口径：`Echo 主责判断、Delta 主责施工`；`Python 3.11+`；四条红线（数据不出域 / 答案可追溯 / 敏感件零漏判 / 人做判断，AI 负责执行）。

---

## 6. 内容纪律与跨章引用

- **无内部解释性表述**：不写“按主编意见 / 脚本事故 / 我们改过方案”等过程痕迹；全书修订明细统一归档至 `CHANGELOG.md`。
- **跨章小节引用校验**：凡写 `第 N 章 N.x / N.x.y`，目标标题必须真实存在于 `textbook/第NN章_*.md`（覆盖全部 17 章，由 `style-lint.py` 自动核验）。
- **溯源纪律**：外部事实性引用保留 URL；不复制 FDE-101 原文；不编造官方报价或不可核验参数。

---

## 7. 自动化检查与发布流程

每次提交或发布前执行：

```bash
pip install mkdocs-material mkdocs-callouts jieba markdown
python scripts/style-lint.py          # 退出码 0 才算过
python scripts/build_docs.py          # 同步源目录到 docs/（复检讲师版与数据集零代码）
mkdocs build                          # 确认构建零报错
node scripts/mermaid-dark-node-check.js   # 改动 Mermaid 样式或主题后运行
```

CI（`.github/workflows/pages.yml`）会在推送 `main` 时自动执行 `style-lint.py` → `build_docs.py` → `mkdocs build` → 部署 `./site` 至 `gh-pages`。

---

## 8. 持续迭代与分批维护 SOP（面向协作者与 AI 代理）

> 每次修改先确认改动归属的“单一权威源”，避免双处维护导致漂移；批次完成后统一登记 `CHANGELOG.md` 并通过文末质量闸门。

### 场景 A：修订教科书章节或实操章（`textbook/`）

1. **定位唯一源**：主实操正文（第 06 / 08 / 10 / 12 / 13 / 17 章）只改 `textbook/` 对应章节，不在 `labs/` 另建副本。
2. **保持体例一致**：
   - 章首保留引用块 + `**本章学习目标：**`，固定尾部四节顺序不变（`反模式与红线 → 本章小结 → 练习与思考 → 延伸阅读`，第 17 章另含 `## 全书收口的话` 且豁免 `下一章`）。
   - 参考提示词、讲师要点、灵魂追问等执行细节统一放入 `??? note "标题"` 折叠块（内部严格 **4 空格缩进**，围栏代码块必须显式标语言）。
   - 正文用中文弯引号 `“”`、克制加粗（不加粗整句）、短段落（约 70–130 字、2–4 行），禁止 `> >` 嵌套引用与连续堆叠引用块/Alert。
3. **跨章引用同步**：若新增/移动/重命名小节，全文检索 `第 N 章 N.x` 并由 `scripts/style-lint.py` 自动验证目标标题真实存在。

### 场景 B：更新只读实验数据包（`labs/lab-datasets/`）

1. **严守零代码红线**：目录内与 `.zip` 包内禁止放入 `.py` / `.js` / `.html` / `.sh` / `.ts` 等任何代码或 UI 壳文件。
2. **同步重新生成校验和与压缩包**：改动任意 CSV/JSON/政策文档后，用 Python `hashlib.sha256` 更新对应 `CHECKSUMS.sha256`，并用 Python `zipfile`（UTF-8 文件名）重新打包对应 `*-data.zip`（`lab5` 包须保持自包含，同步最新 `departments.csv` 与 5 份 `policy-docs/`）。
3. **同步联动位置**：若样本数量、列名或任务数变化，同步更新 `labs/lab-datasets/README.md`、对应实操章正文（第 08/10/12/13 章）、对应向导（`wizards/lab2~lab5-prompt-wizard.html`）以及认证量规（`resources/certification/lab2~lab5-rubric.md`）。

### 场景 C：更新交互向导（`wizards/*.html`）

1. **保持零外部依赖与统一视觉**：所有样式/脚本内联自包含，禁止引入外部 CDN；严格复用 §4 的 Warm Ivory + Steel Blue + Forest Green + Warm Amber 浅深双主题 CSS 变量。
2. **保留持久化与安全复制契约**：
   - 每个向导保持唯一 `localStorage` key（`fde102_wizard_lab1`–`lab6`、`fde102_wizard_migrate`）及全局主题 key（`fde102_theme`）。
   - 保留草稿自动保存、JSON 导入/导出、清空草稿与 `safeCopy()`（含 `textarea + execCommand` 降级）能力；`lab2–lab5` 向导只组装启动提示词，**严禁改为“一键施工”跳过 gstack 八环节**。
3. **语法与 DOM 校验**：改动后用 Node 提取全部内联 `<script>` 块并执行 `new Function(src)` 校验，核对所有 `go('...')` / `getElementById('...')` 目标存在且 `.gs-nodes` 中不含 `施工`。

### 场景 D：刷新模型与工具版本（第 07 / 09 / 11 / 14 章）

1. **方法论正文保持抽象**：第 14 章（私有化部署与微调）正文始终使用**能力档位**（轻量高速 Flash 档 / 均衡主力档 / 深度推理旗舰档 / 本地开源档），避免把短期型号与单价硬编码进原理段落。
2. **集中更新速查表**：仅更新第 14 章 `14.5` 动态速查表与第 07 章工具表，型号、参数、许可证与定价须核对官方模型卡/官方文档，注明口径年月且不编造价格。
3. **工具链口径不变**：主推 **DSH / WorkBuddy**，保留“工具自由，纪律不变”说明，运行时默认维持硅基流动（SiliconFlow）OpenAI 兼容接口抽象。

### 场景 E：新增或修改 Mermaid 图表与主题色

1. 节点数 `> 4` 一律采用 `flowchart TB` / `TD` 垂直布局；每张教科书 Mermaid 图配 `*图 N-x：标题*`。
2. 如引入新的自定义 `fill:#xxxxxx`，同步补入 `javascripts/mermaid-themefix.js` 的 `DARK_FILLS`（强制白字）或 `LIGHT_FILLS`（强制 `#0f1822` 深字）以及 `assets/extra.css` 兜底规则，确保浅深色双主题对比度清晰。

### 提交前质量闸门（Pre-Push Checklist）

- [ ] `python scripts/style-lint.py -v` → 退出码 `0`（目标 `0 ERROR, 0 WARN`）
- [ ] `python scripts/build_docs.py` → 退出码 `0`（0 个 `讲师版`，`lab-datasets/` 0 个代码文件）
- [ ] `mkdocs build --clean` → 退出码 `0`（0 警告、0 断链、0 断锚点）
- [ ] 若改动数据包：确认 `CHECKSUMS.sha256` 在磁盘与 `.zip` 内逐字节一致
- [ ] 若改动向导：确认所有 `<script>` 块通过 Node `new Function(src)` 校验
- [ ] 若为重要版本节点：在 `CHANGELOG.md` 追加记录（只追加，不删改历史）
- [ ] 使用 Conventional Commits 提交（`feat:` / `fix:` / `docs:` / `style:` / `chore:`）并推送 `main`
