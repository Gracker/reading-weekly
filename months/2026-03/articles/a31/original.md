# 谈设计决策（1）

决策无处不在。每天每个人都会做出无数的决策，吃什么饭穿什么衣服，已经变成无意识的行为。软件构建过程中，从需求，分析，开发，测试各个环节和阶段，也进行着无数的决策。作为一个理性软件工程师，肯定希望自己做出的决策都是合理的，有价值的。每个优秀的软件工程师要主动去思考设计决策过程。软件架构定义中一个有意思的定义，就是用设计决策进行定义，重要的设计决策是架构设计确定形状的过程：
>
> "Architecture represents the significant design decisions that shape a system, where significant is measured by cost of change." -- Grady Booch

![](images/a31-001.jpg)

理解一个复杂软件，可以根据三种方式进行理解软件分别是：结构维度（静态）、行为维度（动态）、演化维度（进化）。结构维度的核心在于从代码中发现实现各种功能和非功能需求的结构（如并发，通信，内存，存储，冗余等）。行为维度在于从运行的角度挖掘组件之间的实际交互，干扰等，目前主要手段是可观测技术。演化维度，核心在于挖掘软件为什么是进化成现在这个样子。理解演化就要从设计决策开始。

Decision定义a conclusion or resolution reached after consideration. 设计决策不言自明的就是影响软件形状和结构做出的重大选择。如果作为一个软件的Meta Thinker的话，需要思考在软件构建中会经常做那些设计决策。发现设计决策，就要思考从什么地方可以找到设计决策，如何从现有项目中用什么方法进行挖掘（基于聚类和LLM），及其在AI时代如何更好的利用好这些软件知识？

之前在[软件设计的时候大脑在想什么？](https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ==&mid=2247484091&idx=1&sn=232e0c301aa8ee0b9f135f48b5065d10&scene=21#wechat_redirect)中提到过自己多年在DRB和TMG评审会议进行技术方案评审，在会上会在DFX角度做各种判断和决策，如故障预防检测恢复选择，并发方式选择，IPC通信方式选择，API命名选择，周边系统的影响，人力总成本，服务器成本等等。做出合理的判断和决策是一个非常困难的事情，要考虑各种约束，如技术约束（物理定律、算法极限）、人的约束（团队组织、技能获取）、经济约束（投入产出比）、法律约束（数字版权）、伦理约束（该不该做）等。

挖掘软件设计决策信息也是非常困难的一件事。一是因为组织原因，各种技术评审组织，每个技术评审组织评审软件方面不同，如安全，DFX，性能等。二是因为没有什么结构化的存储，基本都在会议纪要，录音，甚至一些群讨论里面。开源社区会好一些，从邮件列表，ISSUE讨论，COMMIT提交的一些信息中可以看到一些why和决策信息。三是以前没有技术手段，工程师惰性也不会按照固定的格式记录设计决策。

但是理解软件尤其复杂软件，设计决策是一个非常重要的方面，对于软件工程研究也是重要的一个维度。在大模型时代，多模态数据处理能力及其大模型总结抽取归纳推理能力增加，从已有的历史资产中提取决策知识变得可行。之前我自己做了一个小工具（仍需要完善），就是从Github issue中挖掘设计决策信息作为一个尝试。通过大模型做好设计决策挖掘，就要把prompt和上下文设计好，及其结构化按照一定格式输出。目前业界对于设计决策也提供了几个模板，可以参考如：

定义1：documenting-architecture-decisions
> **Title**
> These documents have names that are short noun phrases. For example, "ADR 1: Deployment on Ruby on Rails 3.0.10" or "ADR 9: LDAP for Multitenant Integration"  
> **Context** This section describes the forces at play, including technological, political, social, and project local. These forces are probably in tension, and should be called out as such. The language in this section is value-neutral. It is simply describing facts.  
> **Decision** This section describes our response to these forces. It is stated in full sentences, with active voice. "We will ..."  
> **Status** A decision may be "proposed" if the project stakeholders haven't agreed with it yet, or "accepted" once it is agreed. If a later ADR changes or reverses a decision, it may be marked as "deprecated" or "superseded" with a reference to its replacement.  
> **Consequences** This section describes the resulting context, after applying the decision. All consequences should be listed here, not just the "positive" ones. A particular decision may have positive, negative, and neutral consequences, but all of them affect the team and project in the future.

定义2：需求分析设计指导书
> **标题【必选】**
> ADR的 "标题" ,对架构决策的简短描述。  
> **背景【必选】** 推动架构师对此项架构决策的具体背景或问题进行描述，以及简洁扼要地表述可能的可选方案。决策背景在一定程度上也是对系统架构的一种描述。  
> **决策【必选】** 该部分包含了具体的架构决策以及相应的决策依据，原则上要使用肯定式、命令式的描述方式表述具体的架构决策，不要存在主观的、消极的、模棱两可的、可能存在歧义的措辞。说明：关注Why 而非 How，理解架构决策的原因比理解怎么实现更加重要  
> **影响【必选】** 该部分描述此项架构决策的整体影响。每项决策都会或多或少的对现有系统产生影响，包括好的影响和坏的影响，通过该章节推动架构师思考这些影响是否超过架构决策的收益。

下篇根据经验对设计决策进行一些分类和归纳，获得一些更加具体的案例。

**参考：**

* https://zhuanlan.zhihu.com/p/2014998893839033768  


