# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2508.02866v3（2025-08-20，IEEE e-Science 2025 版式），与 arXiv 当前最新版一致；arXiv 页面标注 CC BY 4.0。
- `original.md` 由 PDF 文本抽取而来，按双栏阅读顺序重排并保留页码标记；公式、代码清单以文本形式呈现，排版以 PDF 为准。图 4 是无图注行的代码清单，按页面区域截取。

## AI 辅助范围

- `translation.md` 正文来自 2026-07-01 的补译回填（原档 `02-全文翻译.md`，生成模型未记录），覆盖摘要、I 到 V 节、致谢与参考文献 29 条，本次逐节核对与原文对应，未改译文。参考文献已逐条译出，未再补入英文书目。
- `03-精读.md` 写于 2026-04-08，为十段式精读，非回填稿。
- 篇首总结、本说明、图中文字转写由 AI 在本轮生成；读图走 openai-codex 路由的 gpt-6.1-sol，原图哈希与模型回执留在内部 QA 目录。转写只记录模型实际读到的内容，模型标为不清的字不补写。

## 精读稿质量核

- 结构：十段齐全，含原文锚点表。
- 数字与论断核对：五类溯源查询 Q1 到 Q5、Flowcept 装饰器 `@flowcept_agent_tool`、`FlowceptLLM` 封装器、仅支持 LLM 的限定（§IV-A）、幻觉检测列为 future work（§V）、实时数据连接仍在开发（§IV-B），均能在原文找到对应句子。
- 精读第 4.1 节的关系链写法（如 `AgentTool → wasInformedBy → AIModelInvocation`）与图 3 的箭头方向一致。
- 未发现问题。精读把「性能开销未量化」列为局限，原文确实没有任何开销数据，这一条是精读者的判断而非作者自述，读者注意区分。

## 图表转写

本篇共 5 张图（图 1、2、3、4、5），无表。图 2 是 W3C PROV 标准图，图 4 是代码清单。以下转写图 3 与图 5 的图中文字，中文为编者译：

**图 3　PROV-AGENT 模型（W3C PROV 扩展，虚线表示 subClassOf）**

- 蓝色矩形（活动类）：Campaign、Workflow、Task、AgentTool、AIModelInvocation
- 米色椭圆（实体类）：DomainData、SchedulingData、TelemetryData、DataObject、ResponseData、Prompt、AIModel
- 橙色多边形（代理类）：AIAgent
- 实线关系：Campaign → Workflow（hadMember）、Workflow → Task / AgentTool（hadMember）、Task ↔ DomainData（used / wasGeneratedBy）、SchedulingData、TelemetryData → Task（wasGeneratedBy）、AgentTool ↔ DataObject（used / wasGeneratedBy）、AgentTool → AIModelInvocation（wasInformedBy）、AIModelInvocation → Prompt、AIModel（used）、ResponseData → AIModelInvocation（wasGeneratedBy）、AgentTool → AIAgent（wasAssociatedWith）、DataObject、ResponseData → AIAgent（wasAttributedTo）
- 灰色虚线：DomainData、SchedulingData、TelemetryData、ResponseData、Prompt → DataObject（子类关系）

**图 5　(A) 增材制造工作流的溯源图实例；(B) 自然语言查询界面截图**

(A) 节点按层编号 i 与 i+1：Experiment_Setup、Scientist_A、Sensor_Driver、Sensor_Data、Physics_Model、Control_Result、Model_Evaluation、Scores、Agent_Tool、Prompt、LLM_Invocation、Response、Agent_Decision、Analysis_Agent。关系标签出现 wasAttributedTo、wasUsedBy、generated、wasInformedBy、wasAssociatedWith；Agent_Decision_i 经 wasUsedBy 指向 Agent_Tool_{i+1}，构成逐层反馈环。(B) 为 Streamlit 界面截图，表格单元与摘要文字在原截图里已被界面裁切，无法完整转写，这是原图自身的限制，不影响正文论证。

## 译文密度提示

正文汉字数与英文词数之比约 1.06，偏低的主要原因是英文侧含代码清单与图表文字。§I、§II 抽查为逐句对应译法，未发现整段遗漏。
