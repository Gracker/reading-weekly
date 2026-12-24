# 各家包仓库如何签名和提供证明

调查各家包仓库的签名、来源证明与可信发布。

给发布的制品附上证据，方便后来下载的人查清来历，有两种办法：软件包签名和证明。签名把字节内容跟包仓库或作者的密钥绑定起来。来源证明是一份签过名的声明，说明制品从哪里来，通常采用 in-toto 格式，通过 [Sigstore](https://www.sigstore.dev/) 签名。SLSA 构建来源证明会列出源码仓库、提交和构建工作流；PyPI 那样的发布证明则记录哪个受信任的发布者上传了文件。

有些包仓库在引入证明的同时，也推出了可信发布，用持续集成（CI）系统提供的短期 OIDC 凭据取代长期 API 令牌。每次上传，包仓库都能收到经过核验的工作流身份，生成来源证明就容易了。也有些仓库只提供可信发布。工作流的身份成了发布凭据，所以一旦工作流失守，就能发布恶意版本。[Python 软件包的 GitHub Actions 安全审计](https://nesbitt.io/2026/05/25/github-actions-security-in-python-packages.html)检查了 PyPI 的这些工作流。

Linux 发行版给软件包签名已有几十年。Debian 在自己的 [buildd](https://wiki.debian.org/buildd) 机器上把上传的源码编译成二进制文件，Fedora 用 [Koji](https://docs.fedoraproject.org/en-US/package-maintainers/Using_the_Koji_Build_System/) 构建，再用归档密钥给产物签名。因此，apt 或 dnf 接受的软件包是发行版自己构建的，源码则由经过审核的打包人员上传。

语言生态的包仓库允许任何有账号的人上传。作者在哪里构建，wheel、gem、crate 或 tar 包就出自哪里，可能是笔记本电脑，也可能是 CI 运行器。仓库对这些字节的签名表明它们跟上传时一致，能防范镜像篡改。用偷来的令牌推送的版本，跟项目真正的工作流发布的版本一样能拿到仓库签名。

证明会记录构建本身。2024 年 12 月 [Ultralytics](https://blog.pypi.org/posts/2024-12-11-ultralytics-attack-analysis/) 遭入侵时，第一批恶意版本出自项目的发布工作流，带有有效证明；后来有人用泄露的 API 令牌上传了另一批，没有证明。调查人员由此区分了两批版本。

我沿用 8 月[双因素认证调查](https://nesbitt.io/2026/08/18/two-factor-authentication-across-package-registries.html)的仓库名单，逐一查看签了什么、证据存在哪里，以及客户端默认查不查。[坏日子里才用得上签名](https://nesbitt.io/2026/05/24/signing-is-for-the-bad-days.html)解释了为什么要有 TUF、in-toto 和 Sigstore。Zach Steindler 在 [FOSDEM 的演讲](https://archive.fosdem.org/2026/schedule/event/BCFZP7-current-state-programming-language-attestations/)（[文字摘要](https://coffeehousecoders.org/blog/fosdem_2026.html)）中更详细地介绍了 npm、PyPI、RubyGems 和 Maven Central。

北卡罗来纳州立大学的 Sivana Hamer 在一份于 2026 年 9 月合并的 [in-toto/friends 拉取请求](https://github.com/in-toto/friends/pull/118)中整理了 in-toto 证明的存放位置。新增的生成方表格涵盖包仓库、Git 仓库和发行版、OCI 镜像清单和引用方、GitHub 的证明 API、Archivista 和 Rekor，逐项注明证明是否跟制品放在一起、格式如何、能否设为私有。Hamer 参与了[对 1,523 个 SLSA 相关 GitHub 议题的研究](https://arxiv.org/abs/2409.05014)，作者们认为推行 SLSA 的主要障碍是实施复杂、沟通不清。她还与 Laurie Williams 合著了[《软件供应链安全研究方向》](https://doi.org/10.1145/3714464)。

## Sigstore

npm 在 2023 年 4 月[推出来源证明](https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/)，起初需主动指定 `--provenance`。包须在 GitHub Actions 或 GitLab CI/CD 的云端运行器上构建，源码仓库须公开，网址与 `package.json` 的 `repository` 字段相符。自 2025 年 7 月[可信发布正式上线](https://github.blog/changelog/2025-07-31-npm-trusted-publishing-with-oidc-is-generally-available/)以来，采用这种发布方式就会默认生成来源证明。包元数据文档的 `dist.attestations` 列出证明，证明包可从 `/-/npm/v1/attestations/<package>@<version>` 获取。

每个附带来源证明的版本在那里都有两个证明包：一份用 Sigstore 证书签名的 SLSA v1 来源声明，以及一份用仓库密钥签名的 npm 发布证明，后者的密钥包含在 Sigstore 的信任根中。npm 设计自己的发布谓词时，in-toto 还没有发行证明类型。后来的 [in-toto 发行谓词](https://github.com/in-toto/attestation/blob/main/spec/predicates/release.md)用另一种格式记录了相同的主张。

[CircleCI](https://github.blog/changelog/2026-04-06-npm-trusted-publishing-now-supports-circleci/) 于 2026 年 4 月成为可信发布者，但仍然只有从 GitHub Actions 和 GitLab 发布才有来源证明，所有服务商都要求使用云托管运行器。[SlugFest](https://workos.com/blog/npm-trusted-publishing-slugfest) 报告指出，信任配置绑定的是仓库名而非 ID。如今 npm 会在 48 小时后[让未经验证的配置失效](https://github.blog/changelog/2026-10-02-unvalidated-npm-trusted-publishing-configurations-now-expire/)，并拒绝 `issue_comment` 触发器。

PyPI 于 2023 年 4 月引入[可信发布](https://docs.pypi.org/trusted-publishers/)，次月[停止接受 PGP 签名](https://blog.pypi.org/posts/2023-05-23-removing-pgp/)，[PEP 740](https://peps.python.org/pep-0740/) 证明于 2024 年 11 月[正式上线](https://blog.sigstore.dev/pypi-attestations-ga/)。对使用可信发布的项目，`pypa/gh-action-pypi-publish` 默认生成证明，采用 PyPI 自己的[发布谓词](https://docs.pypi.org/attestations/publish/v1/)，不用 SLSA 构建来源证明。比如 pip 26.2.2 的 wheel 的来源对象里只有一份来自 GitHub 的发布证明。PyPI 接受 GitHub Actions、GitLab CI/CD、Google Cloud 和 ActiveState 作为发布者，2025 年 11 月起还提供自托管 GitLab 的测试版支持。

PyPI 按文件提供证明，可通过[完整性 API](https://docs.pypi.org/api/integrity/) 的 `/integrity/<project>/<version>/<filename>/provenance` 获取，Simple JSON API 中每个文件也有相应链接。PyPI 用自己的封装格式包住 Sigstore 材料。PEP 740 允许上传后再补证明，所以采集程序得重新抓取已经处理过的文件。

RubyGems 于 2023 年 12 月为 GitHub Actions 增加[可信发布](https://guides.rubygems.org/trusted-publishing/)，2024 年 11 月在[服务端支持 Sigstore 证明](https://github.com/rubygems/rubygems.org/pull/4987)。可用 `gem push --attestation` 上传证明，也可通过 `rubygems/release-gem` 操作上传，后者把这个输入标作实验性功能。证明以 Sigstore 包的形式从 `/api/v1/attestations/<name>-<version>.json` 提供。[gem push 自动生成证明](https://github.com/ruby/rubygems/pull/9325)的改动于 2026 年 4 月合并，随 RubyGems 4.1 系列提供，仅限从 GitHub Actions 发布到 rubygems.org。

RubyGems 还有一套较早的 [X.509 签名方案](https://guides.rubygems.org/security/)，使用 `gem cert`，指南说很少有人用。用 `-P` 传入信任策略后，`gem install` 会检查这些签名。

[JSR](https://jsr.io/docs/trust) 自 2024 年 3 月[公开测试](https://deno.com/blog/jsr_open_beta)起就支持从 GitHub Actions 通过 OIDC 发布。从 Actions 发布会自动把 SLSA 来源证明记入 Rekor，可用 `--no-provenance` 退出。[Maven Central](https://central.sonatype.org/news/20250128_sigstore_signature_validation_via_portal/) 自 2025 年 1 月起会验证可选的 `.sigstore.json` 文件，文件无效时发出警告。Sonatype 说 PGP 签名仍是必需的。

conda 的 [CEP 27](https://github.com/conda/ceps/pull/112) 于 2025 年 7 月通过，定义了 Sigstore 包中的发布谓词。2026 年 9 月通过的 [CEP 50](https://github.com/conda/ceps/pull/142) 规定把证明放在各软件包旁边的 `.sigs` 配套文件里，通过 repodata 中的 `attestations_sha256` 字段列出。[prefix.dev](https://prefix.dev/blog/securing-the-conda-package-supply-chain-with-sigstore) 自 2025 年 8 月起为通过 GitHub Actions、GitLab CI/CD 或 Google Cloud 可信发布上传的包生成 CEP 27 证明。

conda-forge 自己的渠道既不用签名，也不用可信发布。每个 feedstock 用专属令牌把构建产物上传到暂存渠道，通过[产物检查](https://conda-forge.org/docs/maintainer/infrastructure/)后再复制到 conda-forge。2025 年 9 月的核心团队会议记录称签名工作进展甚微。conda 客户端会对照 repodata 中的 SHA-256 和大小[检查每次下载](https://github.com/conda/conda/blob/main/conda/gateways/connection/download.py)，不符就报错。[rattler](https://github.com/conda/rattler/pull/2795) 于 2026 年 9 月增加可选的安装时 Sigstore 验证，conda 也有要求安装时验证的[未结议题](https://github.com/conda/conda/issues/13965)。

在这些客户端中，验证与安装是分开的。npm 提供独立命令 [`npm audit signatures`](https://docs.npmjs.com/verifying-registry-signatures)，检查仓库签名和来源证明。Python 方面，[pip](https://github.com/pypa/pip/issues/13531)（PEP 751 锁文件中的 `attestation-identities` 字段）和 [uv](https://github.com/astral-sh/uv/issues/9122)（PEP 740）各有未结议题跟踪安装时检查。PyPI 文档建议用 [`pypi-attestations`](https://docs.pypi.org/attestations/consuming-attestations/) 命令行工具手动检查。

## 身份

检查证明上的签名，能知道签名所用的密钥经过 Sigstore 认证。确认证书属于你预期的仓库还得再走一步。`gh` 和 `pypi-attestations` 都要求用户提供仓库信息：每次调用 [`gh attestation verify`](https://cli.github.com/manual/gh_attestation_verify) 要传 `--owner` 或 `--repo`，`pypi-attestations verify pypi` 要传 `--repository`。两者都会把传入的值跟签名证书中的仓库比较。[PEP 751](https://peps.python.org/pep-0751/) 锁文件允许在 `attestation-identities` 中为每个包记录一次预期身份，上面提到的 pip 议题就要求安装时对照该字段检查。

## 密钥

npm 从 2023 年 4 月弃用 PGP 签名时起，用 ECDSA [仓库密钥](https://docs.npmjs.com/about-registry-signatures)给所有包签名。签名在 `dist.signatures` 中，公钥在 `/-/npm/v1/keys`。[NuGet.org](https://learn.microsoft.com/en-us/nuget/reference/signed-packages-reference) 给所有包加仓库签名，也接受可选的作者签名，所用 X.509 证书须由 Windows 根证书存储中的 CA 签发。dotnet 客户端默认[在还原时检查这些签名](https://learn.microsoft.com/en-us/dotnet/core/tools/nuget-signed-package-verification)：Windows 一直开启，Linux 从 .NET 8 SDK 起开启，macOS 仍关闭。NuGet 于 2025 年 9 月为 GitHub Actions 引入[可信发布](https://devblogs.microsoft.com/dotnet/enhanced-security-is-here-with-the-new-trust-publishing-on-nuget-org/)，通过[令牌 API](https://learn.microsoft.com/en-us/nuget/nuget-org/trusted-publishing) 支持 GitLab。制品层面的证据只有签名。

Maven Central [要求](https://central.sonatype.org/publish/requirements/gpg/)每个发布文件都有 PGP `.asc` 签名，以及 MD5 和 SHA-1 校验和。加上 [pgpverify-maven-plugin](https://www.simplify4u.org/pgpverify-maven-plugin/) 等插件之后，Maven 会在解析依赖时检查签名。PGP 签名能标明上传者的密钥，没有记录文件由什么源码构建，Central 也没有可信发布来提供这项记录。

[Clojars](https://github.com/clojars/clojars-web/wiki/Pushing) 接受可选的 PGP `.asc` 或 SSH `.sig` 文件。一次部署中只要给一个制品签名，就得给全部制品签名，但仓库不会用密钥核验签名。Leiningen 默认在校验和不符时失败，通过 `lein deps :verify` 检查 PGP 签名；tools.deps 在校验和不符时警告，跳过签名检查。

[Terraform Registry](https://developer.hashicorp.com/terraform/registry/providers/publishing) 要求提供方用上传到仓库的密钥为 `SHA256SUMS` 文件生成并发布 GPG 签名。`terraform init` 默认检查签名，并报告签名密钥属于 HashiCorp、合作伙伴还是社区发布者。Terraform 模块通过 webhook 从 git 标签发布，不签名。

[Open VSX](https://github.com/eclipse-openvsx/openvsx/issues/543) 用仓库密钥为所有扩展签名，版本 API 返回签名、SHA-256 和公钥网址。`ovsx` 命令行工具于 2026 年 9 月加入 `verify` 命令。安装时是否检查取决于各编辑器的构建版本，Arch 的 Code - OSS 包就[有过验证失败的情况](https://github.com/eclipse-openvsx/openvsx/issues/1247)。Open VSX 在 2026 年 9 月发布的服务端 v1.2.0 中为 GitHub Actions 和 GitLab CI 推出[可信发布](https://github.com/eclipse-openvsx/openvsx/pull/2000)，给版本设置 `publishedWithTrustedPublishing` 标志。尚待部署到 open-vsx.org 的 v1.3.0 会在每次上传时[记录 CI 运行信息](https://github.com/eclipse-openvsx/openvsx/pull/2283)。

[Hex](https://github.com/hexpm/specifications/blob/main/registry-v2.md) 用仓库 RSA 密钥给所有仓库资源签名，`hex_core` 客户端每次获取都验签。Hex 于 2026 年 10 月加入[工作负载身份](https://hex.pm/docs/workload-identity)，这是它对可信发布的称呼。GitHub Actions 任务用 OIDC 令牌换取一把仅用于一个包、有效期 15 分钟的密钥。经核验的声明未经签名就存入发行记录，在包页面显示为「来源」卡片。SLSA 来源证明和 Sigstore 都在 [Erlang 生态基金会的路线图](https://security.erlef.org/aegis/roadmap/hex-build-provenance)上，还没有资助。

CPAN 为每位作者提供的 `CHECKSUMS` 文件有 PGP 签名，含 SHA-256 哈希值。作者可用 `Module::Signature` 给发行包签名。[CPAN.pm](https://fastapi.metacpan.org/v1/pod/CPAN?content-type=text/plain) 和 [cpanm](https://fastapi.metacpan.org/v1/pod/App::cpanminus?content-type=text/plain) 都只在用户主动开启时检查签名。

Swift 包仓库协议从 Swift 5.9 起支持 [CMS 签名](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0391-package-registry-publish.md)。SwiftPM 默认把[校验和锁定](https://github.com/swiftlang/swift-package-manager/blob/main/Documentation/PackageRegistry/PackageRegistryUsage.md)设为严格模式，并对照信任库[验证有签名的归档](https://github.com/swiftlang/swift-package-manager/blob/main/Documentation/PackageRegistry/PackageRegistryUsage.md#validating-signed-packages)。[Swift Package Index](https://swiftpackageindex.com/) 列的是 git 仓库网址，SwiftPM 用克隆的方式获取这些包，所以仓库签名只覆盖从包仓库安装的包。

[Hackage](https://well-typed.com/blog/2015/07/hackage-security-alpha) 通过 hackage-security 用 TUF 签署索引，签过名的索引中的哈希值覆盖各软件包归档。对 hackage.haskell.org，cabal-install 默认[开启检查](https://github.com/haskell/cabal/blob/master/cabal-install/src/Distribution/Client/Config.hs)。

包仓库可以部署 [Repository Service for TUF](https://github.com/repository-service-tuf)（RSTUF），定期为索引签名并重新发布。Zach Steindler 在 FOSDEM 的演讲中提到，常规生产安装流程还不会验证 RSTUF 的输出。

## 校验和

2019 年 Go 1.13 起，Go 默认开启 sum.golang.org 的[校验和数据库](https://go.dev/blog/module-mirror-launch)。这是一份记录模块哈希值的透明日志，保证所有客户端对给定版本拿到相同的字节内容。可以用 `GOPRIVATE` 或 `GONOSUMDB` 按路径跳过。Go 模块的版本就是推送到源码仓库的 git 标签，因此校验和数据库是唯一有签名的记录。

crates.io 在[索引](https://doc.rust-lang.org/cargo/reference/registry-index.html)里记录每个 `.crate` 的 SHA-256。下载内容的哈希值不符时 Cargo 会拒绝，但索引本身没有签名。[Sigstore RFC](https://github.com/rust-lang/rfcs/pull/3403) 已关闭，[TUF RFC](https://github.com/rust-lang/rfcs/pull/3724) 自 2024 年 10 月起一直开放。crates.io 于 2025 年 7 月为 GitHub Actions 推出[可信发布](https://blog.rust-lang.org/2025/07/11/crates-io-development-update-2025-07/)，2026 年 1 月[增加 GitLab 支持](https://blog.rust-lang.org/2026/01/21/crates-io-development-update/)，还加入了按 crate 禁用令牌发布的设置。

Julia 的 General 仓库为每个版本存储按内容寻址的 [git 树哈希值](https://github.com/JuliaLang/Pkg.jl/blob/master/docs/src/protocol.md)，这是它唯一的完整性检查。CRAN 的 `PACKAGES` 文件列出各包的 MD5，`install.packages` 下载时会忽略它。2026 年 4 月发布的 R 4.6.0 加入可选的包签名：软件包可附带 `SHA256` 文件及独立的 GnuPG 签名。只要有签名，`R CMD INSTALL` 就会检查；设置了 `_R_INSTALL_REQUIRE_SIGNED` 时必须有签名。其他情况下使用归档内未签名的哈希文件。

## 缓存

Nix、Guix 和 Spack 跟 Debian、Fedora 一样，在项目自己的基础设施上从源码构建软件包，给提供的二进制缓存签名。客户端都默认验签。在 cache.nixos.org，每个 `.narinfo` 都带有覆盖存储路径、路径的哈希值及引用的 Ed25519 签名。Nix 的 [require-sigs](https://nix.dev/manual/nix/latest/command-ref/conf-file.html) 默认为 `true`，默认的 `trusted-public-keys` 包含 cache.nixos.org 的密钥。

Guix 拒绝未签名或签名密钥不在访问控制名单内的替代包。从 2020 年的 1.2.0 起，`guix pull` 会根据父提交 `.guix-authorizations` 文件中列出的 OpenPGP 密钥验证渠道的每次提交。`guix git authenticate` 可对任意仓库做同样检查。Spack 用 GPG 为构建缓存清单签名，安装时默认验证，可用 `--no-check-signature` 和 `--unsigned` 退出。不过 `spack buildcache keys --install --trust` 会安装并信任镜像提供的所有密钥。Nix 有一项未结的 [Sigstore 议题](https://github.com/NixOS/nix/issues/7216)和一份[跟踪来源的拉取请求](https://github.com/NixOS/nix/pull/11749)，这是三者中仅有的构建来源提案。

## 退役

Anaconda 基于 TUF 的 [conda-content-trust](https://www.anaconda.com/blog/conda-signature-verification) 自 2021 年起提供，2026 年 9 月终止支持。Docker 于 2025 年 7 月[宣布退役](https://www.docker.com/blog/retiring-docker-content-trust/) Docker Content Trust。notary.docker.io 的 Notary v1 服务器将于 2026 年 12 月 8 日[关闭](https://www.docker.com/blog/docker-content-trust-retirement-and-migration-guidance/)，发布者可改用 cosign 和 Notation。Docker Hardened Images [用 cosign 签名](https://docs.docker.com/dhi/core-concepts/signatures/)，带有来源、软件物料清单（SBOM）和漏洞可利用性交换（VEX）证明。

## 无签名

[pub.dev](https://dart.dev/tools/pub/automated-publishing) 从 2023 年 1 月起接受来自 GitHub Actions 和 Google Cloud 的 OIDC 发布，审计日志会记录发布各版本的 CI 运行信息。packagist.org 既不提供签名也不提供可信发布。自 2026 年 7 月起，每个稳定版都[绑定到一次提交](https://blog.packagist.com/immutable-versions-on-packagist/)，不过 dist 压缩包仍由 GitHub 按请求生成。安全事件的[透明日志](https://blog.packagist.com/strengthening-php-supply-chain-security-with-a-transparency-log-for-packagist-org/)正在开发中。[未定日期的长期计划](https://blog.packagist.com/an-update-on-composer-packagist-supply-chain-security/)是托管制品，附带由 Composer 验证的 SLSA 来源证明和 Sigstore 证明。CocoaPods 靠 git 保证完整性，trunk 将于 2026 年 12 月 2 日[停止接受](https://blog.cocoapods.org/CocoaPods-Specs-Repo/)新 podspec。

## 代码托管平台

包仓库在可信发布时认可的身份提供方就是代码托管平台。对 Homebrew 这类基于 git 的包仓库来说，证明也存在那里。GitHub [制品证明](https://docs.github.com/en/actions/concepts/security/artifact-attestations)于 2024 年 6 月[正式上线](https://github.blog/changelog/2024-06-25-artifact-attestations-is-generally-available/)。公开仓库的证明通过 Sigstore 的公益实例签名，记入 Rekor；私有仓库用 GitHub 自己的实例，没有透明日志。可通过 [REST API](https://docs.github.com/en/rest/repos/attestations) 按证明对象摘要列出证明，用 `predicate_type` 筛选。

[不可变发行版](https://github.blog/changelog/2025-10-28-immutable-releases-are-now-generally-available/)于 2025 年 10 月正式推出，增加了采用专用 in-toto 谓词的发行证明，可用 `gh release verify` 检查。Action 本身是通过标签或 SHA 引用的仓库，没有签名。Immutable Actions 原计划把 Action 作为带来源证明的 OCI 包发布，2025 年 12 月[从路线图移除](https://github.com/github/roadmap/issues/592)。2026 年 10 月进入公开预览的[工作流锁文件](https://github.blog/changelog/2026-10-14-github-actions-workflow-lockfiles-in-public-preview/)将直接和间接依赖的 Action 固定到具体提交，不含完整性哈希值。

Homebrew [从 2024 年 5 月起](https://blog.trailofbits.com/2024/05/14/a-peek-into-build-provenance-for-homebrew/)为 homebrew-core 的预编译包附上 GitHub 证明。验证须主动设置 `HOMEBREW_VERIFY_ATTESTATIONS`，它会调用 `gh`。[《谁构建了它？》](https://nesbitt.io/2026/04/07/who-built-this.html)沿着这样的证明从包追到提交，[《语言包管理器中的可复现构建》](https://nesbitt.io/2026/02/24/reproducible-builds-in-language-package-managers.html)则介绍如何通过重新构建核验制品。

GitLab 在 18.3 中实验性引入 [SLSA 三级来源证明](https://docs.gitlab.com/ci/pipeline_security/slsa/level_3/)，至今仍标为实验功能，仅供 GitLab.com Ultimate 上的公开项目使用，由 `slsa_provenance_statement` 功能开关控制。可用[证明 API](https://docs.gitlab.com/api/attestations/) 按项目和对象摘要列出证明，用 `glab attestation verify` 检查。npm、PyPI、crates.io、NuGet、Open VSX 和 prefix.dev 都接受 GitLab 作为可信发布的 OIDC 签发方。

Codeberg 使用的 Forgejo 于 2026 年 4 月发布 v15，加入 [Actions 的 OIDC 身份令牌](https://forgejo.org/2026-04-release-v15-0)，尚无包仓库接受它作为可信发布者。PyPI 有个[讨论帖](https://discuss.python.org/t/new-oidc-providers-for-trusted-publishing/106334)，crates.io 也提过这种可能。Gitea 于 2026 年 10 月为尚未发布的 29.0 版[合并了同等功能](https://github.com/go-gitea/gitea/pull/39052)。Bitbucket Pipelines 会签发 OIDC 令牌。Atlassian 的 Bitbucket Cloud 议题跟踪系统里有个[请求](https://jira.atlassian.com/browse/BCLOUD-23917)，希望支持从 Pipelines 向 npm 可信发布，状态是「征集意向」。

Gitea、Forgejo、Bitbucket Cloud、Gerrit 和 Tangled 都没有专门的证明接口。基于 Forgejo 的 [fremforge](https://docs.frem.sh/security/immutable-releases/) 有发行证明接口，可返回 DSSE 封装和 Sigstore 包。

## 汇总

看「默认验签」这一列：Go 的校验和日志与 Hackage 的 TUF 索引签署的是包含哈希值的元数据，因此 go 命令和 cabal-install 既验证下载内容，也验证哈希值的真实性。Cargo、Julia 的 Pkg 和 conda 则对照经 TLS 传输但未签名的元数据中的哈希值检查下载内容。这样能发现数据损坏，但你能多信任提供哈希值的仓库，就只能多信任这些哈希值。

|  | 签名 | 来源证明 | 可信发布 | 默认验签 | 默认验证证明 |
| --- | --- | --- | --- | --- | --- |
| npm | 仓库 ECDSA | SLSA + npm 发布证明, Sigstore | GitHub, GitLab, CircleCI | 否; `npm audit signatures` | 否; `npm audit signatures` |
| PyPI | PGP 于 2023 年移除 | PEP 740 发布证明 | GitHub, GitLab, Google Cloud, ActiveState | 不适用 | 否; `pypi-attestations` |
| RubyGems | 可选 X.509 | Sigstore | GitHub | 手动开启 (`-P`) | 否 |
| JSR | 无 | SLSA, Sigstore | GitHub | 不适用 | 否 |
| Maven Central | PGP 必需 | 可选 `.sigstore.json` | 否 | 插件 | 否 |
| prefix.dev | 无 | Sigstore (CEP 27) | GitHub, GitLab, Google Cloud | 不适用 | 手动开启 (rattler) |
| conda-forge | 无 | 无 | 否 | 不适用; repodata 校验和 | 不适用 |
| NuGet | 仓库签名 + 作者签名可选 | 无 | GitHub, GitLab | Windows, Linux | 不适用 |
| Clojars | 可选 PGP/SSH, 不验证 | 无 | 否 | 手动开启 (Leiningen); 校验和 | 不适用 |
| Terraform Registry | GPG 提供方必需 | 无 | 否 | 是, 提供方 | 不适用 |
| Open VSX | 仓库密钥 | 无 | GitHub, GitLab | 取决于编辑器 | 不适用 |
| Hex.pm | 仓库 RSA | 计划中 | GitHub | 是 | 不适用 |
| CPAN | PGP CHECKSUMS, 作者签名可选 | 无 | 否 | 手动开启 | 不适用 |
| Swift 包仓库 | CMS | 无 | 否 | 是; 锁定校验和 | 不适用 |
| Hackage | TUF 索引 | 无 | 否 | 是, TUF | 不适用 |
| Go | 签名校验和日志 | 无 | 不适用 | 是, 校验和数据库 | 不适用 |
| crates.io | 无 | 无 | GitHub, GitLab | 不适用; 索引校验和 | 不适用 |
| Julia General | 无 | 无 | 不适用 | 不适用; 树哈希 | 不适用 |
| CRAN | 可选 GnuPG (R 4.6) | 无 | 否 | 有则检查 | 不适用 |
| nixpkgs | Ed25519 缓存签名 | 无 | 不适用 | 是 | 不适用 |
| Guix | 替代包及签名提交 | 无 | 不适用 | 是 | 不适用 |
| Spack | 构建缓存用 GPG | 无 | 不适用 | 是 | 不适用 |
| Docker Hub | DCT，2026 年 12 月退役 | 仅 Hardened Images | 否 | 否 | 否 |
| pub.dev | 无 | 无 | GitHub, Google Cloud | 不适用 | 不适用 |
| Packagist | 无 | 计划中 | 计划中 | 不适用 | 不适用 |
| CocoaPods | 无 | 无 | 否 | 不适用 | 不适用 |
| GitHub Actions | 无 | 仅不可变发行版 | 不适用 | 不适用 | 否 |
| Homebrew | 无 | GitHub 证明 | 不适用 | 不适用 | 手动开启 |
