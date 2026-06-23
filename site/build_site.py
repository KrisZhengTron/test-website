#!/usr/bin/env python3
"""SmartChains 静态官网生成器（唯一数据源）。

把全站的 header / footer / <head> 模板和各页正文集中在这里，
生成 index / services / use-cases / security / company / contact / privacy / terms 八个页面。
改一处即可全站生效，避免手抄重复结构出错。

内容口径基于 WIX_SITE_CONTENT.md 最新版（已去 family-office 强绑定、弱化 risk/alert、强化边界）。
联系表单使用 Netlify Forms（部署到 Netlify 后零配置即可收表单）。

用法：python3 build_site.py  （只用标准库，无第三方依赖）
"""
from pathlib import Path

OUT_DIR = Path(__file__).parent

# ---------- 公共：<head> 模板 ----------
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<meta property="og:title" content="{{TITLE}}">
<meta property="og:description" content="{{DESC}}">
<meta property="og:image" content="assets/IMG-09.png">
<meta property="og:type" content="website">
<link rel="icon" href="assets/logo-icon-dark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
"""

# ---------- 公共：Header ----------
HEADER = """
<header class="site-header">
  <div class="container nav">
    <a class="brand" href="index.html">
      <svg class="logo-tile" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34D6C4"/><stop offset="1" stop-color="#0D9488"/></linearGradient></defs>
        <rect width="40" height="40" rx="11" fill="url(#lg)"/>
        <g fill="none" stroke="#04201c" stroke-width="3" stroke-linecap="round"><rect x="9" y="15.5" width="15" height="9" rx="4.5"/><rect x="16" y="15.5" width="15" height="9" rx="4.5"/></g>
      </svg>
      SmartChains
    </a>
    <ul class="nav-links">
      <li><a href="services.html">Services</a></li>
      <li><a href="use-cases.html">Use Cases</a></li>
      <li><a href="security.html">Security &amp; Trust</a></li>
      <li><a href="company.html">Company</a></li>
    </ul>
    <div class="nav-cta">
      <a class="btn btn-primary" href="contact.html">Contact Us</a>
      <button class="nav-toggle" aria-label="Toggle menu">
        <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>
"""

# ---------- 公共：Footer ----------
FOOTER = """
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="brand" href="index.html">
          <svg class="logo-tile" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <defs><linearGradient id="lgf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34D6C4"/><stop offset="1" stop-color="#0D9488"/></linearGradient></defs>
            <rect width="40" height="40" rx="11" fill="url(#lgf)"/>
            <g fill="none" stroke="#04201c" stroke-width="3" stroke-linecap="round"><rect x="9" y="15.5" width="15" height="9" rx="4.5"/><rect x="16" y="15.5" width="15" height="9" rx="4.5"/></g>
          </svg>
          SmartChains
        </a>
        <p>Bespoke digital asset monitoring, reporting and advisory workflow technology.</p>
      </div>
      <div class="footer-col"><h4>Services</h4><ul><li><a href="services.html">Monitoring</a></li><li><a href="services.html">Reporting</a></li><li><a href="services.html">Integrations</a></li></ul></div>
      <div class="footer-col"><h4>Use Cases</h4><ul><li><a href="use-cases.html">Portfolio Monitoring</a></li><li><a href="use-cases.html">DeFi Operations</a></li><li><a href="use-cases.html">Reporting Workflows</a></li><li><a href="use-cases.html">API Integrations</a></li></ul></div>
      <div class="footer-col"><h4>Company</h4><ul><li><a href="company.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div class="footer-col"><h4>Legal</h4><ul><li><a href="privacy.html">Privacy Policy</a></li><li><a href="terms.html">Terms of Service</a></li></ul></div>
    </div>
    <div class="footer-bottom">
      © 2026 SmartChains. SmartChains is operated by Searing Heat Limited. SmartChains provides technology integration, monitoring and reporting support only. We do not provide investment, legal or financial advice and do not custody, transfer, trade or manage client assets.
    </div>
  </div>
</footer>

<script src="main.js"></script>
</body>
</html>
"""

# ---------- 复用的 SVG 图标 ----------
IC_MONITOR = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M6 13l3-4 2.5 3L15 8l3 5"/><path d="M9 21h6"/></svg>'
IC_REPORT = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><path d="M9 17v-3M12 17v-5M15 17v-2"/></svg>'
IC_INTEGRATE = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><path d="M14 17.5l2 2 4-4"/></svg>'
IC_SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 4.5-3 7.5-8 9-5-1.5-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>'
IC_LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>'
IC_LAYERS = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/></svg>'
IC_KEY = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v4M21 12v3"/></svg>'
IC_USERS = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M16 19v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 19v-2a4 4 0 0 0-3-3.87"/></svg>'
IC_MIN = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12h8"/></svg>'


def icon_card(icon, title, body, boundary=None):
    tag = f'\n        <span class="boundary-tag">{boundary}</span>' if boundary else ''
    return f'''      <div class="card">
        <div class="icon">{icon}</div>
        <h3>{title}</h3>
        <p>{body}</p>{tag}
      </div>'''


def block(num, title, body):
    return f'''      <div class="block">
        <div class="num">{num}</div>
        <div><h3>{title}</h3><p>{body}</p></div>
      </div>'''


# ==================================================================
# 各页正文（文案对应 WIX_SITE_CONTENT.md 最新版）
# ==================================================================

HOME = """
<section class="hero">
  <div class="hero-bg" style="background-image:url('assets/IMG-01.png')"></div>
  <div class="container hero-inner">
    <span class="eyebrow">Digital asset monitoring technology</span>
    <h1>Bespoke monitoring for digital asset portfolios <span class="grad">built around client-authorized wallets.</span></h1>
    <p class="lead">SmartChains helps clients monitor wallets, DeFi positions and transaction activity through customized dashboards, review workflows, reports and licensed third-party risk data integrations.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="contact.html">Contact Us</a>
      <a class="btn btn-ghost" href="services.html">View Services</a>
    </div>
    <div class="trust-bar">
      <span class="trust-pill"><span class="dot"></span> Read-only monitoring</span>
      <span class="trust-pill"><span class="dot"></span> No custody or signing authority</span>
      <span class="trust-pill"><span class="dot"></span> Licensed third-party data integrations</span>
      <span class="trust-pill"><span class="dot"></span> Client-specific reporting workflows</span>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Company</span>
    <h2>A technology partner for digital asset monitoring</h2>
    <p class="lead" style="margin-bottom:44px">SmartChains is a digital asset monitoring and reporting technology brand operated by Searing Heat Limited. We support clients with bespoke monitoring, reporting and technical advisory workflows for on-chain assets.</p>
    <div class="grid grid-3">
""" + "\n".join([
    icon_card(IC_MONITOR, "Portfolio &amp; wallet monitoring", "Track client-authorized wallets, DeFi positions and treasury activity in a unified monitoring view.", "Read-only access only"),
    icon_card(IC_REPORT, "Asset reporting &amp; reconciliation", "Prepare client-specific position, activity and exception reports based on authorized wallet and transaction data.", "Not investment advice"),
    icon_card(IC_INTEGRATE, "Third-party data integration", "Integrate licensed blockchain intelligence and risk data into private dashboards and review workflows.", "No data resale"),
]) + """
    </div>
  </div>
</section>

<section class="section" style="background:var(--bg2);border-top:1px solid var(--border);border-bottom:1px solid var(--border)">
  <div class="container">
    <span class="eyebrow">Services</span>
    <h2>Customized workflows, not a generic data product</h2>
    <p class="lead" style="margin-bottom:36px">Our services are designed around each client's wallet structure, monitoring needs, reporting cadence and internal review process.</p>
    <ul class="feature-list">
      <li>Digital asset portfolio monitoring across client-authorized wallets and protocols</li>
      <li>DeFi position monitoring for lending, staking and liquidity positions</li>
      <li>Wallet and transaction screening workflows using licensed third-party blockchain intelligence providers</li>
      <li>Exception review and technical advisory workflow support</li>
      <li>Asset reporting and reconciliation support</li>
      <li>API integration, dashboard configuration and workflow automation</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Coverage</span>
    <h2>Built around client-approved wallets and protocols</h2>
    <div class="tag-wrap" style="margin-top:24px">
      <span class="tag">Ethereum</span><span class="tag">Tron</span><span class="tag">Arbitrum</span>
      <span class="tag">Base</span><span class="tag">Optimism</span><span class="tag">Polygon</span>
    </div>
    <div class="tag-wrap">
      <span class="tag alt">Aave</span><span class="tag alt">Compound</span><span class="tag alt">Lido</span>
      <span class="tag alt">EigenLayer</span><span class="tag alt">Morpho</span><span class="tag alt">Spark</span>
      <span class="tag alt">Wallet Monitoring</span><span class="tag alt">Treasury Reporting</span>
    </div>
    <p class="muted" style="font-size:.9rem;margin-top:8px">Coverage is configured based on each client's authorized wallets, reporting needs and licensed data availability.</p>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="cta-band">
      <h2>Interested in SmartChains?</h2>
      <p class="lead">Contact us to learn how SmartChains can support your digital asset monitoring and reporting workflows.</p>
      <a class="btn btn-primary" href="contact.html">Contact Us</a>
      <p class="assurance">Read-only monitoring · No custody · No client fund operations · No resale of vendor data · Operated by Searing Heat Limited</p>
    </div>
  </div>
</section>
"""

SERVICES = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Services</span>
    <h1>Services</h1>
    <p class="lead">Bespoke monitoring, reporting and integration services for on-chain assets.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="blocks">
""" + "\n".join([
    block(1, "Portfolio &amp; wallet monitoring", "Configure read-only monitoring for client-authorized wallets, treasury addresses and DeFi positions across supported chains and protocols."),
    block(2, "DeFi position monitoring", "Track lending, staking, liquidity and yield positions, including position health, unusual changes, protocol events and review items."),
    block(3, "Transaction review workflows", "Support wallet and transaction review processes using licensed third-party blockchain intelligence providers, internal data and client-approved policies."),
    block(4, "Asset reporting &amp; reconciliation", "Prepare client-specific reports covering balances, transaction activity, exceptions, position changes and review notes."),
    block(5, "Exception review workflows", "Organize relevant review items with context, status and supporting records for the appropriate internal team or advisor."),
    block(6, "API integration &amp; dashboards", "Integrate licensed third-party APIs, wallet data and reporting logic into bespoke dashboards and workflow tools."),
]) + """
    </div>
  </div>
</section>
<section class="section-sm">
  <div class="container">
    <div class="cta-band">
      <h2>Interested in SmartChains?</h2>
      <p class="lead">Contact us to learn how SmartChains can support your digital asset monitoring and reporting workflows.</p>
      <a class="btn btn-primary" href="contact.html">Contact Us</a>
      <p class="assurance">Read-only monitoring · No custody · No client fund operations · No resale of vendor data · Operated by Searing Heat Limited</p>
    </div>
  </div>
</section>
"""

USE_CASES = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Use Cases</span>
    <h1>Use Cases</h1>
    <p class="lead">Designed for teams that need visibility, control and defensible records for client-authorized digital asset portfolios.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="grid grid-2">
""" + "\n".join([
    icon_card(IC_USERS, "Family offices", "Monitor authorized wallets, DeFi positions and transaction activity across family-controlled entities with a private, low-noise operating view."),
    icon_card(IC_REPORT, "Private investment offices", "Support internal teams with reporting, reconciliation, review workflows and integration for digital asset portfolios."),
    icon_card(IC_LAYERS, "Affiliated investment entities", "Configure entity-specific reporting and review workflows for related holding companies, funds or treasury vehicles."),
    icon_card(IC_MONITOR, "Advisors and technical review teams", "Provide technical dashboards and evidence trails that help internal teams, external advisors and service providers review activity efficiently."),
]) + """
    </div>
    <p class="muted" style="margin-top:28px;max-width:780px">SmartChains provides technology and review support. We do not make investment decisions, provide legal opinions, custody assets, operate client funds or replace the client's regulated service providers.</p>
  </div>
</section>
"""

SECURITY = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Security &amp; Trust</span>
    <h1>Security &amp; Trust</h1>
    <p class="lead">Private capital requires clear boundaries, careful access control and defensible data handling.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="grid grid-3">
""" + "\n".join([
    icon_card(IC_SHIELD, "Read-only by design", "We monitor public blockchain addresses and client-authorized data feeds. We do not request private keys, seed phrases or signing rights."),
    icon_card(IC_LOCK, "No custody or transaction authority", "SmartChains cannot move, trade, pledge, stake or transfer client assets."),
    icon_card(IC_LAYERS, "Client-specific configuration", "Wallet lists, reports and review rules are configured for each client engagement and kept separate from other clients."),
    icon_card(IC_INTEGRATE, "Licensed data integrations", "Third-party blockchain intelligence data is used only according to applicable vendor contracts and client-approved workflows."),
    icon_card(IC_KEY, "Access control &amp; auditability", "Dashboards and reports are designed with role-based access, operational logs and review records where required."),
    icon_card(IC_MIN, "Data minimization", "We collect and process only the information required to deliver monitoring, reporting and workflow support."),
]) + """
    </div>
  </div>
</section>
"""

COMPANY = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Company</span>
    <h1>About SmartChains</h1>
    <p class="lead">SmartChains is operated by Searing Heat Limited.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="split">
      <div>
        <ul class="info-list">
          <li><h3>Company profile</h3><p>SmartChains provides bespoke digital asset monitoring, reporting and technology integration services.</p></li>
          <li><h3>Our role</h3><p>We help clients make licensed third-party blockchain intelligence, wallet data and review records usable inside private monitoring and reporting workflows.</p></li>
          <li><h3>Our boundary</h3><p>We are not an exchange, custodian, broker, payment processor, asset manager or blockchain intelligence data vendor.</p></li>
          <li><h3>Get in touch</h3><p>For product inquiries, partnerships or business questions, reach us at <a href="mailto:contact@smartchains.ai">contact@smartchains.ai</a>.</p></li>
        </ul>
      </div>
      <div><img src="assets/IMG-09.png" alt="SmartChains brand visual"></div>
    </div>
  </div>
</section>
"""

CONTACT = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Contact</span>
    <h1>Contact SmartChains</h1>
    <p class="lead">Interested in our product or services? Please contact us below.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="split" style="align-items:start">
      <div class="form-card">
        <!-- Netlify Forms：部署到 Netlify 后自动识别。提交进 Netlify 后台 + 可设邮件通知到 contact@smartchains.ai。 -->
        <form id="contact-form" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thank-you.html">
          <input type="hidden" name="form-name" value="contact">
          <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
          <div class="field"><label>Full name <span class="req">*</span></label><input type="text" name="full_name" required></div>
          <div class="field"><label>Work email <span class="req">*</span></label><input type="email" name="work_email" required></div>
          <div class="field"><label>Organization <span class="req">*</span></label><input type="text" name="organization" required></div>
          <div class="field"><label>Inquiry type <span class="req">*</span></label>
            <select name="inquiry_type" required>
              <option value="" disabled selected>Select an option</option>
              <option>Product inquiry</option>
              <option>Partnership</option>
              <option>Business question</option>
              <option>Other</option>
            </select>
          </div>
          <div class="field"><label>Message <span class="req">*</span></label><textarea name="message" required></textarea></div>
          <button class="btn btn-primary" type="submit">Submit inquiry</button>
        </form>
        <p class="assurance" style="text-align:left">Operated by Searing Heat Limited · Read-only services · No custody · No resale of vendor data</p>
      </div>
      <div>
        <ul class="info-list">
          <li><h3>Email</h3><p><a href="mailto:contact@smartchains.ai">contact@smartchains.ai</a></p></li>
          <li><h3>Privacy</h3><p><a href="mailto:privacy@smartchains.ai">privacy@smartchains.ai</a></p></li>
          <li><h3>Legal</h3><p><a href="mailto:legal@smartchains.ai">legal@smartchains.ai</a></p></li>
          <li><h3>Operator</h3><p>SmartChains is operated by Searing Heat Limited.</p></li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""

THANKYOU = """
<section class="section" style="padding:120px 0">
  <div class="container center">
    <span class="eyebrow">Contact</span>
    <h1 style="font-size:clamp(1.8rem,4vw,2.6rem);margin-bottom:14px">Thank you. Your inquiry has been received.</h1>
    <p class="lead">We will get back to you at the email you provided.</p>
    <p style="margin-top:26px"><a class="btn btn-primary" href="index.html">Back to home</a></p>
    <p class="assurance">Operated by Searing Heat Limited · Read-only services · No custody · No resale of vendor data</p>
  </div>
</section>
"""

PRIVACY = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Legal</span>
    <h1>Privacy Policy</h1>
    <p class="updated">Last updated: June 2026</p>
  </div>
</section>
<section class="section doc" style="padding-top:8px">
  <div class="container" style="max-width:820px">
    <ol>
      <li><strong>Data we process.</strong> We may process company contact information, authorized wallet addresses, public on-chain data, client-provided records, reporting inputs and usage logs. We do not collect private keys, seed phrases or signing credentials.</li>
      <li><strong>How we use data.</strong> We use data to provide monitoring, reporting, review workflow support, technical integration, service administration and security. Where third-party blockchain intelligence providers are used, data is processed subject to applicable vendor contracts and client-approved workflows.</li>
      <li><strong>Data isolation &amp; retention.</strong> Client information is handled separately for each engagement. We retain data for the duration required to provide the service, comply with legal obligations and maintain operational records.</li>
      <li><strong>Your rights.</strong> Subject to applicable law, you may request access, correction or deletion of personal data. Contact us using the details on this site.</li>
      <li><strong>Contact.</strong> Questions about this policy can be sent to <a href="mailto:privacy@smartchains.ai">privacy@smartchains.ai</a>.</li>
    </ol>
  </div>
</section>
"""

TERMS = """
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Legal</span>
    <h1>Terms of Service</h1>
    <p class="updated">Last updated: June 2026</p>
  </div>
</section>
<section class="section doc" style="padding-top:8px">
  <div class="container" style="max-width:820px">
    <ol>
      <li><strong>The service.</strong> SmartChains provides technology integration, monitoring, reporting and operational workflow support for digital asset activities. The service is read-only and does not custody, transfer, trade, stake or manage any assets.</li>
      <li><strong>Information only.</strong> Reports, dashboards and review records are informational and operational in nature. Final investment, legal, compliance and operational decisions rest with the client and their advisors.</li>
      <li><strong>Third-party data.</strong> Where licensed third-party blockchain intelligence providers are used, such data is used only as permitted by the applicable vendor agreements and is not resold or redistributed as a standalone data product.</li>
      <li><strong>Acceptable use.</strong> Clients may only monitor addresses and data they are authorized to monitor. The service may not be used to facilitate illegal activity or circumvent sanctions.</li>
      <li><strong>Contact.</strong> Questions about these terms can be sent to <a href="mailto:legal@smartchains.ai">legal@smartchains.ai</a>.</li>
    </ol>
  </div>
</section>
"""

# ---------- 页面清单 ----------
PAGES = {
    "index.html": (
        "SmartChains — Digital Asset Monitoring & Reporting Technology",
        "Bespoke digital asset monitoring, reporting and technology integration services. Operated by Searing Heat Limited.",
        HOME,
    ),
    "services.html": (
        "Services — SmartChains",
        "Bespoke monitoring, reporting and integration services for on-chain assets.",
        SERVICES,
    ),
    "use-cases.html": (
        "Use Cases — SmartChains",
        "Digital asset monitoring and reporting use cases for family offices, private investment offices and affiliated investment entities.",
        USE_CASES,
    ),
    "security.html": (
        "Security & Trust — SmartChains",
        "Read-only by design, no custody, client-specific configuration and licensed data integrations.",
        SECURITY,
    ),
    "company.html": (
        "About — SmartChains",
        "SmartChains is a digital asset monitoring and reporting technology brand operated by Searing Heat Limited.",
        COMPANY,
    ),
    "contact.html": (
        "Contact — SmartChains",
        "Contact SmartChains for product inquiries, partnerships or business questions.",
        CONTACT,
    ),
    "thank-you.html": (
        "Thank you — SmartChains",
        "Your inquiry has been received.",
        THANKYOU,
    ),
    "privacy.html": (
        "Privacy Policy — SmartChains",
        "How SmartChains processes, isolates and retains data for digital asset monitoring and reporting services.",
        PRIVACY,
    ),
    "terms.html": (
        "Terms of Service — SmartChains",
        "Terms governing SmartChains read-only monitoring, reporting and integration services.",
        TERMS,
    ),
}


def render(title, desc, body):
    head = HEAD.replace("{{TITLE}}", title).replace("{{DESC}}", desc)
    return head + HEADER + body + FOOTER


def main():
    for fname, (title, desc, body) in PAGES.items():
        (OUT_DIR / fname).write_text(render(title, desc, body), encoding="utf-8")
        print(f"已生成: {fname}")


if __name__ == "__main__":
    main()
