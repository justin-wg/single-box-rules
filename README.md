# single-box-rules

**本项目基于 [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules)。** 规则内容由上游维护。本仓库将上游发布的 14 份 Clash 规则集转换为 sing-box 的二进制规则集（`.srs`）和可读源码（`.json`），供 Hiddify 和其他支持 sing-box 远程规则集的客户端使用。

## 一键导入 Hiddify

[打开公共导入助手](https://justin-wg.github.io/single-box-rules/) · [下载离线版 HTML](https://github.com/justin-wg/single-box-rules/raw/refs/heads/main/import/hiddify.html)

从 14 份规则中勾选需要的项目，选择 jsDelivr 或 GitHub Raw，再点击「打开 Hiddify」。默认勾选 7 项。Google 列表按上游说明标为「慎用」，默认不选；手动勾选后沿用上游白名单示例中的代理出站。未勾选的规则不会加入自选文件。

如客户端未弹出提示，可用「复制链接」搭配 Hiddify 的「从剪贴板导入规则」，或「下载 JSON」搭配「从文件导入规则」。两项都在「设置 → 路由 → ⋮」菜单中。远程 SRS 会定期刷新，只需导入一次。

**导入会替换现有自定义路由列表，保留节点订阅。** 如需备份，请先在同一菜单中保存规则到文件。所选规则按页面顺序排在内置规则之前。导入包将内置规则放在末尾，并采用 Hiddify 默认开关：局域网与地区直连开启，系统服务直连与广告拦截关闭；地区为「其他」时，客户端会省略地区规则。[Hiddify 5.9.15 导入实现](https://github.com/hiddify/hiddify-app/blob/v5.9.15/lib/features/route_rules/notifier/rules_notifier.dart)

也可直接下载包含全部 14 项的固定预设，其中 7 项启用、Google 关闭：[jsDelivr 规则源](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@main/import/hiddify-cdn.json) · [GitHub Raw 规则源](https://raw.githubusercontent.com/justin-wg/single-box-rules/main/import/hiddify-raw.json)。

## 原生 sing-box 配置

原生 sing-box 可将以下 JSON 的 `route.rule_set` 和 `route.rules` 合并到现有配置，将路由规则放在兜底规则之前。片段包含与 Hiddify 预设默认启用的 7 项相同的策略，使用 `direct` 和 `proxy` 两个出站标签，请按现有配置的实际标签调整。适用于支持规则动作的 sing-box 1.11 及以上版本。[jsDelivr 加速](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@main/import/sing-box-cdn.json) · [GitHub Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/main/import/sing-box-raw.json)

## 在 Hiddify 中单独添加规则

1. 打开 **设置 → 路由**，点 **＋** 添加规则。
2. 选择匹配后的出站，在 **URLset** 中粘贴下表的 **SRS** 链接。例如，拦截广告可选择 **Block**，使用 `reject` 这一行；国内直连可选择 **Direct**，使用 `direct`。
3. 保存后按需要调整顺序。Hiddify 从上到下匹配，优先让拦截规则命中时，将其放在宽泛的直连或代理规则前面。

每份规则可独立使用。Hiddify 按客户端自己的周期刷新，发布和设备刷新之间可能有延迟。[Hiddify 路由说明](https://hiddify.com/app/Routing-in-Hiddify-app/)

## 规则下载地址

复制 **Raw** 或 **jsDelivr** 的链接地址即可。两种地址均指向 `release` 分支，jsDelivr 的缓存可能稍晚刷新。

| 规则 | 匹配内容 | SRS · GitHub Raw | SRS · jsDelivr | JSON · GitHub Raw | JSON · jsDelivr |
| --- | --- | --- | --- | --- | --- |
| `direct` | 直连域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/direct.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/direct.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/direct.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/direct.json) |
| `proxy` | 代理域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/proxy.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/proxy.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/proxy.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/proxy.json) |
| `reject` | 广告等拦截域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/reject.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/reject.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/reject.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/reject.json) |
| `private` | 私有网络域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/private.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/private.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/private.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/private.json) |
| `apple` | Apple 在中国大陆可直连的域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/apple.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/apple.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/apple.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/apple.json) |
| `icloud` | iCloud 域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/icloud.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/icloud.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/icloud.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/icloud.json) |
| `google` | **慎用** · Google 在中国大陆可直连的部分域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/google.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/google.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/google.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/google.json) |
| `gfw` | GFWList 域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/gfw.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/gfw.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/gfw.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/gfw.json) |
| `greatfire` | GreatFire 域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/greatfire.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/greatfire.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/greatfire.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/greatfire.json) |
| `tld-not-cn` | 非中国大陆使用的顶级域名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/tld-not-cn.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/tld-not-cn.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/tld-not-cn.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/tld-not-cn.json) |
| `telegramcidr` | Telegram IP 网段 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/telegramcidr.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/telegramcidr.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/telegramcidr.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/telegramcidr.json) |
| `lancidr` | 局域网及保留 IP 网段 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/lancidr.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/lancidr.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/lancidr.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/lancidr.json) |
| `cncidr` | 中国大陆 IP 网段 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/cncidr.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/cncidr.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/cncidr.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/cncidr.json) |
| `applications` | 常见直连软件的桌面进程名 | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/srs/applications.srs) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/srs/applications.srs) | [Raw](https://raw.githubusercontent.com/justin-wg/single-box-rules/release/json/applications.json) | [jsDelivr](https://cdn.jsdelivr.net/gh/justin-wg/single-box-rules@release/json/applications.json) |

## 转换与更新

GitHub Actions 计划在每天北京时间 **08:17** 检查上游，也支持在 Actions 页手动运行。每次读取上游 `release` 分支的一个完整快照，保留精确域名、域名后缀、IPv4/IPv6 网段和进程名的匹配范围。进程名规则适用于能识别进程的桌面客户端。

工作流使用 sing-box 1.11.15 编译格式版本 2 的 JSON，将每份 SRS 反编译验证后统一发布。下载、转换或校验失败时，客户端仍可使用上一次发布的文件。发布提交注明了生成该批规则使用的上游提交。[上游规则文件](https://github.com/Loyalsoldier/clash-rules/tree/release) · [sing-box 规则集格式](https://sing-box.sagernet.org/configuration/rule-set/source-format/)

## 来源与许可

感谢 Loyalsoldier 和上游数据项目的维护者。本仓库采用 GPL-3.0，并随规则分发上游许可证。各数据来源见上游说明。[Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules#说明) · [LICENSE](LICENSE)
