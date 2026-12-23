# FDE 实战：Echo 与 Delta 的交付之道（FDE-102 一体化站点）

> **把问题变成答案，把定制变成能力。**

FDE（前沿部署工程师）能力培养的**一体化公开交付仓库**，采用 **17 章教科书（含六大主实操单一权威）+ 实验中心与只读数据包 + 7 个交互向导 + 随书资源**架构，并基于 MkDocs Material 构建为单一文档站点。

## 目录结构（公开交付物）

```text
fde-102-next/
├── index.md              # 统一站点首页
├── CHANGELOG.md          # 全书修订记录（自导读页剥离，面向维护者查阅）
├── textbook/             # 教科书正文（唯一权威源：00 导读 + 第01–17章 + assets/）
│                         # 含六大主实操：第06/08/10/12/13/17章
├── labs/                 # 实验中心（总览路线图、客户需求材料、gstack 流程、迁移复盘）
│   └── lab-datasets/     # 零代码只读数据包（4 子目录 + 4 个 ZIP + CHECKSUMS.sha256 + .env.example）
├── wizards/              # 交互向导中心（index.md + 7 个离线 HTML 向导，支持草稿自动保存与导入导出）
├── resources/            # 随书资源包（environment/、templates/、certification/ lab1~6、index/）
├── assets/               # Warm Ivory + Steel Blue 设计系统与本地 vendor（KaTeX / Mermaid）
├── javascripts/          # 站点脚本（GA4 统计、KaTeX 渲染、Mermaid 深浅节点对比度修复）
├── scripts/              # 构建与质量检查（build_docs.py、style-lint.py、mermaid-dark-node-check.js）
├── mkdocs.yml            # 统一站点配置与导航
└── .github/workflows/    # GitHub Pages 自动 lint + 构建 + 部署流程
```

> **公开边界与零代码纪律**：本仓库只分发学员版与公开教学交付物，任何文件名含 `讲师版` 的文件严禁进入公开站点。`labs/lab-datasets/` 严格执行**零代码规则**（仅含原始语料、冻结 CSV/JSON、`.env.example`、`CHECKSUMS.sha256`、`README.md` 与 4 个 `.zip` 包，禁止 `.py`/`.js`/`.html`/`.sh`），`scripts/build_docs.py` 会在同步阶段自动复检。

## 工具链与统一运行底座

- **开发期 Coding Agent（国产优先、工具自由）**：主推 **DSH（DeepSeek Harness）** 与 **WorkBuddy（腾讯）**；同时完全兼容 Claude Code、Codex、Cursor、opencode、Trae、Qoder 等主流工具，方法论与 gstack 八环节纪律与工具无关。
- **统一运行时 API**：默认使用**硅基流动（SiliconFlow）**单一 `SILICONFLOW_API_KEY` 驱动对话与 `BAAI/bge-m3` 中文向量检索（可选 `BAAI/bge-reranker-v2-m3`），第 14 章可平滑切换为本地 OpenAI 兼容端点。
- **标准评测输出契约**：实操二至五统一输出 `eval_summary.json`，由实操六工作台一键汇总评审。

## 本地预览与校验

```bash
# 1. 安装依赖（Python 3.11+）
pip install mkdocs-material mkdocs-callouts jieba markdown

# 2. 运行体例与渲染检查（覆盖 textbook/ + labs/ + lab-datasets/README.md）
python scripts/style-lint.py

# 3. 同步源目录到 docs/ 并构建站点
python scripts/build_docs.py
mkdocs build

# 4. 本地实时预览
mkdocs serve
```

如需运行 Mermaid 深浅节点对比度回归检查（可选，需要 Node.js）：

```bash
cd scripts && npm install && cd ..
node scripts/mermaid-dark-node-check.js
```

## 网站设计系统

- **视觉体系**：采用灵感源自 `fde.huaqloud.com` 的 **Warm Ivory Paper + Engineering Steel Blue + Forest Green + Warm Amber** 设计系统（浅色：`#f7f6f2` 画布 + `34×34px` 淡网格、`#0d5ea6` 主蓝、`#186f43` 森林绿、`#924d04` 琥珀；深色：`#0c1118` 画布、`#111924` 卡片、`#5fb0d6` 蓝、`#7db38e` 绿、`#d6a04a` 琥珀），教科书站点与 7 个交互向导视觉统一。
- **字体栈**：正文 `-apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", "PingFang SC", "Noto Sans SC", sans-serif`，代码 `"Cascadia Mono", "Consolas", "SFMono-Regular", "Courier New", monospace`。

## 网站访问统计（GA4）

FDE-101 与 FDE-102 共用衡量 ID `G-DSM77VN7ZQ`。`javascripts/analytics.js` 仅在正式域名 `cloudzun.com` / `www.cloudzun.com` 的 `/fde-course/` 与 `/fde-102/` 路径下采集；本地预览不计入。首屏与 Material 无刷新页面切换上报 `page_view`，同页锚点与重复挂载不重复计数。不要另外粘贴 Google tag 或配置 Material 的 `extra.analytics`。

**GA4 后台必做设置**：管理 → 数据流 → 对应网站数据流 → 增强型衡量 → 网页浏览 → 高级设置 → 关闭“根据浏览器历史记录事件进行网页更改”（英文为“Page changes based on browser history events”）。

**发布与验收**：推送 `main` 后由 GitHub Actions 自动执行 `style-lint.py` → `build_docs.py` → `mkdocs build` 并部署 `gh-pages`。上线前请确认适用的隐私告知与同意要求，勿在 URL 中放置敏感个人信息。

## 持续维护与协作文档

本项目按持续迭代的开源课程站点设计，后续章节审校、数据包更新、向导升级或模型/工具刷新请先阅读：

- [CONTRIBUTING.md](CONTRIBUTING.md) —— 面向维护者的五类常见更新工作流、规范速查卡与发布/域名切换指引
- [AGENTS.md](AGENTS.md) —— 面向协作者与 AI 代理的完整体例、单一权威边界与 §8 持续迭代 SOP
- [CHANGELOG.md](CHANGELOG.md) —— 全书与站点历史修订记录（自 `v0.1` 至 `v2.0`）

GitHub 仓库：[cloudzun/fde-102-next](https://github.com/cloudzun/fde-102-next)（在线预览：[cloudzun.github.io/fde-102-next](https://cloudzun.github.io/fde-102-next/)；保留原 [cloudzun/fde-102](https://github.com/cloudzun/fde-102) 作为历史基线）。

## 文件命名纪律

`textbook/` 下章节文件固定 `第NN章_<主题>.md`（两位序号），导读为 `00_导读与体例说明.md`。文件名确定后不要随意改名，以免破坏全文与站内交叉引用。
