# SmartChains 官网 — Netlify 上线 + 绑定自有域名步骤

> 目标:把现成的静态站发布到网上,绑定你自己的域名,全程免费、无服务器维护。
> 部署文件:`smartchains-site.zip`(已帮你打包好,解压后就是要上传的内容)。

---

## 一、注册 Netlify

1. 打开 https://app.netlify.com
2. 用邮箱或 GitHub/Google 账号注册登录(免费,无需信用卡)

## 二、上传站点(拖拽上线)

1. 登录后打开 https://app.netlify.com/drop
2. 把 `smartchains-site.zip` **解压**,得到一个文件夹(里面有 index.html 等)
3. 把这个**文件夹**直接拖进网页里的上传区
4. 等待几秒,Netlify 会给你一个临时网址,形如 `https://随机名.netlify.app`
5. 点开确认页面显示正常(8 个页面、导航、图片都在)

> 之后要更新内容:在站点的 **Deploys** 页,把新文件夹再拖进去即可覆盖。

## 三、绑定你自己的域名

1. 在站点页面进入 **Domain management / Domains**
2. 点 **Add a domain**,输入你的域名(如 `smartchains.ai`),确认
3. Netlify 会显示需要配置的 DNS 记录,两种方式二选一:

   **方式 A:把 DNS 交给 Netlify 管理(最省事)**
   - Netlify 给你几个 nameserver(形如 `dns1.p01.nsone.net`)
   - 去你买域名的注册商后台,把域名的 **nameserver / 名称服务器** 改成这几个
   - 之后所有 DNS 都在 Netlify 里管,HTTPS 自动配好

   **方式 B:保留现有 DNS,只加记录(适合域名还有邮箱等其他用途)**
   - 主域名(`smartchains.ai`):按 Netlify 提示加一条 **A 记录** 指向它给的 IP
   - www 子域名:加一条 **CNAME** 指向 `随机名.netlify.app`

4. 保存后等 DNS 生效(几分钟到几小时)
5. HTTPS 证书 Netlify 会**自动签发**,无需手动操作

> 在哪改 DNS?就是你**买域名的那个平台**后台(GoDaddy / 阿里云 / Namecheap / Cloudflare 等)。
> 告诉我你的域名在哪买的,我可以给你那一家的具体点击路径。

---

## 四、上线前必处理:联系表单

`contact.html` 的表单目前是占位的(`REPLACE_WITH_FORM_ENDPOINT`),**现在提交不会真的发出**。

**推荐方案:用 Netlify 自带表单(免费,无需后端)**
- 免费额度:每月 100 次提交
- 提交内容会出现在 Netlify 后台,并可设置转发到你邮箱
- 需要对 `contact.html` 的 `<form>` 做两处小改动(加 `data-netlify="true"` 等)
- **这一步我可以帮你改好**,改完重新打包即可

---

## 五、其他上线前检查(来自 README)

- **法务**:`privacy.html` / `terms.html` 上线前请 Legal 过一遍
- **公司信息**:核对 `Searing Heat Limited`、各邮箱地址无误

---

## 费用小结

| 项目 | 费用 |
|------|------|
| Netlify 托管 | **免费**(个人 Starter 套餐) |
| HTTPS 证书 | 免费(自动) |
| 全球 CDN 加速 | 免费(自带) |
| 表单(Netlify Forms) | 免费 100 次/月 |
| 域名 | 你已有,只需续费 ≈ $10–15/年 |

**第一年额外支出:基本为 0(域名你已经有了)。**
