# 中国大陆服务分流

这两个文本规则集同时适用于 Surge 和 Mihomo。使用现有的 `Domestic` 选择组，首选 `DIRECT`。它们独立于上游文件，合并上游时可以保留。

| 文件 | 放置位置 | 范围 |
|---|---|---|
| [Allow.list](Allow.list) | AdBlock 前 | 仅匹配有业务影响的具体主机，例如[淘宝购物车误拦报告](https://github.com/privacy-protection-tools/anti-AD/issues/778)中的域名 |
| [Priority.list](Priority.list) | AdBlock 和 Special 后，通用应用组前 | 大陆域名后缀及常用电商、外卖、出行、支付、金融和云服务。政务网站的 gov.cn 后缀已由 cn 覆盖 |

`.cn` 按域名分流，无法保证服务器的物理位置。保留原有广告拦截、其他服务策略和国内网段、ASN、GeoIP 规则。[Sukka 国内域名集](https://ruleset.skk.moe/) 提供持续更新的补充，放在已有服务策略和通用代理规则之后、国内 IP 规则之前。客户端直接订阅该项目，两份自维护列表不包含它的副本。

## Surge

把以下三行分别插入 `[Rule]` 的相应位置，保留中间的原有规则。

```ini
# Before AdBlock
RULE-SET,https://raw.githubusercontent.com/caoool/Rules/main/Domestic/Allow.list,Domestic,extended-matching

# After AdBlock and Special, before application groups
RULE-SET,https://raw.githubusercontent.com/caoool/Rules/main/Domestic/Priority.list,Domestic,extended-matching

# After the original Domestic domain list, before Domestic IPs
RULE-SET,https://raw.githubusercontent.com/SukkaLab/ruleset.skk.moe/master/List/non_ip/domestic.conf,Domestic,extended-matching
```

## Mihomo

在现有 `rule-providers` 和 `rules` 中合并以下内容。三条规则的位置和 Surge 相同，刷新间隔为一天。

```yaml
rule-providers:
  Domestic Allow:
    type: http
    behavior: classical
    format: text
    url: https://raw.githubusercontent.com/caoool/Rules/main/Domestic/Allow.list
    path: ./rules/Domestic_Allow.list
    interval: 86400
  Domestic Priority:
    type: http
    behavior: classical
    format: text
    url: https://raw.githubusercontent.com/caoool/Rules/main/Domestic/Priority.list
    path: ./rules/Domestic_Priority.list
    interval: 86400
  Domestic Supplement:
    type: http
    behavior: classical
    format: text
    url: https://raw.githubusercontent.com/SukkaLab/ruleset.skk.moe/master/Clash/non_ip/domestic.txt
    path: ./rules/Domestic_Supplement.list
    interval: 86400
rules:
  - RULE-SET,Domestic Allow,Domestic
  # Keep AdBlock and Special here.
  - RULE-SET,Domestic Priority,Domestic
  # Keep service groups, Proxy and the original Domestic domain list here.
  - RULE-SET,Domestic Supplement,Domestic
  # Keep Domestic IPs, ASN, LAN, GEOIP and the final rule below.
```

Mihomo 可另设 `geo-auto-update: true` 和 `geo-update-interval: 24`，按小时更新正在使用的地理数据库。规则集订阅与数据库更新由各自的设置控制。

## 验收

- `amdc.m.taobao.com` 应先命中 Allow。广告跟踪主机仍应由原广告规则处理。
- `api.m.jd.com`、`waimai.meituan.com`、`www.didichuxing.com`、`www.azure.cn` 应进入 Domestic。
- 海外服务如 `www.youtube.com` 和 `github.com` 应保留各自原有策略。
