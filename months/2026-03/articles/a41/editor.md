# 阅读边界与版本说明

本译稿对应 arXiv:2503.21460v1（2025 年 3 月 27 日），共 26 页。方法、应用和风险判断属于综述作者，中译及以下说明不构成相关研究的独立复现。

## 原文措辞和文献归属

- 首页的 Fellow, IEEE 是 Dacheng Tao 与 Philip S. Yu 的荣衔，不是另两位作者。作者机构及联系邮箱来自论文公开首页，不是收藏者个人资料。
- 引言中「have achieved generational across multiple dimensions」缺少中心名词；译文保留这一原文缺损并单独标明，没有补成作者未写出的具体能力结论。
- 图 2 中写作 Betch-Generated，正文为 batch-generated；图中 Wijudge、Latrieval 等标识与正文或参考文献的拼写也有差异。各处按所收版本分别保留，不默默统一作者原文。
- 第 3.2.1 节写作 REST APT；第 5.1.4 节先写 KALIN、后写 KAILIN。译文保留这些来源写法。第 4.2.1 节对 FITD 的描述确为「逐渐纳入无害请求」，没有按常识改成「有害请求」。
- 第 4.4.2 节原句在语法上将 misinterpreted 和 overestimated 都指向「这一局限」，与后文过度依赖模型的逻辑关系存在疑点。译文未将第二个动词的对象擅改为「模型能力」。
- 方法名与文献条目也有待进一步核查的对应问题。例如正文和表 1 以 [74] 指称 LLM-Blender，而书目 [74] 的题名为 Llmlingua: Compressing prompts for accelerated inference of large language models。这里保留原综述的引用，不据此宣称相关引文已逐篇验证。

## 阅读范围

第 6 节包括 6.1–6.6 六个挑战与未来方向，第 7 节为结论；英文参考文献 [1]–[329] 保留。书目的分栏和编号关联按原页版式整理，原有英文、URL 和行末连字符未作学术校订。论文没有另附算法代码或附录。

医学、隐私与攻击方法是公开综述中的研究对象。模拟医院、患者智能体及医疗基准不等于临床有效性证明；译文保留作者关于不确定性、人工核验和严格验证的限定，不延伸为医疗建议。


## 独审后增补（本书编者，AI 辅助，2026-12-14）

- 安全基准 ASB（Agent security bench）：正文第 4.1/4.2.1 节、表 4 把相关注入／防御数据指向 [176]，而本版书目 [176] 实为 W. Zhang 等《Agent-pro: Learning to evolve via policy-level reflection and optimization》（ACL 2024）。这是原综述的引文对象错配，非译文问题；按编号查证会落在错误对象上，「最高攻击成功率」等数字只当原综述未独立核实的陈述读。保留原编号与书目，不代作者替换。
- 图 2 的 Hybrid Architecture 名单（KnowAgent [83]、WKM [84]、Textgrad [85]）与表 1 及 §2.2.3 正文所列（CAMEL、AFlow、EoT 等）不对应，属分类与章节映射分歧；阅读分类时以正文与表 1 为准并看图注，不据图名单重构方法归类。
