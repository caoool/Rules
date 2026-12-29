# Source 软件包和镜像下载

[Source.list](Source.list) 是 Mihomo 和 Surge 共用的文本规则集。它只按域名匹配，出口由客户端的 `Source` 选择组决定。建议把它放在明确的单域名例外之后、广告、AI、国内和通用代理规则之前。

- [Docker Hub](https://docs.docker.com/desktop/enterprise/allow-list/) 和常用 OCI 仓库包含镜像分层下载与认证主机。
- [Hugging Face](https://huggingface.co/docs/hub/main/models-downloading#downloading-behind-a-proxy-or-firewall) 涵盖主站的模型与数据集下载、Xet 和 LFS。主站页面和 API 也会匹配同一主机，独立的推理入口 `router.huggingface.co` 不在此列。
- JavaScript 包包括 npm、pnpm、Yarn 使用的公共仓库。Python 包包括 [PyPI](https://docs.pypi.org/api/index-api/)、pip、uv、Poetry 和 Conda 常用的索引与文件主机。
- 还包括 GitHub Packages、发布文件、源码归档、Homebrew、Go、Rust、Maven、Gradle、NuGet、RubyGems、CachyOS、Arch Linux 和常见镜像。

仅凭域名无法区分同一主机下的不同 URL 路径。第三方重定向按目标域名重新匹配，未列入的私有镜像及共享存储继续走后续规则。维护时优先使用精确主机名，避免纳入整个 GitHub、S3、CloudFront 或公共云存储域。

## Mihomo

```yaml
rule-providers:
  Source:
    type: http
    behavior: classical
    format: text
    url: https://raw.githubusercontent.com/caoool/Rules/main/Source/Source.list
    path: ./rules/Source.list
    interval: 86400

rules:
  - RULE-SET,Source,Source
```

OpenClash 可将本地缓存路径改为 `./rule_provider/Source.list`。客户端需先定义名为 `Source` 的选择组。

## Surge

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/caoool/Rules/main/Source/Source.list,Source,extended-matching
```

编辑共享列表时每行使用一条 `DOMAIN` 或 `DOMAIN-SUFFIX` 规则，不附加策略名。
