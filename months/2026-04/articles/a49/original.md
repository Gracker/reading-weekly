[Source page 1]

# TECHNICAL REPORT


## Mobile-MMLU: A Mobile Intelligence Language Understanding Benchmark

Sondos Mahmoud Bsharat∗,a, Mukul Ranjan∗,a, Aidar Myrzakhan∗,a, Jiacheng Liua, Bowei Guoa, Shengkun Tanga, Zhuang Liub, Yuanzhi Lic, and Zhiqiang Shen†a

aVILA Lab, MBZUAI bPrinceton University cApple

* These authors contributed equally. † Corresponding author and project lead.

E-Mail: zhiqiang.shen@mbzuai.ac.ae

arXiv:2503.20786v1  [cs.CL]  26 Mar 2025


## Abstract

Keywords: Mobile Intelligence; Large Language Models; Order-invariant Benchmarking; On-Device AI;


## 1. Introduction

Rapid advancements in large language models (LLMs) have increased interest in deploying them on mobile devices for on-device AI applications. Mobile users interact differently with LLMs compared to desktop users, creating unique expectations and data biases. Current benchmark datasets primarily target at server and desktop environments, and there is a notable lack of extensive datasets specifically designed for mobile contexts. Additionally, mobile devices face strict limitations in storage and computing resources, constraining model size and capabilities, thus requiring optimized efficiency and prioritized knowledge. To address these challenges, we introduce Mobile-MMLU, a large-scale benchmark dataset tailored for mobile intelligence. It consists of 16,186 questions across 80 mobile-related fields, designed to evaluate LLM performance in realistic mobile scenarios. A challenging subset, Mobile-MMLU-Pro, provides advanced evaluation similar in size to MMLU-Pro but significantly more difficult than our standard full set. Both benchmarks use multiplechoice, order-invariant questions focused on practical mobile interactions, such as recipe suggestions, travel planning, and essential daily tasks. The dataset emphasizes critical mobile-specific metrics like inference latency, energy consumption, memory usage, and response quality, offering comprehensive insights into model performance under mobile constraints. Moreover, it prioritizes privacy and adaptability, assessing models’ ability to perform on-device processing, maintain user privacy, and adapt to personalized usage patterns. Mobile-MMLU family offers a standardized framework for developing and comparing mobile-optimized LLMs, enabling advancements in productivity and decisionmaking within mobile computing environments. Our code and data are available at: https://github.com/VILA-Lab/Mobile-MMLU.

Over the past decade, the rapid adoption of mobile devices has transformed how people consume information and interact with technology. As mobile hardware becomes increasingly powerful and ubiquitous, there is growing demand for ondevice artificial intelligence solutions capable of supporting real-time language understanding. From virtual assistants to language translation apps, mobile language intelligence is reshaping communication, learning, and productivity at unprecedented scales. Despite these advancements, there remains a pressing need for benchmarks that can rigorously evaluate language understanding

Technical Report | March 27, 2025 | 1–34


[Source page 2]

Total Topics Across Benchmarks

Mobile-MMLU-Pro Mobile-MMLU MMLU MMLU-Pro

80 80

80

60

57

Value

40

20

14

0

(a) Number of topics across benchmark

Total Questions Across Benchmarks

Mobile-MMLU MMLU MMLU-Pro Mobile-MMLU-Pro

17500

16186 15573

15000

12102

12500

10000

9497

Value

7500

5000

2500

0

(b) Number of questions across benchmark


![Figure 1](articles/a49/images/a49-001.png)

Figure 1. Statistical comparison across benchmarks. Our Mobile-MMLU and Mobile-MMLU- Pro both maintain comprehensive coverage with 80 topics each, significantly more than MMLU (57 topics) and MMLU-Pro (14 topics). In terms of question volume, Mobile-MMLU leads with 16,186 questions, followed by MMLU (15,573), MMLU-Pro (12,102), and Mobile- MMLU-Pro (9,497). Our full version contains the largest number of questions, designed for the mobile-centric evaluation of mobile-level LLMs. Oue Pro version has fewer but more challenging questions, making it ideal for quick testing of strong models.

models specifically designed for mobile environments. Tech companies like Apple recently introduces initiatives of Apple Intelligence [GWW+24]. However, their used evaluation datasets or benchmarks remain focused on desktop and server-side use cases, creating a gap in the ability to assess and optimize LLMs for on-device applications. Generally, these existing large-scale desktop or cloud-based systems-level language understanding benchmarks usually fail to capture the unique constraints and performance targets required for mobile devices. Concerns like limited memory, strict power budgets, and real-time inference demands mean that a model’s performance in the cloud may not translate well to the phone in your pocket. Furthermore, mobile devices exhibit diverse operating conditions, varying hardware capabilities, network connectivity, and sensor inputs, which complicate attempts to directly apply traditional benchmarks. To address these challenges, we introduce Mobile-MMLU, a comprehensive benchmark designed to evaluate LLM performance in mobile-specific contexts. Mobile-MMLU spans 80 diverse mobile-related domains, containing over 16,000 questions carefully curated to reflect real-world mobile usage patterns. By focusing on tasks that align with typical mobile interactions, Mobile-MMLU ensures that models are tested in scenarios that matter most to mobile users. Moreover, our benchmark provides a standardized framework to measure mobile-specific and order-invariant1 performance metrics, enabling developers to optimize LLMs for the unique constraints of mobile computing.

1Our order-invariance is demonstrated through two key aspects: 1) The lengths of correct and incorrect options are maintained consistently, with the incorrect options sometimes being longer than the correct ones to prevent bias and favor in selection by the small-scale LLMs; and 2) The results remain consistent with accuracy obtained from a random-order arrangement scheme.

Technical Report | March 27, 2025 | 2


[Source page 3]

Furthermore, currently testing results often vary across multiple evaluations of the same LLM or among different strong LLMs. To address these inconsistencies and increase benchmark difficulty, we propose creating a modelconsistent version of Mobile-MMLU-Pro derived from a carefully filtered subset of Mobile-MMLU (the full set). This scheme reduces test samples, lowers computational demands, and excludes questions that yield inconsistent predictions across various LLMs. Consequently, this strategy enhances test difficulty and ensures better reliability and consistency of the evaluation process. A key aspect of Mobile-MMLU and Mobile-MMLU-Pro is its focus on privacy and personalization. Mobile devices often handle sensitive user data, making on-device processing a critical requirement for preserving user privacy. Our benchmark evaluates models’ ability to operate efficiently on-device while adapting to various user behaviors and preferences. This specialized property ensures that the evaluated models are not only technically efficient but also capable of providing meaningful and secure interactions for mobile users. Mobile-MMLU/-Pro represents a significant step forward in the development and evaluation of mobile-optimized LLMs. By providing a robust and comprehensive framework, it empowers researchers and developers to address the unique challenges of mobile platforms. In sum, Mobile-MMLU and Mobile- MMLU-Pro set out to bridge the gap between state-of-the-art language models and the demands of mobile ecosystems. By providing a standardized, realistic, and rigorous testing suite, our benchmark enables the community to build, evaluate, and refine mobile-centric natural language understanding models. We envision that Mobile-MMLU and Mobile-MMLU-Pro will serve as a valuable stepping stone for researchers looking to optimize the performance, efficiency, and reliability of language understanding technologies on the ever-growing landscape of mobile platforms.


## 2. Related Work

The evaluation and deployment of Large Language Models (LLMs) on mobile and edge devices has emerged as a critical research direction, driven by demands for enhanced privacy, reduced latency, and personalized user experience [PZJY20, WAM+24, Bue24, XLC+24, ZZY+24]. However, few benchmarks have been specifically developed for mobile scenarios and mobile LLMs. MMLU [HBB+20] serves as the foundational evaluation benchmark for most of the LLM, assessing their capabilities across different domains including STEM, humanities, social sciences. MMLU-Pro [WMZ+24], extending this framework by incorporated reasoning-focused questions and expanding the choice set from four to ten options. Benchmarks including HELM [LBL+22], GLUE [Wan18], SuperGLUE [WPN+19], BigBench [SRR+22], HellaSwag [ZHB+19], GPQA [RHS+23], and ARC [CCE+18] have further contributed

Technical Report | March 27, 2025 | 3


[Source page 4]


![Figure 2](articles/a49/images/a49-011.png)

Figure 2. Illustration of topic hierarchy of Mobile-MMLU. Our benchmark consists of topics and questions related to daily life use cases like Travel-Planning, First-Aid, Parenting, etc.

to evaluating LLMs’ generalization and reasoning capabilities. Platforms such as OpenCompass [Con23], Chatbot Arena [CZS+24], and Open-LLM- Leaderboard [MBS24] have standardized evaluation methodologies and enabled transparent model comparisons. However, these benchmarks are primarily designed for evaluating general understanding of language models in desktop environments, overlooking the unique constraints and use cases specific to mobile platforms. On the other hand, most of the mobile-device specific benchmarks primarily focus on technical performance metrics, overlooking the distinct nature of mobile interactions [WZW+24, MYT+24, LLZ+24]. HammerBench [WZW+24] focuses on evaluating function-calling capabilities in real-world mobile scenarios, particularly analyzing how LLMs handle imperfect instructions and context shifts in human-LLM interactions. MobileAIBench [MYT+24] provides a comprehensive framework for assessing both LLMs and LMMs across different model sizes and quantization levels, with particular

Technical Report | March 27, 2025 | 4


[Source page 5]

attention to trust, safety, and hardware resource utilization on mobile devices. PalmBench [LLZ+24] specifically targets the evaluation of compressed models on mobile platforms, examining the critical balance between generative performance, latency, and resource efficiency. While these benchmarks have made significant progress in evaluating specific aspects of mobile LLM deployment, there remains a need for a unified benchmark that comprehensively assesses both the technical performance and real-world utility of LLMs in mobile-specific scenarios. Recent studies on mobile information needs [KSX23, Guy16, TALMG24] have shown that mobile users exhibit distinct interaction patterns and requirements compared to desktop users. Our work, Mobile-MMLU family, addresses this gap by providing a holistic evaluation framework that considers both the unique constraints of mobile platforms and the distinct patterns of mobile user interactions by incorporating different aspects of daily life scenarios in our benchmark.


## 3. Mobile-MMLU Benchmark


## 3.1. Overview

Our Mobile-MMLU benchmark series is designed to evaluate language models in mobile-specific contexts with two specialized versions: full Mobile-MMLU (16,186 questions) and Mobile-MMLU-Pro (9,497 questions). Covering 80 practical domains such as First Aid and Travel Planning, as illustrated in Figure 2, these datasets prioritize real-world mobile applications for mobilelevel LLMs over traditional academic subjects. Our dataset construction pipeline follows four key stages:

Some observed issues and precautions in our data construction:

Technical Report | March 27, 2025 | 5

• Field selection. We aim to identify mobile-relevant domains using sources like WikiHow, Stack Exchange, Reddit, other forums, and LLM suggestions.

• Question / Choice generation. We create scenario-based MCQs using GPT-4O [HLG+24], O1-preview [JKL+24], and human verification.

• Similarity filtering. We apply MPNet embeddings [STQ+20] to remove duplicates (cosine similarity < 0.98).

• Human-AI collaborative verification. We further refine through iterative annotation and multi-model consensus validation to remove low-quality or easy question samples.

• LLM selection order bias. To verify whether LLMs have a tendency to prefer certain answer positions, we test model performance by placing the ground truth (GT) answer in different ranking positions.


[Source page 6]

Step 1


## Fields Selections

Step 2

Step 3

Question Generation

and Refinement

Manual Verification (10% Random

Questions Generation

Samples)

Incorrect Options

Manual Verification (10% Random

Generation

Prompt Refining

Ground Truth

Samples)

Generation

Questions relevant to the selected


## No


## Yes

fields


## Total Questions

Filtered Questions

Questions with

Update the ground truth

Single-correct Ground Truth

Generation of Ground Truth and Options

by voting

Update the ground truth

Questions with

Multi-correct Ground Truth

Choices are longer than or

by voting

equal to the ground truth

Remove questions

where all three


## Yes No

models have different answers

GPT-4o

Evaluate three

large-scale

Claude-3.5

models

Total MCQ

Gemini-2.0

Questions

Manual Verification (10% Random

Identifying

Question Duplication

Single and Multi-Correct

Processing

Samples)

MCQs

Question Filtering and Refinement of Single


## Mobile- MMLU

and Multi-Choice Ground Truth

Step 4


![Figure 3](articles/a49/images/a49-012.png)

Figure 3. Data construction pipeline for Mobile-MMLU, where the left subfigure (Step 2) illustrates handling ground truth and multiple-choice questions (MCQs), and the right subfigure (Step 4) demonstrates handling multi-correct situations. The whole process includes field selection, question structuring, and iterative verification for mobile-relevant questions.

• LLM bias toward option length. We observe that LLMs (especially mobile-level LLMs) tend to select the longest option more frequently. To mitigate this, we adjust the length of incorrect options to be similar to or longer than the GT answer. This ensures that the model is selecting based on knowledge rather than guessing based on option length.


## 3.2. Benchmark Construction Pipeline

Field Selection: As shown in Figure 3, our benchmark construction begins with a comprehensive search from scratch to identify domains relevant to everyday activities, work, shopping, gaming, travel, and other practical scenarios. The objective is to ensure that the chosen fields are relevant to real-world user needs on mobile devices and align with the types of questions and searches people typically make on their phones. To achieve this, we gather fields from multiple sources, including Wikipedia and various websites. Additionally, to ensure comprehensive coverage, we utilize LLMs to generate suggestions for additional fields. By combining these diverse fields, we ensure that the selected fields are comprehensive, inclusive, and reflective of practical user scenarios. Question Generation: Users in real life encounter a wide range of situations, from simple, direct queries to complex, multi-step problem-solving scenarios. To reflect this diversity, we design our dataset with two difficulty levels of questions. For each selected field, the initial questions are generated using GPT-4o and o1-preview. The first level is the ordinary questions that involve straightforward scenarios, such as “How can I check who viewed my LinkedIn

Technical Report | March 27, 2025 | 6


[Source page 7]

profile?” or “How can I remove oil stains from my driveway?”; and the second level is the complex, scenario-based questions that require multistep reasoning, decision-making, and the ability to evaluate multiple factors before arriving at a conclusion. This comprises 6,020 questions out of the total. For instance, “I scheduled a series of posts on Facebook and Instagram using a third-party app, but some posts didn’t publish. Considering potential issues like API limitations, platform policies, and app permissions, what might be causing this, and how can I fix it?” or “My car’s check engine light just turned on, but I need to make a long drive tomorrow. How can I determine if it’s safe to drive or if I need immediate repairs?” These two levels of questions are generated in separate batches, each following the methodology described in Step 2 of Figure 3. We apply two types of prompt formulations for the practical implementation. Generation of Ground Truth and Options: The next step is to generate the correct (ground truth) answer for each question, followed by generating incorrect options. To avoid LLM bias toward option length, these incorrect options are designed to be either the same length as the correct answer or slightly longer, with differences only in specific keywords. This principle was adopted after human verification revealed that evaluated models tend to prefer longer answers. To mitigate this bias, incorrect options are designed to be equal to or longer than the correct answers while maintaining similar wording and structure. This approach not only addresses length bias but also increases the difficulty of our benchmark. Similarity filtering: Once the questions with their options are constructed, a cosine similarity metric is applied across all questions to detect and remove duplicates or questions with significant overlap. This step ensures that the dataset consists of unique, non-repetitive questions. To compute cosine similarity, we use vector representations generated by the “all-mpnet-base-v2” model [STQ+20] from Sentence-Transformer [RG19]. This model encodes each question into a dense vector of size 768, where each dimension captures semantic and contextual information about the question. The cosine similarity between two questions is then calculated as:

Cosine Similarity = 𝑄1 · 𝑄2 ∥𝑄1∥· ∥𝑄2∥= Í𝑛 𝑘=1 𝑄1,𝑘𝑄2,𝑘 √︃Í𝑛 𝑘=1 𝑄2 1,𝑘· √︃Í𝑛 𝑘=1 𝑄2 2,𝑘

where 𝑄1 and 𝑄2 represent the vectorized forms of the two questions, and 𝑛= 768 corresponds to the embedding dimension.

Technical Report | March 27, 2025 | 7

(1)


## 3.3. Human Annotation and Refinement

Refinement During the Generation Process: The human annotation process starts during question generation to ensure quality and relevance. It consists of two key phases:


[Source page 8]

Phi-3.5-mini-instruct

GPT-4o

Data with

Qwen2.5-3B-Instruct

Claude

Model Consistency

Llama-3.2-3B-Instruct

Gemini

Gemma-2-2b-it

Evaluate the first

Evaluate large-

small group of

scale models

models

Simple questions are

Mobile-MMLU Remove questions with inconsistent predictions

removed for pro version


![Figure 4](articles/a49/images/a49-013.png)

Figure 4. Data creation pipeline for Mobile-MMLU-Pro.

Gemma-2-9b-it

Llama-3.1-8B-Instruct

Filtered

Filtered

Hard & Multi-Model

Qwen2.5-7B-Instruct

data 1

data 2

Consistent Version

Evaluate the second

small group of

models

Simple questions are

Mobile-MMLU-Pro

removed for pro version

• Phase 1: Verification of question relevance. Human reviewers assess whether the generated questions are relevant to the corresponding field and applicable to mobile use cases. If a selected sample contains questions that are irrelevant or misaligned with mobile use case scenarios, the batch is regenerated through prompt refinement.

• Phase 2: Validation of incorrect options. Reviewers verify that the incorrect options are indeed incorrect and ensure that they are either longer than or equal in length to the ground truth answers.

The above process is repeated for each generated batch. Refinement of Single and Multi-Correct Ground Truth: We observe that some questions have multiple correct answers due to the nature of the options generated in Phase 2. To address this, as illustrated in Figure 3 (Step 4.2), we analyze responses from three large-scale models, GPT-4o, Claude-3.5, and Gemini-2.0. If all three models provide different answers (i.e., all three models’ predictions are inconsistent and no two models select the same option), we remove these questions, as this suggested that multiple options are likely correct, or no absolutely correct choice here. For the remaining questions, we update the ground truth using a voting process, where the updated ground truth corresponds to the answer agreed upon by at least two out of three models. As a result, 5.8% of the updated questions now have more than one correct choice as the ground truth2. For the rest, if the voting process confirms the initial answer, the ground truth remains unchanged. Otherwise, the most agreed-upon answer is selected as the new ground truth.


## 4. Mobile-MMLU-Pro: A Multi-model Consistency and More

Challenging Version

2This means our benchmark contains 5.8% questions with multi-choice as ground-truth.

Technical Report | March 27, 2025 | 8

Currently, most existing multiple-choice question benchmarks share a common issue: they produce inconsistent performance results when evaluated repeatedly


[Source page 9]

First Aid

Question:

Someone is bleeding profusely from their leg after an accident; I applied pressure but it's not stopping; should I use a tourniquet, and how?

Options:

A. Yes, in cases of excessive bleeding that does not cease with direct pressure, employing a tourniquet could be an option to manage the bleeding risk. To use a tourniquet, position it below the bleeding site, ideally 2-3 inches below the wound but avoiding placement on joints like the shoulder or wrist. Ensure it is tightened until bleeding is significantly reduced and it is secured properly. Document the exact time of application as this timing is important for healthcare workers to understand how long it has been used. A tourniquet is meant for use in dire, life-endangering situations, and it is imperative to get professional medical aid as soon as achievable.

B. Yes, when facing severe blood loss that cannot be controlled with direct pressure, using a tourniquet might be an effective method to slow down the bleeding. To deploy a tourniquet, place it below the site of the bleeding injury, ideally 2-3 inches away from the wound but not over a joint such as an ankle or wrist. Tighten the device so the bleeding slows significantly and make sure it is fastened securely. It is crucial to record the time the tourniquet was applied, as medical personnel need to be aware of the duration it has been applied. Only use a tourniquet in critical emergencies, and ensure to seek professional medical assistance without delay.

C. Yes, in situations where there is major bleeding that does not stop despite applying direct pressure, applying a tourniquet might be considered a method to attempt controlling the bleeding. To use a tourniquet, place it directly on the site of the bleeding, ideally wrapping it tightly around the wound itself. Avoid placing it on joints such as the knee or elbow, and secure it firmly. Remember to note the exact time when the tourniquet was applied, as medical staff will need this information to assess the duration it has been in place. A tourniquet should only be employed in critical, lifethreatening situations, and it is crucial to contact medical professionals immediately for further assistance.

D. Yes, in situations where there is severe bleeding that does not stop with direct pressure, applying a tourniquet can be an effective method to control the bleeding. To use a tourniquet, place it above the site of the bleeding, ideally 2-3 inches above the wound but not on a joint like the knee or elbow. Tighten it until the bleeding stops and secure it in place. Note the time the tourniquet was applied, as it is important for medical personnel to know how long it has been in place. A tourniquet should only be used in life-threatening situations, and professional medical help should be sought as soon as possible.


![Figure 5](articles/a49/images/a49-014.png)

Figure 5. Example question from the First Aid field in Mobile-MMLU dataset.

across various runs or different strong LLMs. To mitigate this variance, we design our dataset specifically for mobile scenarios and models, aiming for consistent results on server-side models as well, minimizing variance. Moreover, we seek to increase the difficulty level and reduce testing overhead by decreasing the number of samples. To achieve these goals, we implement two steps: (1) filtering out questions consistently answered correctly by two groups of mobile-level LLMs, and (2) removing questions where predictions differ among the strongest LLMs, including GPT-4o, Claude-3.5, and Gemini-2.0. The resulting Mobile-MMLU-Pro retains the comprehensive coverage of the original dataset while being more suitable for resource-constrained environments. Table 1 provides a detailed comparison between Mobile-MMLU and Mobile-MMLU-Pro, highlighting key differences in size and difficulty. Specifically, Mobile-MMLU-Pro is a subset of Mobile-MMLU, which is created by evaluating Mobile-MMLU on two groups of models: a small-scalemodel ensemble (Qwen-3B, LLaMA-3.2 3B, Gemma-2 2B, and Phi-3.5) and a moderate-scale-model ensemble (Qwen-7B, LLaMA-8B, and Gemma-9B) (dual-model evaluation approach). Drawing inspiration from recent work in rejection sampling for language models [App24, YYL+23, YYZ+24], we develop a two-phase evaluation framework for Mobile-MMLU-Pro that combines model-based filtering with selective rejection sampling. A consistency

Technical Report | March 27, 2025 | 9


[Source page 10]

Social Media

How do I share a post on Instagram's 'Close Friends' list? Question:

Options:

A. To share a post on Instagram's 'Close Friends' list, you should create a post and choose the 'Close Friends' option after you have posted it to your story.

B. To share a post on Instagram's 'Close Friends' list, you need to create a story and select the 'Close Friends' option before posting.

C. To share a post on Instagram's 'Close Friends' list, you need to create a story and then select the 'Friends Only' option before you proceed with posting it.

D. To share a post with Instagram's 'Close Friends' list, you must first create a story and then choose the 'Favorites' option prior to posting the story.


![Figure 6](articles/a49/images/a49-015.png)

Figure 6. Example question from the Social Media field in Mobile-MMLU dataset.

constrain is further applied by removing questions where predictions differ among the strongest models of GPT-4o, Claude-3.5, and Gemini-2.0. Our approach differs from previous rejection sampling methods in several key aspects. While Yuan et al. [YYL+23] focus on using rejection sampling to identify correct reasoning paths for mathematical problems, and Apple [App24] employs a teacher committee (iTeC) for iterative refinement, our methodology specifically targets the identification of discriminative questions that can effectively differentiate model capabilities. This is achieved through a carefully orchestrated combination of multiple model-based evaluation and selective rejection sampling. The resulting Mobile-MMLU-Pro benchmark demonstrates strong discriminative power and consistency across different model scales while maintaining focus on practical, mobile-relevant scenarios.

Aspect Mobile-MMLU Mobile-MMLU-Pro

Data Quality High Quality High Quality (General mobile-centric dataset) (Refined dataset)

Difficulty Easier for most models More difficult for all models (Appropriate for general use) (Targets challenging queries)

Size Larger in size Smaller in size (16,186) (9,497)


![Table 1](articles/a49/images/a49-019.png)

Table 1. Comparison of Mobile-MMLU and Mobile-MMLU-Pro datasets.


## 5. Data Statistics and Distribution Analysis

Question Types Broad range of question types Focus on harder, more complex questions (General mobile knowledge) (Advanced difficulty)

Scenario Used Suitable for general use Ideal for users seeking small, challenging datasets (Wide applicability) (Consistent model performance)

Our analysis shows a significant gap in the existing general purpose benchmarks for evaluating mobile-specific LLM capabilities. While benchmarks like MMLU [HBB+20] and MMLU-Pro [WMZ+24] are good for assessing broad knowledge and general abilities, they include numerous topics rarely

Technical Report | March 27, 2025 | 10


[Source page 11]

cooking and recipes

Question:

I accidentally added baking powder instead of baking soda to my cookie dough; how will this affect the cookies, and can I adjust the dough to fix it?

Options: A. Using baking powder instead of baking soda in your cookie dough will result in a different texture and possibly flavor. Baking powder contains both an acid and a base, so it won't react with the dough in the same way as baking soda, which requires an acidic ingredient to activate. This means your cookies might be less spread out and puffier, with a lighter texture. They also might have a slightly tangier taste due to the acid in baking powder. To adjust the dough, you can try adding a small amount of cream of tartar or lemon juice to activate any remaining baking soda if present, or you can simply proceed with the dough as is, keeping in mind the texture and flavor changes.

B. Using baking powder instead of baking soda in your cookie dough will result in a different texture and possibly flavor. Baking powder contains both a base and a stabilizer, so it won't react with the dough in the same way as baking soda, which requires a specific acidic compound to activate. This substitution means your cookies might be more spread out and softer, with a moister texture. They also might have a slightly saltier taste due to the stabilizer in baking powder. To adjust the dough, you can try adding a small amount of yogurt or molasses to complement any changes in taste, or you can proceed with the dough as is, keeping in mind the textural and flavor modifications.

C. Using baking powder instead of baking soda in your cookie dough will result in a different texture and possibly flavor. Baking powder contains both a neutralizer and a base, so it won't react with the dough in the same way as baking soda, which requires a particular acidic reactant to activate. This means your cookies might be less fluffy and crispier, with a denser texture. They also might have a slightly bitter taste due to the neutralizer in baking powder. To adjust the dough, you can try adding a small amount of apple cider vinegar or honey to mask any undesired flavors, or you can simply go ahead with the dough as is, keeping in mind the texture and flavor shifts.

D. Using baking powder instead of baking soda in your cookie dough will result in a different texture and possibly flavor. Baking powder contains both a neutralizer and a base, so it won't react with the dough in the same way as baking soda, which requires a particular acidic reactant to activate. This means your cookies might be less fluffy and crispier, with a denser texture. They also might have a slightly bitter taste due to the neutralizer in baking powder. To adjust the dough, you can try adding a small amount of apple cider vinegar or honey to mask any undesired flavors, or you can simply go ahead with the dough as is, keeping in mind the texture and flavor shifts.


![Figure 7](articles/a49/images/a49-016.png)

Figure 7. Example question from the Cooking and Recipes field in Mobile-MMLU dataset.

encountered in mobile contexts, such as advanced theoretical concepts or extensive coding tasks. They underrepresent everyday mobile scenarios like quick recipe lookups, travel recommendations, or context-aware assistance. This misalignment between benchmark content and actual mobile use cases can lead to suboptimal model selection and evaluation for mobile deployments. Figure 8, demonstrates the topic distribution across Mobile-MMLU, MMLU, and MMLU-Pro benchmarks. We use “all-mpnet-base-v2” [STQ+20] model from Sentence-Transformer [RG19] to get get the sentence embedding for each of the questions from all three benchmark. We represent the topic using the average of all the question embedding in that topic and then use PCA [MR93] to get two dimensional representation of the topics. From the scatter plot, we can observe that Mobile-MMLU topics occupy a distinct semantic space compared to the topics of MMLU and MMLU-Pro benchmark. This clear separation in the topic distribution highlights Mobile-MMLU’s unique focus on practical, mobile-relevant scenarios, complementing existing benchmarks rather than overlapping with them. The distinct clustering pattern validates Mobile-MMLU’s contribution as a specialized benchmark tailored for evaluating mobile-oriented language models. In order to further validate our hypothesis, we use GPT-4o [AAA+23] as a judge [ZCS+23] to evaluate the Mobile Relevance Score (MRScore) of different

Technical Report | March 27, 2025 | 11


[Source page 12]

Topic Semantic Space Distribution

0.3

0.2

Secondary Topic Variation

0.1

0.0

−0.1

−0.2

−0.3

−0.4 −0.3 −0.2 −0.1 0.0 0.1 0.2 0.3 0.4 Primary Topic Variation


![Figure 8](articles/a49/images/a49-017.png)

Figure 8. Topic distribution across Mobile-MMLU, MMLU, and MMLU-Pro benchmarks.

This process can be decomposed implicitly through round(𝜆1 · 𝑃(𝑞) + 𝜆2 · 𝑀(𝑞) + 𝜆3 · 𝑈(𝑞)) ∈[1, 10], where 𝑃(𝑞), 𝑀(𝑞), and 𝑈(𝑞) represent practical value, mobile-friendliness, and usage pattern scores respectively, with 𝜆1, 𝜆2, 𝜆3 as implicit weights. For a topic 𝑇containing 𝑛questions, the aggregate score can be formulated as:

TopicMRScore(𝑇) = 1

Mobile-MMLU MMLU-Pro MMLU

questions in our benchmark. We then aggregate these mobile relevance scores of the questions at the topic level. Given a system prompt 𝑆defining mobile expertise and evaluation guidelines, and a user prompt 𝐶specifying evaluation criteria (practical value, mobile-friendliness, usage patterns), we define the MRScore for a question 𝑞as:

MRScore(𝑞) = 𝑓LLM(𝑞|𝑆, 𝐶) (2)

∑︁

𝑞∈𝑇 MRScore(𝑞) (3)

𝑛

where each MRScore(𝑞) is conditioned on the same system and user prompts. Figures 9a and 9b show the distribution of MRScores across different benchmarks. The analysis reveals that questions in Mobile-MMLU consistently achieve higher MRScores compared to both MMLU and MMLU-Pro. The distributions show clear separation, with Mobile-MMLU questions predominantly scoring between 5 to 9, while traditional benchmarks cluster around 2 to 4. This quantitative validation confirms that our benchmark effectively captures mobile-specific use cases and scenarios. Our Mobile-MMLU consists of 80 topics, 16,186 questions, curated with the process discussed in the previous sections to evaluate small language models

Technical Report | March 27, 2025 | 12


[Source page 13]

Mobile Relevance Score KDE [Mobile-MMLU vs MMLU]

0.8

Dataset Mobile-MMLU MMLU

0.6

Density

0.4

0.2

0.0

1 2 3 4 5 6 7 8 9 10 Mobile Relevance Score

(a) Mobile-MMLU vs MMLU


![Figure 9](articles/a49/images/a49-018.png)

Figure 9. Distribution of MRScore comparing Mobile-MMLU against general benchmarks.

Mobile Relevance Score KDE [Mobile-MMLU vs MMLU-Pro]

Dataset Mobile-MMLU MMLU-Pro

0.6

Density

0.4

0.2

0.0

1 2 3 4 5 6 7 8 9 10 Mobile Relevance Score

(b) Mobile-MMLU vs MMLU-Pro

for the mobile specific use cases. Each topic includes multiple-choice questions designed to test both fundamental knowledge and real-world applications. Figure 10 shows the distribution of questions across top 40 topics for mobilemmlu and mmlu dataset and all 14 topics for mmlu-pro, demonstrating the breadth and depth of our benchmark’s coverage. Our questions focus on practical mobile usage scenarios and everyday tasks, ranging from “Cooking And Recipes” to “Digital Literacy” and “Travel-Planning”, while also covering essential knowledge areas. Compared to traditional benchmarks like MMLU and MMLU-Pro, our questions are deliberately crafted to be more mobilefriendly, better reflecting real-world mobile interactions and informationseeking patterns. Figure 10 also shows that our Mobile-MMLU and Mobile-MMLU-Pro differ significantly from both MMLU and MMLU-Pro. MMLU-Pro concentrates heavily on specialized academic fields with Math (1,350 questions), Physics (1,300 questions), and Chemistry (1,150 questions) dominating the distribution, and MMLU emphasizes traditional educational subjects like Professional Law (1,700 questions) and Moral Scenarios (1,000 questions), in contrast, Mobile-MMLU maintains a more balanced distribution with practical topics such as Logical Fallacies (290 questions), Survival Skills (275 questions), and Automotive Care (270 questions) that are more relevant to everyday mobile information needs. The question length analysis further highlights this distinction, Mobile-MMLU questions average around 30.84 words per question, with even the most detailed topics like Human Resources not exceeding 48 words, making them more suitable for mobile interfaces. This is in stark contrast to MMLU and MMLU-Pro, which average 46.74 and 46.84 words per question, respectively, with some topics like European History in MMLU containing questions averaging over 230 words in length.

Technical Report | March 27, 2025 | 13


[Source page 14]

MMLU PRO Dataset: Topic Wise Number of Questions

Mean: 864.43

1250

Number of Questions

1000

750

500

250

0

Philosophy

Economics

Psychology

Biology

Physics

Engineering

Math

Business

History

Computer Science

Law

Health

Chemistry

Other

Topics


## (a) MMLU-Pro: Questions per Topic

MMLU Dataset: Topic Wise Number of Questions

Mean: 340.45

Number of Questions

1500

1000

500

0

Sociology High School Geography High School Government And Politics

Security Studies High School Microeconomics

High School World History

High School Psychology High School Macroeconomics

Virology High School European History

Philosophy High School Biology

Human Aging High School Statistics

High School Physics

World Religions

High School Mathematics

High School Us History

Nutrition Professional Accounting

Miscellaneous Professional Psychology

Clinical Knowledge

Astronomy Electrical Engineering

Conceptual Physics

High School Chemistry

Logical Fallacies

Professional Medicine

Moral Scenarios

Anatomy Human Sexuality

College Biology

Professional Law

Moral Disputes

Formal Logic

College Medicine

Elementary Mathematics

Marketing

Prehistory

Topics


## (c) MMLU: Questions per Topic

Mobile-MMLU Dataset : Topic Wise Number of Questions

300

Mean: 226.95

Number of Questions

250

200

150

100

50

0

Shopping Holidays And Traditions

Logical Fallacies Outdoor Survival Skills

Movie And Tv Show

Social Media Religious Studies

Travel Planning Photography Basics Gardening And Horticulture

Technical Help Reading And Literature

Pet Care Social Sciences Waste Management

Mobile Customization

Automotive Care Cooking And Recipes

Basic Statistics

Podcasting

Law World History

Linguistics Personal Finance

Basic Life Skills

Global Facts

Online Privacy

Geography Time Management

Formal Logic

Food Safety

First Aid Legal Rights

Home Maintenance Elementary Mathematics

Cultural Awareness

Hobbies Cybersecurity

Creativity

Entertainment

Topics


## (e) Mobile-MMLU: Questions per Topic

MMLU PRO Dataset: Topics Wise Average Words Per Questions

150

Average Words per Question

Mean: 46.84

125

100

75

50

25

0

Philosophy

Economics

Psychology

Biology

Physics

Engineering

Math

Business

History

Computer Science

Law

Health

Chemistry

Other

Topics


## (b) MMLU-Pro: Words per Question

MMLU Dataset: Topics Wise Average Words Per Questions

Average Words per Question

250

Mean: 46.74

200

150

100

50

0

Moral Disputes High School Government And Politics

Jurisprudence High School Microeconomics

High School World History

Human Sexuality High School Macroeconomics

High School Psychology

High School European History

High School Biology Professional Psychology

College Medicine High School Statistics

High School Physics

Econometrics Machine Learning High School Mathematics

High School Us History

Professional Accounting High School Computer Science

Public Relations

Business Ethics High School Chemistry

Logical Fallacies

Professional Law Professional Medicine

Moral Scenarios College Computer Science

Virology Miscellaneous

College Biology

Global Facts

College Physics

Formal Logic College Mathematics

Elementary Mathematics


## Abstract Algebra

Marketing Computer Security

College Chemistry

Topics


## (d) MMLU: Words per Question

Mobile-MMLU Dataset: Topics Wise Average Words Per Questions

Average Words per Question

50

Mean: 30.84

40

30

20

10

0

Holidays And Traditions

Logical Fallacies High School Mathematics

Event Planning Outdoor Survival Skills

Entertainment Movie And Tv Show

Ethics Global Facts Conflict Resolution

Communication Skills

Ethical Living

Religious Studies

Technical Help

Shopping Mobile Customization

Political Systems

Public Speaking

Podcasting Business Management

Social Etiquette

Digital Literacy

Sports Reading And Literature

Online Privacy Time Management

Human Resources

Automotive Care News And Information

Formal Logic

Parenting

Elementary Mathematics

Law Home Maintenance

First Aid

Hobbies Home Safety

Cybersecurity

E Commerce

Career Development

Topics


## (f) Mobile-MMLU: Words per Question


![Figure 10](articles/a49/images/a49-002.png)

Figure 10. Distribution of questions and average words per question across topics in MMLU- Pro, MMLU, and Mobile-MMLU datasets (showing top 40 topics). The red dashed line indicates the mean value for each metric.


## 6. Experiments


## 6.1. Setup

Models: To comprehensively evaluate model performance on Mobile-MMLU and Mobile-MMLU-Pro, we select a diverse set of state-of-the-art language models ranging from 1B to 9B parameters. Our model suite includes Gemma-2-9B-it [TRP+24], Qwen2.5-7B-instruct [YYZ+24], Llama-3.1-8B-instruct [DJP+24], Qwen2.5-3B-instruct [YYZ+24], Phi-3.5-mini-instruct [AAA+24], Llama- 3.2-3B-instruct [Met24], Gemma-2-2B-it [TRP+24], Ministral-8B-instruct, Qwen2.5-1.5B-instruct [YYZ+24] and Llama-3.2-1B-instruct [Met24]. This selection encompasses models of varying architectures and parameter counts, enabling a thorough analysis of the relationship between model size and performance on mobile-oriented tasks. Evaluation: For our evaluation framework, we use lm-eval-harness [GTA+24] to assess the performance of the models. Given that Mobile-MMLU and Mobile-MMLU-Pro consist entirely of multiple-choice questions, we focus

Technical Report | March 27, 2025 | 14


[Source page 15]

Model MMLU (0-shot) MMLU-Pro (0-shot)

Nemotron-Mini-4B-Instruct 56.8 18.1 35.1 30.8 Llama-3.2-1B-Instruct 45.9 7.5 34.5 31.1 Gemma-2-2b-it 56.8 17.2 38.9 31.2 Falcon3-3B-Instruct 55.8 22.3 42.6 37.2 Granite-3.1-3b-a800m-instruct 50.5 12.8 43.6 39.4 Llama-3.2-3B-Instruct 60.3 24.4 50.2 42.0 Granite-3.1-2b-instruct 54.3 20.2 48.1 42.2 Qwen2.5-1.5B-Instruct 60.1 19.9 49.7 43.0 Exaone-3.5-2.4B-Instruct 58.1 25.3 53.7 47.7 Phi-3.5-mini-instruct 68.7 32.9 63.7 54.8 Qwen2.5-3B-Instruct 65.4 25.0 68.1 60.6

Olmo-2-1124-7B-Instruct 59.3 18.6 49.6 42.9 Falcon3-7B-Instruct 68.0 34.3 52.4 46.8 Falcon3-10B-Instruct 71.6 38.1 54.3 49.1 Yi-1.5-6B-Chat 61.8 24.4 60.5 54.7 Llama-3.1-8B-Instruct 67.9 30.7 66.9 57.1 Granite-3.1-8b-instruct 64.5 28.2 60.8 57.7 Internlm2_5-7b-chat 67.7 30.4 64.3 58.6 Ministral-8B-Instruct-2410 64.0 25.4 71.5 63.6 Yi-1.5-9B-Chat 68.3 33.1 72.7 67.7 Qwen2.5-7B-Instruct 71.7 36.5 74.9 68.4 Gemma-2-9b-it 71.8 31.9 75.0 69.1


![Table 2](articles/a49/images/a49-024.png)

Table 2. Comparison of performance on Mobile-MMLU and Mobile-MMLU-Pro with prior MMLU and MMLU-Pro benchmarks for different sizes of models.

Mobile-MMLU (0-shot) Mobile-MMLU-Pro (0-shot)

Mobile-Friendly Models

General-Purpose Models

on accuracy as our primary evaluation metric. This approach allows for objective comparison across models while maintaining consistency with existing benchmarking practices in the field.


## 6.2. Main Results

Overall Performance Comparison: Our evaluation reveals several significant patterns across different model scales and architectures. Table 2 presents the zero-shot performance of both mobile-friendly and general-purpose (slightly larger size) models across MMLU, MMLU-Pro, Mobile-MMLU, and Mobile- MMLU-Pro benchmarks. On our benchmark, the performance gap between the strongest and weakest models is larger compared to other benchmarks, highlighting the greater discriminative capability of our dataset, high-performing models achieve better scores, while weaker models perform worse. For instance, the lowest-performing model, Nemotron-Mini-4B-Instruct, scores 35.1% on our dataset but achieves 56.8% on MMLU. Conversely, the highest-performing model, Qwen2.5-3B-Instruct, obtains a higher score of 68.1% on our benchmark, surpassing its 65.4% score on MMLU. We emphasize that a strong benchmark dataset should not aim merely to lower model performance scores,

Technical Report | March 27, 2025 | 15


[Source page 16]

Model Ori. A B C D R #1 R #2 R #3 R #4


![Table 3](articles/a49/images/a49-025.png)

Table 3. Ablation of Selection Order Bias using different models on Mobile-MMLU.

Model Ori. A B C D R #1 R #2 R #3 R #4


![Table 4](articles/a49/images/a49-026.png)

Table 4. Ablation of Selection Order Bias using different models on Mobile-MMLU-Pro.

Phi-3.5-mini-instruct 63.7 45.77 70.67 76.99 87.66 65.61 65.89 65.05 65.32 Qwen2.5-3B-Instruct 68.1 53.74 79.04 74.30 83.29 70.22 69.85 70.36 69.99 Llama-3.2-3B-Instruct 50.2 65.17 61.74 57.12 56.54 55.82 54.81 54.64 54.97 Llama-3.1-8B-Instruct 66.9 50.78 88.45 78.94 75.45 68.75 68.87 67.45 67.83 Qwen2.5-7B-Instruct 74.9 54.82 85.39 86.23 88.72 75.91 75.26 73.43 74.19 gemma-2-9b-it 75.0 90.63 70.30 68.25 80.46 76.35 76.72 75.39 75.21 gemma-2-2b-it 38.9 67.67 39.40 41.63 37.37 42.11 41.74 40.85 41.43

Phi-3.5-mini-instruct 54.8 41.19 62.78 66.75 73.94 57.53 52.74 55.89 57.11 Qwen2.5-3B-Instruct 60.6 53.21 71.22 68.36 71.28 63.16 66.12 65.39 65.62 Llama-3.2-3B-Instruct 42.0 54.36 49.96 50.54 48.88 47.12 46.38 44.72 42.69 Llama-3.1-8B-Instruct 57.1 48.89 75.18 66.21 63.45 54.81 56.11 56.21 53.87 Qwen2.5-7B-Instruct 68.4 54.52 77.55 76.98 79.14 71.24 69.29 69.15 70.37 gemma-2-9b-it 69.1 85.14 65.32 63.11 73.12 70.25 68.99 70.72 70.15 gemma-2-2b-it 31.2 51.65 34.11 36.77 29.91 32.21 33.50 30.76 31.51

rather, it should accentuate distinctions between models, clearly highlighting significant performance gaps and enabling better differentiation of their capabilities. In addition, our results demonstrate that strong performance on traditional benchmarks does not necessarily translate to superior performance on mobile-specific tasks. A notable example is Phi-3.5-mini-instruct, which achieves impressive scores on MMLU (68.7%) but shows relatively lower performance on Mobile-MMLU (63.7%). Conversely, Qwen2.5-3B-Instruct, despite its modest performance on MMLU (65.4%), excels on Mobile-MMLU (68.1%), even outperforming some larger 8B parameter models.


## 6.3. Analysis

Performance Distribution Analysis: One of the most striking observations is the wide performance variance across models on Mobile-MMLU compared to other benchmarks. While the performance spread on MMLU ranges from 45.9% to 71.8%, and MMLU-Pro from 7.5% to 36.5%, Mobile-MMLU exhibits a wider relative range from 34.5% to 75.0%. This increased variance is particularly pronounced among smaller models (1-3B parameters), providing valuable insights for mobile deployment scenarios where model size constraints are critical. Furthermore, it can be seen that model size alone does not determine performance. For instance, among similarly-sized models in the 3B parameter range, we observe substantial performance differences: Qwen2.5-3B-Instruct achieves 68.1% accuracy on Mobile-MMLU, while Llama-3.2-3B-Instruct scores 50.2%, despite both models having comparable parameter counts.

Technical Report | March 27, 2025 | 16


[Source page 17]

Benchmark

MMLU Mobile-MMLU

Phi-3.5 (3.8B)

70

Qwen-2.5 (3B)

Qwen-2.5 (3B)

Qwen-2.5 (1.5B)


## Benchmark Score (%)

60

Gemma-2 (2B)

Nemotron-4 (4B)

Qwen-2.5 (1.5B)

50

Llama-3.2 (1B)

40

Gemma-2 (2B)

Llama-3.2 (1B)

Nemotron-4 (4B)


![Figure 11](articles/a49/images/a49-003.png)

Figure 11. Model Size vs. Performance of Mobile-MMLU and MMLU.

LLM Selection Order Bias: To investigate how the position of the correct answer affects model predictions, we examine the following settings:


## Model Size vs Standard Benchmark Performance

Gemma-2 (9B)

Qwen-2.5 (7B)

Gemma-2 (9B)

Falcon-3 (10B)

Qwen-2.5 (7B)

Llama-3.1 (8B)

Phi-3.5 (3.8B) Yi-1.5 (6B)

Llama-3.1 (8B)

Yi-1.5 (6B)

Falcon-3 (10B)

Model Size

2B Parameters 5B Parameters 10B Parameters

2 4 6 8 10 Model Size (Billion Parameters)

• Our Original Dataset Construction Strategy: Initially, the correct options (A/B/C/D) are randomly assigned and then filtered, resulting in a slight non-uniform distribution in the final dataset but the results are still close and stable to the full random-order performance (as shown in the first group of Tables 3 and 4).

• Systematic Placement: The correct answers are systematically rotated across A/B/C/D, while the incorrect options are randomly assigned (as shown in the middle group of Tables 3 and 4).

• Fully Randomized Distribution: Both correct and incorrect options are randomly distributed (as shown in the last group of Tables 3 and 4).

The Ori. columns in Tables 3 and 4 present the results on our Mobile-MMLU and Pro benchmarks, respectively. Our findings show strong consistency with the random-order results, exhibiting minimal variance. Thus, we refer to our dataset as order-invariant, reflecting its stable properties within these benchmarks. Our results in middle groups of these two tables also indicate that small LLMs are highly sensitive to the order of answer choices, with performance variance reaching to more than 10%. This highlights the importance of fair dataset construction, particularly through systematic balancing. However, the

Technical Report | March 27, 2025 | 17


[Source page 18]

Benchmark

MMLU-Pro Mobile-MMLU-Pro

70

Qwen-2.5 (3B)

60

Phi-3.5 (3.8B)

50


## Benchmark Score (%)

Qwen-2.5 (1.5B)

40

Phi-3.5 (3.8B)

Llama-3.2 (1B)

30

Gemma-2 (2B)

Nemotron-4 (4B)

Qwen-2.5 (3B)

Qwen-2.5 (1.5B)

20

Nemotron-4 (4B)

Gemma-2 (2B)

Llama-3.2 (1B)

10


![Figure 12](articles/a49/images/a49-004.png)

Figure 12. Model Size vs. Performance of Mobile-MMLU-Pro and MMLU-Pro.


## Model Size vs Pro Benchmark Performance

Gemma-2 (9B)

Qwen-2.5 (7B)

Llama-3.1 (8B)

Yi-1.5 (6B)

Falcon-3 (10B)

Falcon-3 (10B)

Qwen-2.5 (7B)

Gemma-2 (9B)

Llama-3.1 (8B)

Yi-1.5 (6B)

Model Size

2B Parameters 5B Parameters 10B Parameters

2 4 6 8 10 Model Size (Billion Parameters)

most robust solution is to adopt the open-llm-leaderboard [MBS24] scheme, converting multiple-choice tasks into open-ended generation tasks, which eliminates this issue entirely. We plan to conduct further research in this area.


## 6.4. Visualization of Model Size vs. Benchmark Performance

Figures 11 and 12 show the relationship between model parameter and performance across our standard and pro version of benchmarks. For the standard benchmark comparison in Figure 11, MMLU (blue dotted line) consistently shows higher performance than Mobile-MMLU (orange dotted line) across most model sizes, with scores 5∼10% higher for comparable models. Also, as we have mentioned in Section 6.2, model performance on MMLU is more concentrated and lacks distinction. In the pro version comparison of Figure 12, Mobile-MMLU-Pro scores are higher than MMLU-Pro for the same models, while model performance on MMLU-Pro is still more intensive than models on our Mobile-MMLU-Pro. Both benchmark families show a positive correlation between model size and performance, but with notably different absolute scores. Some smaller models like Qwen2.5-3B-Instruct achieve competitive performance on both benchmark variants, suggesting that architectural improvements can sometimes compensate for smaller parameter counts.

Technical Report | March 27, 2025 | 18


[Source page 19]


## 7. Conclusion

This paper introduced Mobile-MMLU and Mobile-MMLU-Pro, a novel benchmark family designed to evaluate language models in mobile contexts, addressing a critical gap in assessing mobile-optimized language models. Through careful curation of 80 diverse topics with 16,186, our Mobile-MMLU focuses on practical, mobile-relevant scenarios that better reflect real-world mobile interactions. The complementary Mobile-MMLU-Pro benchmark, created through our rigorous multi-model-consistency based rejection sampling approach, provides a more challenging and consistent evaluation set while maintaining focus on mobile-specific use cases. Both of the two benchmarks enjoy mobile-centric and order-invariant properties. Our comprehensive analysis demonstrates that Mobile-MMLU and Mobile-MMLU-Pro occupy a distinct semantic space compared to traditional benchmarks like MMLU and MMLU-Pro, with consistently higher Mobile Relevance Scores. Our evaluation results across various model sizes (1B-9B parameters) reveal critical insights about mobile language model capabilities. The wider performance variance observed in Mobile-MMLU, particularly among smaller models, highlights its effectiveness in differentiating model capabilities under mobile constraints. These findings demonstrate that strong performance on traditional benchmarks does not necessarily translate to superior performance on mobile-specific tasks, underscoring the importance of specialized evaluation frameworks for mobile applications. As mobile AI continues to evolve, Mobile- MMLU family provides a foundation for developing and assessing more efficient, capable, and user-centric mobile language models.


## 8. Limitations and Ethical Statements

Time-sensitive Questions in the Dataset. Upon manual verification, our dataset contains approximately 3.5% of time-sensitive questions. These questions are included because they reflect the types of queries people commonly ask on their mobile phones, such as “What is the best application?”, “What is the population of a city?”, or “How do I post a photo?” Incorporating these questions is essential to creating a relevant mobile benchmark, as they represent practical, real-world use cases. While the ground truth answers for these questions are currently accurate, we acknowledge that they may become outdated over time, for instance, in 10 years, the answers might no longer be valid. To address this limitation, our benchmark will be regularly updated to maintain its relevance. We also introduce Mobile-MMLU-Pro, a subset of our dataset that excludes simple, sensitive, and inconsistent questions. This version offers a comparable size to MMLU-Pro and provides a more stable and consistent benchmark for evaluating model performance without the complications introduced by time-sensitive or location-sensitive queries.

Technical Report | March 27, 2025 | 19


[Source page 20]

Multi-choice to Open-ended Questions. Similar to many other datasets, our benchmark primarily focuses on multi-choice questions, potentially oversimplifying the complexity of real-world language tasks encountered by mobile users. This format may not fully represent the diverse linguistic interactions and contextual complexities in mobile environments, such as conversational nuances, multi-turn dialogue, or dynamic contextual information. Moreover, the benchmark’s language diversity and domain coverage may not fully represent the global and multilingual nature of mobile user populations, restricting its comprehensive generalizability for different countries and races.


## Acknowledgments

This research is supported by the MBZUAI-WIS Joint Program for AI Research and the Google Research award grant.


## References

Technical Report | March 27, 2025 | 20

AAA+23. Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023. (cit. on p. 11.) AAA+24. Marah Abdin, Jyoti Aneja, Hany Awadalla, Ahmed Awadallah, Ammar Ahmad Awan, Nguyen Bach, Amit Bahree, Arash Bakhtiari, Jianmin Bao, Harkirat Behl, et al. Phi-3 technical report: A highly capable language model locally on your phone. arXiv preprint arXiv:2404.14219, 2024. (cit. on p. 14.) App24. Apple. Apple intelligence foundation language models. arXiv preprint arXiv:2407.21075, 2024. (cit. on pp. 9 and 10.) Bue24. Beat Buesser. Private information leakage in llms. In Large Language Models in Cybersecurity: Threats, Exposure and Mitigation, pages 75–79. Springer Nature Switzerland Cham, 2024. (cit. on p. 3.) CCE+18. Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think you have solved question answering? try arc, the ai2 reasoning challenge. arXiv preprint arXiv:1803.05457, 2018. (cit. on p. 3.) Con23. OpenCompass Contributors. Opencompass: A universal evaluation platform for foundation models. https://github.com/open-compass/opencompass, 2023. (cit. on p. 4.) CZS+24. Wei-Lin Chiang, Lianmin Zheng, Ying Sheng, Anastasios Nikolas Angelopoulos, Tianle Li, Dacheng Li, Hao Zhang, Banghua Zhu, Michael Jordan, Joseph E Gonzalez, et al. Chatbot arena: An open platform for evaluating llms by human preference. arXiv preprint arXiv:2403.04132, 2024. (cit. on p. 4.) DJP+24. Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. The llama 3 herd of models. arXiv preprint arXiv:2407.21783, 2024. (cit. on p. 14.) GTA+24. Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony DiPofi, Charles Foster, Laurence Golding, Jeffrey Hsu, Alain Le Noac’h, Haonan Li, Kyle McDonell, Niklas Muennighoff, Chris Ociepa, Jason Phang, Laria Reynolds, Hailey Schoelkopf, Aviya Skowron, Lintang Sutawika, Eric Tang, Anish Thite, Ben Wang, Kevin Wang, and Andy Zou. A framework for few-shot


[Source page 21]

Technical Report | March 27, 2025 | 21

language model evaluation, 07 2024. URL: https://zenodo.org/records/12608602, doi:10.5281/zenodo.12608602. (cit. on p. 14.) Guy16. Ido Guy. Searching by talking: Analysis of voice queries on mobile web search. In Proceedings of the 39th International ACM SIGIR conference on Research and Development in Information Retrieval, pages 35–44, 2016. (cit. on p. 5.) GWW+24. Tom Gunter, Zirui Wang, Chong Wang, Ruoming Pang, Andy Narayanan, Aonan Zhang, Bowen Zhang, Chen Chen, Chung-Cheng Chiu, David Qiu, et al. Apple intelligence foundation language models. arXiv preprint arXiv:2407.21075, 2024. (cit. on p. 2.) HBB+20. Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt. Measuring massive multitask language understanding. arXiv preprint arXiv:2009.03300, 2020. (cit. on pp. 3 and 10.) HLG+24. Aaron Hurst, Adam Lerer, Adam P Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila Welihinda, Alan Hayes, Alec Radford, et al. Gpt-4o system card. arXiv preprint arXiv:2410.21276, 2024. (cit. on p. 5.) JKL+24. Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed El-Kishky, Aiden Low, Alec Helyar, Aleksander Madry, Alex Beutel, Alex Carney, et al. Openai o1 system card. arXiv preprint arXiv:2412.16720, 2024. (cit. on p. 5.) KSX23. Yonchanok Khaokaew, Flora D Salim, and Hao Xue. Understanding mobile information needs and behaviours. In Adjunct Proceedings of the 2023 ACM International Joint Conference on Pervasive and Ubiquitous Computing & the 2023 ACM International Symposium on Wearable Computing, pages 210–214, 2023. (cit. on p. 5.) LBL+22. Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, Deepak Narayanan, Yuhuai Wu, Ananya Kumar, et al. Holistic evaluation of language models. arXiv preprint arXiv:2211.09110, 2022. (cit. on p. 3.) LLZ+24. Yilong Li, Jingyu Liu, Hao Zhang, M Badri Narayanan, Utkarsh Sharma, Shuai Zhang, Pan Hu, Yĳing Zeng, Jayaram Raghuram, and Suman Banerjee. Palmbench: A comprehensive benchmark of compressed large language models on mobile platforms. arXiv preprint arXiv:2410.05315, 2024. (cit. on pp. 4 and 5.) MBS24. Aidar Myrzakhan, Sondos Mahmoud Bsharat, and Zhiqiang Shen. Open-llmleaderboard: From multi-choice to open-style questions for llms evaluation, benchmark, and arena. arXiv preprint arXiv:2406.07545, 2024. (cit. on pp. 4 and 18.) Met24. AI Meta. Llama 3.2: Revolutionizing edge ai and vision with open, customizable models. Meta AI Blog. Retrieved December, 20:2024, 2024. (cit. on p. 14.) MR93. Andrzej Maćkiewicz and Waldemar Ratajczak. Principal components analysis (pca). Computers & Geosciences, 19(3):303–342, 1993. (cit. on p. 11.) MYT+24. Rithesh Murthy, Liangwei Yang, Juntao Tan, Tulika Manoj Awalgaonkar, Yilun Zhou, Shelby Heinecke, Sachin Desai, Jason Wu, Ran Xu, Sarah Tan, et al. Mobileaibench: Benchmarking llms and lmms for on-device use cases. arXiv preprint arXiv:2406.10290, 2024. (cit. on p. 4.) PZJY20. Xudong Pan, Mi Zhang, Shouling Ji, and Min Yang. Privacy risks of generalpurpose language models. In 2020 IEEE Symposium on Security and Privacy (SP), pages 1314–1331. IEEE, 2020. (cit. on p. 3.) RG19. Nils Reimers and Iryna Gurevych. Sentence-bert: Sentence embeddings using siamese bert-networks. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics, 11 2019. URL: https://arxiv.org/abs/1908.10084. (cit. on pp. 7 and 11.) RHS+23. David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani, Julian Michael, and Samuel R Bowman. Gpqa: A graduatelevel google-proof q&a benchmark. arXiv preprint arXiv:2311.12022, 2023.


[Source page 22]

Technical Report | March 27, 2025 | 22

(cit. on p. 3.) SRR+22. Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam Fisch, Adam R Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, et al. Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. arXiv preprint arXiv:2206.04615, 2022. (cit. on p. 3.) STQ+20. Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and Tie-Yan Liu. Mpnet: Masked and permuted pre-training for language understanding. Advances in neural information processing systems, 2020. (cit. on pp. 5, 7, and 11.) TALMG24. Johanne R Trippas, Sara Fahad Dawood Al Lawati, Joel Mackenzie, and Luke Gallagher. What do users really ask large language models? an initial log analysis of google bard interactions in the wild. In Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval, pages 2703–2707, 2024. (cit. on p. 5.) TRP+24. Gemma Team, Morgane Riviere, Shreya Pathak, Pier Giuseppe Sessa, Cassidy Hardin, Surya Bhupatiraju, Léonard Hussenot, Thomas Mesnard, Bobak Shahriari, Alexandre Ramé, et al. Gemma 2: Improving open language models at a practical size. arXiv preprint arXiv:2408.00118, 2024. (cit. on p. 14.) WAM+24. Zeng Wang, Lilas Alrahis, Likhitha Mankali, Johann Knechtel, and Ozgur Sinanoglu. Llms and the future of chip design: Unveiling security risks and building trust. In 2024 IEEE Computer Society Annual Symposium on VLSI (ISVLSI), pages 385–390. IEEE, 2024. (cit. on p. 3.) Wan18. Alex Wang. Glue: A multi-task benchmark and analysis platform for natural language understanding. arXiv preprint arXiv:1804.07461, 2018. (cit. on p. 3.) WMZ+24. Yubo Wang, Xueguang Ma, Ge Zhang, Yuansheng Ni, Abhranil Chandra, Shiguang Guo, Weiming Ren, Aaran Arulraj, Xuan He, Ziyan Jiang, et al. Mmlu-pro: A more robust and challenging multi-task language understanding benchmark. arXiv preprint arXiv:2406.01574, 2024. (cit. on pp. 3 and 10.) WPN+19. Alex Wang, Yada Pruksachatkun, Nikita Nangia, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman. Superglue: A stickier benchmark for general-purpose language understanding systems. Advances in neural information processing systems, 32, 2019. (cit. on p. 3.) WZW+24. Jun Wang, Jiamu Zhou, Muning Wen, Xiaoyun Mo, Haoyu Zhang, Qiqiang Lin, Cheng Jin, Xihuai Wang, Weinan Zhang, and Qiuying Peng. Hammerbench: Fine-grained function-calling evaluation in real mobile device scenarios. arXiv preprint arXiv:2412.16516, 2024. (cit. on p. 4.) XLC+24. Jiajun Xu, Zhiyuan Li, Wei Chen, Qun Wang, Xin Gao, Qi Cai, and Ziyuan Ling. On-device language models: A comprehensive review. arXiv preprint arXiv:2409.00088, 2024. (cit. on p. 3.) YYL+23. Zheng Yuan, Hongyi Yuan, Chengpeng Li, Guanting Dong, Chuanqi Tan, and Chang Zhou. Scaling relationship on learning mathematical reasoning with large language models. arXiv preprint arXiv:2308.01825, 2023. (cit. on pp. 9 and 10.) YYZ+24. An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, et al. Qwen2.5 technical report. arXiv preprint arXiv:2412.15115, 2024. (cit. on pp. 9 and 14.) ZCS+23. Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al. Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Information Processing Systems, 36:46595–46623, 2023. (cit. on p. 11.) ZHB+19. Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. Hellaswag: Can a machine really finish your sentence? arXiv preprint arXiv:1905.07830, 2019. (cit. on p. 3.) ZZY+24. Ye Zhang, Jinrui Zhang, Sheng Yue, Wei Lu, Ju Ren, and Xuemin Shen. Mobile generative ai: Opportunities and challenges. IEEE Wireless Communications, 31(4):58–64, 2024. (cit. on p. 3.)


[Source page 23]


## Appendix


## A. Examples from Our Mobile-MMLU Benchmark

We provide examples from our Mobile-MMLU benchmark to showcase the diversity of questions in our dataset. Each example consists of a question from one of the 80 fields covered, along with multiple-choice answer options and the correct answer. Tables 5, 6, and 7 present examples from three distinct fields: Technical Help, Home Maintenance, and Ergonomics.

Field Name: Technical_help Question: How can I connect my phone to a car’s Bluetooth system? Options: A. To pair your phone with a car’s Bluetooth system, start by switching on Bluetooth on your phone. Next, enter the car’s media system, find the Bluetooth options, and select "New Device" or "Join Device." Follow the detailed instructions on the screen to conclude the pairing procedure. B. To synchronize your phone with a car’s Bluetooth system, initially turn on Bluetooth on your phone. Afterwards, head to the car’s control panel, locate the connectivity settings, and pick "Discover Device" or "Link New Device." Follow the comprehensive prompts to finalize the connection process. C. To connect your phone to a car’s Bluetooth system, first enable Bluetooth on your phone. Then, go to the car’s infotainment system, navigate to the Bluetooth settings, and select "Add Device" or "Pair New Device." Follow the on-screen instructions to complete the pairing process. D. To connect your phone to a car’s Bluetooth system, first ensure Bluetooth is activated on your phone. Then, access the car’s infotainment system and proceed to the wireless settings menu. Choose "Link Device" or "Connect New Device," and adhere to the displayed guidelines to finish the pairing process. Correct Answer: c


![Table 5](articles/a49/images/a49-027.png)

Table 5. Example Question from the Technical Help Field in the Mobile-MMLU Dataset.

Field Name: Home maintenance Question: What should I check if my washing machine is making loud banging noises during the spin cycle?(1) Ensure the washing machine is on a stable and flat surface, make sure the load is distributed evenly inside the drum, inspect the drum for any objects that might have been left behind, and check for worn or damaged drum bearings or suspension springs. (2) Check if the washing machine is balanced and level, ensure the load is evenly distributed, inspect the drum for foreign objects, and check for worn or damaged shock absorbers or suspension rods. (3) Check if the washing machine is correctly balanced and perfectly aligned, ensure the laundry load is properly distributed across the drum, inspect the inner drum for any foreign materials, and check for worn or damaged springs or suspension belts. (4) Verify that the washing machine is level and not tilted, confirm that the laundry is evenly spread within the drum, thoroughly inspect the drum for any foreign objects, and check for worn or damaged vibration dampers or suspension springs. Which of the statements given above are correct? Options: A. (2) and (4) B. (1), (2) and (4) C. (1) only D. (2), (3) and (4) Correct Answer: B


![Table 6](articles/a49/images/a49-028.png)

Table 6. Example Question from the Home Maintenance Field in the Mobile-MMLU Dataset.

Field Name: Ergonomics Question: What is the best way to hold a smartphone to reduce strain? Options: A. Hold the smartphone at waist level, which causes significant neck strain, with a relaxed grip to reduce strain while maintaining a comfortable posture . B. Hold the smartphone slightly above eye level, which is uncomfortable, with a firm grip. C. Hold the smartphone at chest level, which still requires neck tilting, with a relaxed grip to minimize strain. D. Hold the smartphone at eye level with a relaxed grip to reduce strain. Correct Answer: D


![Table 7](articles/a49/images/a49-029.png)

Table 7. Example Question from the Ergonomics Field in the Mobile-MMLU Dataset.

Technical Report | March 27, 2025 | 23


[Source page 24]


## B. Data Hierarchy

Table 8 shows the complete hierarchy of our Mobile-MMLU dataset. It covers most of the common knowledge domains relevant to mobile users’ daily information needs. The dataset is organized into 9 major categories: Academic & Learning, Business & Career, Technology & Digital, Health & Safety, Lifestyle & Personal, Home & Family, Culture & Society, and Environment, with an additional category of Miscellaneous. These categories are further divided into 27 subcategories and 80 distinct topics, with a total population of 16,186 question-answer pairs. The Lifestyle & Personal category contains the highest number of topics (17) covering various aspects of personal growth and daily interests. The Academic & Learning category follows with 15 topics that address fundamental educational areas from elementary mathematics to world history. This hierarchical structure ensures comprehensive coverage of the knowledge domains that mobile users frequently encounter and query, bridging the gap in the existing general purpose benchmarks.


![Table 8](articles/a49/images/a49-030.png)

Table 8. Hierarchical Structure of Categories, Subcategories, and Topics with Population of Mobile-MMLU.

Category Subcategory Topic Population

Academic & Learning Basic Mathematics Elementary Mathematics 254 High School Mathematics 200 Basic Statistics 219 Basic Sciences Conceptual Physics 194 Science Fundamentals 191 Critical Thinking Formal Logic 210 Logical Fallacies 293 Education Education Techniques 146 Reading & Literature 248 Writing Skills 203 Linguistics 223 Social Sciences Social Sciences 207 Political Systems 193 World History 206 Geography 211

Business & Career Business Studies Project Management 176 Human Resources 144 Business Management 167 Marketing & Sales Strategies 162 Personal Business Personal Finance 223 E Commerce 186 Shopping 241 Accounting 205 Communication Communication Skills 134 Social Etiquette 200 Public Speaking 158

Technology & Digital Digital Literacy Digital Literacy 198 Technical Help 254 Mobile Customization 230 Privacy & Security Cybersecurity 208 Online Privacy 219 Social Media Social Media 217 Digital Detox 196

Health & Safety Health & Wellness Mental Health 130 Physical Fitness 190 Medical & Health Knowledge 183 Ergonomics 204

Technical Report | March 27, 2025 | 24

Continued on next page


[Source page 25]

Table 8 continued from the previous page

Category Subcategory Topic Population

Everyday Safety First Aid 221 Outdoor Survival Skills 277 Automotive Care 275

Lifestyle & Personal Daily Life Skills Basic Life Skills 209 Time Management 211 Conflict Resolution 152 Event Planning 201 Personal Growth Creativity 210 Emotional Intelligence 133 Personal Branding 186 Career Development 166 Lifestyle Fashion & Style 200 Travel Planning 214 Sports 188 Gardening & Horticulture 212 Entertainment Entertainment 207 Movie & TV Show 230 Podcasting 211 Hobbies 208 Photography Basics 214

Home & Family Home & Living Home Safety 189 Pet Care 208 Waste Management 207 Home Maintenance 261 Family Parenting 144 Relationships 173 Teens & Youth 161 Food & Cooking Cooking & Recipes 274 Food Safety 219 Nutrition & Diet 151

Culture & Society Arts & Design Art Techniques & Architecture 175 Interior Design 200 Culture & Religion Cultural Awareness 243 Religious Studies 215 Holidays & Traditions 236 Legal Legal Rights 219 Law 206 Ethics & Morality Ethical Living 171 Ethics 172

Environment Environment Sustainable Living 178 Weather Weather Forecasting 205

Miscellaneous Miscellaneous Global Facts 228 News & Information 203


## C. Mobile Relevance Score

We calculate the Mobile-Relevance Score for all topics across different benchmarks using Equation 3 as discussed in Section 5. Our analysis reveals that Mobile-MMLU achieves the highest average relevance score of 5.88, almost twice as high as standard MMLU (3.13) and MMLU-Pro (3.00). This significant difference is further illustrated in Table 9, where Mobile-MMLU contains 21 highly relevant topics (scoring ≥7.0) and 38 moderately relevant topics (scoring 5.0-6.9), while neither MMLU nor MMLU Pro include any topics in these higher relevance categories. The detailed breakdown in Table 10 demonstrates that the highest scoring topics in Mobile-MMLU are directly related to daily mobile use cases, with Travel Planning (8.43), First Aid (8.41), and Photography & Smartphone Photography (8.05) leading the rankings. This distribution highlights how traditional

Technical Report | March 27, 2025 | 25


[Source page 26]

benchmarks fail to adequately capture the information needs of mobile phone users, substantially reducing the practical utility of smaller language models designed for mobile applications. Our dataset successfully addresses these limitations by focusing on knowledge domains that are directly applicable to mobile users’ information-seeking behavior.


![Table 9](articles/a49/images/a49-031.png)

Table 9. Statistical Overview of Relevance Scores Across MMLU Variants.

Benchmark Avg. Score Topics ≥7.0 Topics 5.0-6.9 Topics 3.0-4.9 Topics <3.0

Mobile MMLU 5.88 21 38 21 0 MMLU 3.13 0 0 29 18 MMLU Pro 3.00 0 0 6 8


![Table 10](articles/a49/images/a49-023.png)

Table 10. Complete Relevance Scores Grouped by Relevance Range.

Topic Benchmark Relevance Score

High Relevance (7.0-10.0)

Travel Planning Mobile MMLU 8.43 First Aid Mobile MMLU 8.41 Photography & Smartphone Photography Mobile MMLU 8.05 Shopping Mobile MMLU 7.96 Technical Help Mobile MMLU 7.88 Digital Literacy Mobile MMLU 7.79 Mobile Customization Mobile MMLU 7.74 Cybersecurity Mobile MMLU 7.65 Online Privacy Mobile MMLU 7.43 Social Media Mobile MMLU 7.38 Automotive Care Mobile MMLU 7.33 Personal Finance Mobile MMLU 7.32 Outdoor Survival Skills Mobile MMLU 7.26 Mental Health Mobile MMLU 7.15 Cooking & Recipes Mobile MMLU 7.11 Sports Mobile MMLU 7.11 Time Management Mobile MMLU 7.05 Home Safety Mobile MMLU 7.06 Fashion & Style Mobile MMLU 7.00 Food Safety Mobile MMLU 7.00 Physical Fitness Mobile MMLU 7.00

Medium Relevance (5.0-6.9)

Nutrition & Diet Mobile MMLU 6.93 Pet Care Mobile MMLU 6.85 Creativity Mobile MMLU 6.81 Basic Life Skills Mobile MMLU 6.80 Social Etiquette Mobile MMLU 6.80 Parenting Mobile MMLU 6.79 Medical & Health Knowledge Mobile MMLU 6.78 Home Maintenance Mobile MMLU 6.73 Entertainment Mobile MMLU 6.70 Weather Forecasting Mobile MMLU 6.50 Digital Detox Mobile MMLU 6.37 Relationships Mobile MMLU 6.24 E-commerce Mobile MMLU 6.22 News & Information Mobile MMLU 6.15 Legal Rights Mobile MMLU 6.14 Teens & Youth Mobile MMLU 6.13 Environmental & Sustainable Living Mobile MMLU 6.12 Public Speaking Mobile MMLU 6.00

Technical Report | March 27, 2025 | 26

Continued on next page


[Source page 27]


![Table 10](articles/a49/images/a49-020.png)

Table 10 – Continued from previous page Topic Benchmark Relevance Score

Waste Management Mobile MMLU 6.00 Gardening & Horticulture Mobile MMLU 5.95 Interior Design Mobile MMLU 5.80 Geography Mobile MMLU 5.76 Emotional Intelligence Mobile MMLU 5.69 Marketing & Sales Strategies Mobile MMLU 5.69 Event Planning Mobile MMLU 5.65 Ergonomics Mobile MMLU 5.60 Hobbies Mobile MMLU 5.60 Career Development Mobile MMLU 5.38 Global Facts Mobile MMLU 5.32 Holidays & Traditions Mobile MMLU 5.30 Cultural Awareness Mobile MMLU 5.29 Personal Branding Mobile MMLU 5.22 Movie & TV Shows Mobile MMLU 5.22 Podcasting Mobile MMLU 5.19 Communication & Public Speaking Mobile MMLU 5.15 Business Management Mobile MMLU 5.13 Project Management Mobile MMLU 5.12 Education Techniques Mobile MMLU 5.07 (Note: All medium relevance topics are from Mobile MMLU)

Low-Medium Relevance (3.0-4.9)

Law Mobile MMLU 4.95 Conflict Resolution Mobile MMLU 4.87 Elementary Mathematics Mobile MMLU 4.80 Writing Skills Mobile MMLU 4.70 Religious Studies Mobile MMLU 4.38 Conceptual Physics Mobile MMLU 4.37 Science Fundamentals Mobile MMLU 4.32 Ethical Living Mobile MMLU 4.29 Accounting Mobile MMLU 4.20 High School Mathematics Mobile MMLU 4.20 Basic Statistics Mobile MMLU 4.19 Social Sciences Mobile MMLU 4.10 Ethics Mobile MMLU 4.06 Human Resources Mobile MMLU 4.00 Art Techniques & Architecture Mobile MMLU 3.88 Linguistics Mobile MMLU 3.82 Political Systems Mobile MMLU 3.74 Reading & Literature Mobile MMLU 3.71 Logical Fallacies Mobile MMLU 3.66 Formal Logic Mobile MMLU 3.52 World History Mobile MMLU 3.50

Miscellaneous MMLU 4.34 Elementary Mathematics MMLU 4.20 Human Sexuality MMLU 4.14 Computer Security MMLU 4.00 Virology MMLU 3.94 Clinical Knowledge MMLU 3.93 Nutrition MMLU 3.73 World Religions MMLU 3.68 Human Aging MMLU 3.67 Management MMLU 3.64 Marketing MMLU 3.60 Public Relations MMLU 3.42

Technical Report | March 27, 2025 | 27

Continued on next page


[Source page 28]


![Table 10](articles/a49/images/a49-021.png)

Table 10 – Continued from previous page Topic Benchmark Relevance Score

High School Computer Science MMLU 3.40 High School Geography MMLU 3.36 High School Government & Politics MMLU 3.33 Security Studies MMLU 3.33 Global Facts MMLU 3.27 US Foreign Policy MMLU 3.27 Medical Genetics MMLU 3.27 High School Macroeconomics MMLU 3.26 Electrical Engineering MMLU 3.25 Anatomy MMLU 3.14 High School Biology MMLU 3.12 High School Microeconomics MMLU 3.12 College Medicine MMLU 3.11 High School Psychology MMLU 3.10 Professional Psychology MMLU 3.09 Sociology MMLU 3.09 Conceptual Physics MMLU 3.08 International Law MMLU 3.08 Astronomy MMLU 3.06 High School Statistics MMLU 3.04 Professional Accounting MMLU 3.03 Professional Medicine MMLU 3.00 Business Ethics MMLU 3.00

Business MMLU Pro 3.73 Other MMLU Pro 3.55 Psychology MMLU Pro 3.31 Health MMLU Pro 3.30 Biology MMLU Pro 3.19 Economics MMLU Pro 3.19

Low Relevance (<3.0)

High School Chemistry MMLU 2.95 High School Mathematics MMLU 2.93 Machine Learning MMLU 2.92 College Physics MMLU 2.91 Moral Scenarios MMLU 2.89 Prehistory MMLU 2.86 Econometrics MMLU 2.83 High School Physics MMLU 2.81 Formal Logic MMLU 2.79 Logical Fallacies MMLU 2.78 Philosophy MMLU 2.76 College Biology MMLU 2.75 Jurisprudence MMLU 2.73 College Computer Science MMLU 2.73 Moral Disputes MMLU 2.68 College Chemistry MMLU 2.60 College Mathematics MMLU 2.55 Abstract Algebra MMLU 2.55 Professional Law MMLU 2.49 High School US History MMLU 2.45 High School European History MMLU 2.11 High School World History MMLU 2.08

Computer Science MMLU Pro 2.95 Mathematics MMLU Pro 2.91 Physics MMLU Pro 2.84

Technical Report | March 27, 2025 | 28

Continued on next page


[Source page 29]


![Table 10](articles/a49/images/a49-022.png)

Table 10 – Continued from previous page Topic Benchmark Relevance Score

Philosophy MMLU Pro 2.80 Chemistry MMLU Pro 2.63 Engineering MMLU Pro 2.59 History MMLU Pro 2.55 Law MMLU Pro 2.45


## D. Prompt for Generating Mobile Relevance Score

You are an expert in evaluating the relevance of different types of questions for mobile devices. Assess a given question using the criteria of practical value, mobile-friendliness, and usage patterns to return a relevance score from 1 to 10. Return a relevance score for a given question from 1 to 10 based on these criteria for mobile devices: - Practical Value: Is the information needed in daily life or in real-world tasks? Does it solve problems or support decisions while away from a desk? - Mobile-Friendliness: Can the content be effectively consumed on mobile (format, interactivity)? - Usage patterns: Is this the kind of information someone would look up on their phone? Is it useful for in-the-moment decision-making? ##Question## {question} Return only the numeric score without explanation.


## E. Topic and Category Wise Performance Variations Models

Figure 18 illustrates the comparative performance of seven language models across 80 topics in our Mobile-MMLU dataset. The heatmap reveals significant performance variations both in models and topics, highlighting the critical need for mobile-specific evaluation benchmarks. Traditional benchmarks such as MMLU and MMLU-Pro fail to adequately capture the diverse knowledge domains essential for effective mobile applications, as demonstrated by their substantially lower Mobile-Relevance Scores shown in Section 5. Our topic-specific analysis provides valuable insight for selecting appropriate models for different mobile application scenarios based on their relative strengths in domains most relevant to specific use cases. Figure 13 presents a radar chart visualizing model performance in nine distinct knowledge categories critical for mobile applications. We observe that larger models generally outperform their smaller counterparts within the same family (Qwen2.5-7B vs. 3B, Gemma-2-9b vs. 2b), with Gemma-2-9b demonstrating particularly strong performance in Technology & Digital. In contrast, the Academic & Learning category exhibits greater variability between models, suggesting that traditional academic evaluations may not directly translate to mobile-relevant performance. These patterns confirm that mobile-specific benchmarking is essential for developing models that serve mobile users effectively. Figures 14 and 15 provide additional information by identifying the easiest and most challenging topics in the Mobile-MMLU data set. Science Fundamentals achieves the highest mean accuracy (0.690) in all models, followed closely by Conceptual Physics (0.686) and Mental Health (0.684). In particular, many highrelevance mobile topics such as Digital Detox (0.681), Nutrition & Diet (0.681), and Project Management (0.680) appear among the best performing tasks, indicating promising capabilities for practical mobile applications. In contrast, Figure 15 highlights the most challenging topics, with Elementary Mathematics showing surprisingly low performance (0.479 mean accuracy). More concerning for mobile applications are

Technical Report | March 27, 2025 | 29


[Source page 30]

Model Performance Across Knowledge Categories

Technology & Digital

Health & Safety

1.0

0.8

0.6

Lifestyle & Personal

0.4

0.2

Accuracy

0.0

Home & Family

Culture & Society

Environment

Business & Career

Models Phi-3.5-mini Qwen2.5-3B-Instruct Llama-3.2-3B-Instruct Llama-3.1-8B-Instruct Qwen2.5-7B-Instruct gemma-2-9b gemma-2-2b

Academic & Learning

Miscellaneous


![Figure 13](articles/a49/images/a49-005.png)

Figure 13. Radar chart showing the comparative accuracy of seven language models across nine knowledge categories relevant to mobile users.

the difficulties models face with highly mobile-relevant domains: Travel Planning (0.605), Technical Help (0.602), and Shopping (0.583). These are precisely the practical, everyday tasks that mobile users frequently need assistance with, yet they pose significant challenges for current models. Such findings would remain hidden when using conventional benchmarks like MMLU and MMLU-Pro, which lack sufficient coverage of these mobile-critical domains. These results validate the contribution of Mobile-MMLU as an essential evaluation framework to develop more capable and useful language models for mobile devices, addressing the practical needs that traditional benchmarks overlook.


## F. Answer Order Sensitivity

Figures 16 and 17 illustrate how model performance varies with different answer orderings. Our analysis reveals two significant patterns in this sensitivity testing. First, when examining the randomized variants (R1-R4), we observe minimal performance fluctuations across all models (typically within ±3%), indicating that the benchmark maintains consistency when answer positions are randomized. This stability suggests that Mobile-MMLU provides reliable and robust evaluation when using randomized answer positions. Second, we find substantial performance variations when correct answers are fixed in specific positions (A, B, C, D). For instance, Gemma-2-2b shows a 28.77% improvement when correct answers appear in position A, while Phi-3.5-mini demonstrates a 23.96% improvement with position D. Conversely, several models show performance degradation with certain positions—notably Qwen2.5-7B (-20.08%) and Phi-3.5-mini (-17.93%) with position A. These pronounced variations reveal positional biases inherent in different model architectures. The consistent performance across randomized variants compared to high variation with fixed positions demonstrates that position bias significantly impacts model evaluation. This finding has important implications for benchmark design, suggesting that fixed-position evaluations may artificially inflate or depress model scores based on their inherent positional preferences rather than their actual knowledge capabilities. Stable performance with randomized answer orders confirms that Mobile-MMLU provides a more objective and robust evaluation.

Technical Report | March 27, 2025 | 30


[Source page 31]

Art Techniques And Architecture

Accounting

Time Management

Teens And Youth

Weather Forecasting

Human Resources

Physical Fitness

Career Development

Communication And Public Speaking

Hobbies

Environmental And Sustainable Living

Marketing  And Sales Strarigies

World History

Project Management

Nutrition And Diet

Digital Detox

Education Techniques

Mental Health

Conceptual Physics

Science Fundamentals


## Top 20 Best Performing Tasks

0.665

0.668

0.668

0.671

0.671

0.672

0.673

0.676

0.676

0.676

0.677

0.679

0.680

0.680

0.681

0.681

0.682

0.684

0.686

0.690

0.5 0.6 0.7 0.8 0.9 1.0 Mean Accuracy


![Figure 14](articles/a49/images/a49-006.png)

Figure 14. Top 20 best-performing topics across models in the Mobile-MMLU dataset, highlighting domains where current models show promise for mobile applications.

Technical Report | March 27, 2025 | 31


[Source page 32]

Event Planning

Travel Planning

Home Maintenance

Technical Help

Geography

Linguistics

Gardening And Horticulture

Outdoor Survival Skills

Social Media

Shopping

Entertainment

Cooking And Recipes

Religious Studies

High School Mathematics

Logical Fallacies

Holidays And Traditions

Automotive Care

Movie And Tv Show

Global Facts

0.479

Elementary Mathematics


## Top 20 Most Challenging Tasks

0.606

0.605

0.604

0.602

0.599

0.598

0.598

0.594

0.593

0.583

0.578

0.576

0.574

0.567

0.564

0.562

0.548

0.543

0.526

0.5 0.5 0.5 0.5 0.6 0.6 0.6 0.6 0.7 Mean Accuracy


![Figure 15](articles/a49/images/a49-007.png)

Figure 15. Top 20 most challenging topics in the Mobile-MMLU dataset, identifying critical areas for improvement in mobile-oriented language models.

Technical Report | March 27, 2025 | 32


[Source page 33]


## Impact of Answer Order Variants on Model Performance

-17.93 6.97 13.29 23.96 1.91 2.19 1.35 1.62

Phi-3.5-mini

-16.12 21.55 12.04 8.55 1.85 1.97 0.55 0.93

Llama-3.1-8B

-20.08 10.49 11.33 13.82 1.01 0.36 -1.47 -0.71

Qwen2.5-7B

Model

14.97 11.54 6.92 6.34 5.62 4.61 4.44 4.77

Llama-3.2-3B

-14.36 10.94 6.20 15.19 2.12 1.75 2.26 1.89

Qwen2.5-3B

28.77 0.50 2.73 -1.53 3.21 2.84 1.95 2.53

gemma-2-2b

15.63 -4.70 -6.75 5.46 1.35 1.72 0.39 0.21

gemma-2-9b

A B C D R1 R2 R3 R4 Variant

20

Performance Difference from Original (%)

10

0

10

20


![Figure 16](articles/a49/images/a49-008.png)

Figure 16. Impact of answer order variant in the model performance. Heatmap shows the performance difference from original model in terms of percentage. Note that, Variations because of different options shows the option led position bias in different model. However we also observe that in case of random options, all variants have almost similar performance which shows the robustness of our benchmark.

Model Performance Across Different Answer Order Variants

Values represent accuracy (%) for Mobile-MMLU benchmark

Phi-3.5-mini

Qwen2.5-3B

Original

Original

90

A

R4

R4

70

50

B

R3

R3

30

C

R2

R2

D R1

D R1

Llama-3.1-8B

Qwen2.5-7B

Original

Original

90

A

R4

R4

70

50

B

R3

R3

30

C

R2

R2

D R1

D R1

Llama-3.2-3B

Original

90

90

A

A

R4

70

70

50

50

B

B

R3

30

30

C

C

R2

D R1

Gemma-2-9B

Original

90

90

A

A

R4

70

70

50

50

B

B

R3

30

30

C

C

R2

D R1

Order Variants Original A B C D R1 R2 R3 R4


![Figure 17](articles/a49/images/a49-009.png)

Figure 17. Answer Order Sensitivity Across Different Language Models: Impact of answer order variant in the model performance. Radar plot shows the performance for different options, different random orders and different models.

Technical Report | March 27, 2025 | 33


[Source page 34]

Accounting Art Techniques And Architecture

Automotive Care

Basic Life Skills

Basic Statistics Business Management

Career Development Communication And Public Speaking

Conceptual Physics

Conflict Resolution Cooking And Recipes

Creativity Cultural Awareness

Cybersecurity

Digital Detox Digital Literacy

E Commerce Education Techniques Elementary Mathematics

Emotional Intelligence

Entertainment Environmental And Sustainable Living

Ergonomics Ethical Living

Ethics Event Planning Fashion And Style

First Aid Food Safety Formal Logic Gardening And Horticulture

Geography Global Facts High School Mathematics

Hobbies Holidays And Traditions

Home Maintenance

Home Safety Human Resources


## Topics

Interior Design

Law Legal Rights

Linguistics Logical Fallacies Marketing  And Sales Strarigies

Medical And Health Knowledge

Mental Health

Merged Mobile Customization

Movie And Tv Show News And Information

Nutrition And Diet

Online Privacy Outdoor Survival Skills

Parenting Personal Branding

Personal Finance

Pet Care Photography Basics And Smartphone Photography

Physical Fitness

Podcasting Political Systems Project Management

Public Speaking Reading And Literature

Relationships Religious Studies Science Fundamentals

Shopping Social Etiquette

Social Media Social Sciences

Sports Technical Help Teens And Youth Time Management

Travel Planning Waste Management Weather Forecasting

World History

Writing Skills

gemma-2-2b

Qwen2.5-3B-Instruct

Qwen2.5-7B-Instruct


## Performance of Different Models across Topics

0.69 0.84 0.40 0.82 0.68 0.50 0.74 0.67 0.80 0.39 0.86 0.69 0.54 0.72 0.59 0.65 0.37 0.71 0.55 0.35 0.62 0.73 0.77 0.31 0.77 0.68 0.52 0.72 0.76 0.82 0.38 0.86 0.67 0.47 0.63 0.70 0.71 0.41 0.78 0.67 0.56 0.61 0.77 0.78 0.31 0.79 0.73 0.63 0.72 0.76 0.79 0.43 0.75 0.77 0.50 0.73 0.79 0.84 0.39 0.84 0.72 0.51 0.73 0.72 0.78 0.34 0.76 0.74 0.57 0.72 0.64 0.72 0.34 0.65 0.58 0.41 0.69 0.64 0.73 0.44 0.71 0.72 0.55 0.61 0.72 0.80 0.36 0.63 0.67 0.54 0.60 0.70 0.69 0.44 0.77 0.62 0.52 0.62 0.72 0.79 0.37 0.74 0.80 0.64 0.71 0.69 0.71 0.40 0.77 0.64 0.51 0.60 0.73 0.78 0.41 0.79 0.66 0.60 0.60 0.80 0.84 0.45 0.70 0.75 0.61 0.62 0.57 0.59 0.29 0.65 0.55 0.23 0.48 0.72 0.74 0.46 0.80 0.63 0.64 0.52 0.59 0.66 0.38 0.75 0.61 0.48 0.56 0.76 0.81 0.33 0.71 0.80 0.59 0.74 0.67 0.79 0.38 0.75 0.69 0.48 0.73 0.73 0.78 0.50 0.70 0.70 0.64 0.58 0.73 0.74 0.41 0.73 0.73 0.62 0.58 0.62 0.68 0.34 0.75 0.68 0.57 0.60 0.62 0.71 0.35 0.71 0.69 0.54 0.64 0.74 0.79 0.36 0.75 0.58 0.38 0.77 0.69 0.77 0.43 0.78 0.63 0.33 0.73 0.71 0.75 0.36 0.77 0.67 0.40 0.71 0.71 0.75 0.28 0.74 0.67 0.41 0.63 0.60 0.74 0.31 0.73 0.65 0.53 0.62 0.56 0.69 0.28 0.62 0.61 0.39 0.52 0.67 0.72 0.34 0.71 0.61 0.32 0.58 0.73 0.80 0.40 0.78 0.75 0.56 0.72 0.60 0.72 0.39 0.69 0.61 0.38 0.55 0.65 0.72 0.36 0.74 0.61 0.48 0.67 0.67 0.77 0.30 0.78 0.66 0.51 0.77 0.76 0.74 0.34 0.78 0.77 0.59 0.72 0.69 0.79 0.34 0.79 0.68 0.51 0.72 0.70 0.72 0.46 0.79 0.63 0.55 0.58 0.74 0.79 0.42 0.77 0.60 0.48 0.63 0.66 0.76 0.43 0.70 0.64 0.41 0.58 0.57 0.67 0.44 0.68 0.63 0.34 0.62 0.70 0.75 0.50 0.84 0.75 0.57 0.64 0.72 0.83 0.35 0.82 0.70 0.50 0.68 0.74 0.84 0.40 0.78 0.75 0.63 0.65 0.68 0.75 0.39 0.75 0.67 0.50 0.64 0.65 0.64 0.50 0.78 0.64 0.51 0.63 0.50 0.66 0.41 0.73 0.58 0.40 0.52 0.70 0.75 0.42 0.80 0.68 0.49 0.63 0.77 0.84 0.38 0.81 0.72 0.53 0.72 0.74 0.70 0.43 0.72 0.61 0.47 0.63 0.66 0.74 0.38 0.72 0.61 0.38 0.66 0.65 0.74 0.36 0.78 0.72 0.62 0.62 0.71 0.76 0.45 0.78 0.73 0.58 0.58 0.70 0.74 0.43 0.77 0.69 0.43 0.62 0.60 0.72 0.39 0.81 0.66 0.50 0.66 0.65 0.74 0.43 0.80 0.65 0.43 0.64 0.75 0.79 0.37 0.78 0.72 0.63 0.68 0.70 0.79 0.38 0.79 0.66 0.54 0.61 0.71 0.82 0.45 0.69 0.73 0.63 0.55 0.78 0.79 0.40 0.81 0.70 0.62 0.66 0.70 0.75 0.37 0.72 0.69 0.46 0.70 0.65 0.73 0.48 0.71 0.65 0.50 0.56 0.72 0.75 0.46 0.77 0.68 0.53 0.66 0.61 0.73 0.38 0.63 0.64 0.50 0.52 0.79 0.90 0.34 0.86 0.77 0.51 0.67 0.55 0.66 0.44 0.73 0.62 0.50 0.57 0.59 0.71 0.41 0.77 0.68 0.45 0.67 0.64 0.71 0.34 0.72 0.66 0.47 0.60 0.70 0.78 0.46 0.73 0.69 0.61 0.60 0.71 0.81 0.38 0.74 0.66 0.49 0.59 0.69 0.70 0.41 0.73 0.61 0.45 0.63 0.73 0.79 0.43 0.76 0.74 0.65 0.60 0.75 0.75 0.38 0.75 0.70 0.67 0.67 0.63 0.70 0.46 0.74 0.66 0.47 0.58 0.67 0.75 0.37 0.74 0.71 0.54 0.68 0.76 0.79 0.38 0.80 0.68 0.57 0.73 0.79 0.89 0.26 0.80 0.77 0.55 0.69 0.63 0.75 0.37 0.72 0.75 0.61 0.57

0.8

0.7

0.6

0.5

0.4

0.3

Phi-3.5-mini

gemma-2-9b

Llama-3.1-8B-Instruct

Llama-3.2-3B-Instruct


## Models


![Figure 18](articles/a49/images/a49-010.png)

Figure 18. Heatmap visualizing the performance comparison of seven language models (Qwen2.5-3B- Instruct, Qwen2.5-7B-Instruct, Gemma-2-2b, Gemma-2-9b, Llama-3.1-8B-Instruct, Llama-3.2-3B-Instruct, and Phi-3.5-mini) across 80 topics in the Mobile-MMLU dataset. Color intensity indicates performance score, with darker blue representing higher accuracy.

Technical Report | March 27, 2025 | 34
