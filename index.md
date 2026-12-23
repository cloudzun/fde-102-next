---
hide:
  - navigation
  - toc
---

<div class="fde-hero" markdown="1">
<div class="fde-hero__main" markdown="1">
<span class="fde-hero__eyebrow">FDE-102 · 17 章 / 六大主实操一体化站点</span>
<h1 class="fde-hero__title">FDE 实战：Echo 与 Delta 的交付之道</h1>
<p class="fde-hero__subtitle">把问题变成答案，把定制变成能力。以 <strong>Echo（主责判断）↔ Delta（主责施工）</strong> 双角色与<strong>西岭市民服务平台</strong>贯穿，六大实操以教科书为单一权威来源。</p>
<div class="fde-hero__actions" markdown="1">
[开始阅读教科书](textbook/00_导读与体例说明.md){ .fde-btn .fde-btn--primary }
[进入实验中心](labs/README.md){ .fde-btn .fde-btn--secondary }
[启动交互向导](wizards/index.md){ .fde-btn .fde-btn--amber }
</div>
</div>
<div class="fde-hero__panel">
  <div class="fde-hero__panel-title">三天闭环 · 六实操总分总</div>
  <div class="fde-mini-step">
    <span class="fde-mini-step__tag">D1</span>
    <span class="fde-mini-step__text"><strong>实操一【总】</strong> · 第 6 章需求调研与解决方案框架</span>
  </div>
  <div class="fde-mini-step fde-mini-step--green">
    <span class="fde-mini-step__tag">D2</span>
    <span class="fde-mini-step__text"><strong>实操二~四【分】</strong> · 分类器、RAG 与路由工作流</span>
  </div>
  <div class="fde-mini-step fde-mini-step--green">
    <span class="fde-mini-step__tag">D2–3</span>
    <span class="fde-mini-step__text"><strong>实操五【合】</strong> · 第 13 章协同 Agent 与 Scale</span>
  </div>
  <div class="fde-mini-step fde-mini-step--amber">
    <span class="fde-mini-step__tag">D3</span>
    <span class="fde-mini-step__text"><strong>实操六【总】</strong> · 第 17 章综合证据评审与汇报</span>
  </div>
</div>
</div>

## 快速入口

<div class="fde-grid" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">教科书正文</span><span class="fde-badge fde-badge--blue">导读 + 17 章</span></div>
<div class="fde-card__desc">六大主实操完整落入正文作为单一权威，覆盖双角色协作、RAG / Agent 纪律、私有化与价值汇报。</div>
<div class="fde-card__link" markdown="1">[进入导读与体例 →](textbook/00_导读与体例说明.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">实验中心</span><span class="fde-badge fde-badge--green">总览与规范</span></div>
<div class="fde-card__desc">汇集实验路线图、客户原始需求材料、gstack 八环节标准流程与课后真实项目迁移实验。</div>
<div class="fde-card__link" markdown="1">[浏览实验中心 →](labs/README.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">只读实验数据包</span><span class="fde-badge fde-badge--amber">4 个 ZIP 包</span></div>
<div class="fde-card__desc">实操二至五零代码冻结数据包（60 条分类 / 20 条政策问答 / 20 条路由 / 6 个协同任务），含 SHA-256 校验。</div>
<div class="fde-card__link" markdown="1">[前往数据包目录 →](labs/lab-datasets/README.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">交互向导</span><span class="fde-badge fde-badge--amber">7 个离线工具</span></div>
<div class="fde-card__desc">覆盖实操一至六与迁移复盘，支持草稿自动保存、JSON 导入导出及实操六汇总 <code>eval_summary.json</code>。</div>
<div class="fde-card__link" markdown="1">[打开向导中心 →](wizards/index.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">环境准备</span><span class="fde-badge fde-badge--slate">开课必读</span></div>
<div class="fde-card__desc">Python 3.11+、DSH / WorkBuddy 安装指引、硅基流动单一 Key 自检脚本与常见故障排查。</div>
<div class="fde-card__link" markdown="1">[查看环境自检 →](resources/environment/environment-check.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">模板与认证量规</span><span class="fde-badge fde-badge--slate">六实操配套</span></div>
<div class="fde-card__desc">6 份可直接套用的权威交付模板、实操一至六量规、八项能力总量规与平行迁移案例。</div>
<div class="fde-card__link" markdown="1">[浏览资源总览 →](resources/README.md)</div>
</div>
</div>

## 工具链与统一运行底座

<div class="fde-grid fde-grid--2" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">开发期 Coding Agent · 国产优先、工具自由</span><span class="fde-badge fde-badge--blue">DSH / WorkBuddy</span></div>
<div class="fde-card__desc">课堂主推 <strong>DSH（DeepSeek Harness）</strong> 与 <strong>WorkBuddy（腾讯）</strong>，同时完全兼容 Claude Code、Codex、Cursor、opencode、Trae、Qoder 等主流工具。FDE 方法论与 gstack 八环节纪律与具体工具无关。</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">统一运行时 API · 单一密钥开箱即用</span><span class="fde-badge fde-badge--green">硅基流动</span></div>
<div class="fde-card__desc">默认通过<strong>硅基流动（SiliconFlow）</strong>单一 <code>SILICONFLOW_API_KEY</code> 统一驱动对话模型与 <code>BAAI/bge-m3</code> 中文向量模型（可选 <code>bge-reranker-v2-m3</code>），第 14 章可平滑切换为本地 OpenAI 兼容端点。</div>
</div>
</div>

## 四条交付红线

任一红线在交付物中被系统性违反，对应实操或认证将直接不通过：

<div class="fde-grid fde-grid--4">
  <div class="fde-redline">
    <div class="fde-redline__num">REDLINE 01</div>
    <div class="fde-redline__title">数据不出域</div>
    <p class="fde-redline__desc">课堂仅用虚构脱敏数据；真实业务数据须在获批安全域内处理。</p>
  </div>
  <div class="fde-redline">
    <div class="fde-redline__num">REDLINE 02</div>
    <div class="fde-redline__title">答案可追溯</div>
    <p class="fde-redline__desc">知识类回答必须附可核查的政策文件、条款号与原文摘录。</p>
  </div>
  <div class="fde-redline">
    <div class="fde-redline__num">REDLINE 03</div>
    <div class="fde-redline__title">敏感件零漏判</div>
    <p class="fde-redline__desc">高风险、紧急或敏感诉求必须稳定触发人工复核与升级兜底。</p>
  </div>
  <div class="fde-redline">
    <div class="fde-redline__num">REDLINE 04</div>
    <div class="fde-redline__title">人做判断，AI 执行</div>
    <p class="fde-redline__desc">目标定义、验收拍板与对外承诺由人承担，AI 负责起草与执行。</p>
  </div>
</div>

## 全书结构一览

| 篇目 | 章节范围 | 核心内容 |
| :--- | :--- | :--- |
| **导读与体例** | 00 | 使用方法、读者画像、四条红线、工具自由声明与全书体例 |
| **第一篇 · 方法与认知** | 第 1–6 章 | FDE 定义与价值、交付四阶段与能力回注、Echo / Delta 分工、Echo 工作法、实操一 |
| **第二篇 · 实战演练** | 第 7–13 章 | Delta 工作法、实操二（分类器）、RAG 与实操三、Agent 与实操四、实操五（协同 Agent） |
| **第三篇 · 生产与价值化** | 第 14–17 章 | 私有化部署与微调、Delta 生产化、Echo 价值化与能力回注、实操六（综合评审） |

## 读者画像与关联站点

<div class="fde-grid fde-grid--2" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">服务提供方（乙方 / 独立服务商）</span><span class="fde-badge fde-badge--blue">卖能力</span></div>
<div class="fde-card__desc">建立“判断—施工—验收—回注”的可复制交付体系，把一次性项目定制沉淀为可复用方法、契约与产品资产。</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">甲方内部服务交付团队</span><span class="fde-badge fde-badge--green">建中台</span></div>
<div class="fde-card__desc">适用于银行总行科技部、政务信息中心等团队，对齐 FDE 打法的验收口径、运营承接与内部能力回注机制。</div>
</div>
</div>

> **关联方法论站点（FDE-101）：** 本书聚焦“怎么练、怎么交付”，独立可读；如需查阅完整方法论体系与行业延伸资料，请访问 [FDE-101 在线站点](https://www.cloudzun.com/fde-course/)。

> [!NOTE] 数据口径声明
> 本站全部实操采用**课堂模拟数据**（虚构、脱敏、不含真实个人信息）。真实客户数据必须按数据分类分级与监管要求，在获批安全域内处理。
