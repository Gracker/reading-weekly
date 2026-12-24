# 信任库也是依赖项

eMudhra 在生成八张[中间 CA 证书](https://emudhra.we-have-a-problem.com/)时出了错，导致人们能从证书本身还原出对应的私钥。10 月 17 日，Firefox（通过 OneCRL 和 CRLite）和 Chrome（通过 CRLSets）封禁了这些中间证书。苹果在 19 日跟进，微软则在 20 日通过 Windows 的信任列表自动更新机制封禁了它们。事件披露页面指出，「许多其他客户端不读取吊销信息，需要更新软件」。页面上的修复表列出了自带根证书副本的软件包：

- certifi 2026.10.19 和 pip 26.2.2
- uv 0.13.4 和 pixi 0.82.1
- webpki-roots 和 webpki-root-certs 1.0.10、rustls-webpki 0.103.16、rustup 1.29.2
- Node.js 22.23.4、24.22.1 和 26.12.1
- Go 1.27.3 和 1.26.10
- Composer 的 ca-bundle、Elixir 的 castore 1.0.22、Perl 的 Mozilla::CA 20261020
- curl 的 CA 证书包、NSS 3.131.1，还有一长串 Linux 发行版
- macOS 自带的 `pip3`，它用的是「自己那份过时的根证书」

Gentoo 的 Python 打包工作有很大一部分由 Michał Górny 维护。他[追查了单单一个 certifi 到底被装到了哪些地方](https://social.treehouse.systems/@mgorny/117476539516487756)。Gentoo 给 certifi 打了补丁，让它使用系统信任库，所以一旦 `ca-certificates` 更新，系统 Python 就能用上改动。其他地方都得各自更新：

- 只要安装了 certifi，每个 virtualenv 和 conda 环境就都有一份自己的副本。
- pip 内置了 certifi，所以每个环境里的 pip 都得升级，还得用旧 pip 去下载新 pip。
- Python 为了初始化新环境，通过 ensurepip 内置了 pip。只要 ensurepip 安装的是随附的 wheel，你就得等 Python 发新版，或者每次运行 `python -m venv` 后都升级 pip。
- 锁文件里要调高 certifi 的版本。对新依赖版本设了等待期的，也得给它开个例外。让信任库等上几天，修复也就晚了几天。
- uv 之类的 Rust 工具把 webpki-roots 编进二进制文件，每个工具都得重新构建、发布，包含它们的容器镜像也一样。
- 每个 Flatpak 运行时都有自己的 `ca-certificates`，有些 Flatpak 应用还在里面另带了一份。

<a id="bundles-in-critical-packages"></a>

### 关键软件包里的证书包[#](#bundles-in-critical-packages)

除了这些大家熟悉的途径，还有哪些？我用 [git-pkgs/certs](https://github.com/git-pkgs/certs) 扫描了 PyPI、npm、crates.io、Go、Maven Central、Packagist、NuGet 和 RubyGems 中被 [ecosyste.ms 标为关键依赖](https://packages.ecosyste.ms/critical)的 6,877 个软件包。它会下载每个包的归档文件，静态读取里面的每个文件，把所有能解析成 X.509 证书的内容提取出来。有 116 个包包含证书，约占 1.7%，大多是测试用的样本和软件包签名证书。其中 28 个随附的证书集合能充当 CA 证书包。另一批 RubyGems 样本又贡献了第 29 个：不在关键名单上的 honeybadger。[这 29 个包的完整结果](https://gist.github.com/andrew/4ee27639efb1eb539f36e791942e6617)列出了各自的版本和加载证书包的方式。

实际数量可能更高。扫描器能读 PEM、DER、JKS 和 PKCS#12，却会跳过编进原生代码的证书。样本里有 50 个针对特定平台的 Python wheel，其中 49 个含有上述格式以外的编译后二进制文件。在这 29 个包里，同样一份 `cacert.pem`，有的包用它来决定每次 TLS 连接信任哪些根证书，有的只在明确要求时才加载，甚至根本不加载：

- Excon、pip 和 redshift-connector 同时加载自带的证书包和系统根证书。操作系统从信任库删掉的根证书仍然受信任，因为自带的证书包又把它加了回来。
- Stripe 的 Ruby 库和运行在 MRI 上的 httpclient 用自带的证书包构建自己的 `OpenSSL::X509::Store`，再交给连接使用。更新 `ca-certificates` 后，它们信任的根证书还是原来那些。
- Honeybadger、aws-sdk-v1、Guzzle 3、stripe-php 和 braintree\_php 默认让 OpenSSL 或 curl 读取自己的文件。另行配置路径就能覆盖默认值。gRPC 的 Ruby、PHP 和 Python 包把自带的根证书注册为默认值。
- 没有 certifi 时，botocore 和 AWS CLI 才用自带文件。httplib2 会先检查配置的路径，再用自己的文件。Google 有两个 Java 客户端在找不到 Java 安装时附带的信任库时，会退回到自带的密钥库。实际部署会不会走到这一步，取决于那里还装了什么。
- aws-sdk-core 默认用系统根证书，调用 `Aws.use_bundled_cert!` 才切换到自带的证书包。gocertifi、Composer 的 ca-bundle 和 ioredis 的 RedisCloud 配置也都得由代码选用才生效。调用方一开启证书验证，nap 就会用自带的文件。
- libv8 内置的 depot\_tools 里有一份证书包，App Engine 的 API 桩代码则把自己的证书包用于本地开发服务器。virtualenv 内嵌的每个 pip wheel 里都有一份 certifi。每次安装都会带上这些文件，它们与应用自己的 HTTPS 请求各走各的。只有一点例外：virtualenv 会把自带的 wheel 安装到它创建的每个环境里，充当该环境的 pip。

<a id="removed-roots"></a>

### 已移除的根证书[#](#removed-roots)

把这些证书集合与 Mozilla 历年的发行版对照，可以看出 honeybadger 的证书包来自 2011 年，httpclient 的来自 2014 或 2015 年。这两个 gem 都有人维护：2025 年 2 月发布了 httpclient 2.9.0，2026 年 9 月发布了 honeybadger 6.9.3。两个版本带的还是当年那份证书包。

Algoliasearch、aws-sdk-v1（上次发布是 2017 年 4 月）和 Guzzle 3（仓库已归档）里仍有 Mozilla 在 2017 年[从 Firefox 58 移除](https://blog.mozilla.org/security/2017/08/30/removing-disabled-wosign-startcom-certificates-firefox-58/)的 StartCom 根证书，它们的有效期分别到 2036 年和 2039 年。在这 29 个自带证书包的软件包里，有 26 个至少含有一张 Mozilla 已从根证书计划中移除、却仍在有效期内的根证书。把证书指纹与 [CCADB 的记录](https://ccadb.my.salesforce-sites.com/ccadb/AllCertificateRecordsCSVFormatV5)逐一精确匹配，在这些包里一共能找到 95 张这样的根证书。

eMudhra 用 emSign Root TLS CA - G3 签发了出问题的中间证书，而 emSign ECC Root CA - G3 又给这个根做了交叉签名。扫描到的证书包里都没有 Root TLS CA - G3 本身，所以这里要看的是给它交叉签名的那个根。Sectigo 还用自己的 AAA Certificate Services 根证书给每张中间证书做了交叉签名。那是 Comodo 在 2004 年签发的证书，有效期到 2028 年。如果客户端把含有 emSign ECC Root CA - G3 或 AAA Certificate Services 的证书包用作信任锚，又跳过吊销检查，它就会接受从叶证书经出问题的中间证书通往该根的证书链，因为 TLS 握手时中间证书由攻击者提供。

Mozilla 在[10 月 20 日的通知](https://groups.google.com/a/mozilla.org/g/dev-tech-crypto/c/vSxZxnOMMvs)中写明，为应对此事，它移除了 emSign ECC Root CA - G3，所以这个根也算在那 95 张里。我扫描的包里有 10 个带着它：Excon、Stripe 的 Ruby 和 PHP 库、gRPC 的 Ruby、PHP 和 Python 版、Composer 的 ca-bundle、gocertifi、App Engine 的 API 桩代码和 virtualenv。直到 2026.7.22 版，certifi 还带着它，到了 2026.10.18 版才删掉，比修复表列出的 2026.10.19 版早一天。如果锁文件把版本钉在 2026.7.22 或其他带有这个根的版本上，安装时还是会把它装回来。

2025 年，Mozilla 不再把 AAA 视为可信的 TLS 根证书，certifi 在 [2025.4.26](https://pypi.org/project/certifi/2025.4.26/) 版中删掉了它。它不在上述 95 张之列，那个数字只统计 Mozilla 从计划里彻底移除的证书。我扫描的包里还有 17 个带着它，包括 honeybadger、httpclient、aws-sdk-v1、Guzzle 3、algoliasearch、nap、gocertifi、httplib2，以及 botocore 备用的证书包。Honeybadger、MRI 上的 httpclient、aws-sdk-v1 和 Guzzle 3 默认用这份文件提供信任锚，algoliasearch 把它加进已有的信任库，另外 12 个则在需要回退或代码明确选用时才用它。

pip 26.2.2 内置的 certifi 2026.10.19 不含这两个根。10 月 20 日，botocore [合并了修复](https://github.com/boto/botocore/pull/3838)，从备用证书包里移除了 AAA，但最新发布的 botocore 仍带着它。AWS [更新了 aws-sdk-core 那份来自 2018 年的证书包](https://github.com/aws/aws-sdk-ruby/pull/3461)，就在有人报告[这个问题](https://github.com/aws/aws-sdk-ruby/issues/3460)的当天。Excon 在 10 月 21 日发布的 1.8.0 版中[替换了证书包](https://github.com/excon/excon/pull/925)，gRPC 的[旧版回移补丁](https://github.com/grpc/grpc/pull/43700)还没合并。

<a id="package-metadata"></a>

### 软件包元数据[#](#package-metadata)

为了弄清这些事，我得下载近七千个归档包，把里面的文件逐个解析一遍。软件包内置信任库这件事，唯一的记录就是那个文件本身。一个应用用了 httpclient，它的依赖清单、锁文件和软件物料清单（SBOM）里记的是 `httpclient 2.9.0`、一个校验和，以及 `pkg:gem/httpclient@2.9.0`。应用建立 TLS 连接依赖的是 Mozilla 在 2014 年那份根证书列表，在这些文档里却只留下了 httpclient 的名字和版本。根证书一旦被撤下，下游漏洞扫描器和依赖管理机器人拿来匹配的就是这些名字和版本。要查「哪些包里有 AAA Certificate Services」，就得从归档包的内容查起。

Vlad Miricioiu 在[《二进制依赖：找出我们都在用的隐形软件包》](https://vlad.website/binary-dependencies-identifying-the-hidden-packages-we-all-depend-on/)里谈到了编译后代码的同一个问题。Python wheel 如果内置了预编译的 C 库，就依赖那个库，「尽管我们看不到这些依赖关系」，因为 wheel 的元数据只列出了 Python 依赖。CA 证书包就是他所说的「幽灵二进制依赖」，只不过 `.so` 换成了 PEM 文件。这些第三方数据在上游由 Mozilla 的根证书计划按自己的节奏维护、发布。有人在某个时候手动把它们拷进软件包，之后的每个版本就一直带着它们。

应用直接依赖 certifi 时，锁文件会写明 certifi 和版本号，工具就能跟踪。pip 把 certifi 内置进来，在 `src/pip/_vendor/vendor.txt` 里记下版本，但这个文件只是 pip 源码仓库的约定。装到机器上的 wheel 元数据里只列了 pip 自己。uv 的 `Cargo.lock` 里能看到 webpki-roots，从 PyPI 或 Homebrew 安装到的 uv 却只有一个可执行文件，根证书编进去了，锁文件没跟来。

gem 里名叫 `cacert.pem` 的文件只会出现在归档包的文件列表里。想知道里面有哪些根证书，就得解析它。很少有软件包注册表在数据结构里留出一个字段，表示「这个包内置了 X 的 Y 版本副本」。Debian 用 [`Built-Using`](https://www.debian.org/doc/debian-policy/ch-relationships.html#additional-source-packages-used-to-build-the-binary-built-using) 字段记录静态链接所用的源码，CycloneDX 用 [`pedigree`](https://cyclonedx.org/docs/1.6/json/#components_items_pedigree) 记录组件内容的来历。大多数 SBOM 都由工具根据锁文件生成，所以 httpclient 那一项只记了 `httpclient 2.9.0`，漏掉了里面那份 2014 年的根证书列表。
