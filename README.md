# FDE 实战：Echo 与 Delta 的交付之道（FDE-102 一体化站点）

> **把问题变成答案，把定制变成能力。**

FDE（前沿部署工程师）能力培养的**一体化公开交付仓库**，统一承载教科书、实验手册、交互向导与随书资源，并基于 MkDocs Material 构建为单一文档站点。

## 目录结构（公开交付物）

```text
fde-102-next/
├── index.md              # 统一站点首页
├── CHANGELOG.md          # 全书修订记录（自导读页剥离，面向维护者查阅）
├── textbook/             # 教科书正文（唯一工作底稿：00 导读 + 第01–16章 + assets/）
├── labs/                 # 实验手册正式册（实操一~五、实操四B、迁移复盘、gstack 流程、lab3-policy-docs/）
├── wizards/              # 交互向导中心（index.md + 7 个离线可用 HTML 向导，支持草稿自动保存与导入导出）
├── resources/            # 随书资源包（environment/、templates/、certification/、index/）
├── assets/               # 站点样式（Editorial Slate + Deep Teal + Warm Copper）与本地 vendor（KaTeX / Mermaid）
├── javascripts/          # 站点脚本（GA4 统计、KaTeX 渲染、Mermaid 深底白字修复）
├── scripts/              # 构建与质量检查（build_docs.py、style-lint.py、mermaid-dark-node-check.js）
├── mkdocs.yml            # 统一站点配置与导航
└── .github/workflows/    # GitHub Pages 自动 lint + 构建 + 部署流程
```

> **公开边界纪律**：本仓库只分发学员版与公开教学交付物；任何文件名含 `讲师版` 的文件均严禁进入公开站点，`scripts/build_docs.py` 也会在同步阶段自动跳过并复检。

## 本地预览与校验

```bash
# 1. 安装依赖
pip install mkdocs-material mkdocs-callouts jieba markdown

# 2. 运行体例与渲染检查（覆盖 textbook/ 与 labs/）
python scripts/style-lint.py

# 3. 同步源目录到 docs/ 并构建站点
python scripts/build_docs.py
mkdocs build

# 4. 本地实时预览
mkdocs serve
```

如需运行 Mermaid 深底深字回归检查（可选，需要 Node.js）：

```bash
cd scripts && npm install && cd ..
node scripts/mermaid-dark-node-check.js
```

## 网站设计系统与后续路线

- **视觉体系**：采用 **Editorial Slate & Deep Teal + Warm Copper** 设计系统（浅色：`#0F172A` 标题/深岩灰骨架、`#0F766E` 深青主色、`#C2410C` 暖铜强调；深色：`#0B1120` 画布、`#131C31` 卡片、`#2DD4BF` 青色、`#FB923C` 暖铜），教科书站点与 7 个交互向导视觉统一。
- **字体栈**：正文 `"Inter", "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif`，代码 `"JetBrains Mono", "Cascadia Mono", "Consolas", monospace`。
- **计划下一批（Batch 4）**：深化实操二 / 三 / 四 / 四B 实验设计、评测样本与交互向导联动体验。

## 网站访问统计（GA4）

FDE-101 与 FDE-102 共用衡量 ID `G-DSM77VN7ZQ`。`javascripts/analytics.js` 仅在正式域名 `cloudzun.com` / `www.cloudzun.com` 的 `/fde-course/` 与 `/fde-102/` 路径下采集；本地预览不计入。首屏与 Material 无刷新页面切换上报 `page_view`，同页锚点与重复挂载不重复计数。不要另外粘贴 Google tag 或配置 Material 的 `extra.analytics`。

**GA4 后台必做设置**：管理 → 数据流 → 对应网站数据流 → 增强型衡量 → 网页浏览 → 高级设置 → 关闭“根据浏览器历史记录事件进行网页更改”（英文为“Page changes based on browser history events”）。

**发布与验收**：推送 `main` 后由 GitHub Actions 自动执行 `style-lint.py` → `build_docs.py` → `mkdocs build` 并部署 `gh-pages`。上线前请确认适用的隐私告知与同意要求，勿在 URL 中放置敏感个人信息。

## 文件命名纪律

`textbook/` 下章节文件固定 `第NN章_<主题>.md`（两位序号），导读为 `00_导读与体例说明.md`。文件名确定后不要随意改名，以免破坏全文与站内交叉引用。
