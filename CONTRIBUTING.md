# FDE-102 持续维护与更新指南（CONTRIBUTING）

本指南面向后续审校、增补和迭代 [cloudzun/fde-102-next](https://github.com/cloudzun/fde-102-next) 的维护者（含人类作者与 AI 协作者）。更细的排版体例与自动校验约定见 [AGENTS.md](AGENTS.md)，历史改动记录见 [CHANGELOG.md](CHANGELOG.md)。

---

## 一、核心原则与单一权威源（Single Source of Truth）

所有内容**只在一个权威位置维护**，避免双份拷贝导致内容漂移：

| 内容类型 | 唯一权威路径 | 维护边界 |
| :--- | :--- | :--- |
| 教科书正文 + 六大主实操完整手册 | `textbook/`（`00_导读` + `第01章`–`第17章`） | 第 06 / 08 / 10 / 12 / 13 / 17 章同时承担完整实验手册职能；执行细节收拢在 `??? note` 折叠块 |
| 实验公共资料与课后迁移实验 | `labs/`（总览、客户需求、`gstack` 流程、迁移实验） | 不再存放各主实操的重复 `.md` 副本 |
| 只读实验数据包与校验 | `labs/lab-datasets/` | 严格**零代码**（仅原始语料、冻结 CSV/JSON、`.env.example`、`CHECKSUMS.sha256` 与 4 个 `.zip`） |
| 交互式向导 | `wizards/`（`index.md` + 7 个离线 HTML） | 零外部 CDN，共享 Warm Ivory + Steel Blue 双主题与 `localStorage` 草稿保存 |
| 环境自检、权威模板与认证量规 | `resources/` | `environment/`、`templates/`、`certification/`（`lab1`–`lab6`）、`index/` |
| 修订记录 | `CHANGELOG.md` | 只追加、不删改历史条目；不放在 `00_导读` 正文内 |

> **安全红线**：任何文件名含 `讲师版` 的文件严禁提交进本公开仓库；`labs/lab-datasets/` 严禁放入 `.py` / `.js` / `.html` / `.sh` 等代码或 UI 壳文件。

---

## 二、五类常见更新工作流

### 1. 修改教科书或主实操章节

- 直接编辑 `textbook/第NN章_*.md`，不要改 `docs/` 或 `site/`（二者为构建生成物）。
- 新增或重排 `## N.x` / `### N.x.y` 时，全文检查 `第 N 章 N.x` 交叉引用与内部锚点（`#145` 类纯数字锚点）。
- 把较长的参考提示词、讲师提示、灵魂追问放进 4 空格缩进的 `??? note "标题"` 折叠块，保持主阅读流清爽。

### 2. 增改只读实验数据包

- 修改 `labs/lab-datasets/<lab>/` 中的样本或政策文档后：
  1. 重新计算并覆盖对应目录的 `CHECKSUMS.sha256`（SHA-256，UTF-8 无 BOM）；
  2. 用 Python `zipfile` 重新生成对应的 `*-data.zip`（如改了 `departments.csv` 或 5 份 `policy-docs/`，同步更新 `lab5-cooperative-agent/` 副本与压缩包）；
  3. 同步更新 `labs/lab-datasets/README.md`、对应实操章、对应向导提示词和 `resources/certification/` 量规中的样本数与字段说明。

### 3. 调整交互向导

- 修改 `wizards/*.html` 时保留：
  - 统一浅深双主题 CSS 变量（`fde.huaqloud.com` 灵感色板）；
  - 唯一 `localStorage` key（`fde102_wizard_lab1`–`lab6`、`fde102_wizard_migrate`）及 `fde102_theme`；
  - `safeCopy()` 降级复制逻辑、JSON 导入/导出与清空草稿按钮；
  - `lab2–lab5` 的 gstack 八环节“一环一停”纪律（绝不改为跳过审批的一键施工）。
- 改完后用 Node 对所有内联 `<script>` 跑语法检查（`new Function(src)`），并在浏览器里抽查浅色与深色模式。

### 4. 刷新大模型与 AI 工具信息

- **原理章节与版本速查解耦**：第 14 章正文仅写“能力档位”，具体型号、上下文、许可证与定价只更新第 14 章 `14.5` 速查表及第 07 章工具表。
- 开发期主推 **DSH / WorkBuddy**，保留“其他 Coding Agent（Claude Code / Codex / Cursor / opencode / Trae / Qoder）同样完全支持”的开放声明；运行时保持硅基流动 OpenAI 兼容接口抽象。

### 5. 修改主题样式或 Mermaid 图表

- 全局视觉令牌集中在 `assets/extra.css`（`default` / `slate` 双套变量）。
- 节点数 `> 4` 的 Mermaid 流程图统一用 `flowchart TB` / `TD`。
- 若使用新的自定义填充色，同步加到 `javascripts/mermaid-themefix.js` 的 `DARK_FILLS` 或 `LIGHT_FILLS` 以及 `assets/extra.css` 的兜底规则中，避免深色模式文字看不清。

---

## 三、格式规范速查卡

| 检查项 | 规范要求 | 自动门禁 |
| :--- | :--- | :--- |
| 引号 | 中文散文统一使用弯引号 `“”`；代码/HTML/URL/CSV/Mermaid 用半角 `"` | `style-lint.py` |
| 引用块 | 语义提示用 `> [!NOTE]` / `[!TIP]` / `[!IMPORTANT]` / `[!CAUTION]`；禁 `> >` 嵌套和堆叠 | `style-lint.py` |
| 代码块 | 所有围栏代码块必须显式标语言（含 `??? note` 内） | `style-lint.py` |
| 粗体与渲染 | 渲染 HTML 后不得残留裸露 `**`；正文不加粗整句 | `style-lint.py` + 人工复核 |
| 段落节奏 | 建议 70–130 字、2–4 行，避免超过 180 字的文字墙 | 人工复核 |
| gstack 术语 | 第 4 步统一写 `build`（禁 `→ 施工` / `环节四：施工`）；区分 `coding agent` 与业务 `Agent` | `style-lint.py` + 人工复核 |
| 交叉引用 | `第 N 章 N.x[.y]` 必须能在对应章节找到真实标题 | `style-lint.py` |
| 数据集零代码 | `labs/lab-datasets/` 与其 ZIP 内不得含 `.py`/`.js`/`.html`/`.sh` | `build_docs.py` |

---

## 四、本地校验、提交与发布

```bash
# 安装依赖（Python 3.11+）
pip install mkdocs-material mkdocs-callouts jieba markdown

# 提交前必跑三件套
python scripts/style-lint.py -v
python scripts/build_docs.py
mkdocs build --clean

# 本地实时预览
mkdocs serve
```

- **提交信息建议**：使用简洁的 Conventional Commits（如 `docs(ch08): ...`、`fix(wizards): ...`、`style(theme): ...`、`feat(datasets): ...`）。
- **自动部署**：推送至 `main` 后，[.github/workflows/pages.yml](.github/workflows/pages.yml) 会自动执行 `style-lint.py` → `build_docs.py` → `mkdocs build`，并将 `./site` 发布到 `gh-pages` 分支。
- **未来切换自定义域名（如切至 `www.cloudzun.com/fde-102/`）**：
  1. 在 `mkdocs.yml` 将 `site_url` 更新为 `https://www.cloudzun.com/fde-102/`；
  2. 在 GitHub 仓库 Settings → Pages 与原站点路由/DNS 完成切换（并同步更新 GA4 允许域名与 `README.md` 链接）；
  3. 重新推送 `main` 触发构建发布。
