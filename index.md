---
hide:
  - navigation
  - toc
---

<div class="fde-hero" markdown="1">
<span class="fde-hero__eyebrow">FDE-102 · 一体化实战站点</span>
<h1 class="fde-hero__title">FDE 实战：Echo 与 Delta 的交付之道</h1>
<p class="fde-hero__subtitle">把问题变成答案，把定制变成能力。以 <strong>Echo（主责判断）↔ Delta（主责施工）</strong> 双角色分工与<strong>西岭市民服务平台</strong>单案例贯穿，一站式汇集教科书、实验手册、交互向导与随书资源。</p>
<div class="fde-hero__actions" markdown="1">
[开始阅读教科书](textbook/00_导读与体例说明.md){ .fde-btn .fde-btn--primary }
[打开实验手册](labs/README.md){ .fde-btn .fde-btn--ghost }
[启动交互向导](wizards/index.md){ .fde-btn .fde-btn--copper }
</div>
</div>

## 三天闭环 · 总分总路径

<div class="fde-loop">
  <div class="fde-loop__step">
    <div class="fde-loop__tag">DAY 1 · 【总】需求与框架</div>
    <div class="fde-loop__name">实操一 · 需求调研</div>
    <p class="fde-loop__desc">Echo 梳理干系人、数据资产与四类风险，输出《解决方案框架》与优先级排序。</p>
  </div>
  <div class="fde-loop__step">
    <div class="fde-loop__tag">DAY 2 · 【分】单点 MVP</div>
    <div class="fde-loop__name">实操二 · 三 · 四</div>
    <p class="fde-loop__desc">诉求智能分类器、政策法规 RAG 问答、工单分级路由工作流，按 gstack 八环节迭代验收。</p>
  </div>
  <div class="fde-loop__step">
    <div class="fde-loop__tag">DAY 2–3 · 进阶与生产</div>
    <div class="fde-loop__name">实操四B · Scale</div>
    <p class="fde-loop__desc">可选受控协同 Agent 桥梁，并完成私有化部署、客户接管、价值测算与能力回注设计。</p>
  </div>
  <div class="fde-loop__step fde-loop__step--accent">
    <div class="fde-loop__tag">DAY 3 · 【总】证据与决策</div>
    <div class="fde-loop__name">实操五 · 综合评审</div>
    <p class="fde-loop__desc">两层验收表、能力回注四步法、下一阶段决策单与面向决策层的十页汇报。</p>
  </div>
</div>

## 快速入口

<div class="fde-grid" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">教科书正文</span><span class="fde-badge fde-badge--teal">导读 + 16 章</span></div>
<div class="fde-card__desc">方法论、双角色协作、RAG / Agent 工程纪律、私有化与生产化、组织采纳与价值汇报，独立可读。</div>
<div class="fde-card__link" markdown="1">[进入导读与体例 →](textbook/00_导读与体例说明.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">实验手册</span><span class="fde-badge fde-badge--teal">学员正式册</span></div>
<div class="fde-card__desc">覆盖实操一至五、实操四B、迁移复盘与 gstack 八环节标准流程，承载步骤、契约与客户需求材料。</div>
<div class="fde-card__link" markdown="1">[浏览实验手册 →](labs/README.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">交互向导</span><span class="fde-badge fde-badge--copper">7 个离线工具</span></div>
<div class="fde-card__desc">角色沙盘、提示词组装向导与项目工作台，支持浏览器自动保存草稿与 JSON 导入导出。</div>
<div class="fde-card__link" markdown="1">[打开向导中心 →](wizards/index.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">环境准备</span><span class="fde-badge fde-badge--slate">开课必读</span></div>
<div class="fde-card__desc">Python 3.11+ 与工具链自检、依赖锁定清单、国内镜像配置以及常见故障排查方案。</div>
<div class="fde-card__link" markdown="1">[查看环境自检 →](resources/environment/environment-check.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">模板与认证量规</span><span class="fde-badge fde-badge--slate">随书资源</span></div>
<div class="fde-card__desc">6 份可直接套用的权威交付模板、八项能力总量规、个人评价与平行迁移案例。</div>
<div class="fde-card__link" markdown="1">[浏览资源总览 →](resources/README.md)</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">实操三政策语料包</span><span class="fde-badge fde-badge--copper">ZIP 下载</span></div>
<div class="fde-card__desc">一次性下载 5 份政策测试语料（社保、医保、保障性住房、户籍迁移、就业创业补贴）。</div>
<div class="fde-card__link" markdown="1"><a href="labs/lab3-policy-docs/Lab3-policy-docs.zip" download>下载 Lab3-policy-docs.zip →</a></div>
</div>
</div>

## 四条交付红线

任一红线在交付物中被系统性违反，对应实操或认证将直接不通过：

<div class="fde-grid fde-grid--4">
  <div class="fde-redline">
    <div class="fde-redline__num">REDLINE 01</div>
    <div class="fde-redline__title">数据不出域</div>
    <p class="fde-redline__desc">课堂仅用虚构脱敏数据；真实业务数据必须在获批安全域内处理。</p>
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
    <div class="fde-redline__title">人做判断，AI 负责执行</div>
    <p class="fde-redline__desc">目标定义、验收拍板与对外承诺由人承担，AI 负责起草与执行。</p>
  </div>
</div>

## 全书结构一览

| 篇目 | 章节范围 | 核心内容 |
| :--- | :--- | :--- |
| **导读与体例** | 00 | 使用方法、读者画像、四条红线、认证评价蓝图与全书体例 |
| **第一篇 · 方法与认知** | 第 1–6 章 | FDE 定义与价值、交付四阶段与能力回注、Echo / Delta 分工、Echo 工作法、实操一 |
| **第二篇 · 实战演练** | 第 7–12 章 | Delta 工作法与工程纪律、实操二（分类器）、RAG 方法与实操三、Agent 边界与实操四 |
| **第三篇 · 生产与价值化** | 第 13–16 章 | 私有化部署与微调、Delta 生产化、Echo 价值化与能力回注、实操五综合收口 |

## 读者画像与关联站点

<div class="fde-grid fde-grid--2" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">服务提供方（乙方 / 独立服务商）</span><span class="fde-badge fde-badge--teal">卖能力</span></div>
<div class="fde-card__desc">建立“判断—施工—验收—回注”的可复制交付体系，把一次性项目定制沉淀为可复用的方法、契约与产品资产。</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">甲方内部服务交付团队</span><span class="fde-badge fde-badge--slate">建中台</span></div>
<div class="fde-card__desc">适用于银行总行科技部、政务信息中心等团队，对齐 FDE 打法的验收口径、运营承接与内部能力回注机制。</div>
</div>
</div>

> **关联方法论站点（FDE-101）：** 本书聚焦“怎么练、怎么交付”，独立可读；如需查阅完整方法论体系与行业延伸资料，请访问 [FDE-101 在线站点](https://www.cloudzun.com/fde-course/)（同源不同书，按需查阅）。

> [!NOTE] 数据口径声明
> 本站全部实操采用**课堂模拟数据**（虚构、脱敏、不含真实个人信息）。真实客户数据必须按数据分类分级与监管要求，在获批安全域内处理。
