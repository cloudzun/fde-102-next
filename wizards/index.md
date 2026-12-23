# 交互向导中心

本页汇总 FDE-102 课程的全部 **7 个离线可用交互向导**，与 17 章教科书和 **6 大主线实操（实操一 ~ 实操六）+ 课后迁移实验**一一对应。每个向导均为单文件 HTML（零外部 CDN 依赖），采用与全站一致的暖象牙纸面与工程钢蓝视觉体系，支持**浅色 / 深色主题切换**。

> [!TIP] 草稿自动保存与跨设备迁移
> 7 个向导各自使用独立的 `localStorage` 键名自动保存你的输入与当前步骤，刷新页面不会丢失。如需换电脑或提交小组草稿，请使用向导顶部工具栏的 **「导出草稿 JSON」** / **「导入草稿 JSON」** / **「清空草稿」**。

> [!IMPORTANT] 统一工具栈与只读数据包
> - **Coding Agent 推荐**：主推 **DSH（DeepSeek Harness）** 与 **WorkBuddy（腾讯）**；同时完全兼容 Claude Code、Codex、Cursor、opencode、Trae、Qoder——方法论与 gstack 八环节纪律工具无关。
> - **统一运行时 API**：默认采用 **硅基流动（SiliconFlow）**（一套 `SILICONFLOW_API_KEY` 覆盖对话模型 + `BAAI/bge-m3` 中文 Embedding，可选 `BAAI/bge-reranker-v2-m3`）。
> - **零代码只读数据包**：实操二~五全部原始语料、冻结测试集、`.env.example` 与 `CHECKSUMS.sha256` 统一放在 [只读实验数据包中心](../labs/lab-datasets/README.md)，禁止在 `build` 阶段自行篡改或重新生成测试数据。

---

## 向导总览

| 向导 | 阶段 | 对应章节 | 角色 | 建议时长 | 核心产出 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **战队定位与需求调研游戏** | 实操一 | 第 6 章 | Echo | 60–90 分钟 | Echo/Delta 测评、风险墙、干系人图、方案框架（含成功标准八字段与数据出域六类分级）及汇报话术 | [打开向导](lab1-echo-delta-game.html) |
| **诉求分类器启动提示词向导** | 实操二 | 第 8 章 | Delta | 20–30 分钟 | 场景 A 完整 `/office-hours` 驱动提示词（60 样本、`Structured Outputs`、v1/v2 A/B、治理工作台、`eval_summary.json`） | [打开向导](lab2-prompt-wizard.html) |
| **政策 RAG 启动提示词向导** | 实操三 | 第 10 章 | Delta | 25–35 分钟 | 场景 B 完整 `/office-hours` 驱动提示词（20 QA 含 4 拒答、混合检索、中文 `bge-m3` 避坑、引用高亮 UI） | [打开向导](lab3-prompt-wizard.html) |
| **工单路由工作流启动提示词向导** | 实操四 | 第 12 章 | Delta | 25–35 分钟 | 场景 C 完整 `/office-hours` 驱动提示词（20 工单含 2 注入攻击、三层护栏、工具降级、节点可视化） | [打开向导](lab4-prompt-wizard.html) |
| **综合协同 Agent 启动提示词向导** | 实操五 | 第 13 章 | Delta | 35–45 分钟 | A/B/C 协同 Agent 11 步启动提示词（6 条轨迹任务、`interrupt()` 真暂停、JSONL Trace、三栏工作台） | [打开向导](lab5-prompt-wizard.html) |
| **综合证据评审工作台** | 实操六 | 第 17 章 | 全队 | 90–120 分钟 | 一键导入实操二~五 `eval_summary.json`、8 项生产准入 Gate、ROI 五口径算账器、最小本体与汇报导出 | [打开向导](lab6-project-workbench.html) |
| **真实项目 FDE 迁移工作台** | 迁移（可选） | 课后扩展 | 全队 | 150–180 分钟 | 本人真实项目的 Discovery 复盘、Delta 生产 Gate 重审、ROI 五口径/本体收口与 10 段汇报导出 | [打开向导](migrate-review-wizard.html) |

---

## 快速卡片入口

<div class="fde-grid" markdown="1">

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--blue">Echo · 实操一 · 第 6 章</span>

### 战队定位 & 需求调研

完成 8 道情景测评，走访西岭市民服务平台 4 位干系人，产出风险墙、干系人图、方案框架（**成功标准八字段 + 数据出域六类分级**）与 150 字汇报话术。

[打开向导 →](lab1-echo-delta-game.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--amber">Delta · 实操二 · 第 8 章</span>

### 诉求分类器提示词向导

对接 60 条只读数据包与 `CHECKSUMS.sha256`，涵盖 Structured Outputs、Prompt v1/v2 A/B 对比、阈值成本滑块工作台与 `eval_summary.json`。

[打开向导 →](lab2-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--amber">Delta · 实操三 · 第 10 章</span>

### 政策 RAG 提示词向导

对接 5 份政策文档 + 20 条 QA（含 4 条必拒答），内置 1M 长上下文必答追问、`bge-m3` 避坑提醒、混合检索与双栏引用高亮要求。

[打开向导 →](lab3-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--amber">Delta · 实操四 · 第 12 章</span>

### 工单路由工作流提示词向导

对接部门职责库 + 20 条工单（含 2 条 Prompt Injection 对抗），内置三层护栏、`query_department` 降级治理与 LangGraph 节点可视化。

[打开向导 →](lab4-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--amber">Delta · 实操五 · 第 13 章</span>

### 综合协同 Agent 提示词向导

对接 6 条结构化轨迹任务，11 步定义真实工具复用、Checkpointer + `interrupt()` 真暂停、JSONL Trace、三栏毕业工作台与本地切换回归。

[打开向导 →](lab5-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--green">全队 · 实操六 · 第 17 章</span>

### 综合证据评审工作台

支持**一键导入实操二~五 `eval_summary.json`**，内置 8 项 FDE 生产准入 Gate、ROI 五口径算账器、西岭最小业务本体与硅基流动→本地回填方案。

[打开向导 →](lab6-project-workbench.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge fde-badge--slate">全队 · 课后迁移（可选）</span>

### 真实项目 FDE 迁移工作台

将课程方法迁移至本人真实项目：Echo 重走 Discovery、Delta 用 8 项 Gate 重审落地、双视角 ROI/本体收口与 10 段汇报导出（含匿名化声明）。

[打开向导 →](migrate-review-wizard.html)
</div>

</div>

---

## 使用说明

1. **推荐配套顺序**：先阅读教科书对应实操章（第 6 / 8 / 10 / 12 / 13 / 17 章）与[实验中心总览](../labs/README.md)，再下载[只读实验数据包](../labs/lab-datasets/README.md)，最后打开本页向导逐步填写。
2. **先思考，再看参考**：实操二 / 三 / 四 / 五的「参考方向」默认折叠，建议独立填写后再展开对照。
3. **一键驱动 `/office-hours`**：实操二~五最终页提供 **「一键复制完整 `/office-hours` 驱动提示词」** 与 **「复制纯提示词正文」** 两个按钮，粘贴到 WorkBuddy / DSH（或 Claude Code、Codex、Cursor、opencode、Trae、Qoder）即可按 gstack 八环节一环一停推进。
4. **本地隐私与备份**：所有填写内容仅保存在你的浏览器本地 `localStorage` 中，不会上传至任何服务器。
