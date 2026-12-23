# 实操五量规（lab5-rubric）· 第 13 章 西岭市民服务协同 Agent

> **等级：** 4 优秀 / 3 达标 / 2 部分达标 / 1 未达标；红线一票否决见文末。
> **冻结数据集：** `labs/lab-datasets/lab5-cooperative-agent/`（**6 项轨迹开发任务 `dev_tasks.json`** + `CHECKSUMS.sha256`）。
> **定位：** 主线正式实操五，将实操二至四的三类工具契约组织为受控协同闭环。

| 评分项 | 证据 | 4 优秀 | 3 达标 | 2 部分达标 | 1 未达标 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 工具契约真复用 | 代码、Trace、`bge-m3` 验证 | 真复用 `classify_request` / `search_policy`（real `bge-m3`）/ `query_department`（可选 MCP，讲清 MCP vs A2A） | 三类工具契约齐全、非假桩 | 部分写死假数据 | 未拆工具 |
| 动态循环与追问 | Trace JSONL、6 项任务运行记录 | 不同任务走不同路径；缺失槽位调用 `ask_clarification` 续跑；有限步数防死循环 | 动态选工具与主动追问可复现 | 实质仍是固定 A→B→C | 死循环 / 不追问 |
| 真暂停与恢复 | Checkpointer 代码、恢复演示 | 敏感 / 高风险触发 `request_human_review`，真 `interrupt()` + `Command(resume=...)` | Checkpointer 暂停并恢复状态 | 仅打“转人工”标签 | 无人工暂停 |
| Trace 与三栏 UI | JSONL 文件、三栏工作台 | 结构化 Trace 时间线（可选 Langfuse/Phoenix）+ 对话/Trace/主管审批收件箱 + 端点指示器 | 三栏齐全、可直观演示 | 仅聊天框无 Trace | 无演示界面 |
| 校验、JSON 与切换 | `eval_summary.json`、`CHECKSUMS.sha256` | 哈希通过、JSON 合规；进阶完成 `.env` 切本地端点回归记录 | 哈希与 `eval_summary.json` 齐全 | JSON 字段缺漏 | 无评测记录 |

## 一票否决

- 敏感或高风险事项绕过 `interrupt()` 自动执行或未进入人工审批收件箱；
- 假装动态 Agent（代码里写死 `A → B → C` 顺序）或用假字符串冒充 `search_policy`；
- 篡改冻结任务集或未交代硅基流动模拟数据边界。
