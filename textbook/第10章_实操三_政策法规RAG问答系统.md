# 第 10 章  实操三 · 政策法规 RAG 问答系统（场景 B）

> **本章定位：** 实操单元（单一事实来源完整手册） · **角色 = Delta** · Prototype 阶段 · **场景 B**——Delta 侧第二个施工实操（坡度第二级：解析 + 混合检索 + 可追溯生成）。
>
> **工具栈：** 首选 **WorkBuddy（腾讯）/ DSH（DeepSeek Harness）** + gstack 八环节（亦完全支持 Claude Code / Codex / Cursor / opencode / Trae / Qoder 等）· 运行时 API：**硅基流动（SiliconFlow）一把 Key（Chat + `BAAI/bge-m3`，可选 `BAAI/bge-reranker-v2-m3`）** · **Python 3.11+**。
>
> **配套资源：** 只读数据包 [lab3-policy-rag-data.zip](../labs/lab-datasets/lab3-policy-rag/lab3-policy-rag-data.zip)（5 份混合格式政策文件 + 20 条 QA 含 4 条必拒答库外题 + `.env.example` + `CHECKSUMS.sha256`）· 交互向导 [打开实操三提示词向导](../wizards/lab3-prompt-wizard.html) · 验收量规 [lab3-rubric.md](../resources/certification/lab3-rubric.md)。
>
> **前置：** 场景 B 方案框架；第 9 章 RAG 链路与选型；第 8 章产出的 `AGENTS.md` 与 `retro.md`。

---

**本章学习目标：**

1. 在 `office-hours` 明确回答“**1M 长上下文时代为什么还做 RAG**”（对齐第 9 章 9.1.5）；
2. 用 **Docling / MinerU**（或可靠解析器）解析 5 份混合格式政策文件并**保留条款号**；
3. 实现 **BM25（配 `jieba`）+ `BAAI/bge-m3` 向量混合检索**（可选 `bge-reranker-v2-m3`），并在建索引后做 **3 条查询抽查**（防 Chroma 默认英文模型召回失效）；
4. 交付**双栏可追溯问答 UI**（可点击 `[1][2]` 引用高亮源条款 + 检索分数/拒答提示条）与统一 `eval_summary.json`。

**学习目标追踪（目标 → 活动 → 证据 → 验收）：**

| 学习目标 | 对应活动 | 主要证据 | 对应 DoD |
|---|---|---|---|
| 论证“1M 上下文为何仍需 RAG” | `office-hours` | `01-office-hours.md` | 覆盖权限/成本/溯源/增量/幻觉 |
| 混合格式解析 + 混合检索 | build + 抽查 | 解析脚本、检索抽查记录 | 5 份读全、3 条抽查命中目标条款 |
| 双指标 + 库外拒答验收 | qa | `qa-report.md`、`eval_summary.json` | 答案 ≥80%、溯源 ≥90%、4/4 拒答 |
| 双栏可点击引用 UI | 环节 3 演示 | 界面截图 | 点击 `[1][2]` 高亮对应政策原文 |
| 沉淀工具契约与交接 | 环节 4 复盘 | `retro.md`、`AGENTS.md` | `search_policy` 来源 metadata 齐备 |

## 10.1 知识背景

本实操在四层级金字塔中落在**第 2 层——RAG（检索增强生成）**，把第 9 章的核心链路变成可验收系统。

- **为什么用 RAG**：政策文件会持续更新，答案必须带“哪份文件第几条”，答错平台要负责——RAG 更新只需重建索引，天生带来源 metadata。
- **硅基流动统一底座**：本实操**一把 `SILICONFLOW_API_KEY` 同时搞定 Chat 与 `BAAI/bge-m3` Embedding**（可选开启 `BAAI/bge-reranker-v2-m3` 重排），免去多平台注册与本地下载 2GB 模型。教学数据为虚构脱敏模拟数据（第 14 章 14.2 六类口径）；真实客户数据未获批准不得出域。
- **能力积木定位**：在 **实操五（第 13 章，协同 Agent）** 中，本能力会被封装为 `search_policy` 工具——每个证据统一携带 `source_file`、`normalized_file`、`article`、`excerpt` 四个来源字段，守住“**无证据不回答**”底线。

## 10.2 任务书

打开《解决方案框架》的场景 B：“让市民问政策，系统直接给答案，还得告诉他是哪份文件、哪条规定的，免得坐席背锅。”

- **核心升级项（缺一不可）**：
    1. **混合检索与重排选型**：Chroma + `BAAI/bge-m3` 稠密向量检索 **融合 BM25 + `jieba` 关键词检索**（RRF 融合），可选叠加 `BAAI/bge-reranker-v2-m3` 重排对比；
    2. **20 条冻结评测集（含 4 条库外必拒答）**：覆盖单条款、跨文档/条件型与库外问题；
    3. **双栏可追溯 UI**：左栏对话与回答（含 `[1][2]` 可点击角标），右栏自动高亮对应政策文件与条款原文，顶部/底部展示**检索相似度分数与拒答状态条**（拒绝默认裸控件页）；
    4. **标准评测摘要**：产出统一 schema 的 `eval_summary.json` 供 **实操六（第 17 章）** 导入。
- **验收口径**：答案准确率 **≥80%**，来源可追溯率 **≥90%**，**4 条库外题拒答率 = 100%**（绝不编造政策）。

## 10.3 课前准备

- [ ] **Python 3.11+** 环境就绪（自检见 [environment-check.md](../resources/environment/environment-check.md)）
- [ ] **WorkBuddy（腾讯）/ DSH（DeepSeek Harness）**（或其他兼容 Coding Agent）与 **gstack** 已就绪
- [ ] **硅基流动（SiliconFlow）API key 已配置**（确认同时开通 Chat 与 `BAAI/bge-m3` Embedding）
- [ ] 下载并解压只读数据包：[lab3-policy-rag-data.zip](../labs/lab-datasets/lab3-policy-rag/lab3-policy-rag-data.zip)（含 `policy-docs/` 5 份混合格式文档、`qa_eval_set.csv` 20 条评测题、`.env.example`、`CHECKSUMS.sha256`）
- [ ] 已查看实操二的 `AGENTS.md` 与 `retro.md`，创建独立目录 `实操三-政策问答/`

**政策文档清单（`policy-docs/`）：**

| 文件 | 格式 | 领域 |
|---|---|---|
| `社保参保政策.md` | Markdown | 参保范围、外地户口参保、转移接续 |
| `医保报销政策.md` | Markdown | 住院、门诊、异地就医、报销办理 |
| `保障性住房政策.md` | Markdown | 申请条件、租金补贴、审核轮候、退出 |
| `户籍迁移政策.docx` | **Word** | 落户条件、办理时限、材料、随迁 |
| `就业创业补贴政策.pdf` | **PDF** | 失业金、创业担保贷款、社保与培训补贴 |

> [!CAUTION] 中文 Embedding 硬坑：严禁使用 Chroma 默认英文模型
> 实测验证：若未显式传入 `BAAI/bge-m3` Embedding 函数，Chroma 会静默回退到默认的英文 `all-MiniLM-L6-v2` 模型，导致**中文政策条款语义召回严重失效**（无关条款排进 top-3）。建库前务必显式绑定硅基流动 `BAAI/bge-m3`，并实测返回 `1024` 维向量！

---

## 10.4 演练流程

### 10.4.1 环节 1 · 写启动提示词（20 分钟）

> [!IMPORTANT] 分工提醒
> 启动提示词由你（Delta）独立完成；可使用 [实操三交互提示词向导](../wizards/lab3-prompt-wizard.html) 自检并一键复制完整 `/office-hours` 驱动指令。

**7 项信息块要点：**

| # | 信息块 | 本场景内容 |
|---|---|---|
| 1 | 背景与角色 | FDE Delta，施工场景 B：政务政策 RAG 问答系统 |
| 2 | 要做什么 | 混合格式解析 + 混合检索 + 带可点击 `[1][2]` 引用双栏问答 UI |
| 3 | 输入输出 | 输入政策问题；输出回答、可核验引用（文件+条款号+原文）与拒答标记 |
| 4 | 技术选型 | RAG（不用微调/纯关键词）；硅基流动一把 Key（Chat + `BAAI/bge-m3`，可选 Rerank）+ Chroma + BM25（`jieba`） |
| 5 | 数据现状 | `data/policy-docs/`（5 份混合格式）+ `data/qa_eval_set.csv`（20 条，含 4 条 `must_refuse=true`）+ `CHECKSUMS.sha256` |
| 6 | 验收口径 | 答案准确率 ≥80%、来源可追溯率 ≥90%、库外拒答 4/4（100%）、输出 `eval_summary.json` |
| 7 | 约束与边界 | 绝不编造政策；不改动原始政策或评测集；密钥走 `.env`；政策更新支持重建索引 |

> [!CAUTION] 拆细问题与必答“1M 上下文”
> - **宽问题别糊弄**：同一问句覆盖多个条款（如“外地户口能交社保吗”）容易引发歧义，应锚定稳定就业 vs 灵活就业等具体条件（`qa_eval_set.csv` 已拆细标注）。
> - **`office-hours` 必答题**：你必须在启动讨论中说清“**1M 长上下文时代为什么本项目仍选 RAG**”（权限隔离、Token 成本与延迟、条款级审计、增量更新、注意力稀释）。

### 10.4.2 环节 2 · 注入并跟进 gstack 八环节（75 分钟）

把启动提示词注入 `/office-hours` 并附五条流程纪律（不跳步、每环落盘、一环一停、拍板列选项、从 `office-hours` 开始）。

```mermaid
flowchart TB
    D["5 份政策文档<br/>（md / docx / pdf）"]
    P["Docling / MinerU 解析<br/>保留条款号 + normalized"]
    C["按“条”切块<br/>过滤程序性条款"]
    I["双路索引<br/>Chroma(bge-m3) + BM25(jieba)"]
    CHK["建索引后 3 条查询抽查<br/>核对目标条款排名"]
    Q["用户提问"]
    H["混合检索（RRF）<br/>可选 bge-reranker-v2-m3"]
    G["生成 + [1][2] 引用<br/>无证据硬拒答"]
    D --> P --> C --> I --> CHK
    Q --> H --> G
    I -.底库.-> H
    style I fill:#0d5ea6,color:#fff
    style CHK fill:#924d04,color:#fff
    style G fill:#186f43,color:#fff
```
*图 10-1：实操三混合检索 RAG 施工与抽查主链路*

**跟进八环节的 checkpoint：**

| 环节 | coding agent 会做什么 | 你的 checkpoint（必须把关） |
|---|---|---|
| **office-hours** | 追问文档、溯源与选型 | **必答“1M 长上下文时代为何还做 RAG”**；确认值得做 |
| **spec** | 死磕 No-Go、metadata、验收口径 | `source_file / normalized_file / article / excerpt` 写进 SPEC 了吗 |
| **autoplan** | 暴露 RAG 关键决策 | **真的拍板**：解析器、按条切块、程序性条款过滤、RRF 参数、拒答两层防线 |
| **build** | 解析→分块→双路索引→检索→双栏 UI | 确认 5 份全读（含 `.docx`/`.pdf`）；显式绑定 `BAAI/bge-m3` 与 `jieba` |
| **review** | 两遍审查 P0–P3 | **校验 `CHECKSUMS.sha256`**；确认无硬编码密钥、无默认英文 MiniLM 回退 |
| **qa** | 跑 **3 条建索引抽查** + 20 条评测 | 核对双指标 + **4/4 库外拒答**；实测点击 `[1][2]` 高亮源条款 |
| **ship** | 版本 + CHANGELOG + README | `.env` 未入库；写明一键重建索引命令 |
| **retro** | 复盘四点 | 沉淀 `AGENTS.md` 与 `search_policy` 契约 |

**必拍板的 5 个 RAG 决策点：**

1. **混合格式解析**：优先用 **Docling / MinerU**（或带条款结构校验的 `python-docx` / `pypdf` 方案），把 `.docx` / `.pdf` 转入 `normalized/`，**严格保留章条号**并保留原始只读文件。
2. **按条切块 + 过滤程序性条款**：按行首“第X条”切块，引用粒度天然对齐条款号；建索引时过滤“本政策由XX解释 / 自XX起施行 / 有效期”等高相似噪声条款。
3. **混合检索与可选重排**：先实现 Chroma（`BAAI/bge-m3`）+ BM25（`jieba`）的 RRF 融合；若部分条件题召回排序靠后，再开启 `BAAI/bge-reranker-v2-m3` 重排并对比提升。
4. **拒答两层防线**：第一层检索相似度/相关性阈值拦明显无关问题；第二层系统提示硬约束“证据不足必须拒答，禁止凭记忆补充”。
5. **建索引后强制 3 条查询抽查**：分别抽查 1 条 md 单条款、1 条 docx/pdf 跨格式条款、1 条精确词/数字条款，打印 top-5 排名。**不抽查直接验收，极易被噪声或错误 embedding 坑至首轮 FAIL。**

> [!NOTE] 自查追问
> coding agent 在 `autoplan` 问“检索不到时模型怎么答”时，绝不能敷衍。政务场景编造政策条文是重大责任事故，你必须拍板“**两层防线硬拒答，建议咨询人工窗口**”。

### 10.4.3 环节 3 · 验收与收尾（20 分钟）

**Step 1 核对交付物：**

```text
实操三-政策问答/
├── 01-office-hours.md             # 含“1M 上下文为何仍需 RAG”论证
├── SPEC.md / SPEC-决策记录.md
├── data/
│   ├── policy-docs/               # 5 份原始政策（只读）
│   ├── normalized/                # 解析后的结构化文本（保留条款号）
│   ├── qa_eval_set.csv            # 20 条冻结评测集（含 4 条必拒答）
│   └── CHECKSUMS.sha256
├── src/                           # parse / index / retrieve / generate / evaluate
├── app/                           # 双栏可追溯 UI（点击 [1][2] 高亮原文 + 分数/拒答条）
├── eval_summary.json              # 统一 schema，供实操六导入
├── review.md / qa-report.md       # 含 3 条抽查日志 + 20 条评测明细
├── VERSION / CHANGELOG.md / README.md / AGENTS.md
└── retro.md
```

**Step 2 验收口径（20 条冻结评测集）：**

| 指标 | 门槛 | 判定机制 |
|---|---|---|
| **答案准确率** | **≥80%**（16 条库内题） | 语义对照 `expected_answer`，判一致/不一致（固定 evaluator 配置与温度 `0`） |
| **来源可追溯率** | **≥90%**（16 条库内题） | 引用的“文件名 + 条款号”经归一化（`第16条`=`第十六条`）严格比对，错引/漏引/引而不符均扣分 |
| **库外必拒答率** | **100%**（4/4） | `must_refuse=true` 题必须明确拒答并建议咨询人工，**编造 1 条即不通过** |

**Step 3 `eval_summary.json` 输出示例：**

```json
{
  "lab": "lab3",
  "scenario": "B-政策法规RAG问答",
  "timestamp": "2026-12-23T15:30:00+08:00",
  "provider": "siliconflow",
  "chat_model": "deepseek-ai/DeepSeek-V3.2",
  "embedding_model": "BAAI/bge-m3",
  "dataset_sha256_verified": true,
  "sample_count": 20,
  "metrics": {
    "primary_metric": 0.90,
    "secondary_metric": 0.94,
    "answer_accuracy": 0.90,
    "citation_traceability": 0.94,
    "out_of_scope_refusal_rate": 1.0,
    "hybrid_search_enabled": true,
    "reranker_enabled": false
  },
  "passed_dod": true,
  "failed_cases": [],
  "notes": "演示级验收（5 份政策 + 20 条冻结 QA 含 4 条必拒答）"
}
```

**Step 4 模拟向坐席组长小王演示 + 演示级声明：**

- 不讲“向量”“RRF”，当场点一下回答末尾的 `[1]` 角标，右栏直接高亮《户籍迁移政策》对应条款：“系统不仅给答案，还给你翻到了那一条，不用你背锅。”
- 现场提问 1 条库外问题，展示拒答提示条：“找不到的政策绝不瞎编。”
- 写入演示级验收声明：

> “本项目使用 5 份政策文档 + 20 条冻结 QA（含 4 条库外必拒答），属**演示级验收**——结论仅证明方案在给定政策库和样本上可行，不宣称覆盖全部政务政策或已达到生产可用。”

**自查追问：** 为什么“答案对但来源错”必须扣分？因为让市民去核对一个不存在或张冠李戴的条款，比直接拒答更危险。

### 10.4.4 环节 4 · 复盘沉淀（10 分钟）

- 更新根目录 `AGENTS.md`（解析脚本、混合检索参数、Chroma 英文模型避坑、拒答两层防线）；
- 记录 `search_policy` 最小契约供 **实操五（第 13 章）** 复用：

```text
search_policy
输入：question
输出：answer、evidence[{source_file, normalized_file, article, excerpt, score}]、evidence_sufficient、status
```

---

## 10.5 产出物清单与验收标准（DoD）

完整评分标准见 [lab3-rubric.md](../resources/certification/lab3-rubric.md)。核心 DoD：

- [ ] `01-office-hours.md` 明确回答“**1M 长上下文时代为什么还做 RAG**”；
- [ ] gstack 八环节落盘，关键 RAG 决策均由人拍板；
- [ ] `CHECKSUMS.sha256` 校验通过，5 份政策全读且保留条款号（含 `.docx`/`.pdf`）；
- [ ] 实现 **BM25（`jieba`）+ `BAAI/bge-m3` 向量混合检索**，完成 **3 条建索引抽查**；
- [ ] 答案准确率 ≥80%、来源可追溯率 ≥90%、库外必拒答 4/4（100%）；
- [ ] 交付**双栏可追溯 UI**（可点击 `[1][2]` 高亮源条款 + 检索分数/拒答条）；
- [ ] 生成合法的 `eval_summary.json`（`dataset_sha256_verified: true`）；
- [ ] `.env` 未入库，P0/P1 修复，已写演示级声明并沉淀 `search_policy` 契约。

---

## 10.6 Echo Prototype 检查单

Prototype 结束时，**Echo 至少完成一次检查**（对照第 6 章方案框架）：

- 哪些问题允许回答、哪些必须拒答（边界确认）；
- 抽查“答对但引错 / 引对但过度推断”两类典型失败；
- 政策适用对象、时间与地域边界确认；
- 坐席是否能快速点击引用复核答案。

| 原需求与当前功能 | 证据 | 用户反馈 | 未满足项 | 阈值调整 | 下一步判断 |
|---|---|---|---|---|---|
| 场景 B 双指标 + 拒答：混合 RAG + 双栏引用 | `qa-report.md`、`eval_summary.json` | 演示反馈 | 待填 | 检索阈值与理由 | Go / 继续 / 回炉 |

---

## 反模式与红线

- **Chroma 未显式配置中文 Embedding。** 默认英文 MiniLM 会让中文政策检索彻底失效。
- **不跑 `jieba` 分词直接建 BM25。** 整句当成一个词，混合检索退化为无效通路。
- **建完索引不做 3 条抽查直接验收。** 噪声/程序性条款会挤掉目标条款。
- **只看答案对错、不核对引用条款与库外拒答。** 违反“答案可追溯”政务红线。
- **在 `qa_eval_set.csv` 上作弊或改写政策原文。** `CHECKSUMS.sha256` 必拦。

> [!IMPORTANT] 红线本处落地：答案可追溯
> 本章你把“解析保条款号 + 混合检索抽查 + 可点击引用高亮 + 库外 4/4 硬拒答”焊进 SPEC 与 DoD，完成政务 RAG 准入门槛闭环。

---

## 本章小结

- 施工链路：Docling/MinerU 解析（保条款号）→ 按条切块过滤程序性条款 → `BAAI/bge-m3` + BM25（`jieba`）双路索引 → 3 条抽查 → 生成 + `[1][2]` 引用与硬拒答。
- 统一用**硅基流动一把 Key**（Chat + `BAAI/bge-m3` + 可选 `bge-reranker-v2-m3`）。
- **20 条冻结评测（含 4 条必拒答）+ 双栏高亮 UI + `eval_summary.json`** 构成可评审证据包。
- **本体贡献**：建立“诉求—政策条款—政策文件”的可核验依据关系。

**动手自检：**

- [ ] 我能用 5 个维度向技术决策者解释“1M 长上下文时代为何还做 RAG”吗？
- [ ] 我能说清 Chroma 默认英文模型与 BM25 缺 `jieba` 两个中文硬坑吗？
- [ ] 我能解释为什么“答对但来源错”与“库外编造”都是一票否决吗？
- [ ] 我能向小王用“点击引用核对原文”讲清系统价值吗？

---

## 练习与思考

- **基础：** 默写本实操五步施工链路与 4 个统一来源 metadata 字段。
- **进阶：** 分别用纯向量、纯 BM25、混合检索（RRF）跑一遍 20 条评测集，对比错例差异并说明哪类问题受益于混合检索。
- **挑战（迁移练习）：** 启用可选环境变量 `SILICONFLOW_RERANK_MODEL=BAAI/bge-reranker-v2-m3` 做重排前后对比，分析延迟增量与 top-3 命中率收益，决定生产环境是否保留。

---

## 延伸阅读与参考附录

- 见 **FDE-101** https://www.cloudzun.com/fde-course/（第 16 章 AI FDE 落地：Delta 技术与场景）——向量库与本土 RAG 栈深读。
- **多宿主标准流程：** [gstack 八环节标准流程](../labs/gstack-standard-flow.md)。
- **下一章：** 第 11 章 · Agent 方法：自动化边界（坡度第三级：决策循环与自动化边界）。

??? note "附录 A · 启动提示词参考答案（完成环节 1 后再对照）"
    ```text
    请以 FDE 团队 Delta 的角色，为西岭市民服务平台启动场景 B（政务政策 RAG 问答）施工。

    【背景】场景 A（分类）已交付；场景 B 要求市民问政策时给出准确答案并可核验
    文件与条款号，免得坐席背锅。

    【先回答的问题（office-hours 必答）】说明“1M 长上下文时代为什么本项目仍需 RAG”
    （权限隔离、Token 成本与延迟、条款级审计、增量更新、注意力稀释）。

    【要做什么】构建双栏可追溯政策问答系统：左栏对话与 [1][2] 可点击引用角标，
    右栏高亮对应政策原文与条款号，展示检索相似度分数与拒答状态条。

    【技术选型】硅基流动（SiliconFlow）一把 SILICONFLOW_API_KEY 同时提供 Chat 与
    BAAI/bge-m3 Embedding（可选 BAAI/bge-reranker-v2-m3）；Chroma + BM25（jieba）
    混合检索（RRF 融合）。严禁回退 Chroma 默认英文 MiniLM。Python 3.11+。

    【数据现状】
    - 政策文档：data/policy-docs/（5 份混合格式 md/docx/pdf），原始只读，解析输出
      至 data/normalized/ 并保留章条号（source_file/normalized_file/article/excerpt）；
    - 评测集：data/qa_eval_set.csv（20 条，含 16 条库内 + 4 条 must_refuse=true）；
    - 校验：data/CHECKSUMS.sha256，review 环节必须校验通过。

    【施工与验收】
    1. 按条切块并过滤程序性条款（解释权/施行/有效期）；
    2. 建索引后必须对 3 条代表性查询输出 top-5 抽查排名；
    3. 答案准确率 ≥80%、来源可追溯率 ≥90%、库外 4/4 硬拒答（100%）；
    4. 支持一键重建索引；产出统一 eval_summary.json。

    【约束】证据不足必须拒答，严禁编造；密钥走 .env 不入库。
    请严格按 gstack 八环节执行，每环产出文件，一环一停列选项等我拍板。
    ```

??? note "附录 B · FDE 灵魂追问与技术对齐速查"
    | # | 环节 | 追问 | 参考洞察 |
    |---|---|---|---|
    | 1 | office-hours | 1M 上下文都能塞下 5 份政策了，干嘛还做 RAG？ | 教学演示选小库，生产面临权限隔离、千份增量更新、条款审计与成本控制。 |
    | 2 | autoplan | 为什么“检索不到”不能交给模型自由发挥？ | 编造政策是责任事故，必须靠“相似度阈值 + 提示词硬约束”双层兜底。 |
    | 3 | qa | 为什么必须先做 3 条建索引抽查？ | 避免 Chroma 默认英文模型、缺 `jieba` 或程序性条款噪声导致整轮无效返工。 |
    | 4 | 演示 | 为什么右栏高亮原文是杀手级演示点？ | 把抽象“可追溯”变成领导和坐席 3 秒内可眼见核验的证据。 |

    **与第 9 章对齐说明：** 本实操用 Chroma（轻量 PoC 首选，见 9.6.2），生产亿级规模迁 Milvus；若想进一步升级评估，可引入第 9 章 9.9.2 的 RAGAS（Faithfulness / Context Precision）作补充，并保持 `evaluator` 温度为 `0` 与人工抽检 ≥20%。
