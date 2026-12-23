---
hide:
  - navigation
  - toc
---

<div class="fde-hero" markdown="1">
<div class="fde-hero__main" markdown="1">
<span class="fde-hero__eyebrow">FDE-102 · FDE 实战教材与实验一体化站点</span>
<h1 class="fde-hero__title">FDE 实战：Echo 与 Delta 的交付之道</h1>
<p class="fde-hero__subtitle">把问题变成答案，把定制变成能力。以 <strong>PPT（人员 · 流程 · 技术）</strong>为骨架、<strong>Echo（主责判断）↔ Delta（主责施工）</strong>为双角色，围绕<strong>能力回注飞轮</strong>与西岭市民服务平台，走完从需求发现到价值落地与能力沉淀的完整闭环。</p>
<div class="fde-hero__actions" markdown="1">
[开始阅读教科书](textbook/00_导读与体例说明.md){ .fde-btn .fde-btn--primary }
[进入实验中心](labs/README.md){ .fde-btn .fde-btn--secondary }
[启动交互向导](wizards/index.md){ .fde-btn .fde-btn--amber }
</div>
</div>
<div class="fde-hero__flywheel">
  <div class="fde-hero__panel-title">FDE 核心引擎 · 能力回注飞轮</div>
  <svg class="fde-flywheel__svg" viewBox="0 0 420 320" role="img" aria-label="FDE 能力回注飞轮：现场解决问题、能力回注、下个项目复用、平台持续变强">
    <defs>
      <marker id="fw-arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="var(--blue)"></path>
      </marker>
      <marker id="fw-arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="var(--green)"></path>
      </marker>
      <marker id="fw-arrow-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="var(--amber)"></path>
      </marker>
    </defs>
    <circle cx="210" cy="160" r="66" fill="none" stroke="var(--line)" stroke-width="1.2" stroke-dasharray="3 4"></circle>
    <circle cx="210" cy="160" r="44" fill="var(--bg2)" stroke="var(--blue)" stroke-width="1.5"></circle>
    <text x="210" y="156" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">能力回注飞轮</text>
    <text x="210" y="173" text-anchor="middle" font-size="9.5" fill="var(--mute)">从卖人力到卖能力</text>
    <path d="M 290 40 Q 348 46 348 130" fill="none" stroke="var(--blue)" stroke-width="1.8" marker-end="url(#fw-arrow-blue)"></path>
    <path d="M 348 186 Q 348 274 294 280" fill="none" stroke="var(--green)" stroke-width="1.8" marker-end="url(#fw-arrow-green)"></path>
    <path d="M 130 280 Q 72 274 72 190" fill="none" stroke="var(--green)" stroke-width="1.8" marker-end="url(#fw-arrow-green)"></path>
    <path d="M 72 134 Q 72 46 126 40" fill="none" stroke="var(--amber)" stroke-width="1.8" marker-end="url(#fw-arrow-amber)"></path>
    <rect x="132" y="14" width="156" height="48" rx="8" fill="var(--bg2)" stroke="var(--blue)" stroke-width="1.4"></rect>
    <text x="210" y="34" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">01 现场解决问题</text>
    <text x="210" y="51" text-anchor="middle" font-size="9.5" fill="var(--mute)">Echo 定问题 · Delta 交付</text>
    <rect x="284" y="136" width="128" height="48" rx="8" fill="var(--bg2)" stroke="var(--green)" stroke-width="1.4"></rect>
    <text x="348" y="156" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">02 能力回注</text>
    <text x="348" y="173" text-anchor="middle" font-size="9.5" fill="var(--mute)">组件与语义沉淀</text>
    <rect x="132" y="258" width="156" height="48" rx="8" fill="var(--bg2)" stroke="var(--green)" stroke-width="1.4"></rect>
    <text x="210" y="278" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">03 下个项目复用</text>
    <text x="210" y="295" text-anchor="middle" font-size="9.5" fill="var(--mute)">碎石路 → 铺装公路</text>
    <rect x="8" y="136" width="128" height="48" rx="8" fill="var(--bg2)" stroke="var(--amber)" stroke-width="1.4"></rect>
    <text x="72" y="156" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">04 平台持续变强</text>
    <text x="72" y="173" text-anchor="middle" font-size="9.5" fill="var(--mute)">价值 × 杠杆双驱</text>
  </svg>
  <div class="fde-flywheel__foot">价值更大 × 交付更轻 → 交付边际成本沿经验曲线递减</div>
</div>
</div>

## 核心方法论：PPT × 能力回注

### PPT 三维度

<p class="fde-method-lead">一次企业级交付绝不只是部署一套软件，而是对人员、流程、技术的同步改造——<strong>People 是根、Process 是脉、Technology 是器</strong>，顺序不可颠倒（此处 PPT 指 People–Process–Technology，而非演示文稿）。</p>

<div class="fde-grid" markdown="1">
<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">People · 人员与组织</span><span class="fde-badge fde-badge--green">是根</span></div>
<div class="fde-card__desc">客户侧对齐决策者、冠军用户与自运营团队；己方侧由 <strong>Echo（判断）↔ Delta（施工）</strong> 结对作战，坚持“人做判断，AI 执行”。</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">Process · 业务与交付流程</span><span class="fde-badge fde-badge--amber">是脉</span></div>
<div class="fde-card__desc">沿 <strong>Discovery → Prototype → Build → Scale</strong> 四阶段推进，每阶段以 Stage Gate 证据放行与止损，先找对问题再快速证明。</div>
</div>

<div class="fde-card" markdown="1">
<div class="fde-card__head"><span class="fde-card__title">Technology · 技术与平台底座</span><span class="fde-badge fde-badge--blue">是器</span></div>
<div class="fde-card__desc">遵循 LLM 能力金字塔“从最简单开始”（分类 → RAG → 工作流 → 受控 Agent），技术方案永远服务于业务价值与合规边界。</div>
</div>
</div>

### 能力回注：从“碎石路”到“铺装公路”

<p class="fde-method-lead">FDE 与传统项目外包的分水岭在于<strong>能力回注</strong>。客户现场的非标定制（碎石路）不会止步于单次交付，而是将可复用的<strong>代码组件</strong>与<strong>业务语义内容</strong>（对象、关系、动作与治理规则）持续反哺进平台，固化为后续项目开箱复用的“铺装公路”。</p>

<div class="fde-loop">
  <div class="fde-loop__step">
    <div class="fde-loop__tag">STEP 01</div>
    <div class="fde-loop__name">识别</div>
    <p class="fde-loop__desc">锁定跨客户高频痛点与通用业务语义，拒绝把低通用定制塞进平台。</p>
  </div>
  <div class="fde-loop__step fde-loop__step--green">
    <div class="fde-loop__tag">STEP 02</div>
    <div class="fde-loop__name">抽象</div>
    <p class="fde-loop__desc">剥离客户专名与非标逻辑，抽离为可配置通用组件与业务本体。</p>
  </div>
  <div class="fde-loop__step fde-loop__step--green">
    <div class="fde-loop__tag">STEP 03</div>
    <div class="fde-loop__name">集成</div>
    <p class="fde-loop__desc">标准化并入平台底座，纳入统一接口、权限与工程质量规范。</p>
  </div>
  <div class="fde-loop__step fde-loop__step--accent">
    <div class="fde-loop__tag">STEP 04</div>
    <div class="fde-loop__name">验证</div>
    <p class="fde-loop__desc">在第二场景或第二客户验证复用效果，确认飞轮杠杆真实提升。</p>
  </div>
</div>

<p class="fde-reinject-link" markdown="1">[深入阅读第 2–3 章：能力回注飞轮与 PPT 方法论 →](textbook/第03章_FDE交付四阶段与能力回注.md)</p>

## 适用读者与关联站点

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
