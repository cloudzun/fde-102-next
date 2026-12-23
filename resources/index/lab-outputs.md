# 六实操产出物索引（学员用）

> **用途：** 一张表看清六个编号实操各用什么零代码数据包、产出什么、在哪验收、流向哪里。
> **口径：** 以教科书第 6/8/10/12/13/17 章为单一事实来源；认证量规见 `resources/certification/lab1-rubric.md`–`lab6-rubric.md`。

| 实操 | 章节 | 冻结数据包（`labs/lab-datasets/`） | 核心产出物 | DoD 要点 | 下游流向 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **实操一** | 第 6 章 | `labs/source-client-requirements.md` | 解决方案框架（八字段 + 六类出域分级）、风险墙、干系人图、150 字汇报 | 三场景 + 选型 + 优先级 + 四类风险 + 出域分级 | 实操二至五任务书；实操六底稿 |
| **实操二** | 第 8 章 | `lab2-classifier/`（**60 条** + SHA-256） | 分类器（Structured Outputs）、Prompt v1/v2 A/B 评测、治理工作台 UI、**`eval_summary.json`** | 自信区 ≥85% + 转人工合理 + 哈希通过 | `classify_request` 契约 → 实操五；JSON → 实操六 |
| **实操三** | 第 10 章 | `lab3-policy-rag/`（**5 文档 + 20 问答，含 4 拒答** + SHA-256） | `bge-m3` + BM25 混合检索、双栏可点击引用 UI、**`eval_summary.json`** | 双指标 + 4/4 库外拒答 + 3 条抽查 + 哈希通过 | `search_policy` 契约 → 实操五；JSON → 实操六 |
| **实操四** | 第 12 章 | `lab4-routing-workflow/`（`departments.csv` + **20 工单，含 2 注入对抗** + SHA-256） | 三层护栏 + LangGraph 工作流 + `query_department` + 实时节点 UI、**`eval_summary.json`** | 敏感件零漏判 + 2/2 注入拦截 + 哈希通过 | `query_department` 契约 → 实操五；JSON → 实操六 |
| **实操五** | 第 13 章 | `lab5-cooperative-agent/`（**6 项轨迹任务** + SHA-256） | 协同 Agent（真复用三工具、Checkpointer 真暂停、JSONL Trace、三栏工作台）、**`eval_summary.json`** | 七维受控验收 + 哈希通过（进阶：本地切换回归） | JSON 与 ≥2 条轨迹演示 → 实操六 |
| **实操六** | 第 17 章 | 导入四份 `eval_summary.json` | 需求满足度表、生产差距表、实操五验收表、四层回注总结、五份决策单、十页汇报稿 | 两层验收 + ≥4 回注 + 五份决策单 + 演示质询 | 全书收口；课后迁移见 `labs/migration-review-real-project.md` |

## 产出物与认证量规对应

- **团队分：** 对照各实操交付物与 `resources/certification/lab1-rubric.md`–`lab6-rubric.md`；
- **个人分：** 对照 `resources/certification/individual-assessment.md`（含对方角色基础能力检查）；
- **迁移能力：** 使用 `resources/certification/parallel-case.md` 与课后《复盘真实项目》。
