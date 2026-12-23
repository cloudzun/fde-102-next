# 核心术语与缩写索引（学员用）

> **用途：** 快速查术语的“一次解释 + 首次出现章节”，服务《FDE-102》17 章 / 六实操主线学习。

## 核心术语

| 术语 | 一句话解释 | 对应章节 |
| :--- | :--- | :--- |
| FDE | Forward Deployed Engineer，前沿部署工程师；岗位 / 团队 / 方法论三层含义 | 第 1 章 1.1 |
| 三重角色 | 全栈工程师 × 业务顾问 × 产品经理 | 第 1 章 1.3 |
| Echo | 业务策略师（Deployment Strategist），主责判断——需求、价值、采用、业务边界 | 第 4 章 4.1 |
| Delta | 技术执行工程师（FDSE 对标），主责施工——实现、验证、生产化、工程边界 | 第 4 章 4.1 |
| Engineering | 基础设施工程师（保阵地）：安全合规、网络、部署运维 | 第 3 章 3.2 |
| 卖人力 → 卖能力 | 全书主线：对外卖价值、对内沉淀能力中台 | 第 1 章 1.5 |
| 能力回注 | 识别 → 抽象 → 集成 → 验证四步法（含内容 / 工具 / 机制 / 语义四层） | 第 3 章 3.6、第 16 章 16.4 |
| 四阶段与 Stage Gate | Discovery → Prototype → Build → Scale 及阶段通过闸门 | 第 3 章 3.3 |
| 解决方案框架 | Echo 交给 Delta 的施工任务书（八字段 + 六类出域分级） | 第 5 章 5.8、第 6 章 |
| DSH | DeepSeek Harness，MIT 开源 Agent Harness（`npx @deepseek-ai/dsh web`，`Agent = Model + Harness`） | 第 7 章 |
| WorkBuddy | 腾讯全场景职场 AI Agent“数字同事”，支持办公与编程双模式及并行任务 | 第 7 章 |
| 硅基流动（SiliconFlow） | 课程统一运行时 API 平台（Chat + `BAAI/bge-m3` Embedding + 可选 Rerank） | 第 7 章、`resources/environment/` |
| `eval_summary.json` | 实操二至五统一机器可读评测产出契约（供实操六工作台一键导入） | 第 8/10/12/13/17 章 |
| `CHECKSUMS.sha256` | 零代码冻结实验数据包完整性校验文件（防止篡改测试集） | `labs/lab-datasets/` |
| 1M 上下文 vs RAG | 长上下文不能替代权限隔离、成本控制、可溯源引用与增量更新 | 第 9 章 9.1.5 |
| 双指标验收 | 答案准确率 + 来源可追溯率（含 4 条 `must_refuse` 库外拒答） | 第 9 章 9.9、第 10 章 |
| 三层护栏 | 规则黑名单 + Prompt 注入过滤 + LLM 路由 + 输出校验 | 第 12 章 |
| MCP vs A2A | MCP 管工具与资源接入；A2A / Subagent 管 Agent 间委派与协作 | 第 11 章 11.5.3 |
| Agent 可观测性 | Trace 与 Eval（结构化 JSONL 时间线，可选 Langfuse / Arize Phoenix） | 第 11 章 11.8.4、第 13 章 |
| 受控协同 Agent | 真复用工具契约、动态选工具、主动追问、`interrupt()` 真暂停（实操五） | 第 13 章 |
| 能力档位选型 | 轻量高速 Flash 档 / 均衡主力档 / 深度推理旗舰档 / 本地开源档 | 第 14 章 14.5 |
| 数据出域六类口径 | 出本地设备 / 出内网 / 上公有云 / 给第三方 / 跨境 / 出批准安全域 | 第 14 章 14.2 |
| FDE 生产准入 Gate | 八项上线准入条件（数据接入 / 集成 / 权限 / 兜底 / 追溯 / 回退 / 接管 / 回注） | 第 15 章 15.5 |
| 价值证据链与五口径 | 痛点→基线→能力→指标→变化→价值；年度价值 / 净收益 / TCO / ROI / 回收期 | 第 16 章 16.2 |
| 下一阶段决策 | Go / Conditional Go / Continue Pilot / No-Go | 第 17 章 17.4.3 |

## 常用缩写

| 缩写 | 全称 | 说明 |
| :--- | :--- | :--- |
| FDE | Forward Deployed Engineer | 前沿部署工程师 |
| LLM | Large Language Model | 大语言模型 |
| RAG | Retrieval-Augmented Generation | 检索增强生成 |
| HITL | Human-in-the-Loop | 人机回环 / 人工兜底 |
| MCP | Model Context Protocol | 模型上下文协议（工具与资源） |
| A2A | Agent2Agent Protocol | Agent 间协作与委派协议 |
| OTEL | OpenTelemetry | 可观测性追踪与指标标准 |
| TCO / ROI | Total Cost of Ownership / Return on Investment | 总拥有成本 / 投资回报率 |
| DoD | Definition of Done | 完成定义 / 验收标准 |
| gstack | Garry Tan stack 工作流 | 八环节 AI 协作施工纪律（一环一停） |
