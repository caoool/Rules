# 公共分流规则

[Surge 片段](Surge.conf) 和 [Clash 片段](Clash.yaml) 给出相同顺序的 44 组公共规则。两份片段不含节点、订阅密钥或设备专用路由，单独使用不能启动客户端。应用前先在本地定义同名策略组，将设备专属路由排在公共规则之前。更新间隔为 86400 秒。

## 如何修改

- 三端共用自定义列表，按 [Custom Direct](../Custom/Custom%20Direct.list) → [Custom Proxy](../Custom/Custom%20Proxy.list) → [Custom Alt](../Custom/Custom%20Alt.list) → Source 的顺序匹配。请将同名手选组也按这个顺序排列。每行一条规则，例如 `DOMAIN-SUFFIX,dmit.io` 同时匹配主域和子域，实际出口由对应手选组决定。空列表可以只留注释。只改列表内容即可随下次刷新生效。
- 软件包、容器和模型下载改 [Source](../Source/Source.list)。大陆白名单和优先域名改 [Domestic](../Domestic/README.md)。外卖域名已经在 Priority 中。
- Tracker 和端口改 [P2P](../P2P/README.md)。使用生成的 Special 版本以免按下载器进程直接放行。
- 新增的高优先级直连、精确主机代理、Siri、国内地理位置规则分别维护在 Surge 的 [Direct Priority](../Surge/Surge%203/Provider/Direct%20Priority.list)、[Proxy Priority](../Surge/Surge%203/Provider/Proxy%20Priority.list)、[Siri](../Surge/Surge%203/Provider/Siri.list)、[Domestic Geo](../Surge/Surge%203/Provider/Domestic%20Geo.list)。脚本同步生成 Clash 对应文件。保留精确代理规则在 Special 之前，避免子域名随主机一起改道。
- 影音服务改各平台 Media 子目录，重新生成 Grouped。两个平台分别保留自己的 User-Agent、进程与地址匹配能力。相同出口且相邻的列表才合并，组内重复项保留第一次出现的位置。
- 局域网和纯 IP 规则分别维护在各平台的 LAN 和 IP Direct 中。Surge 保留原内置 LAN 的特殊地址范围。先匹配业务，再匹配国内地址和局域网，然后对纯 IP 直连。未匹配请求由客户端的 FINAL 或 MATCH 交给 Others。
- 广告继续使用当前 [Dler 上游](https://github.com/dler-io/Rules)，本仓库原 AdBlock 含额外的 PCDN 条目，保持独立。国内补充、ASN 与 NSFW 分别使用 [Sukka](https://github.com/SukkaLab/ruleset.skk.moe)、[GetSomeFries](https://github.com/VirgilClyne/GetSomeFries)、[NSFWruleset](https://github.com/tanmoumou252/NSFWruleset) 的 GitHub 原始文件。其他源见两个片段里的 URL。

在仓库根目录生成并检查，然后一同提交源文件和生成结果。

```sh
python3 scripts/build_media.py
python3 scripts/build_routing.py
python3 scripts/build_media.py --check
python3 scripts/build_routing.py --check
git diff --check
```

已有列表的内容会随客户端刷新生效。增加列表、改变顺序或改目标策略时，还要把新片段合并到相应主配置中。不要把完整客户端配置提交到此目录。
