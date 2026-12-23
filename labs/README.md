# labs/ · 实验手册正式册（与 textbook/ 同级）

> [!NOTE] 权威源与版本说明
> 本册（`labs/`）是教科书配套的**实验手册正式册**——实操执行细节的唯一权威（步骤、模板、参考答案、素材）。自 2026-08 起，**本册与 `resources/templates/` 为实验手册与模板的唯一权威来源**；历史目录不再作为上游。内容已与当前教科书章节号对齐（原 `ch06` → 第 9 章、原 `ch07` → 第 11 章、六类“出域”口径 → 第 13 章 13.2）。

## 一、文件与中文对照

| 本册文件名 | 对应实操 | 推荐配套 |
|---|---|---|
| [`source-client-requirements.md`](source-client-requirements.md) | 实操一材料（Echo 走访原始记录） | — |
| [`lab1-requirements-brainstorm.md`](lab1-requirements-brainstorm.md) | 实操一 · 需求调研与解决方案框架 | [交互演练向导](../wizards/lab1-echo-delta-game.html) |
| [`lab2-classifier.md`](lab2-classifier.md) | 实操二 · 诉求分类（场景 A） | [启动提示词向导](../wizards/lab2-prompt-wizard.html) |
| [`lab3-policy-rag.md`](lab3-policy-rag.md) | 实操三 · 政策 RAG（场景 B） | [启动提示词向导](../wizards/lab3-prompt-wizard.html) |
| [`lab4-routing-workflow.md`](lab4-routing-workflow.md) | 实操四 · 工单智能分级路由工作流（场景 C） | [启动提示词向导](../wizards/lab4-prompt-wizard.html) |
| [`lab4b-cooperative-agent.md`](lab4b-cooperative-agent.md) | **实操四B（Lab4B）** · 西岭市民服务协同 Agent | [启动提示词向导](../wizards/lab4b-prompt-wizard.html) |
| [`lab5-review-and-report.md`](lab5-review-and-report.md) | 实操五 · 综合证据评审与决策层汇报 | [项目工作台](../wizards/lab5-project-workbench.html) |
| [`migration-review-real-project.md`](migration-review-real-project.md) | **复盘真实项目**（无编号可选迁移实验） | [迁移复盘向导](../wizards/migrate-review-wizard.html) |
| [`gstack-standard-flow.md`](gstack-standard-flow.md) | gstack 八环节标准流程（各实操引用） | — |
| [`lab3-policy-docs/Lab3-policy-docs.zip`](lab3-policy-docs/Lab3-policy-docs.zip) | 实操三政策文档打包下载（5 份混合格式） | 含社保/医保/保障性住房 `.md` + 户籍迁移 `.docx` + 就业创业补贴 `.pdf` |

## 二、统一站点资源入口

- **交互向导（浏览器直接打开）：** 见 [`../wizards/index.md`](../wizards/index.md)（覆盖 Lab1–Lab5、Lab4B 与真实项目迁移复盘共 7 个自包含向导，支持本地草稿自动保存与 JSON 导入/导出）。
- **政策语料包一键下载：** [`lab3-policy-docs/Lab3-policy-docs.zip`](lab3-policy-docs/Lab3-policy-docs.zip)（也可直接浏览 `lab3-policy-docs/` 目录下的 5 份原文件）。
- **环境、模板与认证量规：** 见 [`../resources/README.md`](../resources/README.md)（含开课前环境自检、权威工作底稿模板、认证量规与全书索引）。

## 三、与教科书的错位分工（引用协议）

**教科书实操章**保留：定位与任务书、技术方案与契约、验收口径与 DoD、关键决策点与自查、反模式红线、桥接、练习。

**本册**承载：逐环节保姆级步骤、启动提示词参考答案、驱动指令全文、模板表格全文、讲师点评与统计提示、素材。

教科书引用本册统一用：**见《实验手册》`labs/<文件名>`**；不在正文复述本册步骤全文，避免双处维护漂移。修改本册时，不改变已与教科书对齐的**命名、契约、验收口径、数据出域口径**；如必须调整，须同步更新教科书对应位置并登记修订记录。

## 四、对齐基线

- **角色与分工：** Echo 主责判断、Delta 主责施工（Engineering 承担基础设施与合规兜底）。
- **环境要求：** Python 3.11+（开课前完成 [`environment-check.md`](../resources/environment/environment-check.md) 自检）。
- **命名：** 实操四 = “工单智能分级路由工作流”；“实操四B（Lab4B）”；“复盘真实项目”。
- **验收口径：** 实操二 分类 ≥85% / 转人工 ≤30%；实操三 双指标（答案 ≥80% + 来源可追溯 ≥90%）；实操四 路由工作流正确率 ≥90% + 敏感件零漏判；实操五 两层验收 + 交付决策。
- **契约：** `classify_request` / `search_policy`（来源元数据 `source_file` / `normalized_file` / `article` / `excerpt`）/ `query_department`。
- **数据出域：** 课堂用完全虚构 / 脱敏教学数据调公网验证流程；真实数据只能在组织批准安全域内落地（六类“出域”口径见教科书第 13 章 13.2）。
