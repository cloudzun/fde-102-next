# 环境排障手册（troubleshooting）

> **用法：** 每项按“现象 → 原因 → 检查 → 修复 → 验证”五段排查；修完必须重跑 `environment-check.md` 的 30 秒联合自检验证。
> **适用栈：** Python 3.11+ · WorkBuddy / DSH（及其他 coding agent）· 硅基流动（SiliconFlow）统一 API（`BAAI/bge-m3`）。

## 1. 安装失败

- **现象：** `pip install` 报错中断（网络超时、找不到包、编译失败）。
- **原因：** 源站慢、包名拼写错误、依赖需要本地编译。
- **检查：** 看报错第一段是网络超时还是包版本冲突；确认 Python 版本 ≥ 3.11。
- **修复：** 使用清华镜像：`pip install -i https://pypi.tuna.tsinghua.edu.cn/simple <包名>`；若仍需编译，追加 `--prefer-binary`。
- **验证：** `pip show <包名>` 可看到版本号，且能正常 `import`。

## 2. 网络 / 代理

- **现象：** API 调用超时、`Connection error`、`SSL` 报错；`npx @deepseek-ai/dsh web` 或 Git clone 卡住。
- **原因：** 本机残留失效代理环境变量、防火墙拦截，或访问境外 GitHub 源缓慢。
- **检查：** 运行 `curl -I https://api.siliconflow.cn/v1/models` 测试硅基流动直连；检查 `HTTP_PROXY` / `HTTPS_PROXY` 是否指向未启动的本地端口。
- **修复：** 访问硅基流动与清华 pip 镜像通常应**直连**（清理失效代理变量）；拉取 GitHub 资源或依赖缓慢时可使用 `https://ghfast.top` 类加速或国内镜像。
- **验证：** 重新执行 1.5 的 30 秒联合自检（Chat + `bge-m3`）。

## 3. API 认证

- **现象：** `401 Unauthorized` / `AuthenticationError` / `Invalid API key`。
- **原因：** `SILICONFLOW_API_KEY` 未加载、变量名写错、密钥已过期，或 `SILICONFLOW_BASE_URL` 漏掉 `/v1`。
- **检查：** 用 `environment-check.md` 1.4 的“只检查不打印”方式确认变量存在；确认代码中调用了 `load_dotenv()`。
- **修复：** 在 `.env` 中正确填写 `SILICONFLOW_API_KEY` 与 `SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1`（注意不打印、不提交密钥）。
- **验证：** Chat 与 Embedding 同时返回正常。

## 4. 依赖冲突

- **现象：** 安装 A 后 B 报 `ModuleNotFoundError` 或版本不兼容；装了 `langgraph` 但缺少 `openai` / `streamlit`。
- **原因：** 混用全局 Python 环境，或只装了部分依赖。
- **检查：** 确认当前终端激活了 `.venv`，运行 `python -c "import sys; print(sys.executable)"` 核对路径。
- **修复：** 新建独立虚拟环境 `python -m venv .venv`，激活后按 `requirements-lock.txt` 一次性装齐；**不要**在全局环境叠装。
- **验证：** 核心包 `openai`、`chromadb`、`langgraph`、`streamlit`、`pydantic`、`pytest` 全部可正常 `import`。

## 5. Windows 路径与编码

- **现象：** 路径含中文报 `FileNotFoundError`；读取 CSV / 政策文档乱码或 `UnicodeDecodeError`。
- **原因：** Windows 默认编码（GBK）与 UTF-8 文件不匹配，或路径分隔符/长路径问题。
- **检查：** 确认源数据文件是 UTF-8 编码；检查 `.env` 与 CSV 路径是否存在多余空格或转义错误。
- **修复：** 读写文件显式指定 `encoding="utf-8"`（读取含 BOM 的 CSV 时用 `utf-8-sig`）；工程目录名优先用英文；PowerShell 终端可执行 `chcp 65001`。
- **验证：** 重新读取数据包 CSV 并正确打印中文表头与前两行。

## 6. 中文 RAG 召回极差

- **现象：** 实操三或实操五检索“外地户口参保”等中文问题时，相关条款不在 top-k 里，或模型频繁拒答。
- **原因：** 未显式配置中文 embedding，Chroma 回退到了默认的英文 `all-MiniLM-L6-v2`。
- **检查：** 打印入库时的向量维度（英文 MiniLM 为 384 维，`BAAI/bge-m3` 为 1024 维）。
- **修复：** 删除旧向量库目录，在 `.env` 配置 `SILICONFLOW_EMBEDDING_MODEL=BAAI/bge-m3` 后**全量重建索引**（若第 14 章切换本地模型同样必须重建索引）。
- **验证：** 抽查 3 条库内问题 + 1 条库外问题，确认库内条款命中前列且库外正常拒答。

## 7. 模型限流、超时与模型名不一致

- **现象：** `429` / `RateLimitError` / `Timeout` / `Model Not Found`。
- **原因：** 并发过高触及账号 QPS/TPM 上限；或平台模型 ID 已更新。
- **检查：** 查看错误码及硅基流动控制台可用模型列表。
- **修复：** 为 API 调用添加指数退避重试（`tenacity`）、合理 `timeout` 与 `max_tokens`；在 `.env` 中将 `SILICONFLOW_CHAT_MODEL` 替换为控制台当前可用的模型 ID（如 DeepSeek / Qwen / GLM 谱系），**不要把模型名写死在代码里**。
- **验证：** 连续 3 次联合自检调用全部成功。
