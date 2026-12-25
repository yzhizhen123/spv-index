# SPV 上架协议（英文通用版 · GitHub 可直接托管）

个人开发者、无海外服务器、无个人网站 —— 这套文件就是按这个前提写的：**纯静态，丢进 GitHub Pages 就有 HTTPS 链接**，不需要服务器、不需要域名、不需要备案。

## 已发布（2026-12-12，全部实测 200）

| 用途 | 线上地址 |
|---|---|
| 仓库 | https://github.com/yzhizhen123/spv-index |
| 落地页 | https://yzhizhen123.github.io/spv-index/ |
| **隐私政策**（填 ASC 用） | https://yzhizhen123.github.io/spv-index/privacy-policy.html |
| 使用条款 / EULA | https://yzhizhen123.github.io/spv-index/terms-of-use.html |

三份页面均返回 `HTTP 200` + `content-type: text/html`，落地页两个链接可互相跳转。

改内容的方式：编辑 `privacy-policy.md` / `terms-of-use.md` → `python3 工具-md转html.py` → `git push`，约 1 分钟后线上更新。**不要直接改 HTML**，下次生成会被覆盖。

## 文件

| 文件 | 用途 | 是否需要上传 |
|---|---|---|
| `index.html` | 产品落地页（Hero/功能/截图/隐私/PRO，页脚链到下面两份法律文档） | 是 |
| `assets/` | 产品页截图（6 张英文，宽度 1400 JPEG，共约 650KB） | 是 |
| `privacy-policy.html` | **隐私政策**（App Store Connect 的 Privacy Policy URL 填这个） | 是 |
| `terms-of-use.html` | **使用条款 / EULA**（含订阅自动续费条款） | 是 |
| `privacy-policy.md` / `terms-of-use.md` | 同内容 Markdown 源，方便 GitHub 上阅读、留改动记录 | 可选 |
| `工具-md转html.py` | 改完 `.md` 后重跑，重新生成两份 HTML（样式统一） | 否 |

改文案的流程：编辑 `.md` → `python3 工具-md转html.py` → 提交。不要在 HTML 里直接改，否则下次生成会被覆盖。

## 发布到 GitHub Pages（约 3 分钟）

1. 新建一个**public** 仓库，名字随意，建议 `spv-index`。
2. 把本目录的 `index.html`、`privacy-policy.html`、`terms-of-use.html`（以及两个 `.md`）上传到仓库根目录。
3. 仓库 → **Settings → Pages** → Source 选 **Deploy from a branch** → Branch 选 `main`，目录选 **/ (root)** → Save。
4. 等 1 分钟左右，得到地址：
   - 落地页：`https://<你的用户名>.github.io/spv-index/`
   - 隐私政策：`https://<你的用户名>.github.io/spv-index/privacy-policy.html`
   - 使用条款：`https://<你的用户名>.github.io/spv-index/terms-of-use.html`

> 用 `github.io` 子域在国内访问可能不稳定，但 App Store 审核与海外用户访问没问题；审核方只需要能打开。

## 填到 App Store Connect 的位置

| 字段 | 填什么 |
|---|---|
| App 信息 → **隐私政策网址**（14 种语言各一处） | `https://<用户名>.github.io/spv-index/privacy-policy.html` |
| App 信息 → **许可协议**（License Agreement） | 留空用 Apple 标准 EULA，或粘贴 `terms-of-use.md` 全文 / 填上面的条款链接 |
| 版本页 → **支持网址**（Support URL） | 可用落地页 `https://<用户名>.github.io/spv-index/` |
| 应用内（设置页） | 「隐私政策」「使用条款」两个入口指向上面对应链接 |

⚠️ 隐私政策网址是**每个语言各一条**。同一份英文文件可以填 14 次，但 Apple 会检查语言一致性 —— 若某语言版本必须本地化，再按同结构补译（`工具-md转html.py` 可复用，加一个文件即可）。

⚠️ 订阅类 App：Apple 要求在**描述里**或**许可协议里**写明「订阅时长、价格、自动续费、如何取消」。这些条款已写进 `terms-of-use.md` 第 4 节，`index.html` 也链了；提交时把该链接放进审核备注更稳。

## 这份协议里已经写进去的事实（与代码一致）

- 无账号、无自建服务器，内容只在本机沙盒内
- 权限：相册、相机、麦克风、本地网络、Face ID／Touch ID、ATT（无通知权限：闯入警报只做应用内记录）
- 第三方：**Firebase Analytics**（使用统计）、**AdMob**（免费版广告）、**Apple**（支付）
- 备份只在用户自己发起（或开启自动备份后每天最多一次）时发生：App 内 iCloud 云盘备份（AES-256-GCM）、WebDAV（NAS／坚果云／Alist）、阿里云盘、iCloud 系统备份、局域网 Wi-Fi／FTP
- 订阅：月 $3.99（首月免费试用）/ 年 $16.99（无试用）/ 永久 $59.99；取消入口在 iOS 设置
- 无密码找回：忘密码即无法恢复（因为无服务器），已明确写入条款第 5 节

## 上线前要确认的三件事

1. **联系邮箱** `a26225737@gmail.com` 是否长期可用（这是 Apple 与用户唯一的联系方式，也是 GDPR 数据请求入口）。
2. **管辖法律**：现写「中华人民共和国法律」，并保留了消费者所在地强制保护的例外。若要改，改 `terms-of-use.md` 第 11 节一处即可。
3. **加密表述**：协议里只写「iOS Data Protection + 应用沙盒 + 密码锁」，没有声称 AES 加密 —— 因为代码里目前没有应用层加密实现（`isFileEncryption` 只有存储、没有读写逻辑）。商店描述里若写了 "encrypted"，两者会对不上，建议统一（详见项目总册第 05 节）。
