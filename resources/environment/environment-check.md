# 环境自检清单（environment-check）

> **用途：** 开课前 30–45 分钟完成一次环境自检，确保第 8/10/12/13 章实操（实操二至五）的最小启动条件成立。
> **配套：** 依赖清单见 `requirements-lock.txt`；报错排查见 `troubleshooting.md`；零代码实验数据包见 [`../../labs/lab-datasets/README.md`](../../labs/lab-datasets/README.md)。
> **工具与模型栈：** 默认主推 **WorkBuddy（腾讯）** 与 **DSH（DeepSeek Harness）**，同时完全支持 **Claude Code / Codex / Cursor / opencode / Trae / Qoder** 等任意 coding agent；运行时统一使用**硅基流动（SiliconFlow）** 单一 API 密钥。

## 0. 通过标准（全部通过才算环境可用）

| # | 检查项 | 通过判据 |
| :--- | :--- | :--- |
| 1 | 操作系统与终端 | 见 1.1，至少一种受支持组合可用 |
| 2 | Python 版本 | `python --version` 输出 **3.11 或更高**（全书统一口径） |
| 3 | Git | `git --version` 正常输出 |
| 4 | Node（使用 DSH 时必选） | `node --version` 输出 18+（运行 `npx @deepseek-ai/dsh web` 需要） |
| 5 | AI Coding 工具 | WorkBuddy / DSH 可启动（或所用 Claude Code / Codex / Cursor / opencode / Trae / Qoder 可正常运行） |
| 6 | 硅基流动 API 连通性 | 30 秒联合自检通过（Chat + `BAAI/bge-m3` Embedding 同时正常返回） |
| 7 | 环境变量 | `SILICONFLOW_API_KEY` 已设置且**不打印密钥本体**（见 1.4） |
| 8 | 数据包完整性 | 实操二至五数据包均可通过 `CHECKSUMS.sha256` 校验 |

## 1. 分项检查

### 1.1 操作系统与终端

| 系统 | 终端 | 支持情况 |
| :--- | :--- | :--- |
| Windows 10/11 | PowerShell / Windows Terminal | 推荐（注意路径与 UTF-8 编码，见 `troubleshooting.md`） |
| macOS | Terminal / iTerm2 | 支持 |
| Linux（Ubuntu/Debian 系） | bash / zsh | 支持 |

Windows 下**建议全程使用 PowerShell**，避免在 cmd 与 PowerShell 之间混用命令。

### 1.2 基础命令与 coding agent 准备

```bash
python --version          # 期望 3.11+
git --version             # 期望 2.x+
node --version            # 使用 DSH 时必选，期望 18+
pip --version             # 期望随 Python 3.11+ 安装
```

- **WorkBuddy（腾讯）**：安装桌面端（Windows / macOS），按界面登录并开启本地工作目录授权；
- **DSH（DeepSeek Harness）**：确认 Node 18+ 可用，在项目根目录执行 `npx @deepseek-ai/dsh web` 启动 Web UI 与任务看板；
- **其他 coding agent**：Claude Code / Codex / Cursor / opencode / Trae / Qoder 均完全支持——只要能读写工作区文件、执行终端命令并遵守 gstack 八环节“一环一停”纪律即可。

### 1.3 Python 版本不符怎么办

- 若为 3.10 及以下：安装 Python 3.11+（官方安装包或 `py -3.11`），**不要**为本项目降级；
- 多版本并存时，用 `python -m venv .venv` 建独立虚拟环境，确认 `python` 指向 3.11+。

### 1.4 环境变量检查（不打印密钥）

推荐在项目根目录的 `.env`（已加入 `.gitignore`，严禁提交）配置以下统一变量：

```dotenv
SILICONFLOW_API_KEY=your_siliconflow_api_key_here
SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1
SILICONFLOW_CHAT_MODEL=deepseek-ai/DeepSeek-V3.2
SILICONFLOW_EMBEDDING_MODEL=BAAI/bge-m3
# SILICONFLOW_RERANK_MODEL=BAAI/bge-reranker-v2-m3
```

```bash
# 正确：只检查是否存在，不打印密钥本体
python -c "import os; print('SILICONFLOW_API_KEY', '已设置' if os.environ.get('SILICONFLOW_API_KEY') else '未设置')"
```

> [!CAUTION] 严禁打印或提交密钥
> **禁止** `echo $env:SILICONFLOW_API_KEY` 或 `print(os.environ['SILICONFLOW_API_KEY'])` 这类打印密钥本体的操作；密钥进入 git 历史、截图或日志即视为安全事故。

### 1.5 30 秒联合自检（Chat + `BAAI/bge-m3` Embedding）

运行前确认已安装 `openai` 与 `python-dotenv`（清华镜像：`pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv`）：

```python
# quick_check_siliconflow.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.environ["SILICONFLOW_API_KEY"],
    base_url=os.environ.get("SILICONFLOW_BASE_URL", "https://api.siliconflow.cn/v1"),
)

chat_model = os.environ.get("SILICONFLOW_CHAT_MODEL", "deepseek-ai/DeepSeek-V3.2")
embed_model = os.environ.get("SILICONFLOW_EMBEDDING_MODEL", "BAAI/bge-m3")

resp = client.chat.completions.create(
    model=chat_model,
    messages=[{"role": "user", "content": "只回复两个字：正常"}],
    max_tokens=10,
)
print("Chat 返回：", resp.choices[0].message.content)

emb = client.embeddings.create(
    model=embed_model,
    input=["外地户口怎么参加城乡居民基本医疗保险？"],
)
vec = emb.data[0].embedding
print(f"Embedding 正常：{embed_model}，维度 = {len(vec)}")
```

期望输出：`Chat 返回： 正常` 以及 `Embedding 正常：BAAI/bge-m3，维度 = 1024`。若失败，按 `troubleshooting.md` 排查。

> [!WARNING] 中文 RAG 必须使用中文向量模型
> 实测表明，Chroma 默认的英文向量模型（`all-MiniLM-L6-v2`）对中文政策文档召回极差（例如“外地户口参保”无法召回核心条款）。第 10 章（实操三）与第 13 章（实操五）**必须显式接入 `BAAI/bge-m3`**（或同等级中文 embedding），并在建索引后做 3 条抽查验证。

### 1.6 第 8 章最小运行测试

按 `requirements-lock.txt` 安装依赖后，将 1.5 中的 `content` 替换为“把这句话分为一类：投诉物业不处理。只输出类别名。”即可验证第 8 章（实操二）启动链路。

第 10 章（实操三）额外使用 `chromadb` 与多格式解析（可选 Docling / MinerU）；第 12/13 章（实操四/五）额外使用 `langgraph` 与 `langgraph-checkpoint`。

## 2. 统一环境变量清单

| 变量 | 用途 | 必填 | 默认参考值 |
| :--- | :--- | :--- | :--- |
| `SILICONFLOW_API_KEY` | 硅基流动单一 API 密钥（覆盖 Chat / Embedding / Rerank） | 必填 | （个人申请，不入库） |
| `SILICONFLOW_BASE_URL` | OpenAI 兼容接口地址（第 14 章可切本地 vLLM） | 必填 | `https://api.siliconflow.cn/v1` |
| `SILICONFLOW_CHAT_MODEL` | 对话/推理模型 ID（可替换为平台任意可用模型） | 必填 | `deepseek-ai/DeepSeek-V3.2` |
| `SILICONFLOW_EMBEDDING_MODEL` | 中文向量模型 ID（实操三 / 五） | 第 10 章起 | `BAAI/bge-m3` |
| `SILICONFLOW_RERANK_MODEL` | 重排模型 ID（可选增强） | 可选 | `BAAI/bge-reranker-v2-m3` |

## 3. 完成后登记

```text
操作系统：____  终端：____
Python：____（>=3.11）  Git：____  Node（DSH 用）：____
Coding Agent：WorkBuddy / DSH / 其他（____）
SILICONFLOW_API_KEY：已设置 / 未设置
30 秒联合自检（Chat + bge-m3）：通过 / 未通过（原因：____）
```
