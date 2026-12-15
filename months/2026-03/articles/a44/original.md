# From Feedback to Failure: Automated Android Performance Issue Reproduction

ZHENGQUAN LI, The Hong Kong University of Science and Technology (Guangzhou), China

ZHENHAO LI, York University, Canada

SIDONG FENG, Monash University, Australia

CUIYUN GAO, Harbin Institute of Technology, China

TAO ZHANG, Macau University of Science and Technology, China

ZISHUO DING, The Hong Kong University of Science and Technology (Guangzhou), China

Mobile application performance is a vital factor for user experience. Yet, performance issues are notoriously difficult to detect in development environments, where they often manifest less conspicuously, making their diagnosis more challenging. In this setting, app reviews from users with diverse device configurations can provide timely and context-rich information about emerging performance issues. However, unlike structured bug reports, app reviews are written by end-users and tend to be more ambiguous, with individual reviews often providing only partial descriptions of the underlying issue. To bridge this gap, we present RevPerf, the first approach to automatically reproduce mobile application performance issues by leveraging and synthesizing information from app reviews. RevPerf retrieves complementary reviews via semantic retrieval and uses prompt engineering to integrate them, enriching the original review with performance issue details. An execution agent is then employed to generate and execute commands to reproduce the issue. After executing all necessary steps, the system incorporates multifaceted detection methods to identify performance issues by monitoring Android logs, GUI changes, and system resource utilization during the reproduction process. Experimental results demonstrate that our proposed framework achieves a 72.73% success rate in reproducing performance issues on the constructed dataset, outperforming the best baseline by 27.28%.

ACM Reference Format:

Zhengquan Li, Zhenhao Li, Sidong Feng, Cuiyun Gao, Tao Zhang, and Zishuo Ding. 2026. From Feedback to Failure: Automated Android Performance Issue Reproduction. In Proceedings of . ACM, New York, NY, USA, 22 pages. https://doi.org/10.1145/nnnnnnn.nnnnnnn

## 1 Introduction

Mobile applications have become integral to daily life, with Android alone serving over three billion users globally [18]. Application performance is critical to user experience [38, 57], as performance issues such as responsiveness delays [19, 32, 39], excessive battery drain [14, 15], or redundant memory usage [25, 52] can severely degrade user satisfaction [23, 44, 45].

Authors’ Contact Information: Zhengquan Li, The Hong Kong University of Science and Technology (Guangzhou), Guangzhou, Guangdong, China; Zhenhao Li, York University, Toronto, Canada; Sidong Feng, Monash University, Melbourne, Australia; Cuiyun Gao, Harbin Institute of Technology, Shenzhen, China; Tao Zhang, Macau University of Science and Technology, Macau, China; Zishuo Ding, The Hong Kong University of Science and Technology (Guangzhou), Guangzhou, Guangdong, China.

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org.

,

© 2026 Copyright held by the owner/author(s). Publication rights licensed to ACM.

ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM

https://doi.org/10.1145/nnnnnnn.nnnnnnn

, Vol. 1, No. 1, Article . Publication date: March 2026.

![Figure 1](images/a44-001.png)

While performance issues in Android apps have received significant attention in current software engineering research [43, 57], the reproduction of performance issues remains a challenge due to multiple reasons. Performance issues often exhibit intermittent manifestation and stem from complex factors [38, 42], compounded by Android’s fragmentation across different environments [18]. Many issues only emerge under specific operational scenarios [31, 58], making stable reproduction in laboratory settings exceedingly difficult. Due to constraints on testing resources and time, developers cannot cover all potential performance issues during development phases. Collectively, these factors make manual performance debugging and issue reproduction arduous, requiring substantial human expertise and time [38].

In this context, the vast corpus of user reviews accumulated in app stores provides a vital way for developers to detect performance issues. These reviews provide direct, in-the-field feedback from users experiencing real-world issues and often contain rich, albeit unstructured, information about functional bugs, user experience, and performance problems [48, 54]. A real-world example from the Markor [9] app is illustrated in Fig. 1, where a user complains that file reading times are significantly longer compared to other applications. When testing a 3MB file in Markor and examining the corresponding Android system logs, we observed that activity creation, which encompasses the file reading process, takes over 3 seconds. This finding in the logs confirms the user’s complaint and provides objective evidence of performance degradation. Analyzing user reviews has become a common approach for bug reproduction [22, 47]. Early work like RepRev [35] used natural language processing (NLP) to extract information from reviews for crash bug reproduction. Recent advances have incorporated LLMs into this process, with tools like AdbGPT [21], ReBL [55], and ReActDroid [27] demonstrating the potential of LLM-based bug reproduction frameworks.

However, existing automated bug reproduction frameworks primarily focus on crash issues [61, 62] and functional bugs [16, 55], neglecting performance issues. This oversight stems from three main limitations. First, existing automated bug reproduction datasets [53, 60–62] predominantly focus on crash and functional bugs, leaving a scarcity of datasets for performance issues. Second, existing performance issue detection methods [34, 43, 50] target individual issue categories with specialized metrics, such as frame latency for lag [43] and power anomalies for energy issues [37], lacking a unified approach that generalizes across diverse performance issues. This fragmentation also complicates LLM-based automation, which must navigate multiple specialized tools and interpret heterogeneous diagnostic outputs.

Motivated by these gaps, we conduct manual analysis on our collected dataset to identify three key challenges (see Section 2.3 for details) in leveraging LLMs to reproduce and detect performance issues. The first challenge is the lack of structured and sufficient context in user reviews. User reviews are written by non-technical users who do not follow any structured format and often include noisy content such as emotional expressions, praise, or complaints unrelated to the issue itself. Moreover, unlike formal bug reports, user reviews often omit critical technical details such as the specific UI screens involved. The second challenge involves hidden environmental and workload dependencies. Performance issues can depend on specific runtime conditions that remain implicit in reviews. These include complex user interactions (e.g., rapid typing, repeated rotations) as well as system-level and in-app configurations. Successful reproduction requires configuring these settings appropriately and executing the corresponding actions correctly before performing the reproduction steps. The third challenge arises from the inherent ambiguity and subjectivity of performance complaints. Users describe issues using imprecise, non-technical terms like “slow” or “laggy”, which cannot be directly mapped to specific system metrics. Moreover, unlike crashes that produce clear failure signals, performance degradation lacks objective thresholds and manifests through diverse symptoms (e.g., UI lag, frame drops, unresponsiveness).

To address the above limitations, we propose RevPerf (Review-based Automated Performance Bug Reproduction), a novel framework for automatically reproducing and detecting performance issues from user reviews. To our knowledge, this is the first framework for automatically reproducing and detecting performance issues from user reviews. RevPerf employs a semantic-based retrieval method to gather relevant information from reviews of the same app version to enrich the original review. It then utilizes an execution agent to generate and execute commands in the Android emulator to reproduce performance issues and collect necessary information, including the log messages and system resource consumption over time. Finally, during the detection phase, it automatically combines the reports from different detection modules and the execution history to determine whether the performance issue has been triggered. Subsequently, it generates an analysis report to conclude the reproduction, reporting whether the expected performance issues were triggered.

To evaluate our framework, we construct a dataset of 95,067 app reviews, including 616 high-quality reviews validated by developer responses or GitHub issues. Among these high-quality reviews, 55 were manually verified to contain reproducible performance issues by the authors. We then conducted a series of experiments by applying RevPerf to this dataset to assess its performance across multiple dimensions. In the results, RevPerf successfully reproduces 40 of the 55 performance issues, achieving a 72.73% success rate. The average reproduction time was 146.66 seconds, demonstrating the framework’s efficiency in extracting performance issues and executing reproduction steps. Furthermore, we conducted an ablation study to evaluate the contribution of each component. The experimental results demonstrate the robustness and effectiveness of our framework for reproducing performance issues.

The contributions of this paper are as follows:

- We conduct an empirical study on the collected app reviews and identify several key challenges in reproducing performance issues from them. Based on this analysis, we construct a dataset of 55 reviews with manually reproduced performance issues. This dataset is available to support future research [11].

- We propose RevPerf, the first framework to automatically reproduce performance issues from app reviews. RevPerf employs a semantic-based retrieval method to enrich the information of the target user review, and three detection approaches to detect different types of performance issues.

- We conduct extensive experiments to evaluate our framework on the constructed dataset. RevPerf achieves a 72.73% success rate (40/55), outperforming the best baseline by 27.28%, with an average reproduction time of 146.66 seconds.

## 2 Preliminary Study of Performance Issue Reproduction from Reviews

Given the limited research [57] on leveraging app reviews to reproduce performance issues, we conduct a preliminary study to better understand the characteristics of such issues in mobile applications and the challenges of reproducing them from user feedback.

### 2.1 Data Collection

#### 2.1.1 Studied Apps

We start by collecting apps referenced in recent studies on automated bug reproduction [21, 27, 55, 56] and widely used in crash or functional bug reproduction datasets [53, 61, 62]. We then select apps based on two criteria: (i) they are actively maintained on Google Play and have at least 1,000 user reviews, and (ii) they are open-source on GitHub, with accessible historical versions and runnable builds on Android emulators.

This process yields a set of 29 open-source apps spanning multiple categories, including Markor (note-taking) [9], AnkiDroid (flashcard learning) [2], and others.

#### 2.1.2 Developer-Attended Reviews

Unlike prior work [35] that treats all user reviews as a monolithic source of feedback, we focus on a curated subset: developer-attended reviews. These are reviews that have either received a developer reply on Google Play or have been referenced in GitHub issues. Such reviews highlight performance problems that are not only visible to users but also recognized by developers as important and actionable. Specifically, we first collect all user reviews using the google-play-scraper library [7], resulting in 95,067 reviews from the previously studied 29 apps. We then filter the reviews to retain only those related to performance issues, using a list of 43 keywords derived from prior work [45, 57] and expanded through manual inspection. Reviews containing at least one keyword are selected, reducing the dataset to 5,661 entries.

While keyword filtering helps reduce irrelevant content, it may still yield false positives [35, 57]. To improve accuracy, we employ Llama3.3:70b [24] to further filter reviews that describe performance issues. We ask the LLM to identify reviews mentioning performance-related problems based on the definitions from previous research [38, 40, 45, 57]. This step results in 3,094 performance-related reviews. One of the authors manually verifies a random sample of 200 filtered reviews and repeats such process three times. Overall, 98.7% of the examined reviews are related to performance issues.

Finally, the dataset consists of 623 reviews from 29 apps, including 576 with developer replies and 47 referenced in GitHub issues. These reviews reflect developer-recognized cases with higher potential for reproduction.

### 2.2 Manual Characterization of Performance Issue Reviews

Based on the collected developer-attended reviews, we conduct a manual examination to bridge the gap between unstructured descriptions and a systematic categorization that can support both diagnosis and reproduction of performance issues.

#### 2.2.1 Methodology of Manual Analysis

Similar to prior work [57], two authors are involved as annotators, and our manual study process consists of three steps:

Step 1: The first annotator reviews 623 reviews and notes key elements such as performance symptoms (e.g., lag) and proposes an initial set of categories to describe performance issues grounded in a performance taxonomy established by prior research [33, 38, 45]. Note that during this process, seven reviews initially selected are excluded, as they either express feature requests or report problems related to other software. This filtering results in a final dataset of 616 reviews.

Step 2: A second annotator reviews the initially proposed categories. The category refinement process is informed by prior studies [40, 57] on app reviews and considers factors relevant to issue reproduction, such as specific triggers, or observable conditions.

Step 3: The two annotators independently label each review using the finalized categories. In addition to issue types, they also annotate reproduction-relevant traits when present. All disagreements are resolved through discussion. To ensure the reliability of our annotation process, we compute Cohen’s κ coefficient, which yields a value of 0.7581 across the categories, indicating substantial agreement between the annotators.

#### 2.2.2 A Categorization of Performance Issues

As a result, three principal categories are distinguished on the basis of their modes of reproduction:

Slow Interaction and Delayed Response. This category includes UI animation lag, slow loading or processing time, and delays in functional response that negatively affect user experience. These issues typically do not block functionality but cause noticeable delays that exceed user expectations. Users often identify such problems by comparing them to previous usage patterns, earlier application versions (i.e., performance regressions), or similar applications (cf. Fig. 1). For example, a user from the messaging application QKSMS reported “App was great until my phone updated it yesterday automatically. Now when I type enough to go to a new line, it doesn’t automatically scroll down until I pause typing for a second, so until I manually stop, I’m typing blind. ...” These issues may happen when operations that require heavy computation or processing occur on the main UI thread (the target thread responsible for updating the interface). While such UI lags stem from diverse root causes, they often yield consistent system log patterns, as the Android framework records most rendering disruptions through standardized alerts (e.g., Choreographer frame-drop warnings). In terms of loading and processing issues, system logs offer precise timing information regarding the execution durations of various tasks, as demonstrated in Fig. 1.

App Freezing and Unresponsiveness. This category covers more severe issues that impair app stability or even functionality. It includes Application Not Responding (ANR) events, interface freezing, and functional failures. Unlike the responsiveness delays in the previous category, these issues render the app or its specific component completely unresponsive, often for more than 5 seconds [3]. For instance, a user reported a usability issue in an app review for the podcast application AntennaPod, stating, “During playback pause play button stops working after screen off and on.” This bug prevents the user from managing playback directly from the main interface. Fig. 2 also shows an ANR event in the AnkiDroid [2] app, where the app becomes unresponsive to user input. We classify such critical degradation under this category.

Excessive Resource Consumption. This category captures performance issues related to inefficient use of device resources, such as CPU and memory. High CPU usage may indicate unnecessary or inefficient computation, while increased memory usage can suggest poor memory management (e.g., memory leaks). Battery drain and network data overuse are also reported by users in reviews. A real example from SMS app QKSMS [10] is shown in Fig. 3, memory usage may rise continuously in memory leak scenarios, especially when certain operations are repeated, indicating improper resource cleanup. When the heap memory usage exceeds the predefined limit in the emulator, the app will be terminated by the Android system. To identify such anomalies, it is essential to track resource fluctuations throughout the reproduction sequence. By correlating each reproduction step with its corresponding resource footprint, one can determine whether specific operations lead to abnormal consumption patterns.

Fig. 4 illustrates the distribution of performance issue categories across the 616 developer-attended reviews. Among them, App Freezing and Unresponsiveness issues are the most commonly reported, followed by Slow Interaction and Delayed Response issues, and Excessive Resource Consumption issues. Notably, a substantial number of reviews fall into multiple categories, indicating that many performance issues are multi-dimensional. For example, 141 reviews report problems related to both slowness and unresponsiveness, while 9 reviews are labeled with all three categories. This indicates that a single code issue can lead to multi-dimensional performance problems, spanning multiple categories. This overlap highlights the complexity of user-perceived performance issues and suggests that effective reproduction and diagnosis often require reasoning across multiple performance aspects.

![Figure 2 and 3](images/a44-002.png)



![Figure 4](images/a44-003.png)

### 2.3 Challenges and Implications for Reproducing Performance Issues

In this section, we summarize the key challenges identified through our manual analysis and discuss their implications for automated reproduction and detection. These challenges arise not only from the content and quality of the user reviews themselves but also from the inherent nature of performance problems, which are often environment-dependent, vaguely described, and multi-dimensional.

Challenge 1: Lack of Structured and Sufficient Context. User reviews are often noisy, brief, and high-level, lacking the structured information needed to support reproduction [35, 57]. Unlike formal issue reports, which may include step-by-step instructions, affected components, or expected behavior, user reviews tend to describe symptoms in vague terms. This is largely due to users’ limited technical background and the informal nature of app store feedback. For example, as shown in Fig. 1, a user reports that the Markor app “struggles with files over 1MB – experiencing lag and even crashes,” but omits key contextual information such as the UI screen involved, the actions taken prior to the lag, or the exact reproduction conditions. Without such details, it is difficult to recreate the issue reliably.

Implication: Effective reproduction frameworks cannot rely on a single, isolated review. They must incorporate mechanisms to infer or enrich missing context. This challenge also calls for advanced natural language processing techniques to extract and interpret reproduction-relevant information from noisy and incomplete user feedback.

Challenge 2: Hidden and Complex Environmental and Workload Dependencies. While examining the app reviews, we also observe that the performance issues reported in user reviews are dependent on specific runtime conditions, such as device settings, network quality, or user workload. These dependencies often remain implicit or vaguely described and span a range of factors: (i) complex user interactions, such as rapid typing or repeated screen rotation, which are challenging to model or automate; and (ii) system and application settings, such as system-level accessibility options (e.g., the “Remove animations” toggle) and in-app UI theme configurations (e.g., light and dark mode), which can significantly alter an application’s runtime behavior.

![Figure 5](images/a44-004.png)

Implication: Reproduction frameworks must consider both observable and implicit contextual factors. This involves checking system conditions before execution and simulating realistic workloads, rather than merely replaying static user actions.

Challenge 3: Ambiguity and Subjectivity in Performance Complaints. Unlike crash bugs that produce clear and deterministic failure signals [21, 55], performance issues are often ambiguous and highly subjective [45]. This ambiguity appears in three main forms:

(i) Subjective user language: Our analysis shows that users tend to describe problems and actions using non-technical terms such as “slow”, “hang”, or “hot” (e.g., overheating or battery drain). These terms lack specificity and introduce a semantic gap that makes it difficult to directly map the descriptions to concrete system metrics.

(ii) Absence of a clear failure signal: Performance issues in reviews typically do not produce binary indicators. Instead, they are characterized by degradation relative to user expectations, such as slower behavior compared to previous usage patterns, earlier versions, or peer applications. Meanwhile, a single symptom is often insufficient to confirm the presence of a performance issue. For instance, a delayed response time might be caused by expected computation demands rather than an underlying performance problem.

(iii) Multi-faceted manifestations: Performance problems can manifest through a wide variety of symptoms, such as UI lag, frame drops, or unresponsiveness. These symptoms differ in severity, visibility, and root cause, making it difficult for any single detection strategy to capture them all. Furthermore, a single underlying performance issue may exhibit multiple concurrent symptoms. Our analysis found that 29.22% (180/616) of the reviews mentioned multiple types of issues within a single report. This multiplicity increases the difficulty of detection, as tools limited to identifying a single performance signal may overlook the broader problem.

Implication: To handle the inherent ambiguity of performance complaints [57], reproduction tools must adopt diverse detection strategies and establish performance baselines. Relying on a single fixed error pattern is insufficient. Instead, frameworks should interpret subjective user feedback, monitor multiple performance dimensions, and correlate varied symptoms to determine whether an issue truly exists.

## 3 Approach

To address the identified challenges in reproducing performance issues from user reviews, we propose RevPerf that automatically analyzes, reproduces, and diagnoses performance problems in Android applications using user feedback.

### 3.1 Approach Overview

As shown in Fig. 5, RevPerf consists of three main stages: Review Augmentation, Feedback-Driven Execution, and Performance Issue Detection. Given a user review, RevPerf retrieves related reviews and app descriptions to provide context. It then generates and executes a sequence of commands in an Android emulator, refining actions based on emulator feedback to improve reproduction success. During the Issue Detection stage, RevPerf collects runtime data (e.g., log messages, system resource, UI state) and uses an Issue Detector to identify performance issues. If successful, it outputs a structured report detailing the issue. Otherwise, it returns a diagnostic explanation for further refinement or manual inspection.

### 3.2 Review Augmentation

Although user reviews often contain noise and informal language, prior studies [35, 57] have shown that they still carry valuable information. Therefore, to address the lack of structured and sufficient context (Challenge 1), we design a review augmentation module, ReviewAggregator, that enriches the original review with contextual information. The goal is to help the LLM better understand the performance issue by incorporating similar reports and app-specific knowledge.

The first step is a semantics-based retrieval process, where the original review is encoded into a vector using a pre-trained embedding model. We then identify the top-k most similar reviews based on cosine similarity from the same app version as potential candidates. Note that we limit the retrieval to the same version because such reviews are more likely to describe the same underlying issue and share a consistent execution context, and thus avoiding inconsistencies caused by feature changes or UI updates.

In the second step, we further filter these candidate samples to reduce potential noise, as previous studies have demonstrated that irrelevant or noisy context can negatively impact the performance of reproduction [26, 63]. Specifically, we employ an LLM to assess the relevance of each candidate to the original review. The LLM is prompted with simple criteria to determine if the candidate review shares the same issue topic, exhibits content overlap, and contains new information. If a candidate review meets these criteria, it is finally selected as a relevant sample.

The selected relevant reviews, along with the original review and essential context, are incorporated into a prompt and fed to the LLM to generate an enriched review with free-form analysis. This analysis provides a consolidated summary of the original and retrieved reviews, and extracts key issue characteristics such as the performance symptom (e.g., UI lag, app freeze) and potential triggers (e.g., after an update, during video playback). The analysis provides the execution agent (cf. Section 3.3) with basic descriptions of the target app and prerequisite knowledge, including usernames and passwords required for login. The app descriptions help the execution agent identify target apps when users do not explicitly mention the app name in their reviews, while the prerequisite knowledge enables the agent to access the app using preset account information. This enriched review provides comprehensive information to facilitate more accurate and efficient reproduction of performance issues during the execution stage.

### 3.3 Feedback-Driven Execution

In this stage, we employ an execution agent based on the iterative “Observation–Thought–Action” paradigm [27, 59] to simulate user interactions within an Android emulator. While this paradigm is well-established in the literature, our primary contribution lies in three key enhancements aimed at addressing Challenge 2 (complex environmental and workload dependencies) and Challenge 3 (ambiguous and subjective performance complaints): (i) an expanded set of actions to simulate complex user interactions, (ii) mechanisms to interpret and enforce environmental constraints from the review, and (iii) a runtime tracing component for continuous system monitoring.

#### 3.3.1 Observation

In the Observation phase, the agent collects various contextual information, including the current GUI hierarchy (in XML format), the enriched review from the previous Review Augmentation stage, and a list of available operations. In subsequent iterations, additional context, such as past actions, emulator feedback, and current task status, is incorporated to assist the agent in adjusting the execution plan and determining the next command to execute.

#### 3.3.2 Thought

The Thought phase is the primary decision-making stage. In this phase, the agent interprets observations and generates the next command in textual form, which is then passed to the Action phase for execution. In each iteration, the agent plans its next action based on the review-reported trigger action (and its UI context), the execution history, and the UI states explored so far. The review-reported trigger action and its UI context are inserted into the execution agent’s initial prompt as the key information for reproduction. For the execution history and the UI states explored so far, we maintain an agent–emulator interaction log that accumulates all past actions and outcomes and is appended to the prompt at each iteration as context for the current reasoning step. The same prompt template also explicitly includes guidelines that instruct the agent to consult the original review for any required settings, including system-level and in-app settings, before navigating to the target screen to perform the trigger action. If the review specifies such settings, the agent applies them first. Otherwise, it proceeds directly with planning and reproducing the issue. Once the agent reaches the target screen, its goal shifts to plan the review-reported action sequence (e.g., entering a value in a text field and tapping the corresponding button) and generate the corresponding commands. Following previous study [55], the agent further leverages execution feedback to adapt its strategy : if an action fails to execute as expected, it explores alternative UI elements or backtracks to previously visited UI states. Failed attempts are logged to avoid redundant actions.

Additionally, the agent monitors for two key conditions to transition to the Issue Detection Phase: (1) when the current GUI state matches the performance issue description from the review, indicating potential issue manifestation, or (2) when all reproduction steps have been successfully executed, requiring verification of whether the performance issue has been triggered.

#### 3.3.3 Action

In the Action phase, the agent parses and validates the generated command from the Thought phase, then executes it in the emulator using a set of predefined operations. Following previous frameworks [27, 55], we implemented ten basic actions, including `restart`, `scroll`, `rotate`, `back`, `swipe`, `multiple_selection`, `navigate_up`, `click`, `long_click`, `set_text`.

Note that to generate commands that support complex interaction scenarios, we extend the action set with additional commands such as `wait`, `input_long_text`, `open_app_drawer`, `lock_screen`, and `unlock_screen`, enabling it to handle behaviors involving delayed responses, cross-app transitions, and large-scale text input. The `input_long_text` instruction inputs extremely long text sequences (2,000,000 characters) to expose potential performance bottlenecks in applications with inefficient text processing, referring to the relevant documentation [5]. Moreover, `open_app_drawer` allows the agent to switch from the foreground app to the App Drawer for cross-app switching. Notably, RevPerf records changes in system resource usage, log messages, and UI states throughout execution. We describe these monitoring signals in detail in Section 3.4.1.

### 3.4 Issue Detection

Once the execution process is complete, RevPerf transitions to the Issue Detection stage, where it determines whether a performance issue has occurred based on runtime data collected during execution. The central task here is to address Challenge 3: ambiguity and subjectivity in performance complaints, which distinguishes this work from crash-focused reproduction that relies on explicit failure signals. To tackle such challenges, we design an Issue Detector that integrates three complementary analyzers: a LogAnalyzer for analyzing log messages, a ResourceDiagnoser for evaluating runtime metrics, and a UIInspector for examining visual state changes. This multifaceted approach enables flexible and reliable diagnosis by correlating varied and often subtle symptoms, moving beyond the limitations of fixed error patterns. Specifically, we integrate the execution agent with an ADB-based monitoring mechanism that continuously collects runtime signals, including log messages, UI state transitions, and system metrics (e.g., heap usage, CPU utilization, memory usage, swap usage, and the number of active activities). These data streams provide a comprehensive view of the app’s runtime behavior and are forwarded to the Issue Detector for analysis.

#### 3.4.1 Design of the Integrated Analyzers

Below, we detail how each analyzer targets a distinct class of performance symptoms and contributes complementary evidence to support the detection process:

(i) LogAnalyzer identifies anomalous entries and system warnings that are indicative of performance issues. RevPerf captures Android log messages using Logcat [8] to obtain system- and application-level information during the action stage. These logs include developer-inserted messages, activity lifecycle events, and function-level execution details. For mobile applications, logs are particularly valuable as they provide a chronological record of runtime events that capture both system-level and app-specific behaviors. Since performance issues often manifest as subtle deviations from normal usage patterns rather than explicit failures (Challenge 3), this sequential data is essential for robust issue detection.

Inspired by the widespread use of log-based anomaly detection, our LogAnalyzer leverages an LLM to interpret log context and detect abnormal sequences. This enables it to uncover critical symptoms, such as skipped frame warnings, rendering delays, or ANRs, that might otherwise be overlooked. Figure 6 shows a real example from a two-factor authentication app Aegis, where the LogAnalyzer successfully correlates log entries with lag frames observed during runtime.

![Figure 6](images/a44-005.png)

(ii) ResourceDiagnoser analyzes runtime metrics (e.g., heap usage, CPU utilization, and live Activity instance count) to detect anomalous behaviors over time. Specifically, it records per-action resource usage to form temporal sequences of metrics, and leverages an LLM to evaluate whether these sequences exhibit sustained growth that may indicate issues such as memory leaks. More generally, this approach enables ResourceDiagnoser to surface a broad range of abnormal trends beyond memory leaks (e.g., an activity count that keeps increasing under repeated back-and-forth operations and atypical memory-related indicators reported by `dumpsys meminfo`).

(iii) UIInspector analyzes the evolution of UI states during execution. It compares UI hierarchy before and after each action to detect visual symptoms such as UI stalling, unresponsive interfaces, or abnormal state transitions. This component is particularly useful for capturing issues that are directly observable from the GUI, complementing log- and resource-based evidence.

![Figure 7](images/a44-006.png)

#### 3.4.2 Design of Detection Prompts

Each analyzer employs a standardized template that incorporates distinct background knowledge and instructions to guide the LLM in identifying and analyzing issues. As shown in Fig. 7, every prompt consists of five sections: Task Overview, Background Knowledge, Chain of Thought Prompting, Examples of Successful and Failed Outputs, and Enriched Review. This prompt structure enables the LLM to understand the task and produce a formatted output for subsequent parsing. We begin with a concise task description to provide the LLM with an initial understanding. Next, by incorporating unique background knowledge for different analyzers, we guide the agent in recognizing performance issues in the logs, UI changes, and system resource changes. LogAnalyzer’s template includes background knowledge related to the logs. For the ResourceDiagnoser, the prompt incorporates an introduction to the meaning of each metric derived from ADB commands. The background knowledge in the prompt of the UIInspector contains GUI analysis prerequisites. Additionally, we provide examples of successful and failed output formats. The parsing function processes these formatted outputs to extract detection results, including performance issue trigger status, specific error types, and complete analysis reports. The Issue Detector validates these reports to generate the final assessment.

When a performance issue is successfully detected and corresponding evidence is found, the Issue Detector outputs a comprehensive reproduction report. This report includes the type of performance issue, the total number of operations executed during reproduction, the total duration of the reproduction process, the evidence confirming successful reproduction, and the associated analysis process. Such evidence may include a set of resource utilization records pertinent to the performance issue, relevant rendering logs, or observed changes in the GUI state (e.g., before and after the presumed trigger), among other indicators. After three consecutive failed reports from all analyzers, the framework terminates the reproduction process and generates a failure analysis report to reduce inference costs and prevent indefinite execution.

## 4 Experiment

### 4.1 Experiment Dataset

Based on our collected dataset of 616 high-quality app reviews, we construct a set of performance issues that can be successfully reproduced in an emulator environment. However, not all review-described issues can be reproduced reliably. For several apps (e.g., Vespucci, WikiMed, and Open Food Facts), the corresponding historical versions are no longer obtainable. For others (e.g., Nextcloud and WordPress), many performance issues depend on specific user data and interactions with remote server-side services. We therefore manually validate each candidate by downloading the APK version mentioned in the review and reproducing the reported behavior in an emulator. This process yields 55 reproducible cases, which we use to evaluate RevPerf.

### 4.2 Implementation

All experiments were performed on a MacBook Air featuring an Apple M1 chip, 16 GB of RAM, and 256 GB of storage, running macOS version 15.4.1. We utilized Gemini-2.5-Flash as the core LLM for each agent. The maximum input length for the LLM during the reproduction process was limited to 10,000 tokens, while this limit was increased to 50,000 tokens for generating reports in the Issue Detector. We have implemented a conversation compression mechanism to handle cases where LLM-simulator interaction history exceeds the model’s input token limits, based on related research [55]. When retrieving similar samples for the target review, the number of candidate samples k was set to 10. For semantic-based retrieval, we employed the sentence_transformers library [12] with the pre-trained paraphrase-MiniLM-L6-v2 [51] model to generate dense vector embeddings for textual data and assess similarity based on vector proximity. Our Android experimental environment was configured using the Genymotion [6] emulator running Android version 12.1. The framework interfaces with the emulator to implement control and operations via uiautomator2 [13], a Python library for Android UI automation, and the ADB [1].

## 5 Results

In this section, we present the experimental results by answering the following two research questions (RQs). For each RQ, we describe its motivation, outline our approach, and then discuss the result.

### RQ1: How effective and efficient is RevPerf at reproducing performance issues from reviews compared with baselines?

Motivation. The goal of this RQ is to evaluate RevPerf’s performance along two key dimensions: its effectiveness in successfully reproducing real-world performance issues from user reviews, and its efficiency, measured by the time required for each successful reproduction attempt.

Approach. To assess the performance of RevPerf, we tested it on the manually reproduced dataset we have constructed in Section 4.1. Specifically, we apply RevPerf to read the original review, execute the potential steps to trigger the performance issue, and detect the issue features in the emulator by checking the logs, UI changes, and system resource usages. Following Huang et al. [27], we report the success rate, which is defined as the percentage of issues successfully reproduced within a predefined time frame (one hour). For efficiency, we measure the average processing time from review input to successful report generation for cases where issues are successfully reproduced.

![Table 1](images/a44-008.png)

After analyzing the quantitative results, we also conducted a qualitative analysis to examine our model’s performance in both successful and failed cases.

Baselines. As there are no existing baseline models that have similar functions to reproduce and detect performance issues, we adopt two recently proposed general LLM-based crash reproduction frameworks, AdbGPT [21] and ReBL [55], as our baselines. For a fair comparison, we evaluate the baselines under the same detection pipeline by attaching our unified performance-issue detector (log, UI, and resource-usage checks) to AdbGPT and ReBL, which is invoked after they complete the predicted reproduction steps. This setup also demonstrates the modularity of our detection component: it can be readily integrated into existing LLM-based bug report reproduction frameworks to provide performance-issue detection, indicating the extensibility of our approach.

Results. In terms of effectiveness, RevPerf achieves a 72.73% success rate in reproducing performance issues, outperforming the best baseline ReBL by 27.28%. The average reproduction time is 146.66 seconds. The detailed results are shown in Table 1. RevPerf successfully reproduced 40 out of 55 performance issues. This performance highlights the ability of our framework to capture key information from app reviews and detecting their existence by monitoring the logs, system usage history, and GUI changes in the screen. In comparison, AdbGPT reproduced only 5 out of 55 issues (9.1%) with an average time of 55.23 seconds, while ReBL reproduced 25 issues (45.45%) with an average time of 116.72 seconds. AdbGPT struggled on most cases because its reproduction capability relies heavily on the completeness and quality of the input review text, whereas app reviews are typically incomplete and ambiguous. Although ReBL achieved a higher success rate than AdbGPT, it still fell short of RevPerf, primarily because it misses actions required for background and cross-app behaviors (e.g., lock/unlock, switching via the App Drawer, and resuming from the background). Moreover, ReBL does not leverage information from related reviews to enrich the execution context, which further limits its ability to reproduce performance issues reported in reviews. To better understand where RevPerf falls short, we next conduct a detailed analysis of the failure cases and summarize the key reasons why reproduction did not succeed.

Analysis on failed reproductions. RevPerf failed to reproduce 15 performance issues from reviews, which we attribute to several reasons encountered during the experiments:

![Figure 8](images/a44-007.png)

First, 11 of the failed performance issues mentioned in the reviews could not be reproduced by our framework because the reproduction requires a series of rapid, consecutive operations without delays. For example, performance issue Kiwix#2, shown in Fig. 8, reported a software freezing problem that can be reproduced by rapidly inputting words into the search box using a virtual keyboard. Similarly, QKSMS#2 presents the same challenge where users reported input lag when typing rapidly using the virtual keyboard. While this issue can be successfully reproduced manually, existing frameworks often rely on functions such as `set_text` or `adb input text` to inject a sequence of characters in a single call, rather than typing through the Input Method Editor (IME) as a real user would. In the future, this can be addressed by developing a specific simulation module that can realistically simulate human-like rapid virtual keyboard typing.

Second, three performance issues can only be effectively detected through the comparison between different app versions. An example is illustrated in Fig. 8. For performance issue AntennaPod#2, the user reported that a new update decreased the subscription refreshing speed. During manual reproduction, testers could detect this issue by comparing the time taken to update the same list across different app versions. However, automated reproduction of this entire process is challenging as it significantly increases operational complexity by doubling the required operations, introducing software version management through installation and uninstallation processes, and requiring the capture of corresponding key logs from different locations within extensive log data. We plan to introduce multi-simulator control mechanisms to reproduce the same operations across different software versions, enabling more complex comparative analysis.

Finally, one performance issue reproduction failure is caused by dynamic interface rendering in the app. Issue Aegis#2 reported that “The app keeps crashing and lagging after I added icons to all entries. I had to clear storage and add my accounts again. This is terrible.” During automated reproduction, the framework is supposed to select an image from the gallery app as the icon for each entry. However, the current framework relies on the AccessibilityService APIs to acquire UI information, and it fails to identify gallery UI elements because the gallery interface is rendered directly on the Canvas [4].

![Table 2](images/a44-009.png)

The efficiency of our framework is measured by the time required to reproduce the issues, shown in Table 1. We record the whole process from reading the review to outputting the report. Human denotes the average time spent by the two authors on manual reproduction, which is 88.41 seconds. Our framework takes an average of 146.66 seconds to finish the whole process, as it involves three main phases, and each phase involving the calling of LLMs. As shown in Table 2, the Feedback-Driven Execution accounts for the majority of the time consumption. AdbGPT and ReBL achieved average reproduction times of 55.23 and 116.72 seconds, respectively, because they only reproduced relatively simple performance issues. To the best of our knowledge, prior work has rarely explored leveraging app reviews to reproduce and detect performance issues, and this result demonstrates the potential for mining app reviews for automated performance issue reproduction.

### RQ2: How does each design component of RevPerf contribute to its overall effectiveness?

Motivation. In this RQ, we aim to evaluate the impact of each component on the overall performance of RevPerf. Given that RevPerf integrates several modules different from crash reproduction frameworks [21, 27, 55], we plan to remove or replace the components, including the ReviewAggregator, LogAnalyzer, UIInspector, and ResourceDiagnoser.

Approach. The ablation study is conducted by systematically disabling or simplifying key components of RevPerf and measuring the change in reproduction success. Specifically, we consider the following variants: RevPerf_RA, RevPerf_RA(VF), RevPerf_LA, RevPerf_RD, and RevPerf_UI. Each variant is applied to the same dataset of 55 performance issues evaluated in RQ1.

- RevPerf_RA: In this variant, we remove the entire ReviewAggregator and use the original reviews along with the essential context as input to reproduce performance issues. This context includes the preset login information in the app and a simple description indicating the current app.

- RevPerf_RA(VF): In this variant, we disable the version-based filter from the ReviewAggregator. This removal allows candidate reviews from other app versions to be included as contextual information for the original reviews.

- RevPerf_LA: In this setting, we remove the LogAnalyzer from the framework to test its impact on RevPerf’s performance.

- RevPerf_RD: In this variant, we remove the ResourceDiagnoser from the framework, testing its impact on the performance of RevPerf.

- RevPerf_UI: In this variant, we disable the UIInspector by removing its method description to prevent the execution agent from calling this method. Additionally, since GUI changes are present in the execution history which is sent from the execution agent to the Issue Detector, we explicitly instruct the Issue Detector not to use GUI changes as evidence. Instead, it must rely on findings from the other two analyzers.

Result. Each component has its contribution to the overall performance of RevPerf. The experiment results show that removing any single component degrades the overall performance of RevPerf. Table 3 compares the ablation results with the original RevPerf in terms of effectiveness and efficiency.

![Table 3](images/a44-010.png)

Removing the ReviewAggregator component resulted in a trade-off between effectiveness and efficiency due to the lack of the first stage. The success rate dropped from 72.73% (40/55) to 61.82% (34/55) (15.00% relative decrease), while the average reproduction time decreased from 146.66s to 134.28s (8.45% faster). When the version-based filtering is disabled in the ReviewAggregator, the results become even worse than removing the whole module. Candidate reviews from other versions may be unrelated to the original review, resulting in noisy context for the reproduction. Furthermore, the longer context required more frequent LLM calls for history compression. This leads to a drop in the success rate from 72.73% (40/55) to 54.55% (30/55), which is a 25.00% relative decrease, and the average reproduction time increases from 146.66s to 175.21s, which is 19.46% longer. Removing LogAnalyzer reduced the success rate by 30.00% and decreased the average reproduction time by 0.79%. Removing ResourceDiagnoser reduced the success rate by 7.50% and increased the average reproduction time by 6.19%. Compared to the baseline, the RevPerf_UI variant resulted in a 10.00% lower success rate and took 16.18% longer to complete. To illustrate the effectiveness of RevPerf, we conduct an analysis based on the success cases.

Analysis on successful detection. First, RevPerf can identify app settings and system settings mentioned in reviews, and proactively check and correct inconsistencies between the mentioned and current settings. For example, Aegis#3 states: “It’s almost perfect but please honor my Android settings with reduced animations, or offer a setting to disable them.” These animations cannot be disabled within the app, resulting in user discomfort. During the Feedback-Driven Execution stage, RevPerf exits the app and navigates to the system settings to disable the animation, thereby providing the prerequisite for successful detection. With this adjustment, RevPerf successfully reproduced the animation-related performance issue described in the review.

Second, ReviewAggregator helps LLMs acquire richer context by retrieving other relevant reviews from the same app version. As an example, AntennaPod#1 reports: “During playback pause play button stops working after screen off and on. Must go back to Queue list and press play from there.” From this single review, we can only infer that the issue is related to playback control after the screen state changes; however, the review does not clearly specify a reproducible action sequence or the observable app behavior beyond the symptom. In this case, ReviewAggregator retrieves another review stating: “Whenever I try to use the audio controls to pause or play, the entire app stops responding. It does not crash however. When I close the app from the app list, it still continues to play in the background and I have no way of stopping the audio unless I force quit the app.” This additional review provides a more explicit action sequence and clarifies the resulting behavior (e.g., UI unresponsiveness and background playback). With the augmented context, the LLM can generate a more concrete and actionable reproduction procedure for the following execution phase.

Moreover, our framework provides detection robustness through multiple analyzers. Performance issues can be detected by multiple analyzers in specific cases. For example, while the memory leak issue in QKSMS#1 (cf. Fig. 3) is successfully detected by monitoring memory usage, LogAnalyzer can also identify logs reporting “A resource failed to call close.” Such findings demonstrate that our framework possesses complementary detection capabilities and does not rely entirely on a single component.

## 6 Discussion

In this section, we discuss failure cases encountered during manual reproduction, which we perform to construct a reproducible dataset of performance-issue reviews. We also summarize key findings from our experiments.

### 6.1 Failure Cases Study

In our collected dataset, 91.07% (561/616) of the issues still cannot be successfully reproduced by the authors due to data requirements, even though they are confirmed by developers. We attribute the failures to two reasons as follows.

The first reason is the insufficient data volume required to trigger performance issues. For example, in the messaging application QKSMS, a user reported that a conversation containing more than 18,000 messages resulted in laggy and slow performance. Manually populating such extensive content is impractical, consequently leading to our failure in reproducing similar performance issues that depend on large-scale data volumes.

The second reason is the heterogeneity of data types necessary for reproducing performance issues. During attempts to reproduce WordPress performance problems, numerous users reported lag and freezing behaviors linked to the article “block” feature. Since blocks represent core compositional elements supporting diverse content types and styling variations, we faced significant challenges in determining the precise block configurations required to replicate the reported performance degradations.

### 6.2 Insights From the Reproduction Study.

Conceptual mismatch between user reports and failure modes. User reviews are often noisy and symptom-oriented, and their wording may not match developer-defined failure modes. We illustrate this mismatch with the frequently used term “freeze”: it is an umbrella term that can indicate multiple underlying behaviors. Our manual investigation reveals that “freeze” reports may correspond to several distinct situations:

- True unresponsiveness (ANR-like behavior): the app becomes genuinely non-responsive and appears frozen.

- Long-running work on the UI without feedback: a heavy computation is executed while the UI provides no progress indicator, causing users to suspect a dead loop or hang after waiting for a long time.

- Lifecycle-driven perceived freeze: a heavy task is tightly coupled to a UI component. When the app is backgrounded, UI updates may be paused, causing the app to appear frozen even if the background task continues and potentially pausing or stalling the task itself.

- Unreliable background task execution: tasks lack of reliable background task management (e.g., retry/backoff or continuation under poor network and resource pressure), leading to intermittent execution and user-perceived freezing.

These failure semantics become evident only when we execute and observe the app behavior during manual reproduction. Consequently, keyword-based matching is insufficient. Since such ambiguity cannot be reliably resolved from review text alone, static analysis provides limited diagnostic guidance, which further highlights the importance of automated methods.

## 7 Related Work

Automated Bug Reproduction. Prior work in automated reproduction research has focused on reproducing crashes and functional issues, with notable approaches including ReCDroid/ReCDroid+ [61, 62], ReproBot [60], MACA [41], DroidScope [28], and Yakusu [20]. These methods are limited by the quality of available information resources and the complexity of target applications. To address these limitations, recent works have improved automated bug reproduction by leveraging LLM capabilities, from transforming bug reports into structured entities [21] to incorporating feedback mechanisms for enhanced accuracy [55], and ultimately enabling reproduction from minimal single-sentence descriptions [27].

To leverage more diverse types of information sources, RepRev [35] employed NLP techniques and exploration algorithms to extract crash-related entities from app reviews, achieving 69.84% reproduction success.

Android Performance Issue Analysis. Several studies have analyzed Android performance issues from different perspectives. Liu et al.[45] conducted an empirical study on 70 real-world performance bugs from popular Android applications to characterize their properties and identify common bug patterns. They validated their findings by building a static analysis tool that successfully detected 126 new performance issues. Liao et al.[38] conducted an empirical study employing app reviews to investigate the root causes of mobile app performance issues and summarized existing datasets and approaches for analyzing performance issues. Kumari et al. [33] qualitatively analyzed 385 Stack Overflow Q&A posts to formulate two distinct taxonomies that categorize performance issues and their underlying causes in Android applications. While many studies have analyzed the characteristics of performance issues from different perspectives, most existing detection tools for general use still rely on static analysis [36, 46, 49] and dynamic analysis [17, 29]. There are limited studies that explore deep learning approaches for Android performance issue detection. Jabbarvand et al. [30] employed deep learning models to observe runtime features and locate energy anomalies. Recently, a vision-based detection method [43] has been applied to detect performance issues, including GUI lags and long loading times of pictures in apps. However, these methods target specific apps and cannot be used for general detection across other apps.

## 8 Threats to Validity

Internal Validity. The inherent randomness of LLMs can introduce variability in outputs. We addressed this through multiple validation checks and structured prompt engineering. The noisy nature of user reviews can impact the accuracy of our semantic search for relevant information. This challenge is largely mitigated by a secondary, fine-grained filtering stage that also utilizes an LLM for more precise, rule-based filtering. The accuracy of data labeling poses a potential threat to the internal validity. Since we manually constructed the dataset and performed multi-class classification, the reliability of our annotation process may affect the experiment result. To mitigate this issue, we conducted initial test labeling and created a detailed guideline for the boundaries and overlapping cases. In the construction of the manually reproduced review dataset, one author attempted to reproduce 616 reviews in the simulator. To address potential misinterpretation of ambiguous review descriptions that could lead to false negatives, failed reproductions were independently validated by a second author.

External Validity. External validity is primarily concerned with dataset representativeness and the influence of the experimental environment. To enhance the generalizability of our findings, our dataset was constructed by referencing application lists from prior automated reproduction studies [21, 27, 55] and by limiting the number of reviews included from each application to ensure a more balanced selection. Nevertheless, the reproduction of performance issues is often highly sensitive to specific environmental configurations and data, meaning that results might vary across different settings despite efforts to standardize the testing environment. To obtain more complete and specific descriptions of the environment, we introduced a review augmentation phase. This phase utilizes semantics-based retrieval and LLM-based filtering to gather additional information from thematically similar review samples, thereby enabling a more detailed characterization of performance issues and their corresponding experimental environments.

## 9 Conclusion

Inspired by recent advancements in research on automated crash reproduction, this paper proposes RevPerf, a novel framework that leverages app reviews to obtain detailed descriptions of performance issues, automatically reproduce them, and flexibly detect their triggering with multiple methods. Using our curated dataset, which comprises 95,067 reviews from 29 apps, our framework RevPerf successfully reproduces 40 of 55 performance issues from app reviews. The average reproduction time observed during this process was 146.66 seconds. To the best of our knowledge, this is the first work to leverage LLMs for detecting performance issues from user reviews. This approach provides significant practical value for mobile application developers and maintenance teams by enabling them to tackle performance issues effectively and efficiently. In future work, we plan to expand RevPerf’s applicability by integrating a wider array of detection methods and enriching it with more extensive background knowledge. Future efforts will also focus on incorporating more automatically adjustable environmental parameters to simulate more realistic and diverse experimental environments.

## REFERENCES

[1] [n. d.]. Android Debug Bridge (Adb) | Android Studio. https://developer.android.com/tools/adb

[2] [n. d.]. AnkiDroid Flashcards - Apps on Google Play. https://play.google.com/store/apps/details?id=com.ichi2.anki&hl=en

[3] [n. d.]. ANRs | App Quality. https://developer.android.com/topic/performance/vitals/anr

[4] [n. d.]. Canvas | API Reference. https://developer.android.com/reference/android/graphics/Canvas

[5] [n. d.]. File Size and Length Limits | CLion. https://www.jetbrains.com/help/clion/configuring-file-size-limit.html

[6] [n. d.]. Genymotion - Android Emulator in the Cloud and for PC & Mac. https://www.genymotion.com/

[7] [n. d.]. JoMingyu/Google-Play-Scraper: Google Play Scraper for Python Inspired by <facundoolano/Google-Play-Scraper>. https://github.com/JoMingyu/google-play-scraper

[8] [n. d.]. Logcat Command-Line Tool | Android Studio. https://developer.android.com/tools/logcat

[9] [n. d.]. Markor | F-Droid - Free and Open Source Android App Repository. https://f-droid.org/packages/net.gsantner.markor/

[10] [n. d.]. QKSMS - Apps on Google Play. https://play.google.com/store/apps/details?id=com.moez.QKSMS&hl=en

[11] [n. d.]. RevPerf.

[12] [n. d.]. SentenceTransformers Documentation — Sentence Transformers Documentation. https://sbert.net/

[13] 2025. Openatx/Uiautomator2. openatx. https://github.com/openatx/uiautomator2

[14] Abhijeet Banerjee, Lee Kee Chong, Clément Ballabriga, and Abhik Roychoudhury. 2017. Energypatch: Repairing resource leaks to improve energy-efficiency of android apps. IEEE Transactions on Software Engineering 44, 5 (2017), 470–490.

[15] Antonin Carette, Mehdi Adel Ait Younes, Geoffrey Hecht, Naouel Moha, and Romain Rouvoy. 2017. Investigating the energy impact of android smells. In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER). IEEE, 115–126.

[16] Jieshan Chen, Jiamou Sun, Sidong Feng, Zhenchang Xing, Qinghua Lu, Xiwei Xu, and Chunyang Chen. 2023. Unveiling the tricks: Automated detection of dark patterns in mobile applications. In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology. 1–20.

[17] Marco Couto, João Saraiva, and João Paulo Fernandes. 2020. Energy refactorings for android in the large and in the wild. In 2020 IEEE 27th international conference on software analysis, evolution and reengineering (SANER). IEEE, 217–228.

[18] David Curry. [n. d.]. Android Statistics (2025). https://www.businessofapps.com/data/android-statistics/

[19] Umar Farooq and Zhijia Zhao. 2018. Runtimedroid: Restarting-free runtime change handling for android apps. In Proceedings of the 16th Annual International Conference on Mobile Systems, Applications, and Services. 110–122.

[20] Mattia Fazzini, Martin Prammer, Marcelo d’Amorim, and Alessandro Orso. 2018. Automatically translating bug reports into test cases for mobile apps. In Proceedings of the 27th ACM SIGSOFT International Symposium on Software Testing and Analysis. 141–152.

[21] Sidong Feng and Chunyang Chen. 2024. Prompting Is All You Need: Automated Android Bug Replay with Large Language Models. In Proceedings of the IEEE/ACM 46th International Conference on Software Engineering. ACM, Lisbon Portugal, 1–13. doi:10.1145/3597503.3608137

[22] Cuiyun Gao, Wujie Zheng, Yuetang Deng, David Lo, Jichuan Zeng, Michael R Lyu, and Irwin King. 2019. Emerging app issue identification from user feedback: Experience on wechat. In 2019 IEEE/ACM 41st International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP). IEEE, 279–288.

[23] Yi Gao, Yang Luo, Daqing Chen, Haocheng Huang, Wei Dong, Mingyuan Xia, Xue Liu, and Jiajun Bu. 2017. Every pixel counts: Fine-grained UI rendering analysis for mobile applications. In IEEE INFOCOM 2017-IEEE Conference on Computer Communications. IEEE, 1–9.

[24] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. 2024. The llama 3 herd of models. arXiv preprint arXiv:2407.21783 (2024).

[25] Sarra Habchi, Naouel Moha, and Romain Rouvoy. 2019. The rise of android code smells: Who is to blame?. In 2019 IEEE/ACM 16th International Conference on Mining Software Repositories (MSR). IEEE, 445–456.

[26] Alex Havrilla and Maia Iyer. 2024. Understanding the Effect of Noise in LLM Training Data with Algorithmic Chains of Thought. arXiv:2402.04004 [cs] doi:10.48550/arXiv.2402.04004

[27] Yuchao Huang, Junjie Wang, Zhe Liu, Mingyang Li, Song Wang, Chunyang Chen, Yuanzhe Hu, and Qing Wang. 2025. One Sentence Can Kill the Bug: Auto-replay Mobile App Crashes from One-sentence Overviews. IEEE Transactions on Software Engineering (2025), 1–15. doi:10.1109/TSE.2025.3535938

[28] Yuchao Huang, Junjie Wang, Zhe Liu, Song Wang, Chunyang Chen, Mingyang Li, and Qing Wang. 2023. Context-aware bug reproduction for mobile apps. In 2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE). IEEE, 2336–2348.

[29] Reyhaneh Jabbarvand and Sam Malek. 2017. μdroid: an energy-aware mutation testing framework for android. In Proceedings of the 2017 11th Joint Meeting on Foundations of Software Engineering. 208–219.

[30] Reyhaneh Jabbarvand, Forough Mehralian, and Sam Malek. 2020. Automated construction of energy test oracles for Android. In Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 927–938.

[31] Reyhaneh Jabbarvand, Alireza Sadeghi, Hamid Bagheri, and Sam Malek. 2016. Energy-aware test-suite minimization for android apps. In Proceedings of the 25th International Symposium on Software Testing and Analysis. 425–436.

[32] Yu Kang, Yangfan Zhou, Hui Xu, and Michael R Lyu. 2016. DiagDroid: Android performance diagnosis via anatomizing asynchronous executions. In Proceedings of the 2016 24th ACM SIGSOFT International Symposium on Foundations of Software Engineering. 410–421.

[33] Nisha Kumari, Teerath Das, and Tommi Mikkonen. 2024. An Empirical Study on Understanding Performance Issues and Causes in Android Apps. In 2024 IEEE International Conference on Source Code Analysis and Manipulation (SCAM). IEEE, Flagstaff, AZ, USA, 242–247. doi:10.1109/SCAM63643.2024.00032

[34] Zhanyao Lei, Wenhua Zhao, Zhenkai Ding, Mingyuan Xia, and Zhengwei Qi. 2022. AppSPIN: reconfiguration-based responsiveness testing and diagnosing for Android Apps. Automated Software Engineering 29, 2 (2022), 47.

[35] Shuyue Li, Jiaqi Guo, Ming Fan, Jian-Guang Lou, Qinghua Zheng, and Ting Liu. 2020. Automated Bug Reproduction from User Reviews for Android Applications. In Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering: Software Engineering in Practice. ACM, Seoul South Korea, 51–60. doi:10.1145/3377813.3381355

[36] Wenjie Li, Yanyan Jiang, Chang Xu, Yepang Liu, Xiaoxing Ma, and Jian Lü. 2019. Characterizing and detecting inefficient image displaying issues in Android apps. In 2019 IEEE 26th international conference on software analysis, evolution and reengineering (SANER). IEEE, 355–365.

[37] Xueliang Li, Yuming Yang, Yepang Liu, John P Gallagher, and Kaishun Wu. 2020. Detecting and diagnosing energy issues for mobile applications. In Proceedings of the 29th ACM SIGSOFT International Symposium on Software Testing and Analysis. 115–127.

[38] Dianshu Liao, Shidong Pan, Siyuan Yang, Yanjie Zhao, Zhenchang Xing, and Xiaoyu Sun. 2024. Automatically Analyzing Performance Issues in Android Apps: How Far Are We? arXiv:2407.05090 [cs] doi:10.48550/arXiv.2407.05090

[39] Hao Lin, Cai Liu, Zhenhua Li, Feng Qian, Mingliang Li, Ping Xiong, and Yunhao Liu. 2023. Aging or glitching? what leads to poor android responsiveness and what can we do about it? IEEE Transactions on Mobile Computing 23, 2 (2023), 1521–1533.

[40] Mario Linares-Vasquez, Christopher Vendome, Qi Luo, and Denys Poshyvanyk. 2015. How Developers Detect and Fix Performance Bottlenecks in Android Apps. In 2015 IEEE International Conference on Software Maintenance and Evolution (ICSME). IEEE, Bremen, Germany, 352–361. doi:10.1109/ICSM.2015.7332486

[41] Hui Liu, Mingzhu Shen, Jiahao Jin, and Yanjie Jiang. 2020. Automated classification of actions in bug reports of mobile apps. In Proceedings of the 29th ACM SIGSOFT International Symposium on Software Testing and Analysis. 128–140.

[42] Jierui Liu, Tianyong Wu, Jun Yan, and Jian Zhang. 2016. Fixing resource leaks in android apps with light-weight static analysis and low-overhead instrumentation. In 2016 IEEE 27th international symposium on software reliability engineering (ISSRE). IEEE, 342–352.

[43] Wei Liu, Feng Lin, Linqiang Guo, Tse-Hsun Chen, and Ahmed E Hassan. 2025. GUIWatcher: Automatically Detecting GUI Lags by Analyzing Mobile Application Screencasts. arXiv preprint arXiv:2502.04202 (2025).

[44] Yi Liu, Jue Wang, Chang Xu, Xiaoxing Ma, and Jian Lü. 2018. NavyDroid: an efficient tool of energy inefficiency problem diagnosis for Android applications. Science China Information Sciences 61 (2018), 1–20.

[45] Yepang Liu, Chang Xu, and Shing-Chi Cheung. 2014. Characterizing and detecting performance bugs for smartphone applications. In Proceedings of the 36th international conference on software engineering. 1013–1024.

[46] Yifei Lu, Minxue Pan, Yu Pei, and Xuandong Li. 2022. Detecting resource utilization bugs induced by variant lifecycles in Android. In Proceedings of the 31st ACM SIGSOFT International Symposium on Software Testing and Analysis. 642–653.

[47] Daniel Martens and Walid Maalej. 2019. Towards Understanding and Detecting Fake Reviews in App Stores. Empirical Software Engineering 24, 6 (Dec. 2019), 3316–3355. doi:10.1007/s10664-019-09706-9

[48] William Martin, Federica Sarro, Yue Jia, Yuanyuan Zhang, and Mark Harman. 2016. A survey of app store analysis for software engineering. IEEE transactions on software engineering 43, 9 (2016), 817–847.

[49] Linjie Pan, Baoquan Cui, Hao Liu, Jiwei Yan, Siqi Wang, Jun Yan, and Jian Zhang. 2020. Static asynchronous component misuse detection for Android applications. In Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 952–963.

[50] Lenin Ravindranath, Jitendra Padhye, Sharad Agarwal, Ratul Mahajan, Ian Obermiller, and Shahin Shayandeh. 2012. {AppInsight}: Mobile App Performance Monitoring in the Wild. In 10th USENIX Symposium on Operating Systems Design and Implementation (OSDI 12). 107–120.

[51] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics. http://arxiv.org/abs/1908.10084

[52] Wei Song, Mengqi Han, and Jeff Huang. 2021. IMGDroid: Detecting image loading defects in Android applications. In 2021 IEEE/ACM 43rd International Conference on Software Engineering (ICSE). IEEE, 823–834.

[53] Ting Su, Jue Wang, and Zhendong Su. 2021. Benchmarking Automated GUI Testing for Android against Real-World Bugs. In Proceedings of 29th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE). 119–130. doi:10.1145/3468264.3468620

[54] Lorenzo Villarroel, Gabriele Bavota, Barbara Russo, Rocco Oliveto, and Massimiliano Di Penta. 2016. Release planning of mobile apps based on user reviews. In Proceedings of the 38th International Conference on Software Engineering. 14–24.

[55] Dingbang Wang, Yu Zhao, Sidong Feng, Zhaoxu Zhang, William G. J. Halfond, Chunyang Chen, Xiaoxia Sun, Jiangfan Shi, and Tingting Yu. 2024. Feedback-Driven Automated Whole Bug Report Reproduction for Android Apps. In Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis. 1048–1060. arXiv:2407.05165 [cs] doi:10.1145/3650212.3680341

[56] Xinchen Wang, Pengfei Gao, Xiangxin Meng, Chao Peng, Ruida Hu, Yun Lin, and Cuiyun Gao. 2024. AEGIS: An Agent-based Framework for General Bug Reproduction from Issue Descriptions. arXiv:2411.18015 [cs] doi:10.48550/arXiv.2411.18015

[57] Zehao Wang, Wei Liu, Jinfu Chen, and Tse-Hsun (Peter) Chen. 2025. RPerf: Mining User Reviews Using Topic Modeling to Assist Performance Testing: An Industrial Experience Report. Journal of Systems and Software 222 (April 2025), 112283. doi:10.1016/j.jss.2024.112283

[58] Dacong Yan, Shengqian Yang, and Atanas Rountev. 2013. Systematic testing for resource leaks in Android applications. In 2013 IEEE 24th International Symposium on Software Reliability Engineering (ISSRE). IEEE, 411–420.

[59] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. [n. d.]. REAC T: SYNERGIZING REASONING AND ACTING IN LANGUAGE MODELS. ([n. d.]).

[60] Zhaoxu Zhang, Robert Winn, Yu Zhao, Tingting Yu, and William GJ Halfond. 2023. Automatically reproducing android bug reports using natural language processing and reinforcement learning. In Proceedings of the 32nd ACM SIGSOFT International Symposium on Software Testing and Analysis. 411–422.

[61] Yu Zhao, Ting Su, Yang Liu, Wei Zheng, Xiaoxue Wu, Ramakanth Kavuluru, William GJ Halfond, and Tingting Yu. 2022. Recdroid+: Automated end-to-end crash reproduction from bug reports for android apps. ACM Transactions on Software Engineering and Methodology (TOSEM) 31, 3 (2022), 1–33.

[62] Yu Zhao, Tingting Yu, Ting Su, Yang Liu, Wei Zheng, Jingzhi Zhang, and William GJ Halfond. 2019. Recdroid: automatically reproducing android application crashes from bug reports. In 2019 IEEE/ACM 41st International Conference on Software Engineering (ICSE). IEEE, 128–139.

[63] Zhanke Zhou, Rong Tao, Jianing Zhu, Yiwen Luo, Zengmao Wang, and Bo Han. [n. d.]. Can Language Models Perform Robust Reasoning in Chain-of-thought Prompting with Noisy Rationales? ([n. d.]).
