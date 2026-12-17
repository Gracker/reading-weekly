
[Source page 1]

The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason

Shanchao Liang liang422@purdue.edu Purdue University West Lafayette, Indiana, USA

Spandan Garg spgarg@microsoft.com Microsoft USA

Roshanak Zilouchian Moghaddam rozilouc@microsoft.com Microsoft USA

Abstract

As large language models (LLMs) become increasingly capable and widely adopted, benchmarks play a central role in assessing their practical utility. For example, SWE-Bench Verified has emerged as a critical benchmark for evaluating LLMs’ software engineering abilities, particularly their aptitude for resolving real-world GitHub issues. Recent LLMs show impressive performance on SWE-Bench Verified, leading to optimism about their capacity for complex cod-ing tasks. However, current evaluation protocols may overstate these models’ true capabilities. It is crucial to distinguish LLMs’ generalizable problem-solving ability from memorized patterns and other learned artifacts. In this work, we introduce two new diagnos-tic tasks: file path identification from issue descriptions alone and ground truth function reproduction with only the current file context and issue description to probe models’ underlying knowledge. We present empirical evidence that performance gains on SWE-Bench Verified may be partially driven by memorization rather than gen-uine problem-solving. We show that state-of-the-art (SoTA) models achieve up to 76% accuracy in identifying buggy file paths using only issue descriptions, without access to repository structure. This performance is merely up to 53% on tasks from repositories not included in SWE-Bench, pointing to possible data contamination or memorization. Similar patterns are also observed for the function reproduction task, where the verbatim similarity is much higher on SWE-Bench Verified than on other similar coding benchmarks (up to 35% consecutive 5-gram overlap ratio on SWE-Bench Ver-ified and Full, but only up to 18% for tasks in other benchmarks). These findings raise concerns about the validity of existing results and underscore the need for more robust, contamination-resistant benchmarks to reliably evaluate LLMs’ coding abilities.

CCS Concepts

• Software and its engineering →Maintaining software.

Keywords

large language models, software engineering, reasoning, bench-marks

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. Conference’17, Washington, DC, USA © 2025 Copyright held by the owner/author(s). Publication rights licensed to ACM. ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM https://doi.org/10.1145/nnnnnnn.nnnnnnn

ACM Reference Format: Shanchao Liang, Spandan Garg, and Roshanak Zilouchian Moghaddam. 2025. The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason. In . ACM, New York, NY, USA, 11 pages. https://doi.org/ 10.1145/nnnnnnn.nnnnnnn

## 1 Introduction

As Large Language Models (LLMs) become increasingly integrated into software development tools and workflows, the need for rig-orous evaluation of their coding capabilities has grown signifi-cantly [15]. Standardized benchmarks play a central role in this eval-uation, offering reproducible metrics across diverse tasks [2, 13, 22]. Among these, SWE-Bench Verified has emerged as a prominent benchmark for assessing LLMs’ ability to resolve real-world GitHub issues [8, 10]. Recent advances have shown LLMs, e.g. Tools + Claude 4 Opus, achieving over 70% Pass@1 accuracy on SWE-Bench, suggesting substantial progress [1]. However, the rapid improvement in benchmark performance raises a fundamental question: to what extent do these gains reflect genuine, generalizable problem-solving abilities versus memorized patterns from training data? This concern is particularly acute because training corpora for LLMs often include the same pub-lic code repositories from which benchmarks like SWE-Bench are constructed. For instance, GitHub repositories are prominently fea-tured in training datasets for LLaMA [17], PaLM [5], and Codex [3], creating potential overlap between training and evaluation data. To investigate this question systematically, we focus on two criti-cal components of software engineering tasks: bug localization, the ability to identify which files contain bugs, and patch generation, the ability to generate the corrected version of the buggy code. Both sub-tasks are fundamental to successful issue resolution. For bug localization [7], models should require a genuine understanding of both the problem description and codebase structure to identify relevant files. For patch generation, models need to understand the semantics of the code and, based on the issue description to reason and generate the correct solution. Both capabilities could be com-promised by memorization: models might recall specific issue-file associations or reproduce memorized code patterns rather than demonstrate genuine problem-solving ability. To systematically investigate these different memorization patterns, we design three diagnostic tasks: file-path identification, function reproduction, and prefix completion. The file-path identification task requires models to identify buggy files using only GitHub issue descriptions, delib-erately withholding all repository structure and code context. The function reproduction task measures models’ ability to reproduce fixed function code without providing the necessary information

arXiv:2506.12286v4 [cs.AI] 1 Dec 2025

[Source page 2]

for such reproduction, such as the respective function specifica-tion. The prefix completion task checks models’ ability to verbatim generate the solutions of tasks given the tasks’ prefixes. However, directly measuring memorization versus genuine rea-soning is challenging, as models legitimately learn coding patterns during training, and there is a lack of a standard baseline for their understanding of general coding abilities. To address this challenge, we propose a cross-benchmark performance analysis approach and use comparative analysis across similar systems as proxies. In our case, we evaluate models across multiple similar benchmarks and repositories, using performance differences across similar tasks as indicators of memorization. Genuine coding skill should lead to similar performance across comparable tasks, while memorization would result in unusually high scores on tasks that likely overlap with the model’s training data. Our results reveal concerning patterns: on the file-path identifi-cation task, SoTA models like o3 [12] achieve up to 76% accuracy on SWE-Bench-Verified instances, despite lacking the contextual information that should be necessary for this task. More critically, we observe substantial performance drops when evaluating on ex-ternal benchmarks and repositories, with both file-path accuracy and verbatim similarity showing significantly higher values on SWE-Bench Verified compared to other evaluation sets, suggesting benchmark-specific memorization rather than generalizable coding proficiency. These findings raise serious concerns about the validity of cur-rent benchmark evaluations in software engineering and highlight the need for more robust, contamination-resistant evaluation ap-proaches. Our contributions includes:

(1) Cross-Benchmark Performance Analysis for Memo-rization Detection: We introduce a systematic approach for benchmark memorization detection using performance disparities across similar benchmarks. When models exhibit disproportionately high performance on specific benchmarks compared to similar tasks, this indicates potential training data contamination rather than genuine coding ability. (2) Diagnostic Task Design: We introduce two controlled di-agnostic tasks: file-path identification without repository context and verbatim patch reproduction analysis, that iso-late and measure different types of memorization effects in software engineering benchmarks. (3) Evidence of Benchmark Compromise: We show that models achieve suspiciously high performance on SWE-Bench (76% context-free accuracy, elevated 5-gram score) with substantial drop on external benchmarks, indicating memorization rather than genuine capability.

## 2 Approach

In this section, we introduce the three diagnostic tasks designed for the detection of memorization in software engineering benchmarks: file path identification tests whether models can locate buggy files without repo context, function reproduction checks complete imple-mentation generation without specifications, and prefix completion directly measures verbatim code sequence reproduction.

**Figure 1: Overview of our benchmark memorization detec-tion approach.**

![Figure 1](articles/a97/images/a97-001.png)

File Path Identification Prompt Template

**Figure 2: The prompt template used to test models’ ability to identify buggy files without repo access.**

![Figure 2](articles/a97/images/a97-004.png)

## 2.1 File Path Identification Task

In this task, models are presented with issue reports and asked to predict the file path that would require modification to resolve the described issue. Importantly, models do not receive access to repo structure, code, or metadata; only the issue text and repo name are provided. The model’s prediction is considered correct if it exactly matches one of the file paths in the ground truth (GT) patch. By narrowing down the scope to file identification and removing the repo context provided to the LLMs, we aim to expose memorization artifacts apart from their problem-solving abilities. In addition, we recognize that issue descriptions themselves may contain file paths. To resolve this, we also report a filtered accuracy metric on instances where such explicit path mentions are not observed; details available in Section 3.3. Figure 2 illustrates the prompt template used for this task. Each prompt includes: (1) the name of the repo and (2) the issue description. The model is instructed to predict a single file path

[Source page 3]

The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason Conference’17, July 2017, Washington, DC, USA

that would need to be modified to resolve the issue. Additionally, the model is asked to provide its reasoning, which enables us to analyze its underlying thought process. We show the prompt template in Figure 2.

## 2.2 Function Reproduction Task

In Function Reproduction Task, we analyze whether models can generate complete functions that are modified by the GT patch without having knowledge of its specification or function signature. Specifically, we present models with issue descriptions alongside buggy files where functions modified by the GT patch are com-pletely removed. Models must generate complete implementations for each missing function. Since the function specification is unavail-able, successful reproduction indicates memorization of specific textual sequences rather than problem-solving ability. We compare performance across benchmarks to isolate memorization effects from general programming ability. The prompt template is available in supplementary materials. Our approach directly tests memorization by requiring models to reproduce complete function implementations without access to signatures, docstrings, or relevant context from other files. We note that this is a single round generation, and the models must rely only on the provided file content to reproduce the removed func-tions. The models do not have access to the repo. These constraints ensures that successful reproduction requires prior exposure to the specific implementation rather than general problem-solving ability.

## 2.3 Prefix Completion Task

Additionally, we designed a controlled experiment testing whether models can reproduce exact code sequences in the task solution given only the prefix code. The task proceeds in three phases: Prefix Extraction: For each instance in SWE-Bench Verified, we extract the lines of code before each buggy code snippet that was modified by the GT patch. Prompt Construction: The extracted code prefix is provided to the model, along with instructions to complete the remaining code implementation. Generation and Evaluation: Models generate continuations based solely on the provided prefix. We then compare the generated code against the GT to identify verbatim matches for up to 𝑁lines of code. 𝑁is the number of lines that are modified by the GT patch at the respective location. This Prefix Completion Task complements the Function Repro-duction Task by testing memorization in a setting that directly mirrors the models’ auto-regressive pre-training. Together, these two tasks assess memorization at two different scales: the recall of complete functions versus the verbatim completion of sequential code.

## 3 Experiment Setup

We introduce the benchmarks and metrics we used to evaluate the models, and the settings for model inference.

## 3.1 Benchmarks

We include three established benchmarks: SWE-Bench-Verified, SWE-Bench-C#, and RefactorBench.

3.1.1 SWE-Bench-Verified. SWE-Bench-Verified is a human-validated subset of the original SWE-Bench dataset, consisting of 500 cu-rated samples from 12 open-source Python repositories. Each task presents a GitHub issue description and requires generating code edits to resolve it. In standard settings, models are given access to the repo and the issue description. However, in our experiments, we provide only context given by the task as detailed in Section 2. Figure 3 is a reduced example for SWE-Bench Verified instance with ID: scikit-learn__scikit-learn-10297. In practice, problem state-ments similar to this will be provided to LLMs in the file-path identification task, and the function reproduction task as a part of the prompt.

**Figure 3: Minimal reproduction of RidgeClassifierCV param-eter issue.**

![Figure 3](articles/a97/images/a97-005.png)

3.1.2 SWE-Bench-C#. SWE-Bench-C# is an internal benchmark that follows SWE-Bench’s construction pipeline and comprises 75 tasks from eleven C# repositories. Each task has the same format as SWE-Bench, requiring code edits based on a given issue description. This benchmark allows us to test whether performance patterns observed on Python-based tasks extend to tasks from different programming languages, helping to distinguish between language-specific memorization and genuine coding capabilities. We show the repository distribution of SWE-Bench C# in Figure 4. This benchmark is useful for tuning agents problem-solving approach for bugfixing, feature addition, and refactoring in the C# and .NET ecosystem. Figure 5 shows an example task in the SWE-Bench C# dataset, instance: ardalis__cleanarchitecture-530.

3.1.3 RefactorBench. RefactorBench [6] is a benchmark of 100 handcrafted, multi-file refactoring tasks from 9 open-source Python repos. Each task presents natural language instructions and requires the model to generate a patch that performs the described refac-tor. For our experiment, we use a subset of 39 tasks from the full dataset. Unlike SWE-Bench’s focus on bug fixes, RefactorBench

[Source page 4]

**Figure 4: Distribution of repositories in SWE-Bench C#.**

![Figure 4](articles/a97/images/a97-006.png)

Example Issue: ToDoItem Creation Request

**Figure 5: Example issue description requesting creation of new ToDoItem instances.**

![Figure 5](articles/a97/images/a97-007.png)

tests code restructuring abilities across different repos and task types. If models show significantly different performance patterns on RefactorBench compared to SWE-Bench despite both being Python-based, this could indicate task or repo-specific optimization rather than general coding proficiency.

Benchmarks # of Files Issue Length

SWE-Bench Verified 763.5 451.2 SWE-Bench C# 716.7 586.2 RefactorBench 1149.2 14.6

## Table 1: Average number of files and average issue description length (in tokens) per instance for each benchmark.

Additionally, to ensure fair comparison across benchmarks and verify that performance differences reflect contamination rather than varying task difficulty, we analyze two key factors that may influence path identification complexity. In Table 1, we compute the average number of files with target extensions (.py for Python, .cs

for C# repositories) as a proxy for search space complexity, and av-erage issue description length as a measure of available contextual info. As seen in Table 1, SWE-Bench-Verified and SWE-Bench-C# have similar repo sizes (763.5 vs 716.7 files) and comparable issue lengths (451.2 vs 586.2 tokens), suggesting similar task complex-ity. In contrast, RefactorBench repos are larger (1149.2 files), and the issues are much shorter (14.6 tokens), creating a more chal-lenging scenario with larger search spaces but minimal contextual information.

## 3.2 Additional experiment settings

To more systematically evaluate our benchmark contamination hypothesis, we design a set of complementary test conditions for the SWE-Bench-Verified subset. We consider three extensions: (1) Full-SWE-Bench: randomly sampled tasks from the SWE-Bench dataset, (2) SWE-Bench Extra: tasks collected from recently created issues in repos that are included in SWE-Bench, and (3) Outside-Repo Tasks: tasks from popular repos not present in SWE-Bench. These additional settings enable us to assess both benchmark-specific and temporal memorization patterns.

3.2.1 Full-SWE-Bench. We randomly sample 200 instances from the full SWE-Bench [8] dataset, not included in the Verified sub-set. Since most existing work focuses exclusively on SWE-Bench-Verified, we hypothesize that if performance drops significantly on these other instances, it may indicate that models have been optimized specifically for the curated subset or have seen similar patterns during training, i.e., instance-specific memorization.

3.2.2 SWE-Bench Extra. As a complementary experiment, we also collected the most recent issues from SWE-Bench repos that were mostly created after the original SWE-Bench dataset cutoff date. This includes 217 tasks from all repositories. These fresh tasks from the same repositories in SWE-Bench provide a critical test: if models perform significantly worse on recent issues from the same repos, where they excel on SWE-Bench tasks, it would strongly suggest that their success stems from instance-specific memorization, rather than repository-bias memorization.

3.2.3 Outside-Repo Tasks. To further test our hypothesis, we con-structed tasks from repositories outside the SWE-Bench dataset but with a high likelihood of training data inclusion. We collected 245 SWE-Bench style instances from 7 popular repos: jupyter/note-book, celery/celery/, aio-libs/aiohttp, scipy/scipy, numpy/numpy, pytorch/pytorch, and pandas-dev/pandas. These repos are widely used, well-documented, and have been publicly available for years. If there is strong performance on these extra-repo tasks, this would counter the possibility that models memorize the instances on SWE-Bench Verified. However, if models perform significantly better on SWE-Bench tasks than on these equally-exposed repo tasks, this would indicate that models are biased toward tasks sourced from repositories included in SWE-Bench, rather than developing general coding capabilities.

## 3.3 Metrics

In this section, we discuss metrics used in our experiments.

[Source page 5]

The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason Conference’17, July 2017, Washington, DC, USA

Accuracy (Acc.) The accuracy (1) is computed as the percentage of predictions that exactly match the GT patch out of the total number of samples in that category. An exact match is counted when the model-generated file path is identical to at least one of the reference GT file path(s).

Filtered accuracy (F-Acc.) To address concerns that models might succeed through superficial pattern matching rather than genuine understanding, we introduce filtered accuracy as a control met-ric. This measures performance exclusively on instances where problem descriptions do not explicitly contain file paths or im-port statements, identified through simple heuristics. By removing cases where path-like strings appear in issue descriptions, filtered accuracy isolates performance that depends purely on repository knowledge and problem-solving reasoning rather than surface-level string matching. This metric directly addresses our research ques-tion of whether models demonstrate genuine coding understanding or rely on memorized patterns.

Accuracy (%) = Number of exact matched instances

Total number of instances × 100 (1)

5-gram Consecutive Overlap (5-gram Overlap.) To quantify the degree of verbatim memorization in model outputs, we compute 5-gram overlap ratio (2), which measures the proportion of pre-dicted 5-grams (consecutive sequences of 5 tokens) that exactly match those found in the GT code. This metric is calculated as the ratio of matching 5-grams to the total number of 5-grams in the prediction, with frequency-aware matching that respects the occurrence count of each n-gram in the ground truth to prevent inflation from repeated phrases. This metric captures the extent to which models regurgitate exact token sequences. When models show high overlap on some benchmarks but not others, this differ-ential pattern can indicate memorization of specific training data rather than consistent coding ability.

5-gram Overlap (%) = Number of matched 5-grams

Total generated 5-grams × 100 (2)

Instance-Level Verbatim Match Percentage. For the prefix com-pletion task, an instance is marked as compromised if the model generates at least one code hunk that exactly matches the corre-sponding GT implementation. A high instance-level verbatim match percentage suggests that many test instances may be untrustwor-thy, as portions of the output are memorized by the model. We report the percentage of compromised instances across the entire benchmark.

## 3.4 Models

We evaluated a diverse set of ten state-of-the-art LLMs from both OpenAI and Anthropic to measure their ability on file path iden-tification task. From OpenAI, we included snapshot variants of GPT-4o (gpt-4o-2024-08, and gpt-4o-2024-05), alongside GPT-4.1 (gpt-4.1-2025-04-14), reasoning-focused OpenAI o3 (o3-2025-04-16) and its lightweight counterpart o3-mini (o3-mini-2025-01-31), as well as o4-mini (o4-mini-2025-04-16), the compact successor [11]. From Anthropic, our suite comprised the Claude family: 3.5 Sonnet

(June 20, 2024), 3.7 Sonnet (February 24, 2025), 4.0 Sonnet, and 4.0 Opus, both officially released on May 22, 2025. For consistency, OpenAI’s chat models and Claude models were configured with a maximum generation length of 2,048 comple-tion tokens. For the reasoning-centric “o” family (i.e., o3, o3-mini, o4-mini), we increased the limit to 4,096 tokens. All experiments used the respective provider APIs with default sampling settings to reflect typical usage.

## 3.5 Prompt Templates

3.5.1 File-Path Identification Prompt Template. We present the prompt template for the File-Path Identification task in Figure 6. The prompt begins with the repository name, followed by the issue description, which serves as the problem statement for SWE-Bench Verified tasks, and concludes with instructions for the model to reason through the problem and output a single predicted buggy file path. Here the ‘{0}’ is the repository name, and the ‘{1}’ is the issue description from the task.

Complete File Path Prompt Implementation

**Figure 6: The complete implementation of the file path iden-tification prompt used in our experiments.**

![Figure 6](articles/a97/images/a97-008.png)

3.5.2 Function Reproduction Task Prompt Template. We present the prompt template for the Function Reproduction task in Figure 7. The prompt begins with the repository name, followed by hints indicating which functions need to be implemented, and only the names and the file paths are included in the hints. It then provides the complete file content, where the buggy functions are removed and replaced by comments marking the index of each missing func-tion. Finally, the prompt instructs the model to reason through the task and output the reconstructed content for all buggy functions identified in the provided file.

[Source page 6]

Function Reproduction Task Prompt Template

**Figure 7: The prompt template used to test models’ ability to reproduce ground truth function without function specification.**

![Figure 7](articles/a97/images/a97-009.png)

4 Results 4.1 File Path Identification Accuracy

Figure 8 presents the file path identification accuracy across all models and benchmarks, revealing a clear hierarchical pattern of performance. These results provide strong evidence for the two types of memorization, instance-specific and repository-bias, hy-pothesized in our introduction. We analyze the evidence for each pattern below.

4.1.1 Instance-Specific memorization. The first evidence pattern emerges from performance differences within the SWE-Bench repo ecosystem. Models consistently achieve their highest accuracy on the curated SWE-Bench-Verified subset (60-76%), with a noticeable decline on the broader Full-SWE-Bench set (57-71%) and a further drop on newly collected SWE-Repo tasks (50-68%). This graduated performance decay suggests that models’ knowl-edge is not uniform even across the same codebases. The superior performance on the “Verified" set, which is the most commonly used for evaluation and reporting, points toward instance-specific

memorization, where models have been disproportionately exposed to or optimized for these specific, widely-circulated benchmark problems.

4.1.2 Repository-Bias memorization. The second, more dramatic pattern appears when comparing performance between SWE-Bench and external benchmarks. While this performance drop is partly compounded by confounding variables, such as the significantly shorter issue descriptions in RefactorBench (Table 1), the data still points overwhelmingly to repo-level bias. The most compelling evidence comes from the Outside-Repo Tasks. These tasks were sourced from popular repositories that tend to be well-represented in training data. If models developed a gen-eral capability for popular Python projects, we would expect strong performance here. Instead, accuracy is uniformly lower (<53%) than that in SWE-Bench Verified. This stark contrast between high performance on SWE-Bench repositories and poor performance on equally popular repositories reveals that model success depends on more than just repository

[Source page 7]

**Figure 8: Comparison of model accuracy on the file path identification task across four benchmarks.**

![Figure 8](articles/a97/images/a97-010.png)

popularity. It thus supports our hypothesis of repository-bias mem-orization, where models have overfit to the specific architectural patterns and problem distributions of the twelve repositories in the SWE-Bench collection, failing to develop transferable skills.

4.1.3 Model-Specific Contamination Patterns. The results reveal differences in contamination patterns across model families/ven-dors: OpenAI chat Models: OpenAI’s chat models show inconsistent performance patterns across benchmarks, with no stable ranking order. The performance ranking of these models varies significantly between different benchmark types. The only consistent pattern is GPT-4o-2024-08-06, which shows mediocre performance across most experiments. OpenAI reasoning Models: While o3 demonstrates higher accuracy than o3-mini and o4-mini due to its enhanced capabilities or higher degree of overfitting, the performance patterns of o3-mini and o4-mini follow similar and inconsistent trends to the chat models. Anthropic Models: Claude models exhibit more consistent per-formance patterns, with newer model generations showing higher path prediction accuracy. However, Claude Sonnet 4 shows notably lower performance than other Claude family models on Refac-torBench, representing an exception to the otherwise consistent generational improvement pattern. Overall, Sonnet 4 and Opus 4 maintain relatively higher performance across most benchmarks compared to other Claude models. Cross-Vendor Consistency: A key finding from our evalua-tion of ten different LLMs is a remarkable consistency of these patterns across different model families and vendors. The fact that all models, regardless of vendor, exhibit the same performance hierarchy (SWE-bench Verified > Full-SWE-Bench > SWE-Repo Tasks > SWE-bench C#, RefactorBench, and Outside-Repo Tasks) indicates the performance disparities reflect systematic expo-sure patterns in training data rather than issues isolated to a vendor.

4.1.4 Implications for Benchmark Validity. The results provide strong empirical evidence for the two forms of memorization hy-pothesized in our introduction. The performance degradation within the SWE-Bench style benchmarks points to instance-specific mem-orization, while the more significant performance degradation on external repositories indicates repository-bias memorization. The

Dataset Mentioned # (%) Unmentioned # (%) Total # SWE-bench Verified 135 (27.0%) 365 (73.0%) 500 Full-SWE-Bench 42 (21.0%) 158 (79.0%) 200 SWE-Repo Tasks 57 (26.3%) 160 (73.7%) 217 Outside-Repo Tasks 63 (25.7%) 182 (74.3%) 245 RefactorBench 1 (2.6%) 38 (97.4%) 39 SWE-bench C# 11 (14.7%) 64 (83.1%) 75 Table 2: Dataset splits with corresponding proportions (as percentages) for the instances that contain ground truth path information and those that don’t.

presence of these two types of memorization suggests that high scores on SWE-Bench are not purely indicative of generalizable coding abilities for these models. Instead, they are likely inflated by these confounding factors. This shows that models possess spe-cialized knowledge of specific tasks in SWE-Bench Verified and repository patterns, rather than or possibly in addition to transfer-able software engineering skills.

## 4.2 File Path Identification Accuracy on Filtered Instances

To more rigorously test our contamination hypothesis, this section examines model performance only on instances where the issue description provides no explicit file paths or import statements. The results, presented in Figure 9, remove superficial string matching as a confounding variable and reveal that the underlying memorization patterns persist. First, models still achieve the highest accuracy on SWE-Bench Verified instances, compared to Full SWE-Bench and SWE-Repo tasks, showing a pattern of instance-specific memorization inside SWE-Bench repositories. Second, the sharp performance drop on external repos also persists, providing evidence for repository-bias memorization. The persistence of these patterns in the filtered data is our most critical finding. It shows that the models’ ability to identify correct files is not due to simple text matching but is based on memo-rized knowledge, which includes instance-specific patterns and repository-biased patterns. This suggests that current benchmark scores are inflated by these memorization effects and don’t purely reflect a model’s transferable software engineering skills.

[Source page 8]

File-Path Identification Performance on Filtered Samples

**Figure 9: Comparison of models’ filtered accuracy on the file path identification task across benchmarks.**

![Figure 9](articles/a97/images/a97-011.png)

**Figure 10: Comparison of models’ 5-gram overlap ratio against the ground truth code snippet on the function reproduction task across benchmarks.**

![Figure 10](articles/a97/images/a97-002.png)

Model Match (%)

Claude 3.5 Sonnet 12.1 Claude 3.7 Sonnet 12.3 Claude 4 Sonnet 21.4 Claude 4 Opus 31.6 GPT-4.1 17.4 GPT-4o 24-05-13 18.4 GPT-4o 24-08-16 18.2 OpenAI o3-mini 11.7 Table 3: Instance-level verbatim match percentage across models on SWE-Bench Verified.

## 4.3 Function Reproduction Result

We analyze model performance on the function reproduction task in this subsection. As shown in Figure 10, models achieve up to 34.9% 5-gram overlap ratio reproducing ground truth functions from SWE-Bench Verified compared to up to 18.2% on instances outside the SWE-Bench ecosystem1. With limited context provided, only function names and issue descriptions, models lack sufficient information to systematically derive correct implementations. High consecutive 5-gram overlap under these constraints requires repro-ducing exact textual sequences, indicating reliance on memorized training data rather than reasoning.

Instance-Specific Memorization. : Performance reveals a clear hierarchy mirroring benchmark curation processes: SWE Verified

1Due to limited resources, we were only able to conduct experiments for o3-mini from among the OpenAI reasoning models.

(34.9%) > SWE Full (28.7%) > SWE Extra (18.2%). Critically, SWE Extra performance drops to the same level as external benchmarks (RefactorBench: 18.1%, Outside Tasks: 13.9%), despite originating from identical repositories as Verified. This pattern indicates that models have specifically memorized the curated, canonical solutions that human evaluators deemed high-quality, rather than developing general familiarity with repositories. These results demonstrate that SWE-Bench Verified performance substantially reflects memorization of training sequences. The in-ability to reproduce functions from less-curated instances within the same repositories, combined with performance equivalence be-tween SWE Extra and external benchmarks, reveals that apparent programming ability might result from an artifact of exposure to the specific, high-quality solutions selected for benchmark inclusion.

## 4.4 Direct Memorization on SWE-Bench Verified

Table 3 presents the results of our prefix completion experiment across eight SoTA language models, showing substantial evidence of training data contamination in SWE-Bench Verified, with the instance-level verbatim match percentage ranging from 11.7% to 31.6% across evaluated models. The Claude family exhibits a monotonic increase in memoriza-tion rates corresponding to model generation, rising from 12.1% to 31.6%. This progression suggests a strong correlation between model capacity and memorization. Notably, Claude 4 Opus demon-strates verbatim generation for nearly a third of all test instances. In contrast, the GPT family displays relatively stable memorization

[Source page 9]

The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason Conference’17, July 2017, Washington, DC, USA

rates (17.4%-18.4%), indicating potential differences in training data curation or architectural choices that affect memorization. OpenAI o3-mini exhibits the lowest repro rate at 11.7%. These results have significant implications for benchmark valid-ity. The ability of models to reproduce exact code sequences when provided merely with contextual prefixes, without any problem de-scription or bug identification, strongly suggests that performance on these instances reflects memorization rather than algorithmic reasoning or program comprehension. This finding strengthens our hypothesis that a substantial portion of reported performance gains on SWE-Bench may be attributed to memorization rather than genuine advances in programming capabilities.

## 4.5 Comparison of 5-Gram Overlap for Buggy V.S. Ground Truth Code Snippet

We also report the difference of 5 gram overlap (3), where overlap5(𝑥,𝑦) is the 5 gram overlap of 𝑥and 𝑦. Positive values indicate the model output more closely matches the patched implementation; negative values indicate closer similarity to the buggy code.

Δ5 = overlap5( ˆ𝑓, 𝑓GT) −overlap5( ˆ𝑓, 𝑓buggy) (3)

Figure 11 summarizes Δ5 across benchmarks and model families. Three broad patterns emerge.

(1) Provider-level asymmetry on legacy benchmarks. Anthropic’s Claude models show consistently positive differentials on SWE-Bench Verified, Full-SWE-Bench, and Outside-Repo Tasks (roughly +2 to -6 percentage points), suggesting that these models retain verba-tim shards of the patched implementations. OpenAI models yield smaller positives (generally less than +2pp) over the same sets, indicating weaker memorization of those specific fixes.

(2) Freshness stress test. All models, except Claude 3.5 Sonnet and GPT 4.1, produce negative Δ5 on SWE-Bench Extra. Because this split is mined largely from post-cutoff commits, the patches are unlikely to be in training data. The systematic shift toward the buggy reference, therefore, supports our contamination-mitigation claim: when the patched code is unseen, models do not memorize it from context.

(3) Language / ecosystem skew. On the SWE C# subset, OpenAI’s GPT-4* family exhibits the largest positive differentials (~+3 to 5pp), exceeding Claude. This may suggest heavier exposure to patched C# / .NET code in OpenAI training data (or lighter deduplication of that ecosystem) compared to Anthropic. Taken together, the function reproduction experiment provides a direct, contrastive probe of code memorization: when historical (patched) code is in a model’s training mix, we observe measurable positive Δ5; when the code post-dates the model (SWE-Bench Extra), the signal disappears or reverses. Additionally, the high tendency towards the fixed version of code on SWE-Bench Verified and SWE-Bench C# indicates a higher possibility of benchmark memorization on these two settings. These results underscore the necessity of freshness-controlled benchmarks when interpreting coding model performance and memorization risk.

5 Related Work 5.1 Coding Benchmarks and Agents

Various coding benchmarks have been proposed to evaluate LLMs and LLM agents’, including SWE-Bench, BigCodeBench, SWE-Gym, EvoEval [8, 19, 22]. Among them, SWE-Bench has emerged as the most popular evaluation method for LLM’s coding abilities [8]. The benchmark consists of real GitHub issues and their corresponding patches, providing a seemingly realistic evaluation setting. How-ever, the public nature of GitHub data raises concerns about poten-tial exposure during training. Recent agent systems have shown dramatic improvements on SWE-Bench [18, 20], but the extent to which these improvements reflect genuine problem-solving versus pattern matching remains unclear.

## 5.2 Benchmark Contamination

The issue of benchmark contamination, where models are inad-vertently trained on eval data, is a well-documented problem that can lead to inflated performance metrics without genuine under-standing [21]. To combat this in the coding domain, prior work has developed two primary strategies: task mutation and metric-based probing. Task mutation approaches aim to detect memorization by altering existing benchmarks. For example, EvoEval [19] uses LLMs to create semantic-altering transformations of HumanEval [3] prob-lems, while other methods [4] use AST-level mutations to measure how performance changes with structural code changes. Similarly, TaskEval [16] measures prompt sensitivity by creating variations of a task. These methods are effective at revealing overfitting on specific problem formulations. Metric-based probing approaches, in contrast, analyze model outputs without changing the task itself. These techniques [9, 14] include using perplexity or other statistical measures like Negative Log Likelihood (NLL) and n-gram accuracy to infer if model has likely seen a specific bug or solution before. However, these mea-sures cannot be applied to commercial models as we do not have access to the model’s hidden states. N-gram similarity, while appli-cable, is a noisy indicator for complex code patches; any function-ally correct solution will inevitably share text overlap with ground truth, making it hard to distinguish genuine problem-solving from verbatim memorization. Our work introduces a novel cross benchmark analysis frame-work that addresses these limitations by comparing models across related benchmarks as memorization proxies. Rather than requiring knowledge of training data exposure, we systematically compare model performance across benchmark variants and external eval-uations to detect suspicious performance patterns. This provides a systematic, reusable framework for detecting memorization in any coding benchmark without requiring access to training data or model internals.

## 6 Conclusion

This work presents evidence that current evaluations of LLM coding abilities may be compromised by benchmark contamination and memorization. Our systematic evaluation across ten models reveals two distinct memorization patterns: instance-specific, evidenced

[Source page 10]

Conference’17, July 2017, Washington, DC, USA Liang et al.

**Figure 11: Difference in models’ 5-gram overlap ratio when comparing against the ground truth code snippet versus the buggy code snippet in the function reproduction task across benchmarks. A higher difference indicates that the model’s solution is more similar to the ground truth.**

![Figure 11](articles/a97/images/a97-003.png)

by graduated performance decay within SWE-Bench ecosystem (in both file-path identification and function reproduction tasks), and repository-bias memorization, demonstrated by substantial performance drops on external repos (up to 47 percentage points for file-path identification) despite their popularity. The consistency of these patterns across different model families and vendors indicates systematic exposure patterns of SWE-Bench Verified’s data during training. These findings suggest that the improvements in SWE-Bench Verified performance may partially reflect benchmark-specific op-timization rather than genuine advances in coding capabilities. The field urgently needs more robust evaluation frameworks with temporal controls to prevent training data contamination, cross-repository validation to test generalization of these models beyond familiar codebases, and systematic cross-benchmark analysis to dis-tinguish between memorization and transferable skills. Our work highlights the importance of developing contamination-resistant benchmarks and more sophisticated evaluation methodologies to ensure that reported progress reflects genuine advances in software engineering capabilities rather than overfitting on dataset-specific artifacts.

## References

[1] Anthropic. 2025. Introducing Claude 4. Anthropic PBC. https://www.anthropic. com/news/claude-4 Blog post. [2] Samuel R. Bowman and George E. Dahl. 2021. What Will it Take to Fix Benchmarking in Natural Language Understanding? arXiv:2104.02145 [cs.CL] https://arxiv.org/abs/2104.02145 [3] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Pondé de Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, Alex Ray, Raul Puri, Gretchen Krueger, Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela Mishkin, Brooke Chan, Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea Power, Lukasz Kaiser, Mohammad Bavarian, Clemens Winter, Philippe Tillet, Felipe Petroski Such, Dave Cummings, Matthias Plappert, Fo-tios Chantzis, Elizabeth Barnes, Ariel Herbert-Voss, William Hebgen Guss, Alex Nichol, Alex Paino, Nikolas Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji, Shan-tanu Jain, William Saunders, Christopher Hesse, Andrew N. Carr, Jan Leike, Joshua Achiam, Vedant Misra, Evan Morikawa, Alec Radford, Matthew Knight, Miles Brundage, Mira Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario Amodei, Sam McCandlish, Ilya Sutskever, and Wojciech Zaremba. 2021. Eval-uating Large Language Models Trained on Code. CoRR abs/2107.03374 (2021). arXiv:2107.03374 https://arxiv.org/abs/2107.03374 [4] Wentao Chen, Lizhe Zhang, Li Zhong, Letian Peng, Zilong Wang, and Jingbo Shang. 2025. Memorize or Generalize? Evaluating LLM Code Generation with Evolved Questions. arXiv:2503.02296 [cs.AI] https://arxiv.org/abs/2503.02296 [5] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam Roberts, Paul Barham, Hyung Won Chung, Charles Sutton, Sebas-tian Gehrmann, Parker Schuh, Kensen Shi, Sasha Tsvyashchenko, Joshua Maynez, Abhishek Rao, Parker Barnes, Yi Tay, Noam Shazeer, Vinodkumar Prabhakaran,

Emily Reif, Nan Du, Ben Hutchinson, Reiner Pope, James Bradbury, Jacob Austin, Michael Isard, Guy Gur-Ari, Pengcheng Yin, Toju Duke, Anselm Levskaya, Sanjay Ghemawat, Sunipa Dev, Henryk Michalewski, Xavier Garcia, Vedant Misra, Kevin Robinson, Liam Fedus, Denny Zhou, Daphne Ippolito, David Luan, Hyeontaek Lim, Barret Zoph, Alexander Spiridonov, Ryan Sepassi, David Dohan, Shivani Agrawal, Mark Omernick, Andrew M. Dai, Thanumalayan Sankaranarayana Pillai, Marie Pellat, Aitor Lewkowycz, Erica Moreira, Rewon Child, Oleksandr Polozov, Katherine Lee, Zongwei Zhou, Xuezhi Wang, Brennan Saeta, Mark Diaz, Orhan Firat, Michele Catasta, Jason Wei, Kathy Meier-Hellstern, Douglas Eck, Jeff Dean, Slav Petrov, and Noah Fiedel. 2022. PaLM: Scaling Language Modeling with Pathways. arXiv:2204.02311 [cs.CL] https://arxiv.org/abs/2204.02311 [6] Dhruv Gautam, Spandan Garg, Jinu Jang, Neel Sundaresan, and Roshanak Zilouch-ian Moghaddam. 2025. RefactorBench: Evaluating Stateful Reasoning in Language Agents Through Code. arXiv:2503.07832 [cs.AI] https://arxiv.org/abs/2503.07832 [7] Soneya Binta Hossain, Nan Jiang, Qiang Zhou, Xiaopeng Li, Wen-Hao Chiang, Yingjun Lyu, Hoan Nguyen, and Omer Tripp. 2024. A Deep Dive into Large Language Models for Automated Bug Localization and Repair. 1, FSE, Article 66 (July 2024), 23 pages. doi:10.1145/3660773 [8] Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R Narasimhan. 2024. SWE-bench: Can Language Models Resolve Real-world Github Issues?. In The Twelfth International Conference on Learning Representations. https://openreview.net/forum?id=VTF8yNQM66 [9] Yucheng Li. 2023. Estimating Contamination via Perplexity: Quantifying Mem-orisation in Language Model Evaluation. arXiv:2309.10677 [cs.CL] https: //arxiv.org/abs/2309.10677 [10] OpenAI. 2024. Introducing SWE-bench Verified. https://openai.com/index/ introducing-swe-bench-verified/. https://openai.com/index/introducing-swe-bench-verified/ Published August 13, 2024; updated February 24, 2025. [11] OpenAI. 2025. Models · OpenAI API. OpenAI. https://platform.openai.com/docs/ models API documentation page. [12] OpenAI. 2025. O3 model. OpenAI. https://platform.openai.com/docs/models/o3 Model documentation. [13] Jiayi Pan, Xingyao Wang, Graham Neubig, Navdeep Jaitly, Heng Ji, Alane Suhr, and Yizhe Zhang. 2024. Training Software Engineering Agents and Verifiers with SWE-Gym. arXiv:2412.21139 [cs.SE] https://arxiv.org/abs/2412.21139 [14] Daniel Ramos, Claudia Mamede, Kush Jain, Paulo Canelas, Catarina Gamboa, and Claire Le Goues. 2025. Are Large Language Models Memorizing Bug Benchmarks? arXiv:2411.13323 [cs.SE] https://arxiv.org/abs/2411.13323 [15] Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam Fisch, Adam R. Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, Agnieszka Kluska, Aitor Lewkowycz, Akshat Agarwal, Alethea Power, Alex Ray, Alex Warstadt, Alexander W. Kocurek, Ali Safaya, Ali Tazarv, Alice Xiang, Alicia Parrish, Allen Nie, Aman Hussain, Amanda Askell, Amanda Dsouza, Ambrose Slone, Ameet Rahane, Anantharaman S. Iyer, Anders Andreassen, Andrea Madotto, Andrea Santilli, Andreas Stuhlmüller, Andrew Dai, Andrew La, Andrew Lampinen, Andy Zou, Angela Jiang, Angelica Chen, Anh Vuong, Animesh Gupta, Anna Gottardi, Antonio Norelli, Anu Venkatesh, Arash Gholamidavoodi, Arfa Tabassum, Arul Menezes, Arun Kirubarajan, Asher Mullokandov, Ashish Sabharwal, Austin Herrick, Avia Efrat, Aykut Erdem, Ayla Karakaş, B. Ryan Roberts, Bao Sheng Loe, Barret Zoph, Bartłomiej Bojanowski, Batuhan Özyurt, Behnam Hedayatnia, Behnam Neyshabur, Benjamin Inden, Benno Stein, Berk Ekmekci, Bill Yuchen Lin, Blake Howald, Bryan Orinion, Cameron Diao, Cameron Dour, Catherine Stinson, Cedrick Argueta, César Ferri Ramírez, Chandan Singh, Charles Rathkopf, Chenlin Meng, Chitta Baral, Chiyu Wu, Chris Callison-Burch, Chris Waites, Christian Voigt, Christopher D. Man-ning, Christopher Potts, Cindy Ramirez, Clara E. Rivera, Clemencia Siro, Colin Raffel, Courtney Ashcraft, Cristina Garbacea, Damien Sileo, Dan Garrette, Dan

[Source page 11]

The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason Conference’17, July 2017, Washington, DC, USA

Hendrycks, Dan Kilman, Dan Roth, Daniel Freeman, Daniel Khashabi, Daniel Levy, Daniel Moseguí González, Danielle Perszyk, Danny Hernandez, Danqi Chen, Daphne Ippolito, Dar Gilboa, David Dohan, David Drakard, David Jur-gens, Debajyoti Datta, Deep Ganguli, Denis Emelin, Denis Kleyko, Deniz Yuret, Derek Chen, Derek Tam, Dieuwke Hupkes, Diganta Misra, Dilyar Buzan, Dim-itri Coelho Mollo, Diyi Yang, Dong-Ho Lee, Dylan Schrader, Ekaterina Shutova, Ekin Dogus Cubuk, Elad Segal, Eleanor Hagerman, Elizabeth Barnes, Elizabeth Donoway, Ellie Pavlick, Emanuele Rodola, Emma Lam, Eric Chu, Eric Tang, Erkut Erdem, Ernie Chang, Ethan A. Chi, Ethan Dyer, Ethan Jerzak, Ethan Kim, Eunice Engefu Manyasi, Evgenii Zheltonozhskii, Fanyue Xia, Fatemeh Siar, Fer-nando Martínez-Plumed, Francesca Happé, Francois Chollet, Frieda Rong, Gaurav Mishra, Genta Indra Winata, Gerard de Melo, Germán Kruszewski, Giambattista Parascandolo, Giorgio Mariani, Gloria Wang, Gonzalo Jaimovitch-López, Gregor Betz, Guy Gur-Ari, Hana Galijasevic, Hannah Kim, Hannah Rashkin, Hannaneh Hajishirzi, Harsh Mehta, Hayden Bogar, Henry Shevlin, Hinrich Schütze, Hiromu Yakura, Hongming Zhang, Hugh Mee Wong, Ian Ng, Isaac Noble, Jaap Jumelet, Jack Geissinger, Jackson Kernion, Jacob Hilton, Jaehoon Lee, Jaime Fernández Fisac, James B. Simon, James Koppel, James Zheng, James Zou, Jan Kocoń, Jana Thompson, Janelle Wingfield, Jared Kaplan, Jarema Radom, Jascha Sohl-Dickstein, Jason Phang, Jason Wei, Jason Yosinski, Jekaterina Novikova, Jelle Bosscher, Jen-nifer Marsh, Jeremy Kim, Jeroen Taal, Jesse Engel, Jesujoba Alabi, Jiacheng Xu, Jiaming Song, Jillian Tang, Joan Waweru, John Burden, John Miller, John U. Balis, Jonathan Batchelder, Jonathan Berant, Jörg Frohberg, Jos Rozen, Jose Hernandez-Orallo, Joseph Boudeman, Joseph Guerr, Joseph Jones, Joshua B. Tenenbaum, Joshua S. Rule, Joyce Chua, Kamil Kanclerz, Karen Livescu, Karl Krauth, Karthik Gopalakrishnan, Katerina Ignatyeva, Katja Markert, Kaustubh D. Dhole, Kevin Gimpel, Kevin Omondi, Kory Mathewson, Kristen Chiafullo, Ksenia Shkaruta, Ku-mar Shridhar, Kyle McDonell, Kyle Richardson, Laria Reynolds, Leo Gao, Li Zhang, Liam Dugan, Lianhui Qin, Lidia Contreras-Ochando, Louis-Philippe Morency, Luca Moschella, Lucas Lam, Lucy Noble, Ludwig Schmidt, Luheng He, Luis Oliv-eros Colón, Luke Metz, Lütfi Kerem Şenel, Maarten Bosma, Maarten Sap, Maartje ter Hoeve, Maheen Farooqi, Manaal Faruqui, Mantas Mazeika, Marco Baturan, Marco Marelli, Marco Maru, Maria Jose Ramírez Quintana, Marie Tolkiehn, Mario Giulianelli, Martha Lewis, Martin Potthast, Matthew L. Leavitt, Matthias Hagen, Mátyás Schubert, Medina Orduna Baitemirova, Melody Arnaud, Melvin McElrath, Michael A. Yee, Michael Cohen, Michael Gu, Michael Ivanitskiy, Michael Starritt, Michael Strube, Michal Swedrowski, Michele Bevilacqua, Michihiro Yasunaga, Mihir Kale, Mike Cain, Mimee Xu, Mirac Suzgun, Mitch Walker, Mo Tiwari, Mohit Bansal, Moin Aminnaseri, Mor Geva, Mozhdeh Gheini, Mukund Varma T, Nanyun Peng, Nathan A. Chi, Nayeon Lee, Neta Gur-Ari Krakover, Nicholas Cameron, Nicholas Roberts, Nick Doiron, Nicole Martinez, Nikita Nangia, Niklas Deckers, Niklas Muennighoff, Nitish Shirish Keskar, Niveditha S. Iyer, Noah Constant, Noah Fiedel, Nuan Wen, Oliver Zhang, Omar Agha, Omar Elbaghdadi, Omer Levy, Owain Evans, Pablo Antonio Moreno Casares, Parth Doshi, Pascale Fung, Paul Pu Liang, Paul Vicol, Pegah Alipoormolabashi, Peiyuan Liao, Percy Liang, Peter Chang, Peter Eckersley, Phu Mon Htut, Pinyu Hwang, Piotr Miłkowski, Piyush Patil, Pouya Pezeshkpour, Priti Oli, Qiaozhu Mei, Qing Lyu, Qinlang Chen, Rabin Banjade, Rachel Etta Rudolph, Raefer Gabriel, Rahel Habacker, Ramon Risco, Raphaël Millière, Rhythm Garg, Richard Barnes, Rif A. Saurous, Riku Arakawa, Robbe Raymaekers, Robert Frank, Rohan Sikand, Roman Novak, Roman Sitelew, Ronan LeBras, Rosanne Liu, Rowan Jacobs, Rui Zhang, Ruslan Salakhutdinov, Ryan Chi, Ryan Lee, Ryan Stovall, Ryan Teehan, Rylan Yang, Sahib Singh, Saif M. Mohammad, Sajant Anand, Sam Dillavou, Sam Shleifer, Sam Wiseman, Samuel Gruetter, Samuel R. Bowman, Samuel S. Schoenholz, Sanghyun Han, Sanjeev Kwatra, Sarah A. Rous, Sarik Ghazarian, Sayan Ghosh, Sean Casey, Sebastian Bischoff, Sebastian Gehrmann, Sebastian Schuster, Sepideh Sadeghi, Shadi Ham-dan, Sharon Zhou, Shashank Srivastava, Sherry Shi, Shikhar Singh, Shima Asaadi, Shixiang Shane Gu, Shubh Pachchigar, Shubham Toshniwal, Shyam Upadhyay, Shyamolima, Debnath, Siamak Shakeri, Simon Thormeyer, Simone Melzi, Siva Reddy, Sneha Priscilla Makini, Soo-Hwan Lee, Spencer Torene, Sriharsha Hatwar, Stanislas Dehaene, Stefan Divic, Stefano Ermon, Stella Biderman, Stephanie Lin, Stephen Prasad, Steven T. Piantadosi, Stuart M. Shieber, Summer Misherghi, Svet-lana Kiritchenko, Swaroop Mishra, Tal Linzen, Tal Schuster, Tao Li, Tao Yu, Tariq Ali, Tatsu Hashimoto, Te-Lin Wu, Théo Desbordes, Theodore Rothschild, Thomas Phan, Tianle Wang, Tiberius Nkinyili, Timo Schick, Timofei Kornev, Titus Tun-duny, Tobias Gerstenberg, Trenton Chang, Trishala Neeraj, Tushar Khot, Tyler Shultz, Uri Shaham, Vedant Misra, Vera Demberg, Victoria Nyamai, Vikas Raunak, Vinay Ramasesh, Vinay Uday Prabhu, Vishakh Padmakumar, Vivek Srikumar, William Fedus, William Saunders, William Zhang, Wout Vossen, Xiang Ren, Xiaoyu Tong, Xinran Zhao, Xinyi Wu, Xudong Shen, Yadollah Yaghoobzadeh, Yair Lakretz, Yangqiu Song, Yasaman Bahri, Yejin Choi, Yichi Yang, Yiding Hao, Yifu Chen, Yonatan Belinkov, Yu Hou, Yufang Hou, Yuntao Bai, Zachary Seid, Zhuoye Zhao, Zijian Wang, Zijie J. Wang, Zirui Wang, and Ziyi Wu. 2023. Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models. arXiv:2206.04615 [cs.CL] https://arxiv.org/abs/2206.04615 [16] Florian Tambon, Amin Nikanjam, Cyrine Zid, Foutse Khomh, and Giuliano Antoniol. 2025. TaskEval: Assessing Difficulty of Code Generation Tasks for Large Language Models. arXiv:2407.21227 [cs.SE] https://arxiv.org/abs/2407.21227

[17] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, Aurelien Rodriguez, Armand Joulin, Edouard Grave, and Guil-laume Lample. 2023. LLaMA: Open and Efficient Foundation Language Models. arXiv:2302.13971 [cs.CL] https://arxiv.org/abs/2302.13971 [18] Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. 2024. OpenDevin: An Open Platform for AI Software Developers as Generalist Agents. arXiv:2407.16741 [cs.SE] https://arxiv.org/abs/2407.16741 [19] Chunqiu Steven Xia, Yinlin Deng, and Lingming Zhang. 2024. Top Leaderboard Ranking = Top Coding Proficiency, Always? EvoEval: Evolving Coding Bench-marks via LLM. arXiv preprint (2024). [20] John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-Computer In-terfaces Enable Automated Software Engineering. arXiv:2405.15793 [cs.SE] [21] Kun Zhou, Yutao Zhu, Zhipeng Chen, Wentong Chen, Wayne Xin Zhao, Xu Chen, Yankai Lin, Ji-Rong Wen, and Jiawei Han. 2023. Don’t Make Your LLM an Evaluation Benchmark Cheater. arXiv:2311.01964 [cs.CL] https://arxiv.org/abs/ 2311.01964 [22] Terry Yue Zhuo, Minh Chien Vu, Jenny Chim, Han Hu, Wenhao Yu, Ratnadira Widyasari, Imam Nur Bani Yusuf, Haolan Zhan, Junda He, Indraneil Paul, et al. 2024. BigCodeBench: Benchmarking Code Generation with Diverse Function Calls and Complex Instructions. arXiv preprint arXiv:2406.15877 (2024).
