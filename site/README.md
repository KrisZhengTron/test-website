# SmartChains 官网 — 静态站点

由资料包 [`WIX_SITE_CONTENT.md`](../WIX_SITE_CONTENT.md) 的文案生成的多页、响应式、深色主题静态网站，可直接部署到任意静态托管平台。

## 目录结构

```
site/
├─ index.html / services.html / use-cases.html / security.html
├─ company.html / contact.html / privacy.html / terms.html
├─ styles.css          # 全站样式（品牌色/响应式）
├─ main.js             # 移动端菜单、当前页高亮、表单占位处理
├─ build_site.py       # 页面生成器（唯一数据源，改这里再重新生成）
└─ assets/             # IMG-01(hero) / IMG-08(favicon) / IMG-09(OG)
```

## 本地预览

```bash
cd smartchains/site
python3 -m http.server 8123
# 浏览器打开 http://localhost:8123
```

## 修改内容

所有文案、导航、页脚、图标都集中在 `build_site.py`。改完后重新生成：

```bash
python3 build_site.py
```

不要直接手改 `*.html`，否则下次生成会被覆盖。

## 部署（任选其一，都免费且自带 HTTPS）

- **Cloudflare Pages**：连接 Git 仓库或直接上传 `site/` 目录。
- **Netlify**：把 `site/` 文件夹拖到 https://app.netlify.com/drop 即可。
- **GitHub Pages**：把 `site/` 内容推到仓库，开启 Pages。

部署后在平台的 Custom domain 里绑定 `smartchains.ai`，按提示在 DNS 加 CNAME / A 记录。

## ⚠️ 上线前必做

1. **联系表单后端**：`contact.html` 里 `<form action="REPLACE_WITH_FORM_ENDPOINT">` 是占位。
   静态站没有后端，需接一个表单服务，例如 [Formspree](https://formspree.io)：
   注册后把 `action` 换成它给的 endpoint（形如 `https://formspree.io/f/xxxx`），
   表单即会把提交转发到 `contact@smartchains.ai`。
2. **法务审核**：`privacy.html` / `terms.html` 上线前请 Legal 过一遍（资料包第 7、12 节要求）。
3. **公司信息核对**：确认 `Searing Heat Limited`、各邮箱、business activity 表述无误。

## 关于图片（合规说明）

按资料包第 10、12 节红线筛选：

| 图 | 用途 | 状态 |
|----|------|------|
| IMG-01 | Hero 背景 | ✅ 已用 |
| IMG-08 | favicon | ✅ 已用 |
| IMG-09 | About 配图 / OG 分享图 | ✅ 已用 |
| IMG-05/06 | 监控/报告图标 | 未用（改用统一内联 SVG 图标） |
| IMG-02 / IMG-03 | 旧产品化 dashboard | ❌ 含 risk score 等，资料包已标注不建议 |
| **IMG-04** | 工作流图 | ❌ 右侧含红色骷髅/危险节点，暗示"非法/制裁地址分类"，违反第 12 节红线 |
| **IMG-07** | 集成图标 | ❌ 天平+放大镜（司法/合规意象），与"非合规服务商"定位冲突 |

三个服务卡片图标改用 teal/blue 描边的内联 SVG，风格统一、无合规歧义。
如需更换为重新生成的中性 dashboard mockup，放进 `assets/` 后在对应页面引用即可。
