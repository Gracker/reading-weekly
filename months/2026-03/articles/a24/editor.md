本书编者补充说明（AI 辅助）

篇首称 2025 年湾区连续举办 7 场 Meetup，文末社区概况称 2025 年硅谷举办 5 场。原文没有说明地域或统计口径是否不同，两处数字均保留，不能替作者选定其一。

图 11 把 10+ TB、硬件成本节省 70%+ 和统一两种检索方式列为金融客户案例的指标，归属分享者提供的材料。图 15 的 Curvine 主表条件是对象存储 oss、数据集 KShivendu/dbpedia-entities-openai-1M，P50/P90/P95/P99 分别为 21/26/30/37 ms，无缓存为 39/50/52/68 ms。其下另摘商业版 LanceDB 的表，测试硬件、并发和完整过滤条件没有一并给出，不能据两个摘录认定是同环境的对照实验。「性能相当」保留为演示材料的说法。

图 20 是使用省略号、末项逗号和未加引号字段的示意，不是可直接执行的 JSON。图 21 的查询类别写作 Heavy/Peek Query，保留 Peek 的原拼写，不擅改成 Peak。图 22 的 No ETL 与不同查询层级互不影响，均是 ScopeDB 幻灯片的产品表述，补译保留否定和隔离条件。

图 26 是报名／加群海报，水印覆盖的末行不影响两项用途判断；二维码编码未解读。图 27 为公开志愿者致谢名单，姓名按原图保留，头像内的背景细字不作为正文补件。其余现场照片只核照片用途、可见主题和原文图注，没有把讲台遮挡或投影外的内容补成完整讲义。

本书编者注（AI 辅助）

张帅介绍的金融知识库案例中，下降 70% 以上的是整体硬件成本。谈 ScopeDB 的问答里，70% 出自提问者，tison 解释了节省成本的途径，未在答复中确认这个比例。文末日程把硅谷站标为「本场」，深圳站的时间和地点见开篇。

本书编者补译（AI 辅助）

深圳站回顾里的「Schema On The Fly」可译作「按需确定数据结构」，「Agent-ready data infra」指供智能体直接使用的数据基础设施。

---

本书编者原图转写与补译（AI 辅助）

以下文字来自本篇原图的可见区域，转写和中文补译由本书编者整理，使用 AI 辅助。原图及其中的标识符保留；看不清或原图未显示的内容不作补写。

## 图 1：原图可见文字与补译

### 可读活动信息及英文中译
| 项目 | 原图转写 | 中文对应 |
|---|---|---|
| 左上方品牌文字 | Datastrato | 品牌名，保留原文 |
| 左上方圆形徽标环形文字 | APACHE LOCAL COMMUNITY | Apache 本地社区 |
| 圆形徽标下方小字 | Shenzhen Chapter | 深圳分会 |
| 主标题（第一行） | Data | 数据 |
| 主标题（第二行） | for AI Meetup | 面向人工智能的交流聚会 |
| 日期 | 2026年3月7日(周六) | — |
| 时间 | 13:30-17:00 | — |
| 地点 | 深圳 · 深国际华南数字谷 H 栋 4 楼 | — |

主标题合起来为 **「Data for AI Meetup」**，可译为「面向人工智能的数据交流聚会」。

图中没有可读的步骤、代码、表格、脚注、条件或否定表述。

## 图 2：原图可见文字与补译

### 可读正文逐项转写及中译
#### 标题与社区标志

| 原文 | 中译 |
|---|---|
| DATA FOR AI | 面向人工智能的数据 |
| COMMUNITY MEETUPS | 社区聚会 |
| Data for AI | 面向人工智能的数据（右上角标志文字） |

#### 成员来源说明

原文按行转写：
```text
Members come from
DATA & AI companies & startups around the world.
```

中译：
```text
成员来自
世界各地的数据与人工智能公司及初创企业。
```

#### 企业名称列表

原图按行转写，保留可见分隔符和末尾省略号：
```text
Alibaba、 Anyscale、 AWS、 Bilibili、 ByteDance、 Databricks、 Datastrato、
eBay、 IBM、 Intel、 LanceDB、 Lilith、 Meta、 Microsoft、 NVIDIA、 OpenAI、
Pinterest、 Roku、 Tencent、 Uber、 Xiaomi、 Zilliz ...
```

逐项中译或名称说明：

| 原文 | 中译／中文对应 |
|---|---|
| Alibaba | 阿里巴巴 |
| Anyscale | Anyscale（企业名称） |
| AWS | 亚马逊云服务 |
| Bilibili | 哔哩哔哩 |
| ByteDance | 字节跳动 |
| Databricks | Databricks（企业名称） |
| Datastrato | Datastrato（企业名称） |
| eBay | eBay（易贝） |
| IBM | 国际商业机器公司 |
| Intel | 英特尔 |
| LanceDB | LanceDB（企业／产品名称） |
| Lilith | 莉莉丝 |
| Meta | Meta（企业名称） |
| Microsoft | 微软 |
| NVIDIA | 英伟达 |
| OpenAI | OpenAI（机构名称） |
| Pinterest | Pinterest（企业名称） |
| Roku | Roku（企业名称） |
| Tencent | 腾讯 |
| Uber | 优步 |
| Xiaomi | 小米 |
| Zilliz | Zilliz（企业名称） |

#### 合作伙伴区

标题原文：
```text
Our Portfolio of Partners
```
中译：**我们的合作伙伴阵容**。

以下按标志区从上到下、从左到右记录可读文字。纯图形标志不根据外部知识补写名称。

| 位置 | 可读原文 | 中译／说明 |
|---|---|---|
| 第一行 | aws | 亚马逊云服务 |
| 第一行 | Uber | 优步 |
| 第一行 | 无文字的绿色图形标志 | 无可转写文字 |
| 第一行 | 无文字的红色图形标志 | 无可转写文字 |
| 第一行 | intel | 英特尔；旁有「®」 |
| 第一行 | Datastrato | Datastrato（企业名称） |
| 第一行 | VELODB | VELODB（企业／产品名称） |
| 第二行 | neo4j | neo4j（企业／产品名称） |
| 第二行 | Airbyte | Airbyte（企业／产品名称） |
| 第二行 | elastic | elastic（品牌名称） |
| 第二行 | Langflow | Langflow（产品名称） |
| 第二行 | star⚡tree | 字样为「star」与「tree」，中间是闪电图形；品牌名称 |
| 第二行 | Grafana Labs | Grafana 实验室 |
| 第二行 | eventual | eventual（品牌名称） |
| 第二行右侧至第三行 | EQUINIX | 易昆尼克斯；红色图形旁有「®」 |
| 第三行 | LAMBDATEST | LAMBDATEST（品牌名称） |
| 第三行 | [不可辨] | 位于 LAMBDATEST 与 zilliz 之间的细线字形标志，无法可靠逐字辨认 |
| 第三行 | zilliz | zilliz（企业名称） |
| 第三行 | DIFFBOT | DIFFBOT（企业／产品名称） |
| 第三行 | CONFLUENT | CONFLUENT（企业名称） |

#### 合影照片内的可读标题

照片中的投影幕布可读部分：
```text
Data for AI Meetup
The Agentic Future of
```

中译：
```text
Data for AI 聚会
……的智能体未来
```

第二行以下还有文字，但受人物遮挡且像素不足，记为 **[不可辨]**；不补全该标题。

本图没有可读代码、数值数据表、计量单位、脚注或条件／否定条款。

## 图 6：原图可见文字与补译

### 全部可读正文转写及英文中译
以下按原图区域排列；多行文字保留换行。

#### 顶部标题

**The Shift: From AI Models to AI Agents**  
中译：转变：从 AI 模型到 AI 智能体

**过去三年 AI 的演进**

#### 左侧时间线

| 时间原文 | 对应正文原文 | 英文中译 |
|---|---|---|
| 2022/3 | Large Language Models | 大语言模型 |
| 2024 | Retrieval Augmented<br>Generation | 检索增强生成 |
| 2025 | AI Agents | AI 智能体 |

其中「2022/3」按图中原样转写，不扩展或改写其时间含义。

#### 左下转变说明

**AI 正从**

**Answering**  
**Questions**

**→**

**Performing**  
**Tasks**

英文中译：
- Answering Questions：回答问题
- Performing Tasks：执行任务

#### 右上框架列表

**Emerging Agent Frameworks**  
中译：新兴智能体框架

逐项文字：
- **OpenClaw**  
  中译：OpenClaw（名称，保留原文）
- **OpenAgents**  
  中译：OpenAgents（名称，保留原文）
- **AutoGPT-like systems**  
  中译：类似 AutoGPT 的系统
- **Enterprise AI copilots**  
  中译：企业 AI 辅助助手

#### 右下能力区

**Key Capabilities**  
中译：关键能力

下列四项前均有勾选图标，位置为两行两列：

| 位置 | 英文原文 | 中译 |
|---|---|---|
| 第一行左侧 | Planning | 规划 |
| 第一行右侧 | Tool Usage | 工具使用 |
| 第二行左侧 | System Interaction | 系统交互 |
| 第二行右侧 | Autonomous Execution | 自主执行 |

#### 底部总结

**Agents are becoming the new software operators**  
中译：智能体正在成为新的软件操作员。

#### 其他正文要素

图中没有可见代码、数据表格、单位、脚注、条件说明或否定语句。

## 图 7：原图可见文字与补译

### 全部可读正文及对应中译
#### 标题
- **The Emerging Architecture**  
  中译：正在形成的架构

#### 左侧架构（按自上而下顺序）

1. **Human**  
   中译：人类
2. ↓
3. **AI Agents**  
   中译：人工智能智能体
4. ↓
5. **Data Control Plane**  
   中译：数据控制平面

   该框内有五个带勾选图标的条目，按原图两列布局转写：

   | 左列原文 | 中译 | 右列原文 | 中译 |
   |---|---|---|---|
   | Unified Catalog | 统一目录 | Metadata Graph | 元数据图谱 |
   | Access Policies | 访问策略 | Lineage | 血缘关系 |
   | Data Discovery | 数据发现 | —（此处无文字） | — |

6. ↓
7. **Multi-engine Data Platform**  
   中译：多引擎数据平台

#### 右侧连接对象面板

面板标题：
- **Data Control Plane Connects**  
  中译：数据控制平面连接

以下按原图每行、每列转写；这是卡片式列表，并非带表头的数据表：

| 行 | 左侧原文及中译 | 右侧原文及中译 |
|---|---|---|
| 第一行 | **Spark**：Spark（名称，保留原名） | **Trino**：Trino（名称，保留原名） |
| 第二行 | **Flink**：Flink（名称，保留原名） | **Ray**：Ray（名称，保留原名） |
| 第三行 | **AI Pipelines**：人工智能流水线 | **Lakehouse Storage**：湖仓存储 |
| 第四行（横跨面板） | **Vector Databases**：向量数据库 | 此行为横跨布局，无独立右栏 |

正文中**没有可读数字、单位、脚注、条件说明、否定表述或代码**。

## 图 9：原图可见文字与补译

### 正文逐字转写
#### 标题
面对海量多模态数据，传统数据湖的困境

#### 标题下说明
传统数据湖在面对大规模多模态数据时，面临存储、计算、管理和治理上的诸多挑战。

#### 左上分区
**存不好**

- 格式碎片化（Parquet/ORC）无法高效混存
- 随机访问性能差，为批量扫描设计，点查慢
- 向量检索能力缺失：向量是大模型理解真实世界的桥梁

#### 右上分区
**算不动**

- 异构计算调度难，传统引擎聚焦CPU，缺乏GPU调度能力
- 模型训练和预处理割裂，分别使用不同计算引擎

#### 左下分区
**管不住**

- 文件夹管理：无集中元数据，无权限管制
- 传统元数据服务：性能差、依赖重、无深度鉴权

#### 右下分区
**治不了**

- 多模态文件持续入湖，向量索引无法及时覆盖
- 同一数据集反复处理导致大量成本，历史版本混乱
- 多版本引发存储膨胀失控

正文中没有表格、代码、数字数值、计量单位或脚注。

### 信息型英文逐项中译
- **Parquet/ORC**：Parquet／ORC 数据格式名称，专名保留原文。
- **CPU**：中央处理器。
- **GPU**：图形处理器。

## 图 10：原图可见文字与补译

### 正文逐项转写
以下按原图层级及从左到右顺序转写；原图中的「★」一并保留。

#### 标题
TBDS全新一代AI湖仓产品架构

#### 应用场景
- 传统数据工程
- AI 增强数据分析 ★
- 数据科学分析 ★
- Data Agent ★

#### 开放 API
- SDK
- RESTful API
- MCP ★
- ...

#### 多模态湖仓

##### 多模态计算
- 数据引擎
- AI引擎 ★

##### 多模态元数据
- Table
- Function ★
- FileSet ★
- Model ★

##### 多模态存储
- Open Table Format: TBDS–Iceberg
- AI Lake Format: Lance ★
- TBDS–FS

##### 右侧模块
- 统一元数据
  - MetaService
- 统一表治理
  - Lakekeeper

#### 右侧说明文字

**①开放API：**
> TBDS湖仓平台通过多种协议方式开放上  
> 层应用，满足数据和AI应用的生态对接需  
> 求。

**②多模态湖仓：**
> 在TBDS湖仓一体基础上深度融合数据与AI能  
> 力，将过去因技术限制而「沉默」的、高价值  
> 的非结构化数据（文本、图像、音视频等）  
> 与结构化数据无缝融合，以更低的成本、更  
> 高的效率，催生全新的、由AI驱动的业务洞  
> 察和应用。

图中没有数据表格、代码段、计量单位或另列脚注；可见编号为「①」「②」。「★」未见图例解释。

### 信息型英文逐项中译
下列译文与原文分开列出；产品名称及标识符保留，不据此扩写原图未给出的全称。

| 原图英文或中英混合文字 | 完整中译 |
|---|---|
| TBDS全新一代AI湖仓产品架构 | TBDS全新一代人工智能湖仓产品架构 |
| AI 增强数据分析 ★ | 人工智能增强数据分析 ★ |
| Data Agent ★ | 数据智能体 ★ |
| 开放 API／开放API | 开放应用程序编程接口 |
| SDK | 软件开发工具包 |
| RESTful API | REST风格的应用程序编程接口 |
| MCP ★ | MCP ★（原图未给出全称） |
| AI引擎 ★ | 人工智能引擎 ★ |
| Table | 表 |
| Function ★ | 函数 ★ |
| FileSet ★ | 文件集 ★ |
| Model ★ | 模型 ★ |
| Open Table Format: TBDS–Iceberg | 开放表格式：TBDS–Iceberg |
| AI Lake Format: Lance ★ | 人工智能湖格式：Lance ★ |
| TBDS–FS | TBDS–FS（标识符保留） |
| MetaService | 元数据服务 |
| Lakekeeper | Lakekeeper（名称保留） |

右侧说明中含英文缩写的句子，对应完整中文为：

- **①** TBDS湖仓平台通过多种协议方式开放上层应用，满足数据和人工智能应用的生态对接需求。
- **②** 在TBDS湖仓一体基础上深度融合数据与人工智能能力，将过去因技术限制而「沉默」的、高价值的非结构化数据（文本、图像、音视频等）与结构化数据无缝融合，以更低的成本、更高的效率，催生全新的、由人工智能驱动的业务洞察和应用。

## 图 11：原图可见文字与补译

### 全部可读正文转写
#### 标题
金融客户案例详解

#### 左侧蓝色框
客户痛点

- **数据量极大：** 10+ TB 文本数据
- 需同时支持文本检索与向量检索
- **存多算少：** 日常流量低，但计算成本极高
- 旧架构为存算一体的检索服务，资源消耗大

#### 右侧方案
TBDS 方案

- 从中心化向量文本服务转向 AI数据湖 **存算分离**架构
- 构建企业内部知识库，统一检索入口
- 存储与计算按需独立扩缩

#### 下方三项指标（从左至右）

| 左侧 | 中间 | 右侧 |
|---|---|---|
| 10+TB | 70%+ | 2 |
| 文本数据量 | 硬件成本节省 | 检索模式统一 |
| — | — | 文本 + 向量 |

「—」仅表示该位置没有文字，不是原图字符。原图没有正文脚注、代码或其他表格。

### 信息型英文及单位中译
- **TBDS 方案**：TBDS 方案。原图未提供 TBDS 的全称，保留该标识。
- **10+ TB／10+TB**：10 太字节以上；原图两处写法分别有空格和无空格。
- **AI数据湖**：人工智能数据湖。
- **70%+**：百分之七十以上。

## 图 12：原图可见文字与补译

### 可见标题与署名
投影标题按原图换行转写：

> Gravitino&Curvine在OPPO多  
> 模态数据湖应用实践

其中，Gravitino、Curvine为名称，保留原文；OPPO为品牌名称，保留原文。

署名：

> David OPPO大数据架构负责人

David为人名，保留原文。

## 图 13：原图可见文字与补译

### 全部可读正文转写
以下按标题、说明及架构层级整理。模块内因排版产生的换行以「／」表示；不补写仅有图标而没有文字的名称。

#### 标题与价值说明

- OPPO的多模态数据湖架构
- 多模态数据湖的价值
- 1、多模态、结构化数据统一存储，解决数据孤岛问题
- 2、统一元数据，统一管理，系统性数据治理
- 3、统一查询，联合分析，充分挖掘多模态数据价值

#### 第3层：上方应用模块

层级编号：**3**

从左至右：

1. 全模态数据挖掘分析
2. 全模态标签生产
3. 全模态算法开发
4. 全模态数据搜索

#### 第2层：管理、算子、检索与处理模块

层级编号：**2**

##### 上排左侧：统一元数据

内部模块从左至右：

| 位置 | 原文（「／」表示原图换行） |
|---|---|
| 1 | 数据／血缘 |
| 2 | 生命／周期／管理 |
| 3 | 数据／健康／分 |
| 4 | 数据／路由 |
| 5 | .... |

##### 上排中间：多模态算子

内部模块从左至右：

| 位置 | 原文（「／」表示原图换行） |
|---|---|
| 1 | ML／算子／合集 |
| 2 | 视频／算子／合集 |
| 3 | 图片／算法／合集 |
| 4 | 文本／算法／合集 |
| 5 | 标签／算法／合集 |
| 6 | …… |

##### 上排右侧：智能检索

内部为两行三列：

| 行 | 左列 | 中列 | 右列 |
|---|---|---|---|
| 上行 | 向量索引／构建 | 全文索引／构建 | 混合检索 |
| 下行 | 检索排序 | 效果评估 | …… |

##### 下排左侧：结构化批处理

内部从左至右：

- Spark
- Hive
- ……

##### 下排中左：MLOPS

内部从左至右：

- GPU／调度
- 模型／训练
- 模型／发布

##### 下排中右：多模态数据处理

可读产品标识：

- LanceDB
- APACHE Spark™

其中「APACHE」为标识中的小字，「Spark」为主体字样，旁有「™」标记。

##### 下排右侧：多模态大模型

- 多模态大模型

该模块下方有三个图形标识，未见可读文字；不据图标补写名称。

#### 第1层：数据类别

层级编号：**1**

##### 左侧

- 结构化数据

下方标识中可读文字：

- HIVE
- Apache
- hudi

另有一个蓝色图形标识，无可读文字。

##### 右侧

- 非结构化数据
- Lance
- PDF

此外有图片、波形、视频形状的图标，无其他可读正文。

#### 右侧纵向管理模块

从上至下：

1. 全模态数据／资产管理
2. 全模态数据／权限管理
3. 全模态数据／治理

#### 数字、单位、代码、条件与脚注核验

- 架构层级编号为：**3、2、1**。
- 价值说明条目编号为：**1、2、3**。
- 图中未见计量数值、计量单位、代码、条件说明、否定语句或正文脚注。
- 各模块中的省略点已在上文对应位置保留，不据此推断后续内容。

### 信息型英文逐项中译
| 原文 | 中文对应 |
|---|---|
| OPPO | 品牌名称，保留原名 |
| ML | 机器学习；「ML算子合集」即「机器学习算子合集」 |
| Spark | 产品名称，保留原名 |
| Hive / HIVE | 产品名称，保留原名 |
| MLOPS | 机器学习运维 |
| GPU | 图形处理器；「GPU调度」即「图形处理器调度」 |
| LanceDB | 产品名称，保留原名 |
| APACHE / Apache | Apache名称，保留原名 |
| hudi | 产品名称，保留原名 |
| Lance | 产品名称，保留原名 |
| PDF | 便携式文档格式 |
| ™ | 商标标记 |

## 图 14：原图可见文字与补译

### 全部可读正文转写
#### 标题
Gravitino统一全模态元数据

#### 左侧正文
**能力成果**

➢ 统一元数据：Hive + Lance 一套目录  
➢ 联邦查询：一条 SQL 跨表 JOIN  
➢ 双链路打通：Connector + lance-spark 均对接  
　Gravitino

**收益**

➢ 用户：一次查、少搬数、权限统一  
➢ 架构：元数据集中、易扩展、易治理

#### 右侧架构图文字
- Spark SQL
- Hive 查询链路
- Lance 查询链路
- Gravitino Spark Connector
- lance-spark Catalog
- Lance REST Service
- Gravitino Server
- Hive Catalog
- Lance Catalog
- Hive Metastore
- Lance 数据
- Hive 表数据

#### 图中可见箭头关系
- Spark SQL → Gravitino Spark Connector，分支标注为「Hive 查询链路」。
- Spark SQL → lance-spark Catalog，分支标注为「Lance 查询链路」。
- Gravitino Spark Connector → Gravitino Server。
- lance-spark Catalog → Lance REST Service → Gravitino Server。
- Gravitino Server → Hive Catalog → Hive Metastore → Hive 表数据。
- Gravitino Server → Lance Catalog → Lance 数据。

### 信息型英文逐项中译
以下保留产品名、组件名及标识符，不将其改写为其他名称。

| 原图英文或中英混合内容 | 完整中译 |
|---|---|
| Gravitino统一全模态元数据 | Gravitino 统一全模态元数据 |
| 统一元数据：Hive + Lance 一套目录 | 统一元数据：Hive 与 Lance 共用一套目录 |
| 联邦查询：一条 SQL 跨表 JOIN | 联邦查询：一条结构化查询语言语句进行跨表连接 |
| 双链路打通：Connector + lance-spark 均对接 Gravitino | 双链路打通：连接器与 lance-spark 均对接 Gravitino |
| Spark SQL | Spark 结构化查询语言 |
| Hive 查询链路 | Hive 查询链路 |
| Lance 查询链路 | Lance 查询链路 |
| Gravitino Spark Connector | Gravitino Spark 连接器 |
| lance-spark Catalog | lance-spark 目录 |
| Lance REST Service | Lance REST 服务 |
| Gravitino Server | Gravitino 服务器 |
| Hive Catalog | Hive 目录 |
| Lance Catalog | Lance 目录 |
| Hive Metastore | Hive 元数据存储 |
| Lance 数据 | Lance 数据 |
| Hive 表数据 | Hive 表数据 |

## 图 15：原图可见文字与补译

### 全部可读正文及表格转写
#### 标题、条件

> LanceDB向量查询加速

> 对象存储：oss  
> 数据集：KShivendu/dbpedia-entities-openai-1M

其中 `LanceDB`、`oss` 和数据集标识按原样保留，不补写其含义。

#### 主表

左上角表头为空。

|  | P50（ms） | P90（ms） | P95（ms） | P99（ms） |
|---|---:|---:|---:|---:|
| curvine 缓存 | 21 | 26 | 30 | 37 |
| 无缓存 | 39 | 50 | 52 | 68 |

表头英文及单位中译：
- `P50`：第50百分位。
- `P90`：第90百分位。
- `P95`：第95百分位。
- `P99`：第99百分位。
- `ms`：毫秒。
- `curvine`：名称，保留原文。

#### 主表下方说明

> LanceDB 商业版官方测试数据，与Curvine+社区版LanceDB 的性能相当

其中「与Curvine+社区版LanceDB 的性能相当」为加粗文字。`LanceDB`、`Curvine` 为名称，保留原文。

#### 内嵌截图顶部英文

可见文字逐行转写：

> filtering, our query latency remains as low as 50ms. It is important to note that we can support  
> thousands of QPS with such query performance.

完整可见部分中译：

> 过滤，我们的查询延迟仍低至50毫秒。需要注意的是，在这样的查询性能下，我们可以支持每秒数千次查询。

说明：首行从 `filtering,` 开始，是截取后的语句片段；不补写此前内容。`QPS` 为每秒查询次数。

#### 内嵌截图表格

| Percentile | Vector Search | Vector Search w. Filtering | Full-Text Search |
|---|---|---|---|
| P50 | 25ms | 30ms | 26ms |
| P90 | 26ms | 39ms | 37ms |
| P99 | 35ms | 50ms | 42ms |

对应完整中译：

| 百分位 | 向量搜索 | 带过滤的向量搜索 | 全文搜索 |
|---|---|---|---|
| 第50百分位 | 25毫秒 | 30毫秒 | 26毫秒 |
| 第90百分位 | 26毫秒 | 39毫秒 | 37毫秒 |
| 第99百分位 | 35毫秒 | 50毫秒 | 42毫秒 |

截图中，`Vector Search` 一列被红色矩形框标出。

图中没有可读脚注，也没有代码。

## 图 17：原图可见文字与补译

### 全部可读信息转写及中译
以下按原图区域排列。英文正文保留原文，逐项附中译。

#### 标题及右上角标识

- **Apache Gravitino: Next-gen unified catalog for data/AI**  
  中译：Apache Gravitino：面向数据／人工智能的下一代统一目录。
- **Datastrato**  
  品牌名称，保留原名。

#### 架构图上层：产品名称

从左至右：

| 原文 | 中译／说明 |
|---|---|
| trino | 产品名称，保留原名 |
| Spark | 产品名称，保留原名 |
| Flink | 产品名称，保留原名 |
| DORIS | 产品名称，保留原名 |
| ClickHouse | 产品名称，保留原名 |
| PyTorch | 产品名称，保留原名 |
| TensorFlow | 产品名称，保留原名 |

#### 架构图中层

标题：

- **Metadata Lake Using Gravitino**  
  中译：使用 Gravitino 的元数据湖。

内部栏目从左至右：

| 原文 | 中译 |
|---|---|
| Hive Metastore | Hive 元数据存储 |
| Built-in Catalog | 内置目录 |
| Schema Registry | 模式注册中心 |
| Fileset Management | 文件集管理 |
| Model Catalog | 模型目录 |

其中 **Fileset Management** 在图中分为两行：
```text
Fileset
Management
```

#### 架构图下层

从左至右：

| 原文 | 中译 |
|---|---|
| Hadoop Data Lake | Hadoop 数据湖 |
| Data Warehouse | 数据仓库 |
| Streaming Processing | 流式处理 |
| Unstructured Data | 非结构化数据 |
| Machine Learning | 机器学习 |

其中 **Unstructured Data** 在图中分为两行：
```text
Unstructured
Data
```

#### 右侧正文

标题：

- **Problems to solve**  
  中译：待解决的问题。

三个项目的逐字转写如下，保留图中换行：

**第一项**
```text
Have a 「whole picture」
of your data and AI
assets
```
中译：全面了解你的数据和人工智能资产的「全貌」。

**第二项**
```text
Manage metadata in
one entry while keep
data in original place.
```
中译：在一个入口中管理元数据，同时将数据保留在原位置。  
原文使用的是 **while keep**，此处未修补其英文语法。

**第三项**
```text
Governance in one
place, secure and audit
all the access
```
中译：在一处进行治理，保障所有访问的安全并对其进行审计。

#### 底部网址

- **https://gravitino.apache.org/**  
  说明：网址原样保留。

#### 关键数字、单位、表格、代码与脚注

- 图中没有可读的数值指标或计量单位。
- 没有正文表格或代码。
- 没有可读脚注，也没有另行标出的条件或否定条款。

### 图形关系
- 上层产品标识区通过向下箭头连接到 **Metadata Lake Using Gravitino** 区域。
- 中层元数据湖区域通过向下箭头连接到底层数据与应用类别。
- 上下层均使用分隔线区分部分栏目。
- 箭头和图标本身没有额外文字。

## 图 18：原图可见文字与补译

### 全部可读正文转写及中译
以下按原图的位置与层级列出；英文原文保留，逐项附中文翻译。

#### 标题

- **Apache Gravitino Architecture**  
  中译：Apache Gravitino 架构

#### 左侧分层标签

| 原文 | 中译 |
|---|---|
| Functionality layer | 功能层 |
| Interface layer | 接口层 |
| Core with object model | 带有对象模型的核心 |
| Connection Layer | 连接层 |

其中「Core with object model」在原图分为两行显示：「Core with object」／「model」。

#### 功能层：从左到右

| 原文 | 中译 |
|---|---|
| Unified Processing | 统一处理 |
| Unified Governing | 统一治理 |

#### 接口层：从左到右

| 原文 | 中译 |
|---|---|
| Unified REST APIs | 统一 REST API |
| Iceberg REST APIs | Iceberg REST API |
| Lance REST APIs | Lance REST API |

#### 核心区域

上方居中的模块：

- **Metalake**  
  中译：元数据湖

下方四列模块逐行转写如下。此处使用表格仅为对应原图位置，原图本身不是数据表格。

| 原图行位置 | 第一列 | 第二列 | 第三列 | 第四列 |
|---|---|---|---|---|
| 第一行 | Catalog（目录） | Catalog（目录） | Catalog（目录） | Catalog（目录） |
| 第二行 | Schema（模式） | Schema（模式） | Schema（模式） | Schema（模式） |
| 第三行 | Table（表） | Fileset（文件集） | Model（模型） | Topic（主题） |

#### 连接层：从左到右

原图共有四个独立模块，文字均为：

1. **Connection**——连接
2. **Connection**——连接
3. **Connection**——连接
4. **Connection**——连接

#### 底部图标标签：从左到右

| 原文 | 中译 |
|---|---|
| Tabular | 表格型数据 |
| Files | 文件 |
| Models | 模型 |
| Message Queue | 消息队列 |

#### 右侧存储图标标签

原图分两行：

> Metadata  
> Storage

中译：元数据存储。

#### 数字、单位、脚注、条件、否定与代码

图中未见正文数字、计量单位、脚注、条件性文字、否定性文字或代码。

## 图 20：原图可见文字与补译

### 全部可读正文与中译
#### 标题及左侧列表

| 原文 | 完整中译 |
|---|---|
| Schema On The Fly | 即时生成模式 |
| Logs and traces | 日志与追踪 |
| Real user monitoring | 真实用户监控 |
| A/B testing | A/B 测试 |
| Anti-scam strategy | 反诈骗策略 |
| Context management | 上下文管理 |

#### 上半部分：代码框

框标题：**User Action**  
中译：**用户行为**

代码逐字转写如下，保留原图中的省略号及末项后的逗号，不修补：

```text
{
  "time": "...",
  "id": "...",
  "attr_1": "...",
  "attr_2": "...",
  "message": "...",
}
```

框右侧为向右箭头，箭头上方有青绿色圆形、白色对勾标记。

#### 上半部分：表格

表格标题：**events**  
中译：**事件**

表格有四列，表头与唯一展示的数据行如下；`var` 单元格中的换行另列于表后：

| time | id | msg | var |
|---|---|---|---|
| ... | ... | ... | 见下方逐行转写 |

`var` 单元格：

```text
{
  attr_1: ...,
  attr_2: ...,
}
```

表头中译：

- **time**：时间
- **id**：标识
- **msg**：消息
- **var**：变量

以上原表头作为字段标识保留，不替换为中文。

#### 下半部分：代码框

框标题：**User Action**  
中译：**用户行为**

代码逐字转写如下：

```text
{
  "time": "...",
  "id": "...",
  "attr_2": "...",
  "attr_3": "...",
  "message": "...",
}
```

框右侧同样为向右箭头，箭头上方有青绿色圆形、白色对勾标记。

#### 下半部分：表格

表格标题：**events**  
中译：**事件**

| time | id | msg | var |
|---|---|---|---|
| ... | ... | ... | 见下方逐行转写 |

`var` 单元格：

```text
{
  attr_2: ...,
  attr_3: ...,
}
```

表头中译与上表相同：**time：时间；id：标识；msg：消息；var：变量**。字段标识本身不翻译替换。

#### 数字、单位、脚注、条件与否定

- 可见数字为代码标识符中的 `1`、`2`、`3`，已按各处原文完整转写。
- 未见计量单位、脚注、额外条件或否定语句。
- 图中的 `...` 均为原图可见的省略写法，不代表本回答省略了内容，不据此推断其所代替的数据。

## 图 21：原图可见文字与补译

### 全部可读正文转写及中译
按从上到下、从左到右的位置列出；保留原图拼写，不按常识改写。

| 位置 | 原文 | 完整中译 |
|---|---|---|
| 左上标题 | `ScopeDB Architecture` | ScopeDB 架构 |
| 右上品牌标志 | `ScopeDB` | ScopeDB（品牌名称） |
| 左侧上方 | `Real-time Ingestion` | 实时摄取 |
| 中间上方 | `Regular Query` | 常规查询 |
| 右侧上方 | `Heavy/Peek Query` | 重型／Peek 查询（原图拼写保留，未替作者解释其类别含义） |
| 左侧实线分组框 | `Ingestion Group` | 摄取组 |
| 中间实线分组框 | `Regular Group` | 常规组 |
| 右侧虚线分组框 | `Temporary Group` | 临时组 |
| 大外框右下，分两行 | `ScopeDB`<br>`Deployment` | ScopeDB 部署 |
| 底部存储圆柱内 | `Shared Object Storage (S3, GCS, Azblob, etc.)` | 共享对象存储（S3、GCS、Azblob 等） |

**数字、单位、表格、脚注、条件、否定与代码：**
- 正文可读数字仅有存储名称 `S3` 中的 `3`，不是带单位的数值。
- 无表格、脚注、条件说明、否定语句或代码。
- `S3`、`GCS`、`Azblob` 按原图保留名称。

## 图 22：原图可见文字与补译

### 全部可读正文及逐项中译
#### 标题
原文：`Why ScopeDB`  
中译：为什么选择 ScopeDB

#### 正文
1. 原文：`No ETL. The data flow of insight is equal to transactions.`  
   中译：无需 ETL。洞察的数据流等同于事务。

2. 原文：`Flexibility. Gradually qualify table schemas.`  
   中译：灵活性。逐步细化表模式。

3. 原文（保留原图换行）：
   ```text
   ScopeQL. One language for both ingestion reshaping and
   any-shape queries.
   ```
   中译：ScopeQL。一种语言，同时用于摄取转换和任意形态的查询。

4. 原文：`Isolation. Different query tiers won’t affect each other.`  
   中译：隔离性。不同的查询层级不会相互影响。

5. 原文：`Cloud elasticity. Pay for resources exactly needed.`  
   中译：云弹性。只为确切需要的资源付费。

#### 品牌文字
右上角标志文字：`ScopeDB`（品牌名称，保留原名）。

图中没有表格、代码、数字、单位或脚注。正文中的否定表述包括 `No ETL` 和 `won’t affect each other`，已完整转写。

## 图 24：原图可见文字与补译

### 可见标题及中译
左侧活动立牌的大标题为：

> Data for AI Meetup

中文：**面向人工智能的数据交流会**。

标题在立牌中分行、分区排布：「Data」「for AI」位于左部，「Meetup」位于右部。

## 图 26：原图可见文字与补译

### 全部可读文字转写
按原图左右分区、自上而下记录：

#### 左侧
> 立即报名  
> 请扫码二维码填写报名表单  
> 名额有限，先到先得～

其中「请扫码二维码」为原图可见措辞，未作修正。

#### 右侧
> 加入社群  
> 欢迎扫码加入活动群  
> 提前获取会议焦点与交流

最后一行受到前景水印遮挡，部分笔画重叠，以上为可辨读文字；被遮位置的字形细节无法完整核验。

#### 右下方叠加水印
> 公众号 DataforAI社区

其中英文名称 **DataforAI** 保留原名；按字面可译为「用于人工智能的数据」。整条水印可理解为「公众号：DataforAI社区」。

图中没有可读的数字、单位、表格、脚注或代码。二维码仅作为可见图形记录，不推断其中编码内容。

## 图 27：原图可见文字与补译

### 主体文字逐项转写及中译
#### 标题
原文：**Thanks to our Voluteers**  
中译：**感谢我们的志愿者**。  
注：原图英文写作「Voluteers」，此处保留原拼写。

#### 第一排姓名（从左至右）
1. 林知渝
2. 邵佳琪
3. 吴泓东
4. 小花
5. 突突
6. Freddy
7. 秀秀

「Freddy」为人名，可音译为「弗雷迪」；原图未提供中文姓名。

#### 第二排姓名（从左至右）
1. 赵友杰
2. 张俭
3. 许静雯
4. 林夏
5. 立秋
6. 许文峰
7. 邓煜

#### 右上角标识
原文分两行：
```text
Data
for AI
```
中译：**用于人工智能的数据**。

#### 底部账号文字
原文：**公众号 · DataforAI社区**

其中「DataforAI」与右上角品牌名称相呼应；整句可理解为「公众号 · 面向人工智能的数据社区」，但原图账号名应按上述原文保留。

### 头像内可读文字及可辨范围
- 第一排第1张头像内，牌子文字：**撸铁至上**。
- 第二排第2张人物照片内，背景左上方可见数字片段：**202**；其后内容被人物等遮挡，不能据此补全。
- 同一人物照片背景下方及话筒牌上的细小文字：**[不可辨]**。
- 第一排第1张头像左下方斜置物体上的细小英文：**[不可辨]**。
- 第一排第5张绿色插画内左侧的小字：**[不可辨]**。

图中没有可读的代码、单位、表格、脚注或条件说明。
