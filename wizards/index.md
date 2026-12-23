# 交互向导中心

本页汇总 FDE-102 课程的全部 **7 个离线可用交互向导**。每个向导均为单文件 HTML（零外部 CDN 依赖），支持**浅色 / 深色主题切换**，并自动将填写进度保存至浏览器本地。

> [!TIP] 草稿自动保存与跨设备迁移
> 7 个向导各自使用独立的 `localStorage` 键名自动保存你的输入与当前步骤，刷新页面不会丢失。如需换电脑或提交小组草稿，请使用向导顶部工具栏的 **「导出草稿 JSON」** / **「导入草稿 JSON」** / **「清空草稿」**。

> [!NOTE] 统一政策文档数据包（实操三 / 实操四B 共用）
> 实操三（政策法规 RAG）与实操四B（综合协同 Agent）共用同一套 5 份混合格式政策文档（3 份 Markdown + 1 份 Word + 1 份 PDF）。  
> 下载地址：[Lab3-policy-docs.zip](../labs/lab3-policy-docs/Lab3-policy-docs.zip)

---

## 向导总览

| 向导 | 阶段 | 角色 | 建议时长 | 核心产出 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **战队定位与需求调研游戏** | 实操一 | Echo | 60–90 分钟 | Echo/Delta 倾向测评、风险墙、干系人矩阵、方案框架与汇报话术（可导出 `.md`） | [打开向导](lab1-echo-delta-game.html) |
| **诉求分类器启动提示词向导** | 实操二 | Delta | 20–30 分钟 | 场景 A `/office-hours` 完整驱动提示词（含 25 条测试集） | [打开向导](lab2-prompt-wizard.html) |
| **政策 RAG 启动提示词向导** | 实操三 | Delta | 25–35 分钟 | 场景 B `/office-hours` 完整驱动提示词（含中文 Embedding 避坑提醒与 6 条 Q&A 验证集） | [打开向导](lab3-prompt-wizard.html) |
| **工单路由工作流启动提示词向导** | 实操四 | Delta | 25–35 分钟 | 场景 C `/office-hours` 完整驱动提示词（含部门职责库与 6 条工单样本） | [打开向导](lab4-prompt-wizard.html) |
| **综合协同 Agent 启动提示词向导** | 实操四B | Delta（进阶） | 35–45 分钟 | A/B/C 综合 Agent 11 步启动提示词、工具契约与 `/office-hours` 驱动指令 | [打开向导](lab4b-prompt-wizard.html) |
| **综合证据评审工作台** | 实操五 | 全队 | 90–120 分钟 | 两层验收表、四层能力回注清单、五项交付决策、10 段汇报稿（可导出 `.md`） | [打开向导](lab5-project-workbench.html) |
| **真实项目 FDE 迁移工作台** | 迁移（可选） | 全队 | 150–180 分钟 | 本人真实项目的 Discovery 复盘、Delta 重审、双视角收口与汇报稿（可导出 `.md`） | [打开向导](migrate-review-wizard.html) |

---

## 快速卡片入口

<div class="fde-grid" markdown="1">

<div class="fde-card" markdown="1">
<span class="fde-badge">Echo · 实操一</span>

### 战队定位 & 需求调研

完成 8 道情景测评，走访西岭市民服务平台 4 位干系人，产出风险墙、干系人图、方案框架与 150 字业务汇报话术。

[打开向导 →](lab1-echo-delta-game.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">Delta · 实操二</span>

### 诉求分类器提示词向导

内置 gstack 八环节与安装指引，7 步生成带 25 条标注测试集的场景 A 启动提示词，一键复制完整 `/office-hours` 驱动指令。

[打开向导 →](lab2-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">Delta · 实操三</span>

### 政策 RAG 提示词向导

含 RAG 链路与选型对照、中文 Embedding（`bge-m3`）避坑提醒、混合格式政策库说明，一键复制完整 `/office-hours` 驱动指令。

[打开向导 →](lab3-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">Delta · 实操四</span>

### 工单路由工作流提示词向导

厘清固定路由工作流与动态 Agent 的边界，内置 LangGraph 环境验证指引、部门职责库与 6 条工单验收样本。

[打开向导 →](lab4-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">Delta 进阶 · 实操四B</span>

### 综合协同 Agent 提示词向导

11 步定义规划—行动—观察—再规划循环、工具契约、状态模型、安全红线与数据落盘要求，参考方向默认折叠防抄袭。

[打开向导 →](lab4b-prompt-wizard.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">全队 · 实操五</span>

### 综合证据评审工作台

按「两层验收 → 能力回注 → 交付决策 → 汇报与导出」四阶段收敛证据，一键导出 Markdown 综合评审报告。

[打开向导 →](lab5-project-workbench.html)
</div>

<div class="fde-card" markdown="1">
<span class="fde-badge">全队 · 迁移（可选）</span>

### 真实项目 FDE 迁移工作台

将课程方法迁移至本人真实项目：Echo 重走 Discovery、Delta 重审落地、双视角收口与 10 段汇报稿（含匿名化声明）。

[打开向导 →](migrate-review-wizard.html)
</div>

</div>

---

## 使用说明

1. **推荐配套顺序**：先在[实验手册](../labs/README.md)阅读对应实操的目标与红线，再打开本页向导逐步填写。
2. **先思考，再看参考**：Lab 2 / 3 / 4 / 4B 的「参考方向」默认折叠，建议独立填写后再展开对照。
3. **一键驱动 `/office-hours`**：Lab 2 / 3 / 4 / 4B 最终页提供 **「一键复制完整 `/office-hours` 驱动提示词」** 与 **「复制纯提示词正文」** 两个按钮，直接粘贴至 opencode 即可按 gstack 八环节（`office-hours → spec → autoplan → build → review → qa → ship → retro`）启动。
4. **本地隐私与备份**：所有填写内容仅保存在你的浏览器本地 `localStorage` 中，不会上传至任何服务器。
