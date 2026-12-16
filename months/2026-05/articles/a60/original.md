
[Source page 1]

Learn Like Humans: Use Meta-cognitive Reflection for Efficient Self-Improvement

Xinmeng Hou1, Peiliang Gong1, Bohao Qu2, Wuqi Wang3, Qing Guo4, Yang Liu1

1Nanyang Technological University, Singapore 2A*STAR, Singapore 3Chang’an University, China 4Nankai University, China {hou_xinmeng, cs-peiliang.gong, yangliu}@ntu.edu.sg qubohao@126.com, wuqiwang@chd.edu.cn, tsingqguo@ieee.org

Abstract

While Large Language Models (LLMs) en-able complex autonomous behavior, current agents remain constrained by static, human-designed prompts that limit adaptability. Ex-isting self-improving frameworks attempt to bridge this gap but typically rely on ineffi-cient, multi-turn recursive loops that incur high computational costs. To address this, we propose Metacognitive Agent Reflective Self-improvement (MARS), a framework that achieves efficient self-evolution within a sin-gle recurrence cycle. Inspired by educational psychology, MARS mimics human learning by integrating principle-based reflection (abstract-ing normative rules to avoid errors) and pro-cedural reflection (deriving step-by-step strate-gies for success). By synthesizing these in-sights into optimized instructions, MARS al-lows agents to systematically refine their rea-soning logic without continuous online feed-back. Extensive experiments on six bench-marks demonstrate that MARS outperforms state-of-the-art self-evolving systems while sig-nificantly reducing computational overhead. Code are available at https://anonymous. 4open.science/r/MARS-9F16

## 1 Introduction

Large language models (LLMs) have enabled au-tonomous agents capable of complex reasoning, planning, and tool use (Brown et al., 2020; Wei et al., 2022; Yao et al., 2023). However, current agents rely on fixed, human-designed components— manually crafted prompts, predefined workflows, and static configurations—limiting their adaptabil-ity to strategies within human intuition (Hu et al., 2025a; Wang et al., 2024). While machine learn-ing history shows hand-designed solutions are con-sistently replaced by learned ones (Elsken et al., 2019; Zoph and Le, 2017), agent development re-mains largely manual. The theoretical basis for self-improving AI dates back to Schmidhuber’s

**Figure 1: The Cognitive Inspiration behind MARS. This framework parallels human reflection with the MARS (Metacognitive Agent with Reflective Self-improvement) agent, converting baseline agent failures into principled-based and procedural instructions to syn-thesize enhanced prompts.**

![Figure 1](articles/a60/images/a60-001.png)

Gödel machines (Schmidhuber, 2007), which for-malized self-referential systems that rewrite their own code. Although formal proof requirements make the original framework impractical (Steune-brink and Schmidhuber, 2011), it has inspired mod-ern self-improving systems that rely on empirical validation instead. However, current self-improvement frameworks for LLM agents tend to be constrained by multi-turn recursiveness, which results in inefficient learn-ing and adaptation, as well as excessive computa-tional resource usage. Humans, by contrast, are able to resolve previous errors and adapt to new solutions more efficiently through structured learn-ing approaches. Research in education science has identified two complementary paradigms for guid-ing learners (Hiebert and Lefevre, 1986; Ander-son, 1983). The first is principle-based learning, which focuses on helping learners avoid mistakes by establishing conceptual categories of what is correct versus incorrect, and understanding the un-derlying rules that govern a domain (Hiebert and Lefevre, 1986; Rittle-Johnson et al., 2001). The second is procedural learning, which emphasizes

arXiv:2601.11974v1 [cs.AI] 17 Jan 2026

[Source page 2]

using prior experience and step-by-step reasoning to increase the likelihood of successful outcomes (Anderson, 1983; Kolb, 1984). Rather than learn-ing in isolation, humans benefit most when they integrate both approaches through systematic re-flection and summarization of their experiences. Studies in metacognition have shown that struc-tured reflection—where learners explicitly analyze what worked, what failed, and why—significantly improves learning efficiency and knowledge trans-fer (Flavell, 1979; Kaplan et al., 2013; Stanton et al., 2021). Furthermore, research on productive failure demonstrates that learning from one’s own errors, when properly guided, leads to deeper con-ceptual understanding than direct instruction alone (Kapur, 2014, 2010). In this work, we propose MARS (Metacognitive Agent with Reflective Self-improvement), a frame-work that enables multi-agent systems to achieve efficient self-improvement within a single recur-rence cycle by integrating both principle-based and procedural learning approaches. Inspired by human metacognitive learning, MARS allows agents to systematically reflect on their experiences, extract-ing general principles that help avoid past mistakes while simultaneously deriving procedural knowl-edge that replicates successful strategies. Unlike existing self-evolving agent frameworks that rely on multi-turn recursive improvement, which often leads to inefficient learning and excessive computa-tional costs, MARS consolidates the learning pro-cess through structured summarization, enabling agents to maximize adaptation efficiency in each improvement cycle. Our main contributions are as follows:

• We propose MARS, a self-improvement framework for multi-agent systems that inte-grates principle-based and procedural learning inspired by human meta-cognitive theory.

• We introduce a triple-pathway reflection mechanism that extracts: (1) normative princi-ples for error avoidance, (2) procedural strate-gies for success replication, and (3) a unified synthesis of both pathways.

• We design a structured summarization mod-ule that consolidates learning within a single cycle, reducing computational overhead from multi-turn recursive improvement.

• We conduct extensive experiments on chal-lenging knowledge and reasoning bench-

marks, showing MARS outperforms exist-ing self-evolving frameworks while requiring fewer iterations.

## 2 Related Work

Recent research has transitioned from static prompting to self-evolving agents—systems capa-ble of analyzing their own performance, learning from errors, and modifying their behavior to im-prove over time. Drawing from meta-learning prin-ciples (Finn et al., 2017; Hospedales et al., 2022), these approaches can be broadly categorized into two paradigms: verbal reflection and structural self-modification. The first category utilizes verbal reflection to facilitate learning from failure. Reflexion (Shinn et al., 2023) introduced this paradigm by enabling agents to generate natural language critiques of their mistakes, storing them in episodic memory to guide future reasoning. RISE (Qu et al., 2024) extends this by training models to iteratively detect and correct errors across multiple turns, demon-strating that self-correction capabilities can be in-ternalized through fine-tuning. While effective, these methods primarily rely on inference-time re-cursion or memory retrieval rather than permanent parameter or prompt optimization. The second category focuses on automated architecture and code evolution. Systems like ADAS (Hu et al., 2025a) employ meta-agents to iteratively gener-ate and evaluate new agent designs in code, while AgentSquare (Shang et al., 2025) adopts a modular approach to evolve components for planning, rea-soning, and tool use. Similarly, Agent-Pro (Zhang et al., 2024) optimizes policies through reflection on historical trajectories. Taking this further, fully self-referential approaches allow agents to modify their own underlying source code. The Gödel Agent (Yin et al., 2025) enables agents to rewrite their logic guided by high-level objectives, a concept ex-tended by the Darwin Gödel Machine (Zhang et al., 2025) and SICA (Robeyns et al., 2025), which in-tegrate evolutionary search to explore diverse self-improvement paths. Despite these advancements, current frameworks face significant efficiency bottlenecks. Reflection-based methods often depend on computationally expensive multi-turn recursive loops, while code-modifying agents require complex validation envi-ronments. Unlike these approaches, our framework draws inspiration from human metacognitive the-

[Source page 3]

ory to achieve efficient self-improvement within a single recurrence cycle.

## 3 Methodology

To achieve efficient self-improvement without the computational overhead of recursive loops, we pro-pose MARS, a three-phase framework designed to systematically transform sporadic model fail-ures into targeted, actionable prompt enhancements. Rather than treating errors as isolated incidents, our approach aggregates failures to identify system-atic weaknesses, synthesizes remediation strategies, and integrates them into a self-improving loop. Fig-ure 2 illustrates the complete pipeline. The framework operates as follows. In the Evalu-ation phase, an analyzer model Mϕ examines each failed question and produces a structured analysis Ai capturing both question characteristics (type τi, topics Ti) and failure attributes (error type ϵi, root cause ρi, specific mistake µi). The Failure Alloca-tion phase then applies a grouping function κ to partition analyses into groups G = {Gj} based on shared type-topic keys, aggregating diagnostic at-tributes into group-level error profiles Ψj. Finally, the Enhancement Generation phase synthesizes tar-geted enhancements (E(c) j , E(r) j ) for each group and combines them with the base prompt P via weighted aggregation to produce enhanced prompts P ′(c) and P ′(r). We detail each phase below.

## 3.1 Evaluation

The first phase of our enhancement pipeline per-forms fine-grained diagnosis of each incorrectly answered question. Rather than treating failures as a homogeneous set, we analyze each instance independently to understand the precise reasoning breakdown that led to the incorrect response. Formally, let Q = {qi}n i=1 denote a set of failed questions from the benchmark evaluation. Each in-stance qi comprises question text, options, ground-truth answer a∗ i , the model’s predicted answer ˆai, and generated reasoning trace. We employ a spe-cialized analyzer model, Mϕ, to dissect these com-ponents. For every qi, the analyzer produces a structured analysis

Ai = (τi, Ti, ϵi, ρi, µi) (1)

, which encapsulates two distinct categories of at-tributes: The first category characterizes question itself. It assigns a “question type” τi ∈Y (where Y =

{factual, conceptual, calculation, application}) and identifies a set of “topics” Ti ⊆D derived from domain vocabulary D. As detailed in Table 1, the combination of question type τi and topic Ti serves as composite key for grouping failures in the subsequent Allocation phase. The second category characterizes specific error mechanism. This includes an “error type” ϵi ∈E, a natural language “root cause” ρi explaining the fundamen-tal reasoning deficit, and a “specific mistake” µi pinpointing the exact step where logic diverged. The error taxonomy E, presented in Table 2, defines six categories ranging from conceptual misunderstandings to calculation errors. To ensure consistent classification, we enforce a strict exclusivity rule: each failure is assigned to exactly one category in E. In cases where multiple failure modes co-occur (e.g., a calculation error stemming from a conceptual misunderstanding), the analyzer assigns the category corresponding to the earliest point of divergence in the reasoning chain. The final output of this phase is the collec-tion of structured analyses A = {Ai}n i=1.

## 3.2 Failure Allocation

This aggregation transforms sparse, per-instance observations into dense, group-level patterns. By clustering failures with shared characteristics, the allocation phase enables the subsequent system to generate high-level guidance that addresses classes of errors simultaneously, ensuring that the en-hanced prompts are both targeted and scalable. The second phase organizes individual error anal-yses into semantically coherent groups to enable pattern discovery. While the previous phase exam-ined each failure in isolation, this phase identifies structural similarities across failures that may share common remediation strategies. We define a com-posite grouping function

κ : A →Y × 2D, κ(Ai) = (τi, Ti) (2)

that maps each analysis to its “type-topic key” via κ(Ai) = (τi, Ti). This two-dimensional group-ing captures the intuition that errors on calculation questions about thermodynamics likely stem from different causes than errors on conceptual questions about molecular biology, and thus require distinct enhancement strategies. Given the analysis set A from the previous phase, we construct a partition

Ψj = (Ej, Rj, Fj) (3)

[Source page 4]

**Figure 2: Overview of the proposed framework: (1) diagnose failed questions into structured analyses Ai, (2) group by type-topic keys and aggregate error profiles Ψj, and (3) synthesize enhancements via weighted aggregation to produce P ′(c) and P ′(r).**

![Figure 2](articles/a60/images/a60-006.png)

Type Description Example

Factual Recall of specific facts or definitions “What is the atomic number of carbon?” Conceptual Understanding of principles or theories “Why does entropy increase in isolated systems?” Calculation Quantitative problem requiring computation “Calculate the final velocity given...” Application Applying knowledge to novel scenarios “Which treatment would be most effective for...” Analysis Breaking down complex information “What can be inferred from this experimental data?” Comparison Evaluating similarities or differences “Which compound has higher boiling point?”

Table 1: Question type categories.

, where each group Gj = {Ai ∈A : κ(Ai) = kj} contains all analyses sharing the same type-topic key kj. Within each group, we aggregate the diagnostic attributes to form a collective “error profile” Ψj = (Ej, Rj, Fj), comprising the set of observed error types Ej = {ϵi : Ai ∈Gj}, recurring root causes Rj = {ρi : Ai ∈Gj}, and common difficulty factors Fj. This aggregation transforms sparse, per-instance observations into dense, group-level patterns. By clustering failures with shared characteristics, the allocation phase enables the subsequent system to generate high-level guidance that addresses classes of errors simultaneously, ensuring that the en-hanced prompts are both targeted and scalable.

## 3.3 Enhancement Generation

The final phase synthesizes the group-level error patterns into prompt enhancements that guide the model toward correct reasoning. For each group Gj ∈G, we first perform pattern analysis to extract actionable guidance, then integrate this guidance into the original prompt template. Given a group Gj with its aggregated error pro-

file Ψj, we query the analyzer model Mϕ to syn-thesize targeted remediation strategies. The ana-lyzer examines the common error types Ej, shared root causes Rj, and recurring mistakes within the group, then produces structured guidance includ-ing typical pitfalls to avoid, verification steps to perform, and domain-specific reasoning strategies. This group-level synthesis captures patterns that may not be apparent from any single failure but emerge clearly when examining multiple related errors. We define an enhancement generation function

ξ : G →S(c) ×S(r), ξ(Gj) = (E(c) j , E(r) j ) (4)

that produces two distinct enhancement variants to accommodate different reasoning scenarios. The “concise” enhancement E(c) j ∈S(c) provides brief warnings and key points, suitable for quick ref-erence during inference. The “reasoning” en-hancement E(r) j ∈S(r) supplies minimal hints designed to trigger self-correction without over-constraining the reasoning process. Formally, for each group Gj, we produce an enhancement pair ξ(Gj) = (E(c) j , E(r) j ).

[Source page 5]

Category Description Typical Manifestation

Conceptual Misunderstanding Fundamental confusion about domain principles Misapplying laws; confusing related concepts Calculation Error Computational or mathematical mistakes Arithmetic errors; unit conversion mistakes Misreading Misinterpretation of question or choices Overlooking negation; misidentifying the question Incomplete Analysis Premature termination of reasoning Stopping after partial solution Wrong Elimination Incorrect rejection of candidate answers Eliminating correct answer based on flawed logic Knowledge Gap Absence of requisite domain knowledge Missing facts; unfamiliar terminology

Table 2: Error categories and descriptions.

Benchmark Focus Categories Details

Primary Domains Sub-categories Key Features Size

DROP (Dua et al., 2019) Discrete Reasoning Numerical Operations Add/Sub, Min/Max, Count, Select, Compare NFL & History passages 96K

MGSM (Shi et al., 2023) Multilingual Math Grade-school Math Arithmetic, Word Problems, Algebra 11 languages (BN, SW, TE incl.) 250

STEM Physics, Chemistry, CS, Math, Biology Humanities History, Philosophy, Law, Ethics MMLU (Hendrycks et al., 2021) General Knowledge Social Sciences Economics, Psychology, Politics 57 subjects; Elem.–Prof. 15.9K

Biology Molecular Bio (8%), Genetics Physics General (10%), Electromagnetism GPQA (Rein et al., 2024) Graduate Science Chemistry Organic (36%), General PhD-level; Google-proof 448

Mathematics (41%) Algebra, Analysis, Combinatorics Sciences (27%) Physics, Chemistry, Biology HLE (Phan et al., 2025) Expert Academic Tech & Humanities (32%) CS/AI, Engineering, Social Sci. 100+ areas; 14% multimodal 2.5K

Algebra & Number Theory Linear, Abstract, Primes, Modular Geometry Euclidean, Analytic, Projective Omni-MATH (Gao et al., 2024) Olympiad Math Analysis & Discrete Calculus, Combinatorics, Graph Theory 33+ sub-domains; 10 levels 4.4K

Table 3: Question categories across six LLM evaluation benchmarks used for category-based hybrid enhancement.

The final enhanced prompt P ′ is constructed by appending the relevant enhancements to the base prompt P. We define an aggregation operator �

that combines enhancements weighted by group cardinality |Gj|, prioritizing guidance derived from larger groups where more failures share the same type-topic characteristics. The resulting enhanced prompts are given by

P ′(c) = P ⊕

m �

j=1 wjE(c) j , P ′(r) = P ⊕

m �

j=1 wjE(r) j (5)

, where wj ∝|Gj|, each embedding the collective remediation knowledge extracted from the failure analysis pipeline. Beyond applying enhancements uniformly, we introduce a Hybrid strategy that dynamically se-lects the optimal enhancement type per question category. We apply four strategies: Concise, Rea-soning, Concise+Reasoning, and Hybrid. The first three serve as ablation baselines. For the Hybrid strategy, each dataset is partitioned into train, val-idation, and test splits (8:1:1). The training set generates enhancements via Phases 1-3. The val-idation set determines which enhancement type performs best for each category c:

E∗ c = arg max E∈{E(c),E(r),E(c+r)} Acc(E, Vc) (6)

where Vc denotes validation questions in category c and E(c+r) combines both enhancement types. The selected E∗ c is applied to matching test questions.

## 4 Experiments

Datasets. We evaluate on six benchmarks span-ning reasoning capacity and knowledge cover-age. For reasoning capacity, we use DROP (Dua et al., 2019), a reading comprehension bench-mark requiring discrete reasoning operations such as addition, counting, and sorting; MGSM (Shi et al., 2023), the Multilingual Grade School Math benchmark containing 250 problems; and OMNI-math (Gao et al., 2024), an Olympiad-level bench-mark with 4,428 competition problems across 33 sub-domains. For knowledge coverage, we use MMLU (Hendrycks et al., 2021), which spans 57 subjects including STEM, humanities, and social sciences; GPQA (Rein et al., 2024), a graduate-level “Google-proof” Q&A benchmark with expert-written questions in biology, physics, and chem-istry; and HLE (Phan et al., 2025) (Humanity’s Last Exam), a frontier benchmark with 2,500 expert-level questions designed to test the limits of current AI systems.

For DROP, MGSM, MMLU, and GPQA, we use gpt-3.5-turbo for comparison with base-lines. For the more challenging benchmarks, Omni-MATH and Humanity’s Last Exam, we use gpt-4o due to its stronger reasoning capabilities and more recent training data cutoff.

[Source page 6]

Method Enhancement Reasoning Knowledge

DROP MGSM MMLU GPQA

MetaAgentSearch (Hu et al., 2025b) -79.4† 53.4† 69.6† 34.6†

Gödel Agent (Yin et al., 2025) -80.9† 64.2† 70.9† 34.9†

Zero-shot (Brown et al., 2020)

n/a 62.0 35.0 64.0 11.8 Concise 63.5+1.5 37.6+2.6 60.7-3.3 11.8+0.0 Reasoning 65.2+3.2 37.0+2.0 64.0+0.0 12.7+0.9 Concise+Reasoning 63.8+1.8 35.2+0.2 64.2+0.2 12.7+0.9 Hybrid 68.4+6.4 39.4+4.4 65.1+1.1 20.0+8.2

Zero-shot-CoT (Kojima et al., 2022)

n/a 74.5 52.9 65.8 16.4 Concise 77.2+2.7 54.4+1.5 66.8+1.0 19.1+2.7 Reasoning 78.8+4.3 54.1+1.2 69.0+3.2 19.1+2.7 Concise+Reasoning 78.1+3.6 54.6+1.7 69.0+3.2 17.3+0.9 Hybrid 81.6+7.1 56.4+3.5 70.5+4.7 22.2+5.8

Self-Refine (Madaan et al., 2023)

n/a 77.8 57.5 48.8 36.4 Concise 80.5+2.7 60.5+3.0 60.5+11.7 38.2+1.8 Reasoning 82.1+4.3 58.4+0.9 59.0+10.2 40.9+4.5 Concise+Reasoning 81.2+3.4 58.7+1.2 63.9+15.1 32.7-3.7 Hybrid 84.3+6.5 61.3+3.8 64.6+15.8 49.1+12.7

Self-Consistency (Wang et al., 2023)

n/a 79.5 63.5 61.8 18.2 Concise 83.8+4.3 73.7+10.2 69.3+7.5 26.4+8.2 Reasoning 84.5+5.0 73.2+9.7 71.3+9.5 24.6+6.4 Concise+Reasoning 83.2+3.7 73.7+10.2 71.7+9.9 21.8+3.6 Hybrid 86.2+6.7 74.3+10.8 72.5+10.7 33.6+15.4

Table 4: Results on DROP, MGSM, MMLU, and GPQA benchmarks. DROP uses F1 score; others use accuracy (%). Subscripts indicate improvement over n/a baseline. Bold indicates results exceeding Gödel Agent. † are results obtained from Yin et al., 2025.

Implementation. We evaluate four base prompt-ing methods: Zero-shot (Brown et al., 2020), Zero-shot-CoT (Kojima et al., 2022) which ap-pends “Let’s think step by step” to elicit reason-ing, Self-Refine (Madaan et al., 2023) which itera-tively critiques and improves responses, and Self-Consistency (Wang et al., 2023) which samples multiple reasoning paths and selects answers via majority voting. We apply four enhancement strategies to each prompting method: Concise (principle-based do’s and don’ts for avoiding common errors), Reasoning (explicit step-by-step instructions to follow correct rationale), Concise+Reasoning (combining both), and Hybrid (dynamically selecting strategies based on question category). Concise, Reasoning, and Concise+Reasoning serve as ablation baselines to isolate the contribution of each enhancement type. For the Hybrid strategy, we leverage the question categories outlined in Table 3: DROP (5 discrete reasoning types), MGSM (3 math types × 11 lan-guages), MMLU (57 subjects across 4 domains), GPQA (3 scientific domains), Humanity’s Last Exam (8 broad categories), and Omni-MATH (33+ mathematical sub-domains). Each dataset is split into train:val:test = 8:1:1. The validation set is

used to discover the optimal enhancement strat-egy for each question category, which is then ap-plied to the corresponding categories in the test set. We compare against MategAgentSearch and Gödel Agent (Yin et al., 2025), in which Gödel Agent represents a state-of-the-art meta-learning optimized agent system. All experiments use tem-perature T = 0 and maximum token length of 3,000. For Self-Consistency, we sample n = 5 responses with temperature T = 0.7. We report F1 score for DROP and accuracy for all other bench-marks.

## 5 Results and Analysis

Main Results Table 4 presents results across four benchmarks: reasoning capacity (DROP and MGSM) and knowledge coverage (MMLU and GPQA). We compare our enhancement strategies against MetaAgentSearch (Hu et al., 2025b) and Gödel Agent (Yin et al., 2025). MetaAgentSearch and Gödel Agent employ instruction-free self-improvement through multiple recursive iterations, automatically discovering agent architectures with-out human-crafted guidance. In contrast, meth-ods like Self-Refine (Madaan et al., 2023) rely on

[Source page 7]

**Figure 3: Performance gain analysis. (a) Inverse relationship between task difficulty and enhancement effectiveness. (b) Performance landscape comparison between Knowledge Coverage (blue) and Reasoning Capacity (red).**

![Figure 3](articles/a60/images/a60-007.png)

Method Enhancement Reasoning Knowledge

OMNI-math HLE

Zero-shot

n/a 23.93 3.40 Concise 23.44-0.49 3.20-0.20 Reasoning 24.56+0.63 3.40+0.00 R+C ⋆ 22.43-1.50 4.20+0.80 Hybrid 25.30+1.37 4.60+1.20

Zero-shot-CoT

n/a 30.81 4.60 Concise 31.04+0.23 5.10+0.50 Reasoning 31.83+1.02 5.40+0.80 R+C ⋆ 31.72+0.91 5.20+0.60 Hybrid 33.60+2.79 6.40+1.80

Self-Refine

n/a 28.78 4.60 Concise 28.67-0.11 6.40+1.80 Reasoning 30.59+1.81 5.50+0.90 R+C ⋆ 29.12+0.34 6.00+1.40 Hybrid 32.40+3.62 7.10+2.50

Self-Consistency

n/a 33.30 3.00 Concise 33.60+0.30 3.40+0.40 Reasoning 34.60+1.30 5.20+2.20 R+C ⋆ 32.50-0.80 4.80+1.80 Hybrid 35.60+2.30 6.00+3.00

Table 5: Results on OMNI-math and HLE. Accuracy (%) reported. Subscripts indicate improvement over baseline. Bold indicates best result per dataset. ⋆s are short for reasoning plus concise enhancements

human-crafted prompts encoding explicit refine-ment strategies without groundtruth. Notably, even without our enhancements, Self-Refine (36.4%) already outperforms both Gödel Agent (34.9%) and MetaAgentSearch (34.6%) on GPQA. This demonstrates that well-designed human-crafted prompting can surpass instruction-free recursive optimization. With hybrid enhancement, Self-Consistency surpasses Gödel Agent on three bench-marks (DROP: 86.2 vs. 80.9, MGSM: 74.3 vs. 64.2, MMLU: 72.5 vs. 70.9), while Self-Refine with hy-

brid reaches 49.1% on GPQA. These results sug-gest that MARS offers a cost-effective alternative to complex recursive agent systems. Zero-shot and Zero-shot-CoT show consistent improvements, with hybrid yielding +6.4 and +7.1 on DROP respectively. Self-Refine achieves dra-matic gains on knowledge benchmarks: +15.8 on MMLU and +12.7 on GPQA. Self-Consistency benefits substantially across all benchmarks (+10.8 on MGSM, +10.7 on MMLU), indicating syn-ergy between multiple reasoning paths and en-hanced prompts. Hybrid enhancement consis-tently yields the largest improvements, validat-ing category-aware selection. Reasoning generally outperforms Concise on reasoning-intensive tasks. Combining both (Concise+Reasoning) does not al-ways yield additive benefits—on GPQA with Self-Refine, it underperforms individual enhancements (32.7% vs. 40.9% for Reasoning), suggesting inter-ference when naively combining strategies.

Generalization to Challenging Benchmarks To investigate whether MARS generalizes to more challenging evaluation settings, we evaluate on two additional benchmarks: Omni-MATH and Human-ity’s Last Exam (HLE). Table 5 presents these re-sults. Omni-MATH tests advanced mathematical rea-soning with baseline accuracies below 35%. De-spite this difficulty, our enhancements provide con-sistent improvements. Reasoning enhancement proves particularly effective, yielding gains across all prompting methods (+0.63 for Zero-shot, +1.02 for Zero-shot-CoT, +1.81 for Self-Refine, +1.30 for Self-Consistency). Hybrid enhancement achieves

[Source page 8]

the best results, with Self-Consistency reaching 35.60% (+2.30). Notably, Concise+Reasoning of-ten underperforms individual enhancements (e.g., 32.50% vs. 34.60% for Self-Consistency), consis-tent with the interference pattern observed in main results. HLE represents an extremely challenging bench-mark with baseline accuracies below 5%. Even in this difficult regime where models operate near floor-level performance, MARS demonstrates ef-fectiveness. Self-Refine with hybrid enhancement achieves 7.10%, a 54.3% relative improvement over baseline (4.60%). Zero-shot-CoT with hybrid reaches 6.40% (+1.80), and Self-Consistency with Reasoning achieves 5.20% (+2.20). These gains indicate that our category-aware enhancements ex-tract meaningful improvements even on problems designed to challenge state-of-the-art systems. Fi-nally, using a different model for enhancement generation did not result in significant changes, as presented in Appendix D. Qwen2.5-72B-Instruct-Turbo produced comparable enhancement patterns across both knowledge coverage and reasoning ca-pacity benchmark that confirms MARS enhance-ment’s effectiveness generalizes across enhance-ment generators rather than being dependent on a specific model.

Performance Gain Analysis We analyze the re-lationship between baseline performance and rela-tive gain from prompt enhancement using scatter plots and 3D surface visualizations across knowl-edge coverage (HLE, GPQA, MMLU) and reason-ing capacity (OMNI-math, MGSM, DROP) bench-marks (Figure 3). A significant inverse correlation exists between baseline performance and relative gain (Spearman ρ = −0.654, p < 0.001), with the fitted model gain = 188.54/baseline + 13.48 (R2 = 0.443). Critically, this relationship is category-dependent: knowledge coverage datasets exhibit strong cor-relation (ρ = −0.795, p = 0.002), while rea-soning capacity datasets show no significant re-lationship (ρ = 0.264, p = 0.433). This diver-gence suggests fundamentally different enhance-ment mechanisms—knowledge tasks benefit dis-proportionately at low baselines, whereas reason-ing gains remain uniform across difficulty levels. The 3D surface analysis reveals a method-enhancement interaction specific to reasoning tasks. For reasoning datasets, self-consistency combined with one-turn MARS enhancement produces signif-

icantly amplified gains compared to other prompt-ing methods (7.31% vs. 2.66%; Mann-Whitney U, p = 0.050). This amplification pattern is not ob-served in knowledge coverage datasets, where high variance (σ = 21.28%) obscures potential interac-tion effects and gains are primarily explained by the baseline-gain relationship.

Items Statistic p-value

Overall baseline-gain correlation ρ = −0.654 < 0.001*** Knowledge baseline-gain correlation ρ = −0.795 = 0.002** Reasoning baseline-gain correlation ρ = 0.264 = 0.433 SC amplification (Reasoning) U = 0.050* Categories differ in gain U = 0.003**

Table 6: Statistical significance summary for gain anal-ysis.

These findings suggest category-aware enhance-ment strategies: for knowledge tasks, prioritize low-baseline scenarios where gains are maximized; for reasoning tasks, leverage self-consistency meth-ods which uniquely amplify MARS enhancement effects.

## 6 Conclusion

We presented MARS, a metacognitive framework that integrates principle-based reflection (learning what to avoid) with procedural reflection (learn-ing how to succeed) for efficient self-improvement in LLM agents. Existing instruction-free self-improvement methods rely on multi-turn recursive optimization that is both computationally expen-sive and often underperforming. MARS overcomes both shortcomings by consolidating learning into a single recurrence cycle through structured sum-marization, while generating targeted, category-aware enhancements from systematic failure anal-ysis. Experiments across six benchmarks demon-strate that MARS consistently outperforms state-of-the-art self-evolving systems with significantly reduced computational overhead, suggesting that human-inspired learning paradigms offer a practi-cal alternative to resource-intensive recursive self-improvement.

## Limitations

Two main limitations warrant consideration. First, the predefined error taxonomy may not general-ize to all task types. Our six error categories and type-topic groupings are designed for structured benchmarks with clear correct answers. For open-ended or creative tasks where errors are less cate-

[Source page 9]

gorical and more subjective, these classifications may prove insufficient. Extending MARS to such domains would require developing more flexible categorization schemes. Second, single-cycle learning trades depth for ef-ficiency. While our approach significantly reduces computational cost compared to recursive methods, it inherently limits the improvement achievable in one pass. For applications prioritizing maximum performance over efficiency, we recommend apply-ing MARS iteratively—using enhanced prompts to generate new failure sets, then deriving further refinements from residual errors.

## References

John R. Anderson. 1983. The Architecture of Cognition. Harvard University Press, Cambridge, MA.

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D. Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, and 1 others. 2020. Language models are few-shot learners. In Advances in Neural Information Processing Systems, volume 33, pages 1877–1901.

Dheeru Dua, Yizhong Wang, Pradeep Dasigi, Gabriel Stanovsky, Sameer Singh, and Matt Gardner. 2019. DROP: A reading comprehension benchmark requir-ing discrete reasoning over paragraphs. In Proceed-ings of NAACL-HLT.

Thomas Elsken, Jan Hendrik Metzen, and Frank Hutter. 2019. Neural architecture search: A survey. Journal of Machine Learning Research, 20(55):1–21.

Chelsea Finn, Pieter Abbeel, and Sergey Levine. 2017. Model-agnostic meta-learning for fast adaptation of deep networks. International Conference on Ma-chine Learning, pages 1126–1135.

John H. Flavell. 1979. Metacognition and cognitive monitoring: A new area of cognitive-developmental inquiry. American Psychologist, 34(10):906–911.

Bofei Gao and 1 others. 2024. Omni-math: A univer-sal olympiad level mathematic benchmark for large language models. arXiv preprint arXiv:2410.07985.

Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt. 2021. Measuring massive multitask language under-standing. ICLR.

James Hiebert and Patricia Lefevre. 1986. Conceptual and procedural knowledge in mathematics: An in-troductory analysis. In Conceptual and Procedural Knowledge: The Case of Mathematics, pages 1–27. Lawrence Erlbaum Associates, Hillsdale, NJ.

Timothy Hospedales, Antreas Antoniou, Paul Micaelli, and Ajo Storkey. 2022. Meta-learning in neural net-works: A survey. IEEE Transactions on Pattern Anal-ysis and Machine Intelligence, 44(9):5149–5169.

Shengran Hu, Cong Lu, and Jeff Clune. 2025a. Auto-mated design of agentic systems. In International Conference on Learning Representations.

Shengran Hu, Cong Lu, and Jeff Clune. 2025b. Au-tomated design of agentic systems. Preprint, arXiv:2408.08435.

Matthew Kaplan, Naomi Silver, Danielle LaVaque-Manty, and Deborah Meizlish. 2013. Using Reflec-tion and Metacognition to Improve Student Learning: Across the Disciplines, Across the Academy. Stylus Publishing, Sterling, VA.

Manu Kapur. 2010. Productive failure in mathematical problem solving. Instructional Science, 38(6):523– 550.

Manu Kapur. 2014. Productive failure in learning math. Cognitive Science, 38(5):1008–1022.

Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yu-taka Matsuo, and Yusuke Iwasawa. 2022. Large lan-guage models are zero-shot reasoners. In Advances in Neural Information Processing Systems, volume 35, pages 22199–22213.

David A. Kolb. 1984. Experiential Learning: Expe-rience as the Source of Learning and Development. Prentice-Hall, Englewood Cliffs, NJ.

Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir Yazdan-bakhsh, and Peter Clark. 2023. Self-refine: Iterative refinement with self-feedback. In Advances in Neu-ral Information Processing Systems, volume 36.

Long Phan, Alice Gatti, Ziwen Han, Nathaniel Li, Josephina Hu, Hugh Zhang, Chen Bo Calvin Zhang, Mohamed Shaaban, John Ling, Sean Shi, Michael Choi, Anish Agrawal, Arnav Chopra, Adam Khoja, Ryan Kim, Richard Ren, Jason Hausenloy, Oliver Zhang, Mantas Mazeika, and 317 others. 2025. Hu-manity’s last exam. Preprint, arXiv:2501.14249.

Yuxiao Qu, Tianjun Zhang, Naman Garg, and Aviral Kumar. 2024. Recursive introspection: Teaching language model agents how to self-improve. In Ad-vances in Neural Information Processing Systems, volume 37.

Qwen Team. 2024. Qwen2.5 technical report. arXiv preprint arXiv:2412.15115.

David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Di-rani, Julian Michael, and Samuel R. Bowman. 2024. GPQA: A graduate-level google-proof q&a bench-mark. COLM.

[Source page 10]

Bethany Rittle-Johnson, Robert S. Siegler, and Martha Wagner Alibali. 2001. Developing concep-tual understanding and procedural skill in mathemat-ics: An iterative process. Journal of Educational Psychology, 93(2):346–362.

Maxime Robeyns, Martin Szummer, and Laurence Aitchison. 2025. A self-improving coding agent. arXiv preprint arXiv:2504.15228. ICLR 2025 Work-shop on Scaling Self-Improving Foundation Models.

Jürgen Schmidhuber. 2007. Gödel machines: Fully self-referential optimal universal self-improvers. In Arti-ficial General Intelligence, pages 199–226. Springer, Berlin, Heidelberg.

Yu Shang, Yu Li, Keyu Zhao, Likai Ma, Jiahe Liu, Fengli Xu, and Yong Li. 2025. Agentsquare: Auto-matic llm agent search in modular design space. In International Conference on Learning Representa-tions.

Freda Shi, Mirac Suzgun, Markus Freitag, Xuezhi Wang, Suraj Srivats, Soroush Vosoughi, Hyung Won Chung, Yi Tay, Sebastian Ruder, Denny Zhou, Dipanjan Das, and Jason Wei. 2023. Language models are multilin-gual chain-of-thought reasoners. In ICLR.

Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. 2023. Re-flexion: Language agents with verbal reinforcement learning. In Advances in Neural Information Pro-cessing Systems, volume 36.

Julie Dangremond Stanton, Amanda J. Sebesta, and John Dunlosky. 2021. Fostering metacognition to support student learning and performance. CBE— Life Sciences Education, 20(2):fe3.

Bas R. Steunebrink and Jürgen Schmidhuber. 2011. A family of gödel machine implementations. In In-ternational Conference on Artificial General Intelli-gence, pages 275–280. Springer.

Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei, and Ji-Rong Wen. 2024. A survey on large language model based autonomous agents. Frontiers of Com-puter Science, 18(6).

Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed H. Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou. 2023. Self-consistency improves chain of thought reasoning in language models. In International Conference on Learning Representa-tions.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed H. Chi, Quoc V. Le, and Denny Zhou. 2022. Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems, 35.

Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. React: Synergizing reasoning and acting in language models. International Conference on Learning Rep-resentations.

Xunjian Yin, Xinyi Wang, Liangming Pan, Li Lin, Xi-aojun Wan, and William Yang Wang. 2025. Gödel agent: A self-referential agent framework for recur-sively self-improvement. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 27890– 27913, Vienna, Austria. Association for Computa-tional Linguistics.

Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. 2025. Darwin gödel machine: Open-ended evolution of self-improving agents. arXiv preprint arXiv:2505.22954.

Wenqi Zhang, Ke Tang, Hai Wu, Mengna Wang, Yongliang Shen, Guiyang Hou, Zeqi Tan, Peng Li, Yueting Zhuang, and Weiming Lu. 2024. Agent-pro: Learning to evolve via policy-level reflection and optimization. In Proceedings of the 62nd Annual Meeting of the Association for Computational Lin-guistics (Volume 1: Long Papers), pages 5348–5375, Bangkok, Thailand. Association for Computational Linguistics.

Barret Zoph and Quoc V. Le. 2017. Neural architecture search with reinforcement learning. In International Conference on Learning Representations.

## A Algorithm

Algorithm 1 presents the main MARS pipeline, which takes a set of failed questions and produces enhanced prompts. Table 7 summarizes the key notation used in the algorithms.

Symbol Description Q Failed question set A Set of failure analyses G Partition of clustered failures Mϕ Analyzer model E Error taxonomy τ Question type T Topic set ϵ Error type ρ Root cause µ Specific mistake E(c) Concise enhancement E(s) Specific enhancement E(r) Reasoning enhancement ⊕ Prompt concatenation

Table 7: Notation used in MARS algorithms.

## B Enhancement Variants

## Our method generates three enhancement variants for each type-topic group, each serving a distinct

[Source page 11]

## Algorithm 1 MARS Enhancement Pipeline

Require: Failed questions Q = {q1, . . . , qn}, ground truths {a∗ i }, predictions {ˆai}, base prompt P, analyzer Mϕ, error taxonomy E Ensure: Enhanced prompts (P ′(c), P ′(s), P ′(r))

1: ▷Phase 1: Evaluation 2: A ←∅ 3: for qi ∈Q do 4: Ai ←DIAGNOSE(Mϕ, qi, a∗ i , ˆai) 5: A ←A ∪{Ai}

6: ▷Phase 2: Failure Allocation 7: G ←CLUSTER(A)

8: ▷Phase 3: Enhancement Generation 9: E ←∅ 10: for Gj ∈G do 11: (E(c) j , E(s) j , E(r) j ) ←SYNTHESIZE(Mϕ, Gj)

12: E ←E ∪{(E(c) j , E(s) j , E(r) j )}

13: ▷Aggregate into final prompts 14: (P ′(c), P ′(s), P ′(r)) ←AGGREGATE(P, E, G)

15: return (P ′(c), P ′(s), P ′(r))

purpose during inference. Table 8 summarizes their characteristics. The concise variant E(c) provides brief warnings derived from common mistakes, suitable for scenar-ios where inference cost is a concern. The specific variant E(s) includes detailed verification steps and explicit reasoning strategies, appropriate when ac-curacy is prioritized over efficiency. The reasoning variant E(r) offers minimal guidance designed to trigger self-correction without over-constraining the model’s reasoning process.

## C Prompts

This appendix provides the complete prompt tem-plates used in our experiments. All prompts use a structured XML-style output format with <reasoning> and <answer> tags to facilitate consistent response parsing. The placeholder {question} is replaced with the specific problem instance at inference time.

## C.1 Zero-Shot Prompting

The zero-shot baseline provides the question di-rectly without any demonstrations or reasoning in-structions.

## C.2 Zero-Shot Chain-of-Thought

Zero-shot chain-of-thought prompting (Kojima et al., 2022) elicits step-by-step reasoning without providing exemplars.

## C.3 Few-Shot Chain-of-Thought

Few-shot chain-of-thought prompting (Wei et al., 2022) provides exemplars demonstrating the rea-soning process.

## C.4 Self-Consistency

Self-consistency (Wang et al., 2023) samples mul-tiple reasoning paths and aggregates answers via majority voting. We evaluate configuration with 10 samples.

## C.5 Self-Refine

Self-refine (Madaan et al., 2023) enables iterative improvement of responses through self-feedback.

## C.6 Enhancement Analyzer

The Enhancement Analyzer is the first LLM-powered agent in our zero-shot enhancement pipeline. It performs individual failure analysis by examining each incorrectly answered GPQA ques-tion to determine the precise cause of error. Given a failed question along with the model’s predicted answer and reasoning, the analyzer classifies the question type (factual, conceptual, calculation, ap-plication, analysis, or comparison), identifies spe-cific scientific topics, and diagnoses the error type (e.g., conceptual misunderstanding, calculation er-ror, misreading, incomplete analysis, wrong elimi-nation, or knowledge gap). The agent produces a structured JSON output containing the root cause explanation, the specific reasoning step that failed, required domain knowledge, and factors contribut-ing to the question’s difficulty. This granular analy-sis enables downstream pattern recognition across multiple failures.

## C.7 Enhancement Synthesizer

The Enhancement Synthesizer is the second LLM-powered agent that operates on grouped failures sharing common characteristics. After the En-hancement Analyzer processes individual ques-tions, failures are clustered by question type and topic. The Synthesizer then analyzes each cluster to identify recurring error patterns, synthesize shared root causes, and generate targeted enhancement strategies. For each type-topic group, it produces common mistake patterns, critical warnings, verifi-cation steps, topic-specific guidance, and a concise prompt addition designed to prevent similar errors. This synthesized knowledge is then used to con-struct three variants of enhanced prompts (concise, specific, and reasoning-focused), each tailored to

[Source page 12]

**Figure 4: Zero-shot prompt template.**

![Figure 4](articles/a60/images/a60-008.png)

address the identified weaknesses while maintain-ing the base prompting strategy’s structure.

## C.8 Model Configuration

Table 9 summarizes the model configuration used across all experiments.

Parameter Value

Default Model GPT-4o Evaluation Model o3-mini Max Tokens 2000 Timeout 30 seconds

Table 9: Model configuration settings.

Component Concise Reasoning Specific

Explicit warnings Yes No Yes Action sequences Yes No Yes Process guidance Brief Detailed Detailed Verification steps No Yes Yes Approach description No Yes Yes

Relative length Short Medium Long

Table 10: Structural comparison of MARS enhancement types.

## D Enhancement Generation with Open-source Model

To evaluate the generalizability of MARS enhance-ments across different enhancement generators, we replicate experiments using Qwen2.5-72B-Instruct-Turbo (Qwen Team, 2024) for enhancement gener-ation on one knowledge coverage dataset (GPQA) and one reasoning capacity dataset (OMNI-math). Results are presented in Tables 11 and 12.

Analysis. Qwen-generated enhancements demonstrate consistent improvement patterns across both datasets. The hybrid enhancement achieves the highest gains, with self-refine + hybrid reaching 48.20% on GPQA (a 32.6% relative improvement over baseline). Individual enhancements show modest gains: concise enhancement improves zero-shot by 7.7% relative, while reasoning+concise provides the largest single-enhancement gain for self-consistency (24.9% relative). These results confirm that MARS enhancement effectiveness generalizes across enhancement generators, though optimal enhancement selection remains task-dependent.

## E One-Turn MARS Enhancement Samples

MARS generates three types of one-turn prompt enhancements from the same error analysis, each with different structures and verbosity lev-els. We demonstrate each type using the Alge-bra_Equations category under zero-shot prompt-ing.

## E.1 Concise Enhancement

The concise enhancement (Figure 11) provides compact, action-oriented guidance organized by type-topic groups. Each group includes warning indicators ([!]) highlighting common failure pat-terns with failure counts, followed by action arrows (->) specifying recommended problem-solving pro-cedures. This format minimizes prompt length while preserving critical guidance.

[Source page 13]

**Figure 5: Zero-shot chain-of-thought prompt template.**

![Figure 5](articles/a60/images/a60-009.png)

**Figure 6: Few-shot chain-of-thought prompt template with one demonstration example.**

![Figure 6](articles/a60/images/a60-010.png)

## E.2 Reasoning Enhancement

The reasoning enhancement (Figure 12) empha-sizes problem-solving strategies over explicit warn-ings. Each type-topic group receives a bulleted consideration (*) describing the recommended rea-soning approach. This format focuses on how to think about problems rather than what to avoid, making it effective for tasks requiring flexible rea-soning.

## E.3 Specific Enhancement (Reasoning + Concise)

The specific enhancement (Figure 13) combines both approaches into a comprehensive three-part structure for each type-topic group: (1) Common Mistakes (x) explicitly enumerate failure patterns;

(2) Verification Steps (+) provide concrete vali-dation actions; (3) Approach describes the rec-ommended problem-solving methodology. This format maximizes guidance completeness at the cost of increased prompt length.

## E.4 Enhancement Comparison

Table 10 summarizes the structural differences be-tween enhancement types.

The hybrid enhancement strategy evaluates all three types on a validation set and selects the op-timal enhancement for each question, combining their complementary strengths.

[Source page 14]

**Figure 7: Self-consistency prompt template (10 samples).**

![Figure 7](articles/a60/images/a60-011.png)

**Figure 8: Self-refine prompt template.**

![Figure 8](articles/a60/images/a60-012.png)

## F Computational Cost Analysis

We compare the computational costs of MARS against recursive self-improvement baselines: Gödel Agent (Yin et al., 2025) and Meta Agent Search (ADAS) (Hu et al., 2025a). Costs are esti-mated based on reported experimental configura-tions and current API pricing.

## F.1 Baseline Method Costs

Meta Agent Search. As reported in (Hu et al., 2025a), Meta Agent Search runs for 25 iterations, where each iteration involves: (1) the meta agent (GPT-4) programming a new agent design, (2) self-reflection refinement (2 iterations per proposal, plus up to 3 error-correction refinements), and (3) evaluation on validation data using GPT-3.5. The authors report a total cost of approximately $300 across four benchmarks (DROP, MGSM, MMLU, GPQA). This high cost stems from the extensive GPT-4 usage for iterative agent design and the growing archive of discovered agents that must be included in each subsequent prompt.

Gödel Agent. As reported in (Yin et al., 2025), Gödel Agent performs 30 recursive self-improvements across four benchmarks, with a total cost of approximately $15. The framework uses GPT-4o for self-modification and GPT-3.5 for policy evaluation. The reduced cost compared to Meta Agent Search is attributed to continuous self-optimization that enables faster convergence. However, the authors note that the main cost driver is the continuously growing historical memory, sug-gesting that longer optimization runs would incur substantially higher costs.

## F.2 MARS Cost Estimation

MARS operates in a single recurrence cycle with three phases:

1. Evaluation Phase: The analyzer model pro-cesses each failed question to produce struc-tured diagnoses. For a typical benchmark with ∼200 failed questions, this requires ∼200 API calls.

2. Failure Allocation Phase: Pure computa-

[Source page 15]

**Figure 9: Enhancement Analyzer prompt template for individual failure analysis.**

![Figure 9](articles/a60/images/a60-013.png)

Method Baseline Concise Reasoning R+C Hybrid

Zero-shot 11.82 12.73 11.82 13.64 19.10 Zero-shot-CoT 16.40 18.18 15.45 13.64 22.70 Self-refine 36.36 37.27 39.09 37.27 48.20 Self-consistency 18.20 19.09 17.27 22.73 32.60

Table 11: GPQA performance (%) with Qwen-generated enhancements.

tional grouping with no API calls required.

3. Enhancement Generation Phase: The syn-thesizer generates enhancements for each type-topic group. With ∼15–20 groups per benchmark, this requires ∼40–60 API calls (including concise, reasoning, and specific variants).

Using GPT-3.5-turbo ($0.0005/1K input, $0.0015/1K output tokens) for both analysis and synthesis, the estimated cost per benchmark is:

## F.3 Cost Comparison Summary

Table 14 summarizes the computational require-ments across methods.

## F.4 Analysis

The cost reduction achieved by MARS stems from three design decisions:

1. Single-cycle learning: While recursive meth-ods require 25–30 iterations to converge, MARS consolidates learning into one pass, eliminating the multiplicative cost of iteration.

2. No growing context: Recursive methods ac-cumulate historical memory (Gödel Agent) or an archive of discovered agents (Meta Agent Search), causing token usage to grow with each iteration. MARS processes fixed-size inputs throughout.

3. Efficient model selection: MARS uses GPT-3.5 for both analysis and synthesis, while re-

[Source page 16]

**Figure 10: Enhancement Synthesizer prompt template for pattern-based enhancement generation.**

![Figure 10](articles/a60/images/a60-002.png)

Method Baseline Concise Reasoning R+C Hybrid

Zero-shot 11.82 12.73 11.82 13.64 19.10 Zero-shot-CoT 16.40 18.18 15.45 13.64 22.70 Self-refine 36.36 37.27 39.09 37.27 48.20 Self-consistency 18.20 19.09 17.27 22.73 32.60

Table 12: OMNI-math performance (%) with Qwen-generated enhancements.

Phase API Calls Tokens (K) Est. Cost

Evaluation ∼200 ∼400 ∼$0.40 Enhancement Gen. ∼50 ∼150 ∼$0.15

Total (per benchmark) ∼250 ∼550 ∼$0.55 Total (4 benchmarks) ∼1,000 ∼2,200 ∼$2.20

Table 13: Estimated MARS computational cost using GPT-3.5-turbo.

cursive methods require GPT-4/GPT-4o for meta-level reasoning. As shown in Ap-pendix D, enhancement quality is robust to generator model choice.

The cost-performance trade-off favors MARS: at 136× lower cost than Meta Agent Search and 6.8× lower than Gödel Agent, MARS achieves compara-ble or superior performance (Table 4). For applica-

tions requiring maximum performance regardless of cost, MARS can be applied iteratively—using enhanced prompts to generate new failure sets for further refinement—while still maintaining sub-stantial cost advantages over recursive baselines.

## G MARS Implementation Details

This appendix provides key code snippets from the MARS implementation.

## G.1 Data Structures

Listing 1 defines the core data structures corre-sponding to Equations 1–3.

1 @dataclass 2 class IndividualFailureAnalysis: 3 """Structured analysis A_i = (tau_i, T_i, epsilon_i, rho_i,

mu_i)""" 4 question_id: str 5 question_text: str

[Source page 17]

**Figure 11: Concise enhancement template structure. Warnings identify failure patterns; arrows provide actionable guidance.**

![Figure 11](articles/a60/images/a60-003.png)

Method Iterations Meta Model Eval Model Cost (4 benchmarks) Relative

Meta Agent Search 25 GPT-4 GPT-3.5 ∼$300 136× Gödel Agent 30 GPT-4o GPT-3.5 ∼$15 6.8× MARS (Ours) 1 GPT-3.5 GPT-3.5 ∼$2.20 1×

## Table 14: Computational cost comparison across self-improvement methods. Costs based on reported values (Yin et al., 2025; Hu et al., 2025a) and our estimates.

6 question_type: str # tau_i in Y (question type) 7 topics: List[str] # T_i subset of D (topic set) 8 error_type: str # epsilon_i in E (error taxonomy) 9 root_cause: str # rho_i (reasoning deficit) 10 specific_mistake: str # mu_i (divergence point) 11 requires_knowledge: List[str] 12 difficulty_factors: List[str] 13 14 @dataclass 15 class QuestionTypeTopicGroup: 16 """Group G_j with error profile Psi_j = (E_j, R_j, F_j)""" 17 question_type: str 18 topics: List[str] 19 failures: List[IndividualFailureAnalysis] 20 common_error_patterns: List[str] # E_j 21 shared_root_causes: List[str] # R_j 22 required_knowledge: Set[str] 23 key_difficulty_factors: List[str] # F_j 24 25 @dataclass 26 class TypeTopicEnhancement: 27 """Enhancement variants for type-topic group: 28 E^(c): concise, E^(r): reasoning, E^(c+r): specific""" 29 question_type: str 30 topics: List[str] 31 num_questions: int # |G_j| for weight w_j 32 # For concise enhancement E^(c): 33 key_warnings: List[str] # Warning indicators [!] 34 # For reasoning enhancement E^(r): 35 enhanced_prompt_addition: str # Process-oriented

guidance 36 # For specific enhancement E^(c+r) = concise + reasoning: 37 common_mistakes: List[str] # Explicit error patterns (x) 38 verification_steps: List[str] # Validation actions (+) 39 type_specific_approach: str # Methodological guidance

## Listing 1: Core data structures for MARS pipeline.

## G.2 Phase 1: Individual Failure Analysis

## Listing 2 shows the evaluation phase that produces structured analyses Ai for each failed question.

1 def analyze_individual_failure(self, failure: Dict, 2 strategy: str) -> IndividualFailureAnalysis: 3 question = failure.get(’question’, ’’) 4 correct_answer = failure.get(’correct_answer’, ’’) 5 model_answer = failure.get(’predicted_answer’, ’’) 6 7 prompt = f"""Analyze this failed question using "{strategy

}" strategy. 8 Question: {question[:2000]} 9 Correct: {correct_answer[:500]} 10 Model Answer: {model_answer[:500]} 11

[Source page 18]

**Figure 12: Reasoning enhancement template structure. Bullet points provide process-oriented guidance for each problem type.**

![Figure 12](articles/a60/images/a60-004.png)

[Source page 19]

**Figure 13: Specific enhancement template structure. Combines explicit mistake warnings, verification steps, and methodological guidance.**

![Figure 13](articles/a60/images/a60-005.png)

[Source page 20]

12 Provide JSON analysis: 13 {{ 14 "question_type": "<factual/conceptual/calculation/

application>", 15 "topics": ["<topic_1>", "<topic_2>"], 16 "error_type": "<conceptual_misunderstanding/

calculation_error/...>", 17 "root_cause": "<fundamental reasoning deficit>", 18 "specific_mistake": "<exact step where logic diverged>", 19 "requires_knowledge": ["<knowledge_1>"], 20 "difficulty_factors": ["<factor_1>"] 21 }}""" 22 23 result = call_llm(self.client, self.model, 24 [{"role": "user", "content": prompt}], 25 temperature=0.3, max_tokens=800) 26 data = json.loads(extract_json(result)) 27 28 return IndividualFailureAnalysis( 29 question_type=data.get(’question_type’), 30 topics=data.get(’topics’, []), 31 error_type=data.get(’error_type’), 32 root_cause=data.get(’root_cause’, ’’), 33 specific_mistake=data.get(’specific_mistake’, ’’), 34 requires_knowledge=data.get(’requires_knowledge’, []), 35 difficulty_factors=data.get(’difficulty_factors’, []))

## Listing 2: Code for individual failure analysis (Evaluation phase).

## G.3 Phase 2: Type-Topic Grouping

## Listing 3 implements the grouping function κ (Equation 2) that partitions analyses into groups G = {Gj}.

1 def group_by_type_topic(self, analyses: List[

IndividualFailureAnalysis] 2 ) -> List[QuestionTypeTopicGroup]: 3 """Apply grouping function kappa: A -> Y x 2^D""" 4 5 # Partition by composite key (tau_i, T_i) 6 groups = defaultdict(list) 7 for analysis in analyses: 8 key = (analysis.question_type, 9 frozenset(analysis.topics[:2])) 10 groups[key].append(analysis) 11 12 type_topic_groups = [] 13 for (q_type, topics), group_analyses in groups.items(): 14 # Aggregate into error profile Psi_j 15 error_patterns = [a.error_type for a in group_analyses ] 16 root_causes = [a.root_cause for a in group_analyses] 17 required_knowledge = set() 18 difficulty_factors = [] 19 20 for a in group_analyses: 21 required_knowledge.update(a.requires_knowledge) 22 difficulty_factors.extend(a.difficulty_factors) 23 24 group = QuestionTypeTopicGroup( 25 question_type=q_type, 26 topics=list(topics), 27 failures=group_analyses, 28 common_error_patterns=list(set(error_patterns)), 29 shared_root_causes=list(set(root_causes)), 30 required_knowledge=required_knowledge, 31 key_difficulty_factors=list(set(difficulty_factors ))) 32 type_topic_groups.append(group) 33 34 return type_topic_groups

## Listing 3: Code for failure allocation via type-topic grouping.

## G.4 Phase 3: Enhancement Generation

## Listing 4 implements the enhancement function ξ (Equation 4) and prompt aggregation (Equation 5).

The three enhancement variants are: (1) concise E(c): warning indicators + action sequences; (2) reasoning E(r): process-oriented guidance; and (3) specific E(c+r): the combination of concise and reasoning, providing common mistakes, verifi-cation steps, and methodological approach.

1 def create_enhanced_prompts(self, base_prompt: str, 2 enhancements: List[ TypeTopicEnhancement], 3 strategy: str, category: str) -> Dict[str, str]: 4 """Generate P’^(c) and P’^(r) via weighted aggregation""" 5 6 # Sort by |G_j| for weight w_j (Eq. 5) 7 sorted_enh = sorted(enhancements, 8 key=lambda e: e.num_questions, reverse =True) 9 all_prompts = {} 10 11 # Concise enhancement E^(c): warnings + action sequences 12 if ’concise’ in self.enhancement_types: 13 text = f"\n## GUIDANCE FOR {category.upper()}\n" 14 text += "### Critical Warnings by Question Type:\n\n" 15 for enh in sorted_enh[:8]: # Top-weighted groups 16 text += f"**{enh.question_type} ({’/’.join(enh. topics)})** " 17 text += f"({enh.num_questions} failures):\n" 18 text += "[!] " + " | ".join(enh.key_warnings[:3]) + "\n" 19 text += f" -> {enh.enhanced_prompt_addition}\n\n" 20 all_prompts[’concise’] = base_prompt + text # P’ = P + E 21 22 # Reasoning enhancement E^(r): process-oriented hints 23 if ’reasoning’ in self.enhancement_types: 24 text = f"\n## GUIDANCE FOR {category.upper()}\n" 25 text += "### Key Considerations by Problem Type:\n\n" 26 for enh in sorted_enh[:6]: 27 text += f"* {enh.question_type} ({’/’.join(enh. topics)}): " 28 text += f"{enh.enhanced_prompt_addition}\n" 29 all_prompts[’reasoning’] = base_prompt + text 30 31 # Specific enhancement E^(c+r): combines concise +

reasoning 32 # Includes: mistakes (concise) + verification (concise) +

approach (reasoning) 33 if ’specific’ in self.enhancement_types: 34 text = f"\n## GUIDANCE FOR {category.upper()}\n" 35 for enh in sorted_enh[:10]: 36 text += f"**{enh.question_type} - {’ & ’.join(enh. topics)}**\n" 37 # From concise: explicit warnings as mistake patterns 38 text += "Common Mistakes:\n" 39 for m in enh.common_mistakes[:3]: text += f" x {m }\n" 40 # From concise: action sequences as verification 41 text += "Verification Steps:\n" 42 for s in enh.verification_steps[:4]: text += f" + {s}\n" 43 # From reasoning: process-oriented approach 44 text += f"Approach: {enh.type_specific_approach}\n \n" 45 all_prompts[’specific’] = base_prompt + text 46 47 return all_prompts

## Listing 4: Code for enhancement generation and prompt aggregation.

## G.5 Hybrid Selection

## Listing 5 implements the hybrid strategy (Equa-tion 6) that selects optimal enhancement per cate-gory.

1 def select_hybrid_enhancement(self, val_data: Dict[str, List],

[Source page 21]

2 enhancements: Dict) -> Dict[str, str]: 3 """Select E*_c = argmax Acc(E, V_c) for each category c 4 where E in {E^(c), E^(r), E^(c+r)} (concise, reasoning, specific)""" 5 6 optimal = {} 7 # specific = concise + reasoning (c+r) 8 etypes = [’concise’, ’reasoning’, ’specific’] 9 10 for category, val_questions in val_data.items(): 11 best_acc, best_type = 0, ’concise’ 12 13 for etype in etypes: 14 enhanced_prompt = enhancements.get(f"{category}_{ etype}") 15 if not enhanced_prompt: continue 16 17 correct = sum(1 for q in val_questions 18 if self.evaluate(enhanced_prompt, q) 19 == q[’correct_answer’]) 20 accuracy = correct / len(val_questions) 21 22 if accuracy > best_acc: 23 best_acc, best_type = accuracy, etype 24 25 optimal[category] = best_type 26 print(f" {category}: ’{best_type}’ (acc: {best_acc :.1%})") 27 28 return optimal

## Listing 5: Code for hybrid enhancement selection.
