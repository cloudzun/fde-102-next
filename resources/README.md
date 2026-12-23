# 资源包（resources）

本目录汇总《FDE-102》随书环境规范、权威工作底稿模板、认证评价量规与全书索引。交互式 HTML 向导位于仓库顶层 [`wizards/`](../wizards/index.md)，只读实验数据包与实验中心总览位于 [`labs/`](../labs/README.md)。

## 目录结构

| 子目录 | 内容定位 | 主要文件 |
| :--- | :--- | :--- |
| [`environment/`](environment/environment-check.md) | 开课前环境自检、锁定依赖与排错指南 | `environment-check.md`、`requirements-lock.txt`、`troubleshooting.md` |
| [`templates/`](templates/README.md) | 可直接填写的工作底稿（**模板唯一权威**） | `solution-framework.md`、`two-layer-acceptance.md`、`capability-reinjection.md`、`decision-sheet.md`、`client-report-outline.md`、`roi-calculator.md` |
| [`certification/`](certification/README.md) | 培训与认证评价量规、个人答辩与平行案例 | `competency-rubric.md`、`lab1-rubric.md`–`lab6-rubric.md`、`individual-assessment.md`、`parallel-case.md` |
| [`index/`](index/terms.md) | 全书检索索引 | `terms.md`（核心术语）、`figures.md`（图表索引）、`lab-outputs.md`（实操产出索引） |

## 关联入口

- **交互式启动向导（7 个 HTML 工具）：** [`../wizards/index.md`](../wizards/index.md)（Echo/Delta 分工演练、实操二至五启动提示词向导、实操六综合证据评审工作台、课后真实项目迁移复盘向导）。
- **实验中心与零代码只读数据包：** [`../labs/README.md`](../labs/README.md)（实操二至五冻结数据包与 `CHECKSUMS.sha256` 见 [`../labs/lab-datasets/README.md`](../labs/lab-datasets/README.md)）。
