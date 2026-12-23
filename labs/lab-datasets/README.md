# 只读实验数据包（`labs/lab-datasets/`）

> [!CAUTION] 严格零代码与只读红线
> 本目录**只存放原始政策语料、冻结评测数据、环境变量模板（`.env.example`）、SHA-256 校验文件（`CHECKSUMS.sha256`）与一键下载压缩包（`.zip`）**，不包含任何 `.py`、`.js`、`.html` 或 `.sh` 代码文件。学员项目**不得篡改、删减或让 coding agent 改写**这些外部给定数据；在 gstack `review` 环节必须校验 `CHECKSUMS.sha256`。

## 一、四个实操数据包总览与下载

| 实操 | 对应教科书章节 | 一键下载压缩包 | 目录内容与样本规模 |
|---|---|---|---|
| **实操二 · 诉求智能分类器** | [第 8 章](../../textbook/第08章_实操二_诉求智能分类器.md) | [`lab2-classifier-data.zip`](lab2-classifier/lab2-classifier-data.zip) | `test_cases.csv`（**60 条**，5 类各 12 条：含直白、口语、错别字与边缘样例）、`.env.example`、`CHECKSUMS.sha256` |
| **实操三 · 政策法规 RAG 问答** | [第 10 章](../../textbook/第10章_实操三_政策法规RAG问答系统.md) | [`lab3-policy-rag-data.zip`](lab3-policy-rag/lab3-policy-rag-data.zip) | `policy-docs/`（**5 份**真实格式语料：3 `.md` + 1 `.docx` + 1 `.pdf`）、`qa_eval_set.csv`（**20 条**：10 单条款 + 6 条件/跨文档 + **4 超范围必拒答**）、`.env.example`、`CHECKSUMS.sha256` |
| **实操四 · 工单分级路由工作流** | [第 12 章](../../textbook/第12章_实操四_工单智能分级路由工作流.md) | [`lab4-routing-workflow-data.zip`](lab4-routing-workflow/lab4-routing-workflow-data.zip) | `departments.csv`（6 个部门职责库）、`tickets_eval.csv`（**20 条**：6 咨询 + 6 跨部门 + 4 敏感 + 2 伪敏感普通询问 + **2 提示注入对抗样本**）、`.env.example`、`CHECKSUMS.sha256` |
| **实操五 · 西岭市民服务协同 Agent** | [第 13 章](../../textbook/第13章_实操五_西岭市民服务协同Agent.md) | [`lab5-cooperative-agent-data.zip`](lab5-cooperative-agent/lab5-cooperative-agent-data.zip) | 自包含包：`dev_tasks.json`（**6 条**结构化轨迹任务）、`departments.csv`、`policy-docs/`（5 份语料）、`.env.example`（含本地私有化切换注释）、`CHECKSUMS.sha256` |

## 二、统一运行底座（硅基流动 SiliconFlow）

各数据包内的 `.env.example` 已统一采用**硅基流动（SiliconFlow）**OpenAI 兼容接口（实操一至五全程共用同一套配置）：

```text
SILICONFLOW_API_KEY=your_siliconflow_api_key_here
SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1
SILICONFLOW_CHAT_MODEL=deepseek-ai/DeepSeek-V3.2
SILICONFLOW_EMBEDDING_MODEL=BAAI/bge-m3
# SILICONFLOW_RERANK_MODEL=BAAI/bge-reranker-v2-m3
```

- 对话模型 ID 可在硅基流动控制台按需切换为其他可用 DeepSeek / Qwen / GLM 模型。
- 政策问答与协同 Agent 必须显式配置中文向量模型（如 `BAAI/bge-m3`），**严禁退回 Chroma 默认英文 MiniLM**。
- 复制为 `.env` 后再填入真实密钥；严禁将 `.env` 提交至 Git 仓库或打印密钥本体。

## 三、SHA-256 完整性校验命令（gstack `review` 必查）

在对应数据目录（或解压目录）下执行校验，确保数据集未被 coding agent 或人工误改：

**Windows（PowerShell）：**

```powershell
Get-Content CHECKSUMS.sha256 | ForEach-Object {
    $expected, $file = $_ -split '\s+', 2
    $actual = (Get-FileHash -Algorithm SHA256 -Path $file).Hash.ToLower()
    if ($actual -eq $expected) { "OK   $file" } else { "FAIL $file" }
}
```

**macOS / Linux（bash / zsh）：**

```bash
sha256sum -c CHECKSUMS.sha256
# macOS 若无 sha256sum，可用：
shasum -a 256 -c CHECKSUMS.sha256
```

## 四、实操产出 `eval_summary.json` 统一契约

实操二至实操五在 `qa` 环节均需导出标准 `eval_summary.json`，供实操六（第 17 章）与 [`lab6-project-workbench.html`](../../wizards/lab6-project-workbench.html) 一键导入汇聚：

```json
{
  "lab": "lab2 | lab3 | lab4 | lab5",
  "scenario": "诉求智能分类器",
  "timestamp": "2026-12-23T10:00:00+08:00",
  "provider": "siliconflow | local",
  "chat_model": "deepseek-ai/DeepSeek-V3.2",
  "embedding_model": "BAAI/bge-m3",
  "dataset_sha256_verified": true,
  "sample_count": 60,
  "metrics": {
    "primary_metric": 0.9,
    "secondary_metric": 0.15
  },
  "passed_dod": true,
  "failed_cases": [
    { "id": "12", "reason": "边缘样例置信度低于阈值，转人工" }
  ],
  "notes": "演示级验收声明"
}
```

> [!NOTE] 课堂数据边界
> 本目录全部语料、工单与测试样本均为**完全虚构的教学模拟数据**，不含任何真实市民个人信息或涉密政策，可在课堂批准的公网 API 环境下验证流程；真实客户数据必须遵守第 14 章 14.2 六类“出域”口径。
