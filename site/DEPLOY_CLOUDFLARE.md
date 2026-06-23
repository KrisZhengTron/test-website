# SmartChains · Cloudflare Pages 部署流程

把这套静态站部署到 Cloudflare Pages（免费、带宽无限、自带 HTTPS）。

---

## A. 部署前准备（2 件事）

### 1) 联系表单改成指向你自己的后端 ⚠️ 必做
现在 `contact.html` 是 **Netlify Forms** 写法（`data-netlify` 等），在 Cloudflare **不生效**。
改成 POST 到你们自己的接口：
```html
<form id="contact-form" action="https://你们的接口地址/contact" method="POST">
  ...字段保持不变...
</form>
```
- POST 到不同域名的接口要在后端**允许 CORS**。
- 提交成功后想跳转到致谢页：后端处理完重定向到 `/thank-you.html`，或前端用 fetch 提交后再跳。

### 2)（可选）整理一个干净的上线文件夹
直接上传 `site/` 也能用，但里面有源文件/中间产物（`build_site.py`、`*.md`、`*.svg.png`、`embed_home.html`），公开站点不必暴露。
建议只上线这些：`*.html`、`styles.css`、`main.js`、`assets/`（图片）。

---

## B. 部署到 Cloudflare Pages（Direct Upload，最简单，不用 Git）

1. 注册/登录 https://dash.cloudflare.com
2. 左侧 **Workers & Pages → Create application → Pages → Upload assets**。
3. 项目命名，例如 `smartchains` → Create。
4. 把准备好的**网站文件夹整个拖进去**上传 → **Deploy site**。
5. 几十秒后得到免费网址 **`https://smartchains.pages.dev`**，打开即可访问（自带 HTTPS）。

> 不需要先有域名，pages.dev 立刻能用。

---

## C. 绑定自定义域名 smartchains.ai

### 方案 1（推荐，最顺）：把域名 DNS 交给 Cloudflare 管理
1. Cloudflare 控制台 → **Add a site** → 输入 `smartchains.ai` → 选 **Free** 计划。
2. Cloudflare 会给你 **2 个 nameserver**；到你域名的注册商处（Wix 或实际注册商）把 nameserver 改成这两个。
3. 等生效（几分钟~几小时，Cloudflare 会显示 Active）。
4. 回到 Pages 项目 → **Custom domains → Set up a custom domain** → 添加 `smartchains.ai` 和 `www.smartchains.ai` → Cloudflare **自动配解析 + 签发 SSL**。

### 方案 2：DNS 留在原处
- 在原 DNS 加记录指向 `smartchains.pages.dev`：
  - `www` → CNAME → `smartchains.pages.dev`
  - 根域 `smartchains.ai` → 需要注册商支持 **CNAME flattening / ALIAS**，否则做不了根域。
- 所以**方案 1 更省事**（根域、SSL、跳转都自动）。

> 注意：域名是在 Wix 买的没关系，DNS 指到哪由你决定，不必留在 Wix 托管。把 nameserver 搬到 Cloudflare 后，Wix 的托管套餐就闲置（域名本身还是你的）。

---

## D. 后续更新

- 改了内容 → 项目里再次 **Upload assets** 覆盖部署；或连 Git 仓库后 `git push` 自动部署。
- 每次部署都是独立版本，**可一键回滚**。
- 免费版唯一限制是**构建 500 次/月**；就算用完，**已上线的站照常访问**，只是暂时发不了新版本。

---

## E. 上线后检查清单

- [ ] 各页能打开、导航正常、深色背景无白闪
- [ ] favicon 显示（`assets/logo-icon-dark.png`）
- [ ] 联系表单提交能进你们后端、能收到/存下
- [ ] `smartchains.ai` 和 `www` 都能访问、HTTPS 正常（小绿锁）
- [ ] 法务页（Privacy/Terms）已让 Legal 过目
- [ ] 全站文案对照红线（无供应商名、无虚假数字、operated by Searing Heat Limited）
