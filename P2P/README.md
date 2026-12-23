# P2P 直连规则

[Mihomo.list](Mihomo.list) 和 [Surge.list](Surge.list) 共用一份域名及目标端口清单，按各自的语法生成。放在内网规则后、一般代理规则前，指向 `DIRECT`。只在目标端口上匹配，避免把临时源端口相同的连接算作 P2P。

- 精确匹配从 [ngosang/trackerslist](https://github.com/ngosang/trackerslist) 挑选的公共 Tracker 主机和 [DHT 引导节点](https://libtorrent.org/reference-Settings.html)。
- 覆盖 [BitTorrent 常用端口](https://wiki.wireshark.org/bittorrent/) 6881–6889、6969、51413、[Syncthing](https://docs.syncthing.net/users/firewall.html) 22000 和 eDonkey TCP 4662、UDP 4672。
- 端口只能作为线索。其他服务复用这些目标端口时也会直连。随机端口的对等连接可能继续匹配后续规则，Tracker 直连不能决定其他连接的路径。

[Special.yaml](Special.yaml) 和 [Special.list](Special.list) 来自本仓库的 Clash 和 Surge Special 规则，去掉了按下载器进程名或迅雷 User-Agent 直连的条件。其余服务的例外保持原样。

## 更新

从上游同步后，核对 `trackers.txt` 里每个域名的用途，运行 `python3 P2P/build.py`，再检查四份生成文件的差异。规则集里不指定策略，客户端可分别选择。

## Surge

```ini
RULE-SET,https://raw.githubusercontent.com/caoool/Rules/main/P2P/Surge.list,DIRECT,extended-matching
```

将原 Special 规则的地址替换为 `https://raw.githubusercontent.com/caoool/Rules/main/P2P/Special.list`。

## Mihomo 和 OpenClash

```yaml
rule-providers:
  P2P:
    type: http
    behavior: classical
    format: text
    url: https://raw.githubusercontent.com/caoool/Rules/main/P2P/Mihomo.list
    path: ./rules/P2P.list
    interval: 86400
rules:
  - RULE-SET,P2P,DIRECT
```

将原 Special 规则集的地址替换为 `https://raw.githubusercontent.com/caoool/Rules/main/P2P/Special.yaml`，使用新的缓存文件名，保留其原有优先级。
