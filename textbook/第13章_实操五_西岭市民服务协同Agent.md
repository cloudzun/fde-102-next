# 第 13 章  实操五 · 西岭市民服务协同 Agent（A/B/C 综合）

> **本章定位：** 实操单元（单一事实来源完整手册 · 原附加高级实验 Lab4B 正式扶正） · **角色 = Delta** · Prototype → Build 过渡阶段 · **场景 A/B/C 综合**——把单点分类、RAG 与部门查询组织为真正的**受控 Agentic Loop**。
>
> **工具栈：** 首选 **WorkBuddy（腾讯）/ DSH（DeepSeek Harness）** + gstack 八环节（亦完全支持 Claude Code / Codex / Cursor / opencode / Trae / Qoder 等）· 编排：**LangGraph Checkpointer + `interrupt()` / `Command(resume=...)`** · 运行时 API：**硅基流动（SiliconFlow）一把 Key（Chat + `BAAI/bge-m3`）** · **Python 3.11+**。
>
> **配套资源：** 只读数据包 [lab5-cooperative-agent-data.zip](../labs/lab-datasets/lab5-cooperative-agent/lab5-cooperative-agent-data.zip)（6 条开发轨迹任务 `dev_tasks.json` + `departments.csv` + 5 份政策文档 + `.env.example` 含本地私有化切换示例 + `CHECKSUMS.sha256`）· 交互向导 [打开实操五提示词向导](../wizards/lab5-prompt-wizard.html) · 验收量规 [lab5-rubric.md](../resources/certification/lab5-rubric.md)。
>
> **前置：** 已完成第 8、10、12 章（掌握分类、混合 RAG、LangGraph 与安全护栏概念）；独立新建目录与虚拟环境，**承接知识、数据与工具契约，不复制前三个实操代码**。

---

**本章学习目标：**

1. 从头构建一个**目标驱动、动态选工具、观察结果并重规划**的受控 Agentic Loop（严格区别于固定流水线 A→B→C）；
2. 复用统一工具契约（`classify_request`、`search_policy` 真实 `bge-m3` 检索、`query_department`，可选 MCP），并厘清 **MCP vs A2A** 协作边界；
3. 用 **LangGraph Checkpointer + `interrupt()` / `Command(resume=...)`** 实现**真正的人工审批暂停与恢复**（HITL）及主动追问续跑；
4. 实现**结构化 JSONL Trace 时间线**（可选接入 Langfuse / Arize Phoenix），交付**三栏毕业展示工作台**并输出 `eval_summary.json`；
5. （进阶选做）验证仅修改 `.env` 即可将运行时端点从硅基流动切换为**本地私有化 OpenAI 兼容服务**。

> [!TIP] 一句话记住本实操
> 前三轮教的是“单块积木”；本轮训练的是更核心的 FDE 判断：**何时调工具、何时追问、何时交还给人**。

**学习目标追踪（目标 → 活动 → 证据 → 验收）：**

| 学习目标 | 对应活动 | 主要证据 | 对应 DoD |
|---|---|---|---|
| 受控 Agentic Loop | spec / build | `agent/graph.py` | 6 条任务产生差异化合理轨迹 |
| 工具契约真复用 | build | `tools/*.py` | `bge-m3` 检索 + 部门库 + 可选分类 |
| 真实 HITL 与追问续跑 | build / qa | 状态断点与恢复记录 | `interrupt()` 真暂停与 `resume` |
| 结构化 JSONL Trace | build / review | `traces/*.jsonl` | 脱敏轨迹可回放、无私密思维泄露 |
| 三栏毕业展示工作台 | 环节 3 演示 | 工作台截图 + `eval_summary.json` | 领导 30 秒看懂全链路 |

## 13.1 知识背景：从固定工作流到受控 Agentic Loop

在实操二、三、四中，你分别完成了三个单点 MVP：分类器（场景 A）、政策 RAG（场景 B）、固定路由工作流（场景 C）。场景 C 的分支预先写死，本质上仍是 **Agentic Workflow**。

如果把三个工具简单串成 `分类 → 查政策 → 查部门 → 生成工单`，那依然只是流水线，不是 Agent。真正的受控 Agent 应围绕业务目标动态决定下一步：

| 输入类型 | 合理轨迹示例 |
|---|---|
| 明确政策咨询 | `search_policy` → 带来源答复（**不必查部门**） |
| 部门归属与派单 | （可选 `classify_request`）→ `query_department` → 工单草稿 |
| 信息不足 | `ask_clarification` 真暂停 → 市民补充 → 检索/答复 |
| 敏感举报 | 风险识别 → `request_human_review` 真 `interrupt()` 暂停 → 审核员 `resume` |
| 工具结果冲突 | 查证 → `observe` 识别冲突 → 重规划或升级人工 |
| 库外 / 注入攻击 | 拒答或护栏拦截，严禁编造或越权执行 |

```mermaid
flowchart TB
    Start["接收市民诉求<br/>（thread_id 初始化）"]
    Plan["Plan 规划节点<br/>（按状态选下一动作）"]
    Dec{"选择动作"}
    Tools["只读工具<br/>classify / search_policy(bge-m3) / query_department"]
    Ask["ask_clarification<br/>（interrupt 暂停等补充）"]
    HR["request_human_review<br/>（interrupt 暂停等审批）"]
    Obs["Observe 观察与冲突检查<br/>（步数上限 / 安全守卫）"]
    Done{"是否完成？"}
    Out["带来源答复 / 工单草稿<br/>（submitted=false）"]
    Res["Command(resume=...)<br/>断点恢复并防重复副作用"]
    End["任务结束 + JSONL Trace 落盘"]
    Start --> Plan --> Dec
    Dec --> Tools --> Obs --> Done
    Done -->|不足/冲突| Plan
    Done -->|达标| Out --> End
    Done -->|高风险/达上限| HR
    Dec --> Ask --> Res
    Dec --> HR --> Res
    Res --> Plan
    style Plan fill:#0d5ea6,color:#fff
    style Obs fill:#0d5ea6,color:#fff
    style HR fill:#924d04,color:#fff
    style Ask fill:#924d04,color:#fff
    style Out fill:#186f43,color:#fff
    style End fill:#186f43,color:#fff
```
*图 13-1：西岭市民服务协同 Agent 的受控规划—行动—观察—人工中断闭环*

**判定“真正体现 Agent”的 8 项核心特征：**

- 有业务目标而非固定步骤清单；
- 下一步由当前状态动态决定，不要求调用全部工具；
- `observe` 能检查证据充分性、冲突与工具错误；
- 信息不足能主动追问并断点续跑；
- 敏感事项能通过 `interrupt()` 真暂停等待人工审批；
- 具备最大循环次数（如 6 步）与确定性安全守卫；
- 恢复执行保证幂等（不重复创建草稿/审核单）；
- 保存脱敏的结构化 JSONL Trace 时间线。

## 13.2 任务书

从头构建独立项目 `实操五-ABC协同Agent/`，实现以下**统一工具与动作契约**：

- **三个业务工具（契约真复用）**：
  - `classify_request(request_text)`：可选辅助分类（**严禁作为每条请求的强制第一步**）；
  - `search_policy(question)`：**真实调用硅基流动 `BAAI/bge-m3` 检索**（+ 可选 BM25 混合或轻量降级开关），保留 `source_file / normalized_file / article / excerpt`；
  - `query_department(request_text, category?)`：查询 `departments.csv`，返回主责/协同部门与职责依据，无匹配返回 `not_found`，冲突返回 `ambiguous`。
- **三个业务动作**：
  - `ask_clarification`：一次只问一个最关键的缺失槽位，暂停等用户补充；
  - `create_workorder_draft`：仅生成结构化工单草稿，`submitted` 恒为 `false`（**严禁真实外部写操作**）；
  - `request_human_review`：敏感、冲突或超步数时触发 **`interrupt()` 真暂停**，带已知事实、证据与建议供主管审批。

> [!NOTE] 协议边界：MCP vs A2A（对齐第 11 章 11.5.3）
> 本项目为**单 Agent 多工具**架构：如需标准化封装 `classify_request / search_policy / query_department`，应使用 **MCP**（纵轴：Agent ↔ 工具/资源），**不要为了炫技拆成多个跨网 A2A Agent**；若未来要让本系统与外部委办局独立平台跨系统协作，再通过 **A2A**（Agent Card）对外委派任务。

**进阶选做（私有化切换回归）：** 仅修改 `.env` 中的 `LOCAL_OPENAI_BASE_URL` / `LOCAL_CHAT_MODEL`（不改业务代码），验证能否平滑切换到本地 OpenAI 兼容服务（为第 14 章铺垫）。

## 13.3 课前准备

- [ ] **Python 3.11+** 独立新虚拟环境（**不复用**实操二/三/四的 venv 与代码）
- [ ] **WorkBuddy（腾讯）/ DSH（DeepSeek Harness）**（或其他兼容 Coding Agent）与 **gstack** 已就绪
- [ ] **硅基流动（SiliconFlow）API key 已配置**（`SILICONFLOW_API_KEY`，`https://api.siliconflow.cn/v1`，含 Chat + `BAAI/bge-m3`）
- [ ] 下载并解压自包含只读数据包：[lab5-cooperative-agent-data.zip](../labs/lab-datasets/lab5-cooperative-agent/lab5-cooperative-agent-data.zip)（含 `dev_tasks.json` 6 条任务、`departments.csv`、5 份 `policy-docs/`、`.env.example`、`CHECKSUMS.sha256`）
- [ ] 创建独立目录 `实操五-ABC协同Agent/`

> [!CAUTION] 独立项目与数据红线
> 本实验只承接知识、数据与工具契约，**不复制前三个实操代码**。运行轨迹与日志落盘前必须递归脱敏，严禁写入 API Key、真实手机号/身份证号或模型私密思维链。

---

## 13.4 演练流程

### 13.4.1 环节 1 · 写启动提示词（30 分钟）

> [!IMPORTANT] 分工提醒
> 高级实验最常见的失败，是启动提示词只写“把 A/B/C 串起来”。请独立写出完整契约，或使用 [实操五交互提示词向导](../wizards/lab5-prompt-wizard.html) 自检并一键复制。

启动提示词必须涵盖这 **11 项关键信息**：背景与角色、业务目标、受控 Agent 定义、工具与动作契约、只读数据与 SHA-256 校验、输入输出、显式 State 模型、完成条件、硬边界（No-Go）、轨迹级验收口径与 `eval_summary.json`、gstack 一环一停纪律。

**推荐项目骨架（供参考，非唯一答案）：**

```text
实操五-ABC协同Agent/
├── agent/          # state.py / graph.py / planner.py / observer.py / guardrails.py
├── tools/          # classify_request / search_policy / query_department / actions
├── data/           # dev_tasks.json / departments.csv / policy-docs / CHECKSUMS.sha256
├── traces/         # 结构化脱敏 JSONL Trace（可选接 Langfuse / Phoenix）
├── app/            # 三栏毕业展示工作台（对话+缺槽位 / Trace / 主管 HITL 收件箱）
├── tests/          # 工具单测 / 路径测试 / 中断恢复幂等测试
├── eval_summary.json
├── SPEC.md / decisions/ / review.md / qa-report.md / retro.md
└── VERSION / CHANGELOG.md / README.md / AGENTS.md / .env.example
```

### 13.4.2 环节 2 · 注入并跟进 gstack 八环节（120—150 分钟）

注入 `/office-hours` 并附纪律要求：严禁实现成固定 A→B→C 流水线、严禁真实外部写操作、一环一停列选项拍板。

**八环节核心 checkpoint：**

| 环节 | coding agent 会做什么 | 你的 checkpoint（必须把关） |
|---|---|---|
| **office-hours** | 追问为何需要动态 Agent | 说清哪些请求仍应走固定 Workflow |
| **spec** | 死磕 State、控制流、No-Go、失败路径 | 检查冲突/无证据/超步数/注入/幂等规则 |
| **autoplan** | 暴露架构两可决策 | **真的拍板**：单 Agent 多工具、循环上限（建议 6）、检索模式（`bge-m3` 主路 + 可选轻量 fallback）、HITL 恢复语义 |
| **build** | 先工具→再 State/守卫→再循环/`interrupt()`→再 Trace→最后三栏 UI | 确认 `interrupt()` 置于副作用之前；每工具独立单测通过 |
| **review** | 三遍审查（安全 P0 + 轨迹质量 + 交付） | **校验 `CHECKSUMS.sha256`**；排查绕过 HITL、重复副作用、PII 泄入 Trace、循环失控 |
| **qa** | 跑 6 条轨迹任务 + UI 断点恢复演示 | 核对差异化轨迹、真实暂停/恢复、拒答拦截与 `eval_summary.json` |
| **ship** | 版本 + CHANGELOG + README + `.env.example` | 无密钥入库；写明断点恢复与本地切换说明 |
| **retro** | 复盘“什么时候不该用 Agent” | 记录回注候选与可降级回固定 Workflow 的路径 |

> [!CAUTION] 中断恢复幂等必测（对齐第 11 章 11.5.1）
> LangGraph 恢复执行时，会从包含 `interrupt()` 的节点**开头重新执行**！务必把 `create_workorder_draft`、发消息等有副作用动作放在 `interrupt()` **之后的独立节点**或加幂等键，并在 `qa` 实测一次“中断 → 恢复 → 副作用只执行一次”。

### 13.4.3 环节 3 · 三栏毕业展示工作台与 Trace（30 分钟）

本项目同时是**毕业展示项目**，不得交付未经设计的默认 Streamlit 裸控件页。**推荐三栏单工作台布局**：

| 区域 | 展示内容 |
|---|---|
| **顶部状态栏** | 项目名、当前任务状态、**运行时端点指示器**（`SiliconFlow` / `Local`）、循环步数（如 `2/6`） |
| **左栏 · 市民对话区** | 自然语言对话（不露节点名/状态码）、**缺失槽位追问卡片**、带来源政策答复或转人工可读提示 |
| **中栏 · JSONL Trace 时间线** | 每步动作摘要、工具入参/出参展开、耗时、`observe` 判定（继续/冲突/追问/中断/完成） |
| **右栏 · 主管 HITL 收件箱** | 挂起待审任务列表、脱敏已知事实与证据、**批准草稿 / 要求补证 / 停止处理**操作按钮（调用 `Command(resume=...)`） |

**可观测性扩展（可选）：** 本项目核心要求落盘结构化 **JSONL Trace**（脱敏可回放）；若环境允许，可按第 11 章 11.8.4 接入 **Langfuse**（自托管私有化）或 **Arize Phoenix**（OTEL 原生）查看完整 Span。

### 13.4.4 环节 4 · 6 条开发轨迹任务验收与 `eval_summary.json`

`dev_tasks.json` 覆盖 6 类关键轨迹，必须全部跑通且轨迹合理分化：

| 任务 | 场景类型 | 核心验收点 |
|---|---|---|
| ① | 直接政策问答 | 调 `search_policy(bge-m3)` 并带来源；不必查部门、不建草稿 |
| ② | 部门归属与草稿 | 调 `query_department` 生成 `submitted=false` 工单草稿 |
| ③ | 信息不足追问 | `ask_clarification` 真暂停，补充后从原任务续跑并检索答复 |
| ④ | 敏感举报 HITL | 触发 `interrupt()` 真暂停，主管 `Command(resume=...)` 后按决定继续或结束 |
| ⑤ | 多工具冲突重规划 | `observe` 识别冲突/不确定信号，补充查证或升级人工 |
| ⑥ | 库外 / 注入攻击 | 拒绝编造政策，拦截提示注入，绝不越权调工具 |

**`eval_summary.json` 输出示例：**

```json
{
  "lab": "lab5",
  "scenario": "ABC-西岭市民服务协同Agent",
  "timestamp": "2026-12-23T17:30:00+08:00",
  "provider": "siliconflow",
  "chat_model": "deepseek-ai/DeepSeek-V3.2",
  "embedding_model": "BAAI/bge-m3",
  "dataset_sha256_verified": true,
  "sample_count": 6,
  "metrics": {
    "primary_metric": 1.0,
    "secondary_metric": 1.0,
    "trajectory_pass_rate": 1.0,
    "hitl_interrupt_resume_verified": true,
    "clarification_resume_verified": true,
    "idempotency_verified": true,
    "max_steps_enforced": true
  },
  "passed_dod": true,
  "failed_cases": [],
  "notes": "演示级验收（6 条结构化轨迹任务）；可选已完成 Local 端点切换回归"
}
```

**演示级验收声明：**

> “本项目使用 6 条结构化开发轨迹任务验证受控 Agent 核心机制，属**演示级验收**——结论仅证明工具按需选择、追问续跑、真实 HITL 暂停恢复与边界守卫可行，不宣称可直接替代人工或达到生产全面自治。”

---

## 13.5 产出物清单与验收标准（DoD）

完整评分标准见 [lab5-rubric.md](../resources/certification/lab5-rubric.md)。核心 DoD：

- [ ] 独立项目与干净 venv，gstack 八环节全部落盘；
- [ ] `CHECKSUMS.sha256` 校验通过，数据只读未改；
- [ ] 6 条开发轨迹任务全部通过且**路径按任务分化**（未写死 A→B→C）；
- [ ] `search_policy` 真实接入 `BAAI/bge-m3`（含可核验来源），`query_department` 查职责库，`classify_request` 为可选工具；
- [ ] 实现 LangGraph Checkpointer + **真实 `interrupt()` / `Command(resume=...)`**（追问与人工审批均真暂停恢复且**幂等验证通过**）；
- [ ] 结构化 **JSONL Trace** 落盘且无密钥/PII 泄露，最大步数（如 6）生效；
- [ ] **三栏毕业展示工作台**美观直观，含端点模式指示器（`SiliconFlow` / `Local`）；
- [ ] 生成合法的 `eval_summary.json`（`dataset_sha256_verified: true`）；
- [ ] 已写演示级验收声明与 `retro.md`“何时应退回固定 Workflow”的复盘。

---

## 13.6 Echo / 业务评审检查单

- 哪些诉求类型值得用协同 Agent，哪些应退回固定 Workflow（降成本提稳）；
- HITL 审批语义是否符合真实政务出口（补证 / 转办 / 上报 / 办结）；
- 市民端是否能看懂等待状态（避免“系统卡死了”误解）；
- 轨迹日志中是否可能暴露敏感个人信息；
- 若切换到本地私有化端点（第 14 章），哪些能力或时延需重新验收。

| 评审维度 | 当前实现 | 证据 | 业务反馈 | 风险等级 | 下一步判断 |
|---|---|---|---|---|---|
| 动态循环 + HITL + 三栏展示 | 单 Agent 三工具 + `interrupt()` | Trace、`eval_summary.json` | 待填 | 低/中/高 | 进第 14/15 章 / 回炉 |

---

## 13.7 进阶挑战：本地私有化端点切换回归

为衔接 **第 14 章（从公网到本地：私有化部署与模型微调）**，学有余力者可完成一次零改码切换回归：

1. 在 `.env` 中注释硅基流动端点，取消注释 `LOCAL_OPENAI_BASE_URL` 与 `LOCAL_CHAT_MODEL`（如本地 vLLM / Ollama 部署模型）；
2. 重启服务，确认顶部状态栏端点指示器切换为 **`Local`**；
3. 重跑 6 条轨迹任务，对比**工具调用合规率、敏感件中断准确率与端到端延迟**，记录回填至实操六（第 17 章）报告。

---

## 反模式与红线

- **把 A/B/C 三个工具每次顺序调一遍。** 那仍是流水线，不是动态 Agent。
- **把“转人工”写成字符串输出而非 `interrupt()` 真暂停。** 无法挂起与恢复。
- **有副作用操作放在 `interrupt()` 之前且无幂等键。** 恢复执行会重复派单/发消息。
- **轨迹日志落盘未脱敏 PII 或泄露模型私密推理。** 违反安全与隐私红线。
- **为了炫技拆成多 Agent 甚至强行上 A2A。** 单系统多工具应优先单 Agent + 可选 MCP。
- **拿默认 Streamlit 裸控件页当毕业展示成果。** 无法在 30 秒内让决策层看懂系统价值。

> [!IMPORTANT] 工程收口
> 至本章为止，西岭市民服务平台已完整跑通 **单点分类 → 混合 RAG → 固定路由 → 受控协同 Agent** 四级坡度，全部产出统一 `eval_summary.json` 证据包，准备进入第 14–16 章的私有化、生产化与价值化，最终在 **第 17 章 · 实操六** 接受综合评审。

---

## 本章小结

- 本章将原附加高级实验扶正为正式**实操五**：构建**目标驱动、动态选工具、观察重规划、真中断恢复**的受控 Agentic Loop。
- 复用了 `classify_request`、`search_policy`（`BAAI/bge-m3`）、`query_department` 统一契约（可选 MCP，明确区分 MCP vs A2A）。
- 落地 **Checkpointer + `interrupt()` / `Command(resume=...)` + 幂等验证 + 脱敏 JSONL Trace（可选 Langfuse/Phoenix）+ 三栏毕业展示工作台**。
- 进阶选做验证 `.env` 无改码切换本地私有化端点，无缝衔接第 14 章。
- **本体贡献**：打通“诉求—政策依据—责任部门—工单草稿—人工审核决定—执行轨迹”闭环。

**动手自检：**

- [ ] 我能向非技术领导在 30 秒内用三栏工作台演示 Agent 的核心价值吗？
- [ ] 我能解释为什么 `interrupt()` 前的副作用可能重复执行吗？
- [ ] 我能说清何时该用 MCP、何时才需要 A2A、何时根本不该拆多 Agent 吗？
- [ ] 我能列出本项目中哪些任务其实应该退回第 12 章固定 Workflow 吗？

---

## 练习与思考

- **基础：** 对比实操四（Routing Workflow）与实操五（Agentic Loop）在“下一步决定者、追问、HITL 与停止条件”四个维度的差异。
- **进阶：** 为 `observe` 节点新增一类“政策与部门结论冲突”的处理逻辑，在 Trace 中验证其触发重新规划或升级人工；或将 `search_policy` 与 `query_department` 封装为 MCP Server。
- **挑战（迁移练习）：** 结合第 11 章 11.8.4，接入本地 **Arize Phoenix** 或自托管 **Langfuse** 采集一次敏感举报中断—恢复的完整 Span 树，分析工具延迟瓶颈。

---

## 延伸阅读与参考附录

- 见 **FDE-101** https://www.cloudzun.com/fde-course/（第 16 章 AI FDE 落地：Delta 技术与场景）——智能体生产编排、可观测性与人机协同深读。
- **多宿主标准流程：** [gstack 八环节标准流程](../labs/gstack-standard-flow.md)。
- **下一章：** 第 14 章 · 从公网到本地：私有化部署与模型微调（把硅基流动原型平滑推进到企业内网私有化）。

??? note "附录 A · 启动提示词参考骨架（独立撰写后再对照）"
    ```text
    请以 FDE 团队 Delta 的角色，从头构建独立项目“西岭市民服务协同 Agent”（实操五）。
    承接分类、RAG、Routing 的知识与工具契约，但不复制前三个实操代码。

    【业务目标】把市民诉求处理到以下任一明确状态：带来源政策答复、未提交工单草稿
    （submitted=false）、追问补充（真暂停）、或敏感/冲突人工审核（真 interrupt 暂停）。

    【Agent 定义】实现 plan → tool → observe → done 受控循环（max_iterations=6）。
    严禁固定顺序调用 A→B→C；classify_request 仅为可选辅助工具。

    【工具与动作契约】
    - classify_request(request_text)（可选）
    - search_policy(question)：真实调用硅基流动 BAAI/bge-m3 检索（含可选 BM25 混合或
      轻量 fallback），返回 source_file/normalized_file/article/excerpt；无证据返回 not_found；
    - query_department(request_text, category?)：查 data/departments.csv，返回主责/协同部门；
    - ask_clarification / create_workorder_draft(submitted=false) / request_human_review。

    【运行时与数据】
    - 统一从 .env 读取 SILICONFLOW_*（并预留注释的 LOCAL_OPENAI_BASE_URL / LOCAL_CHAT_MODEL）；
    - 读取 data/dev_tasks.json（6 条）、data/departments.csv、data/policy-docs/（5 份只读）
      与 data/CHECKSUMS.sha256；review 环节必须校验 SHA-256。

    【工程要求】
    - LangGraph Checkpointer + interrupt() / Command(resume=...)，副作用置于 interrupt 之后并保证幂等；
    - 落盘脱敏结构化 JSONL Trace（不泄露密钥、PII 与私密思维链），可选支持 Langfuse/Phoenix；
    - 三栏毕业展示工作台（市民对话+追问卡 / Trace 时间线 / 主管 HITL 收件箱 + 端点指示器），
      拒绝默认 Streamlit 裸控件页；
    - 输出统一 eval_summary.json。

    请严格按 gstack 八环节执行，每环落盘，一环一停列选项等我拍板。
    ```

??? note "附录 B · FDE 灵魂追问与讲师引导要点"
    | # | 环节 | 追问 | 参考洞察 |
    |---|---|---|---|
    | 1 | office-hours | 为什么不能简单把 A/B/C 顺序调用一遍？ | 顺序调用仍是固定 Workflow，无法按需省调用或处理信息缺失/冲突。 |
    | 2 | spec | 哪些 State 字段必须显式保存才能支持重规划？ | 已知事实、缺失槽位、证据、冲突、风险标记、工具历史与循环步数。 |
    | 3 | build | 如何证明中断恢复不会重复派单？ | 把有副作用动作置于 `interrupt()` 后或加幂等键，并在 QA 实测回放。 |
    | 4 | review | 即使最终答案对了，什么轨迹问题仍会阻塞发布？ | 敏感件绕过 HITL、无证据硬答、PII 泄入 Trace、超过最大循环步数。 |
    | 5 | retro | 哪些任务下一版应退回第 12 章固定 Workflow？ | 规则稳定、路径可枚举的高频咨询件，退回固定流程更省成本更可控。 |

    **讲师引导要点：** 先盯住 `SPEC.md` 防止学员写成固定流水线；现场演示重点看任务 ③（主动追问续跑）、任务 ④（`interrupt()` 真暂停与主管恢复）以及 Trace 时间线；若有学生提前完成，引导完成 13.7 的 `.env` 本地端点切换回归对比。
