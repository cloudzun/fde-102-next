# 实验中心 · 总览与路线图

> [!NOTE] 单一事实源说明
> 自 **Batch 4** 起，**全书 6 个主线实操的完整实验步骤、启动提示词、灵魂追问与验收口径均已合入教科书正文（单一事实源）**。本实验中心不再重复维护第二套实操手册正文，而是集中提供：**原始需求材料、只读零代码数据包、gstack 八环节标准流程、课后真实项目迁移实验**。

## 一、六大主线实操路线图（直达教科书）

| 实操 | 角色 | 教科书完整实验章（单一事实源） | 只读数据包 | 交互向导 |
|---|---|---|---|---|
| **实操一 · 需求调研与解决方案框架** | Echo | [第 6 章](../textbook/第06章_实操一_西岭需求调研与解决方案框架.md) | [`source-client-requirements.md`](source-client-requirements.md) | [Echo/Delta 演练](../wizards/lab1-echo-delta-game.html) |
| **实操二 · 诉求智能分类器（场景 A）** | Delta | [第 8 章](../textbook/第08章_实操二_诉求智能分类器.md) | [`lab2-classifier-data.zip`](lab-datasets/lab2-classifier/lab2-classifier-data.zip) | [启动提示词向导](../wizards/lab2-prompt-wizard.html) |
| **实操三 · 政策法规 RAG 问答（场景 B）** | Delta | [第 10 章](../textbook/第10章_实操三_政策法规RAG问答系统.md) | [`lab3-policy-rag-data.zip`](lab-datasets/lab3-policy-rag/lab3-policy-rag-data.zip) | [启动提示词向导](../wizards/lab3-prompt-wizard.html) |
| **实操四 · 工单分级路由工作流（场景 C）** | Delta | [第 12 章](../textbook/第12章_实操四_工单智能分级路由工作流.md) | [`lab4-routing-workflow-data.zip`](lab-datasets/lab4-routing-workflow/lab4-routing-workflow-data.zip) | [启动提示词向导](../wizards/lab4-prompt-wizard.html) |
| **实操五 · 西岭市民服务协同 Agent** | Delta | [第 13 章](../textbook/第13章_实操五_西岭市民服务协同Agent.md) | [`lab5-cooperative-agent-data.zip`](lab-datasets/lab5-cooperative-agent/lab5-cooperative-agent-data.zip) | [启动提示词向导](../wizards/lab5-prompt-wizard.html) |
| **实操六 · 综合证据评审与决策层汇报** | 全团队 | [第 17 章](../textbook/第17章_实操六_综合证据评审与决策层汇报.md) | 导入实操二~五 `eval_summary.json` | [项目评审工作台](../wizards/lab6-project-workbench.html) |

## 二、实验中心核心文件

- [`source-client-requirements.md`](source-client-requirements.md)：实操一原始客户需求材料（Echo 走访记录）。
- [`lab-datasets/README.md`](lab-datasets/README.md)：**只读零代码数据包总览**（4 个压缩包下载、样本清单、`CHECKSUMS.sha256` 校验命令与 `eval_summary.json` 统一契约）。
- [`gstack-standard-flow.md`](gstack-standard-flow.md)：gstack 八环节标准开发流程（实操二~五共用；含 `review` 数据校验与 `qa` 证据导出纪律）。
- [`migration-review-real-project.md`](migration-review-real-project.md)：**课后可选迁移实验 · 复盘真实项目**（无编号，衔接 [迁移复盘向导](../wizards/migrate-review-wizard.html)）。

## 三、工具自由，纪律不变

- **主推国产 Coding Agent：** **DSH（DeepSeek Harness）**（`npx @deepseek-ai/dsh web`）与 **WorkBuddy（腾讯）**。
- **完全兼容其他工具：** Claude Code、Codex、Cursor、opencode、Trae、Qoder 等均可完成全套实操——方法论与 gstack 八环节纪律与具体工具解耦。
- **统一运行 API 底座：** **硅基流动（SiliconFlow）**（`SILICONFLOW_API_KEY` + `deepseek-ai/DeepSeek-V3.2` + `BAAI/bge-m3`，可选 `BAAI/bge-reranker-v2-m3`），实操五进阶选做支持通过 `.env` 切换至本地兼容端点（见第 14 章）。

## 四、关联资源入口

- **交互向导总览（7 个 HTML 工具）：** [`../wizards/index.md`](../wizards/index.md)
- **随书环境、模板、认证量规与索引：** [`../resources/README.md`](../resources/README.md)
- **开课前环境自检（Python 3.11+）：** [`../resources/environment/environment-check.md`](../resources/environment/environment-check.md)

## 五、全书对齐基线

- **章节结构：** 共 **17 章 / 6 个主线实操**（原附加实验 4B 扶正为第 13 章实操五；原第 13–16 章顺延为第 14–17 章）。
- **角色分工：** Echo 主责判断、Delta 主责施工（Engineering 承担基础设施与合规兜底）。
- **零代码与防作弊纪律：** `lab-datasets/` 严格零代码；冻结数据集通过 `CHECKSUMS.sha256` 校验；实操二~五统一输出 `eval_summary.json`。
- **数据出域红线：** 课堂全部使用虚构教学数据验证流程；真实客户数据须按教科书第 14 章 14.2 六类“出域”口径评估并留在组织批准安全域内。
