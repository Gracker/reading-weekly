[Source page 1]

# Android Instrumentation Testing in Continuous Integration: Practices, Patterns, and Performance

Hamid Parsazadeh Faculty of Information University of Toronto Toronto, Ontario, Canada b.parsazadeh@mail.utoronto.ca

Abstract—Android instrumentation tests—end-to-end tests that run on a device or emulator—can catch problems that simpler tests miss. However, running these tests automatically in continuous integration (CI) is often difficult because emulator setup is fragile and configurations tend to drift over time. We study how open-source Android apps run instrumentation tests in CI by analyzing 4,518 repositories that use CI (snapshot: Aug. 10, 2025). We examine CI workflow files, scripts, and build configurations to identify cases where device setup is defined in Gradle (e.g., Gradle Managed Devices). Our results answer three questions about adoption, evolution, and outcomes. First, only about one in ten repositories (481/4,518; 10.6%) run instrumentation tests in CI, typically using either reusable community components or repository-specific custom scripts to set up emulators. Second, these setups usually stay the same over time; when changes happen, projects tend to move from custom scripts toward reusable community components. Third, we study why projects change their CI setup by analyzing their commits, pull requests, and issue messages. We evaluate how different setup styles perform using GitHub Actions run- and step-level metadata (e.g., outcomes, duration, reruns, and queue delay). We find that teams often change approaches to expand test coverage, and that each approach fits different needs: community-based setups are typically the most reliable and efficient for everyday checks on new code, third-party device labs suit scheduled regression testing but can be costlier and fail more often, and custom scripting provides flexibility but is associated with more reruns. Index Terms—Android, Emulator, Instrumentation testing, Gradle Managed Devices (GMD), Continuous integration (CI), GitHub Actions, CI configurations, Mining software repositories (MSR)

arXiv:2604.03438v1  [cs.SE]  3 Apr 2026


## I. INTRODUCTION

Instrumentation tests provide end-to-end assurance for Android apps by validating behavior on devices or emulators. Despite their importance, prior research shows that Android projects often struggle to run and maintain such tests effectively at scale, with practical challenges around cost, brittleness, and environmental complexity [1]–[3]. These challenges become more pronounced in headless continuous integration (CI), where unstable execution environments and configuration drift can slow runs and contribute to nondeterministic outcomes (i.e., flakiness) [4, 5]. Although prior studies investigated CI configuration practices and pipeline evolution in open-source software (including Android) [6]–[10], there remains a lack of a clear, evidencebased understanding of how Android instrumentation tests

Safwat Hassan Faculty of Information University of Toronto Toronto, Ontario, Canada safwat.hassan@utoronto.ca

Taher A. Ghaleb Department of Computer Science Trent University Peterborough, Ontario, Canada taherghaleb@trentu.ca

are executed in CI, especially concerning which execution environments (emulator/device setups) are used and how these choices evolve over time. CI configuration mining characterizes pipelines at scale but often cannot verify instrumentationtest execution and its underlying environment from repositoryauditable evidence, while Android testing research documents testing approaches, quality, adoption, and challenges without directly characterizing observable CI execution environments or how those environment choices evolve over time [1]–[3]. We bridge this gap by linking CI automation (workflows and invoked artifacts) to build-configuration signals to identify where instrumentation tests run, how execution-environment styles evolve, and what operational trade-offs these styles entail. To address this, we investigate execution-environment patterns for instrumentation testing through a comprehensive empirical study of 4,518 open-source Android repositories that support continuous integration. The study is structured around three complementary dimensions: what is used today, how it changes over time, and why it changes and what these changes imply operationally. We first establish a baseline by identifying adoption trends, execution-environment styles, and invocation processes. Building on this baseline, we examine the evolution of execution-environment choices on the default branch over time. Finally, we analyze trade-offs among execution styles by relating observed changes to developer-facing motivations and CI operational characteristics. Specifically, we address the following three research questions (RQs).

RQ1: What are the current adoption practices for instrumentation testing in CI? We detect CI execution of instrumentation tests, classify execution-environment styles, and record invocation mechanisms when observable. We observe that instrumentation testing in CI is uncommon (481/4,518; 10.6%), with adoption mainly dominated by Community wrappers and Custom scripting.

RQ2: How do execution environments evolve over time on the default branch? We segment default-branch histories into stable “episodes” of unchanged environment styles. We observe that execution-environment configurations change infrequently, and when migrations occur, they most often go from Custom to Community.


[Source page 2]

RQ3: What drives projects to change instrumentationtest environments, and how does CI performance vary by style? We mine episode-boundary development context to infer motivations for environment changes and analyze CI run/step telemetry to compare operational profiles across styles. We observe that teams often change environments to expand or strengthen CI-backed instrumentation testing, and that styles exhibit distinct operational profiles.

Contributions. This paper makes the following contributions.

• A large-scale, cross-layer analysis of 4,518 CIenabled Android repositories that detects CI-based instrumentation-test signals from workflows/commands, and mines Gradle build scripts to identify GMD when device setup is declared in Gradle.

• An execution-environment taxonomy (where tests run) covering Community wrappers, Custom scripting, GMD, Third Party device labs, and rare Real Device cases, along with a secondary characterization of invocation mechanisms (how tests are triggered) when explicitly observable.

• A longitudinal episode-based framework for reconstructing default-branch execution-environment evolution, including state-machine summaries of transitions across styles.

• An analysis framework that combines episode-boundary development context (commit/PR/issue text) with CI runand step-level telemetry to study environment-change drivers and style-specific operational profiles.

• A replication package (data, scripts, and reproduction instructions) is publicly available.1

Paper organization. Section II provides background and reviews the literature. Section III details our methodology. Section IV presents our empirical findings. Section V discusses the implications of our findings. Section VI discusses threats. Section VII concludes the paper and outlines future work.


## II. BACKGROUND AND RELATED WORK

This section reviews the background and related work needed to contextualize our study, covering instrumentation testing in Continuous Integration (CI) workflows, execution environments, CI practices in mobile development, and test reliability issues such as flakiness.


## A. Android instrumentation testing and CI

Instrumentation tests validate Android apps end-to-end by exercising the application on a device or emulator using the Android testing framework [11, 12]. Compared to unit tests, they depend on the Android runtime and device state, making them more expensive to run and more sensitive to environmental differences. In CI, these tests are executed as part of an automated build-and-test pipeline [11, 13]. Prior studies show that, despite their practical importance, Android projects often face challenges running end-to-end tests reliably and

1https://doi.org/10.6084/m9.figshare.30934721

consistently, due to factors such as execution cost, instability, and environment complexity [1]–[3].


## B. Execution environments and configuration fidelity

Execution reliability depends on execution-environment fidelity, such as keeping device/API configurations consistent and minimizing drift across CI runs [14]. In practice, projects differ in where the Android runtime runs and how much of the device setup is standardized versus project-specific, which can affect reproducibility, maintenance effort, and failure modes. Android instrumentation tests are executed under several recurring environment approaches, including reusable community automation (e.g., emulator-related actions) [15, 16], repository-specific setup via custom scripting [14], Gradle Managed Devices (GMD) configured in the build system [17], and third-party device labs/device clouds (e.g., Firebase Test Lab) [18]–[20]; Real-device execution is also possible but less common [3, 18, 19]. These options differ in who specifies device/runtime configuration (CI workflow vs. build scripts vs. external providers) [15]–[22], how standardized the setup is [17, 22]–[24], and how observable the configuration is from repository artifacts [22]–[25]—dimensions we operationalize as execution-environment styles in Section III-D.


## C. CI practices in mobile development and workflow indirection

In GitHub Actions [26], automation is often assembled from reusable components such as actions, composite actions, and reusable workflows [21, 23, 24]. As a result, a workflow file may expose only high-level steps while important execution details reside in referenced components. Execution may also depend on self-hosted runners whose environments are customized by the project [25]. Prior studies of GitHub Actions failures and resource usage suggest that workflow design has operational consequences [27, 28]. Because critical setup logic can be hidden behind reusable actions/workflows and repository scripts, analyzing YAML alone can miss where tests actually run. This motivates our CI-layer mining that expands workflows to include inline commands, referenced scripts, and local actions.


## D. Test flakiness and configuration drift

Flaky tests are tests that can pass or fail nondeterministically under the same code and expected behavior, making them costly to diagnose and maintain [4, 5, 29]. Android and UI-centric testing is particularly exposed to timing, asynchronous behavior, and device-state variability, contributing to developer-facing maintenance burdens [30]–[32]. Recent evidence also shows persistent practical barriers to effective Android testing in open source [3]. Environment drift and fragile setup can amplify these issues in headless CI [8, 14].


## E. Comparison with most relevant work

Studies on CI practices, configuration mining, and CI outcomes. Prior studies have investigated CI adoption and its effects in open-source software broadly [6, 7, 33], including recent work on CI adoption outcomes in Android


[Source page 3]

apps [34], the heterogeneity of CI configurations and workflow complexity [8, 35], pipeline evolution, generation, and migration [9, 10, 36]–[38], and CI log analysis support [39, 40]. Collectively, these studies improve understanding of how CI is adopted, configured, evolved, and analyzed, but they do not directly characterize where Android instrumentation tests run in CI using repository-auditable evidence that expands beyond workflow YAML to invoked scripts/actions and buildsystem device configuration. Our work complements this literature by detecting CI execution of instrumentation tests through workflow-expanded artifacts, introducing a taxonomy of execution-environment styles grounded in observable repository evidence, and modeling how these styles evolve over time.

Studies on Android testing and instrumentation-related practice. Android testing research has examined the area through systematic reviews, large-scale empirical studies, and practitioner-oriented analyses [1]–[3, 41, 42]. Prior work has also studied challenges closely related to instrumentationstyle and UI-driven testing, such as flaky tests [30]–[32] and testing on device clouds or virtual device farms [19, 20]. In addition, some work has investigated Android regression testing specifically in CI settings [43]. However, this literature still does not provide a repository-auditable, cross-layer characterization of observable CI execution environments for Android instrumentation tests, nor does it explain how those environment choices change longitudinally across repositories. Our study addresses this gap by focusing specifically on CI-executed instrumentation testing, characterizing executionenvironment choices, tracing their evolution, and relating them to operational profiles observed in CI.


## III. METHODOLOGY

We apply the following filtration and analysis steps to identify repositories that represent Android apps adopting CI services and instrumentation testing in CI. Figure 1 provides an overview of our approach. The next sections describe our process for identifying Android repositories that adopt instrumentation testing in CI.

Data collection cut-off. All repository metadata and artifacts analyzed in this study are collected as a snapshot on August 10, 2025. Therefore, our results reflect the public state of these repositories and their CI configurations as of that date (and, where applicable, their historical changes up to that cut-off).


## A. Identifying CI-adopting apps

As shown in Figure 1, we progressively filter from a broad set of GitHub candidates to CI-enabled Android app repositories and then clone the final set for analysis. Step 1: Searching for candidate repositories. We use the GitHub Search API [44] to identify candidate repositories via five independent queries: (i) Kotlin projects, (ii) Java projects, (iii) Dart projects, (iv) repositories tagged with the android topic, and (v) repositories in which “android” appears in the name, description, or README. Each query

applies three constraints: stars:>50, fork:false, and archived:false, which together define the initial target set, yielding 75,053 unique repositories. Step 2: Filtering repositories with Manifest & Activity. Following prior approaches, we retain repositories that contain an AndroidManifest.xml with at least one <activity> declaration, thereby excluding non-app code (e.g., samples and templates). This step yields 28,250 repositories. Step 3: Filtering for Real Apps (Removal Keywords). Following prior research, we conservatively remove likely non–real-app repositories (e.g., tutorials, samples, templates, SDKs) using keyword-based screening of the repository name, description, README, and selected paths. Flagged repositories are excluded, leaving 18,102 repositories. Step 4: Filtering for CI Config presence. Following prior work on CI configurations, we retain repositories that exhibit CI usage by containing associated configuration files [8, 38]. Our detection relies on provider-specific paths and patterns (Table I); repositories without such files are excluded. This step yields 4,697 repositories.


![TABLE I](articles/a46/images/a46-005.png)

TABLE I: CI services and their Path (regular expression)

CI service Path (regular expression) GitHub Actions r’\.github/workflows/.*\.(yml|yaml)\$’ Travis CI r’\.travis\.yml\$’ CircleCI r’(\.circleci/config\.yml|circle\.yml)\$’ GitLab CI r’\.gitlab-ci\.yml\$’ Azure Pipelines r’azure-pipelines\.yml\$’ AppVeyor r’(\.appveyor\.yml|appveyor\.yml)\$’ Bitbucket r’bitbucket-pipelines\.yml\$’ Bitrise r’bitrise\.yml\$’ Bamboo r’bamboo\.yml\$’ Codeship r’codeship-services\.yml\$’ GoCD r’\.gocd\.yaml\$’ Cirrus r’\.cirrus\.yml\$’ Wercker r’wercker\.yaml\$’ Semaphore r’semaphore\.yml\$’ Codemagic r’codemagic\.yaml\$’

Step 5: Cloning final repositories. Following prior approaches, we shallow-clone each qualifying repository at its default branch and extract analysis artifacts. In addition to collecting CI configuration files (hereafter, “YML files”; .yml or .yaml), we also resolve workflow-referenced artifacts that workflows call indirectly. Concretely, when a workflow refers to a repository script (e.g., a .sh file) or a local GitHub Action (e.g., uses: ./...), we locate the referenced file(s) and store them using their referenced paths. This allows us to analyze each workflow together with the scripts/local actions it calls when detecting instrumentation-testing signals. We also extract Gradle build scripts (*.gradle and *.gradle.kts) for analysis. This completes the pipeline with 4,518 successful clones, yielding 12,677 CI configuration files and 21,339 Gradle build scripts.


## B. Detecting Instrumentation Testing in CI Pipeline

This section explains how we detect repositories whose CI workflows execute Android instrumentation tests. Our focus is on CI-layer evidence: workflow YML files and the commands they execute, including inline commands, referenced scripts, and local actions.


[Source page 4]

Identify CI/CD apps

Search for Android

Filter for Apps with Manifest & Activity

Filter for Apps with CI-Config Presence

Filter for Real-App

repos (5 Queries)

(18,102 repos)

(75,053 repos)

(28,250 repos)

(4,697 repos)

1) Detection criteria: Executing Android instrumentation tests in CI typically requires (i) an Android execution environment (e.g., an emulator/device runtime or device-lab service) and (ii) an explicit test invocation (e.g., Gradle Android test tasks or Android Debug Bridge (ADB) instrumentation commands) [11, 13, 14]. We treat CI instrumentation adoption as a repository-level property: a repository is an adopter if any of its CI workflows contains explicit evidence of Android instrumentation-test execution-environment or test invocation. (A) Android execution-environment signals. Examples include installing/using the Android SDK, configuring an emulator/Android Virtual Device (AVD), launching an emulator [14], or integrating with a device-lab service (e.g., vendor CLI wrappers such as Firebase Test Lab) [18]. We also include Android-specific steps such as using adb [13]. (B) Instrumentation-test invocation signals. We look for workflow steps that clearly run instrumentation tests. In practice, this often appears as a Gradle command that triggers device-based tests (e.g., connectedAndroidTest or deviceCheck) [11] or as an explicit Android test command (e.g., an adb instrumentation run) [13]. We also count device-lab or vendor commands when they clearly indicate that instrumentation tests are executed [18]. Scope note: We treat execution environment and test invocation as independent components of CI-based instrumentation testing and use both to detect CI instrumentation testing. However, execution environments are central to reproducibility and CI reliability (e.g., device/runtime configuration and drift) [5, 11, 14], and exhibit greater cross-project configuration diversity (wrappers vs. custom setup vs. GMD vs. device labs) [14, 17, 18]. By contrast, invocation is often standardized once established and may be less directly observable when mediated by scripts/actions or CI defaults [21, 24, 45]. Accordingly, we focus our analyses on execution environments and their changes over time. Flutter repositories (Android-scoped CI detection).: Our CI-layer detection is Android-scoped. For Flutter-related repositories, we only count CI evidence when it clearly targets Android execution (e.g., emulator/device provisioning, Android SDK/adb usage, or Android test invocation such as connectedAndroidTest or adb shell am instrument) [11, 13, 14]. Thus, Flutter-related results should be interpreted as Android-targeted CI instrumentation execution rather than overall Flutter testing in CI. 2) Gradle Managed Devices (GMD) in build scripts: Some projects run instrumentation tests through Gradle Managed

RQ1: Characterize Current

Practices (Adopters vs Non-adopters)

Detect Instrumentation Testing in CI Pipeline

Clone (4,518 repos: Workflow YMLs, All Gradle & Build

RQ2: Evolution (What is the change: patterns & state machine)

Inline Commands

Local Actions

+ Local Action &

Referenced

Referenced Scripts

RQ3: Performance

Scripts)

(Why they change: Intentions & CI run metrics)


![Fig. 1](articles/a46/images/a46-001.png)

Fig. 1: Overview of the dataset construction and analysis pipeline.

Devices (GMD), where the emulator/device setup is defined in Gradle rather than in the CI workflow [17]. To capture this, we scan Gradle build scripts (*.gradle and *.gradle.kts) for GMD configuration blocks and for Gradle tasks associated with running tests on managed devices. When a CI workflow invokes such tasks, we use the Gradle-side GMD configuration as supporting evidence that instrumentation tests are intended to run in CI.


## C. Validation by Manual Review

To assess the accuracy of our CI instrumentation-test detection, we conducted a manual validation on a statistically grounded random sample of the N = 4,518 CI-enabled repositories.

Sample size and sampling procedure. We used a standard finite-population sample-size calculation for estimating a proportion with 90% confidence, ±10% margin of error, and a conservative population proportion of 0.5 (worst case). This yields a required sample size n = 68 repositories. We draw a simple random sample without replacement using a fixed random seed to ensure reproducibility.

Manual review protocol. For each sampled repository, we manually inspected its CI workflows and the workflowexpanded artifacts used by our detector (inline commands, workflow-referenced scripts, and local actions). We then determined whether the CI pipeline contains explicit evidence of Android instrumentation-testing in CI, operationalized as a concrete execution-environment signal and/or a concrete test-invocation signal in an Android context, matching the definition used in our automated pipeline.

Accuracy. Across the 68 reviewed repositories, our automated classification matches the manual judgement in 66 cases, yielding an overall agreement/accuracy of 66/68 ≈97.1%. Only two cases were mismatched. These mismatches were due to boundary situations where CI evidence was atypical or ambiguous (e.g., workflows that configure an Android execution environment but do not clearly execute Android instrumentation tests, or cases where test execution is triggered indirectly and is not explicit in the workflow text). Overall, this manual validation indicates that our CI instrumentationtest detection has high accuracy on the studied population.


## D. Analysis Procedures of RQs

This section describes the analysis procedures used in each research question (RQ1–RQ3), including the units of analysis and operationalization steps used in our empirical study.


[Source page 5]

RQ1: What are the current adoption practices for instrumentation testing in CI? To characterize current instrumentation-testing adoption in Android CI, we examine how often it is used and how execution environments are configured across open-source projects. For repositories identified as CI instrumentation-test adopters (Section III-B), we infer which execution-environment styles appear in their CI workflows by analyzing inline commands, workflow-called scripts, local actions, and Gradle signals for GMD (Section III-B2) [17].

Style labels. We use six labels:

• Community: community-maintained wrappers/actions that encapsulate emulator setup/startup on CI runners [14].

• Custom: project-specific scripting for emulator/device setup and execution.

• GMD: Gradle Managed Devices-based execution where device definitions are declared in Gradle [17].

• Third Party: third-party device-lab/device-farm services (e.g., Firebase Test Lab) [18].

• Real Device: execution on physical devices explicitly indicated in repository artifacts.

• Unclassified: CI clearly runs instrumentation tests, but the emulator/device setup cannot be mapped to our main styles because the environment is not explicitly visible in the repository artifacts we analyze (e.g., remote marketplace actions treated as black boxes, non-standard wrappers, or implicit/externally configured device execution) [22, 25].

Any-use vs. Single-style counting. A repository can use multiple styles across different workflows; therefore, we report: (i) Any-use prevalence using multi-label counting (each style counted at most once per repository), and (ii) Singlestyle comparisons restricted to repositories that use exactly one style. Repositories using multiple styles are reported descriptively and excluded from statistical comparisons.

RQ2: How do execution environments evolve over time on the default branch? Given that a project’s current CI setup reflects only its latest state, we study how executionenvironment styles evolve over time by focusing on repositories with at least one detected execution-environment episode traceable on the default branch up to the cut-off date. For this analysis, we retrieve sufficient default-branch commit history (by deepening/fetching repository history as needed) to traverse execution-environment evidence up to the cut-off date for the included adopter repositories.

Input set. From the N = 481 adopter repositories identified by our CI instrumentation detector, we include repositories with a detectable and traceable history for the executionenvironment evidence signals on the default branch (yielding N = 434 repositories used for evolution analysis).

Episode definition. We model evolution as change episodes: maximal contiguous time intervals over the default-branch history during which the execution-environment style set remains

unchanged. This design follows prior work on CI pipeline evolution and CI-tool adoption/migration [9, 10].

Timeline extraction. For each repository, we traverse the default branch (mainline) history up to the cut-off date and map each snapshot to a canonical execution-environment style set using the same taxonomy and evidence functions as RQ1. We use a first-parent traversal to avoid inflating changes from short-lived side branches and to approximate merged history.

Retention rule (noise reduction). To reduce noise from transient edits, we retain an episode only if it (i) persists for at least 14 days, or (ii) is still active at the cut-off date [5, 46]. Episodes are labeled by the single style when exactly one style is present, and labeled as Mixed when multiple styles appear.

State-machine summarization. We summarize episode-toepisode transitions as a state machine over the observed style states, consistent with event-log/process-mining approaches that derive compact transition models from temporal traces [47].

RQ3: What drives projects to change instrumentationtest environments, and how does CI performance vary by style? Given that configuration changes alone do not explain developer intent, we examine (i) text-mined intention signals around episode boundaries and (ii) CI run telemetry that characterizes operational performance under different executionenvironment styles. Motivation (intention) extraction from boundary context: To interpret why repositories change execution environments, we analyze boundary commits associated with environment adds/removals/transitions using commit, pull request (PR) and issue text and categorize them into a fixed set of developerfacing motivation labels (Table II). For each boundary commit, we build a weighted boundary document by concatenating available context fields (commit subject/body; PR title/body and discussion; issue title/body and discussion). We follow a Subcat-style dictionary-based approach for intention classification [48], using term frequency-inverse document frequency (TF–IDF) weighting [49] with term specificity derived from inverse document frequency (IDF) [50] (background: [51]). We mine candidate n-grams (up to 3-grams) to refine dictionaries and rank candidates using an IDF-like specificity factor [49, 50, 52]. We allow up to three labels per boundary, apply rule-based constraints to suppress implausible labels, and assign an automatic confidence level (HIGH/MEDIUM/LOW), following prior dictionary-based validation practice [48]. CI run telemetry and operational metrics: To complement textual intent, we derive operational profiles for execution-environment styles using GitHub Actions run telemetry. We retain repositories for which we can observe instrumentation-test runs on GitHub Actions and extract runlevel outcomes (conclusion), runtime duration, and rerun attempts. Where available, we also extract step-level timestamps to attribute time to environment setup versus test execution and supporting steps, and we report descriptive breakdowns to support interpretation [27, 28].


[Source page 6]


![TABLE II](articles/a46/images/a46-006.png)

TABLE II: Motivation labels (short description + representative example commit message).

No. Label Description Example commit message

1 Address performance or stability issues Fix flaky/slow emulator tests. test(app): stablise flaky tests after removing retry test rule (#782) 2 Expand test scope or capabilities Add/expand instrumentation coverage. Automated screenshot testing

3 Introduce / strengthen CI-backed tests Enable tests in CI (gates/coverage). [Build] Code coverage report and run android test with emulator (#38) 4 Clean up or simplify CI / environment configuration Simplify CI + emulator setup. ci: remove .travis.yml

5 Migrate or modernize CI infrastructure Move CI to newer tooling. ci(github): migrate to GitHub actions 6 Automate or integrate release workflows Automate build/sign/release. feat(qa-build): update pipeline for generating ios and android builds (#17601)


## E. Statistical Analysis

Because this is an observational study, we report associations only and do not infer causality.

Categorical associations. For associations between categorical variables (e.g., adoption vs. team-size group), we use the χ2 test of independence [53, 54]. For 2×2 contingency tables, we report ϕ as the effect size; for larger tables, we report Cramér’s V [54]. Following common benchmarks for effect sizes [55], we interpret ϕ (and, heuristically, Cramér’s V ) as follows: |e| < 0.10 is negligible, 0.10 ≤|e| < 0.30 is small, 0.30 ≤|e| < 0.50 is medium, and |e| ≥0.50 is large.

Multiple comparisons. When performing families of related hypothesis tests (e.g., the style-specific intention skews in Table VI), we control the false discovery rate using the Benjamini–Hochberg procedure and report adjusted p-values as pFDR [56].

Proportion differences. When comparing two proportions, we report Cohen’s h [55]. We interpret |h| < 0.20 as negligible, 0.20 ≤|h| < 0.50 as small, 0.50 ≤|h| < 0.80 as medium, and |h| ≥0.80 as large [55].

Heavy-tailed numeric metrics. For repository-level numeric metrics that are heavy-tailed (e.g., commits, pull requests, issues), we use one-sided Mann–Whitney U tests [57]. We report Cliff’s δ as an ordinal effect size [58] and interpret its magnitude using commonly cited thresholds: |δ| < 0.147 negligible, 0.147 ≤|δ| < 0.33 small, 0.33 ≤|δ| < 0.474 medium, and |δ| ≥0.474 large. The sign of δ indicates direction (positive when the first group tends to have larger values). [59] Implementation. All statistical tests are implemented in Python using SciPy [60].


## IV. EMPIRICAL RESULTS

This section reports empirical findings for RQ1–RQ3 based on the dataset and analysis procedures described in Section III. For each research question, we summarize the key observations and supporting evidence.


## A. RQ1 Results.

Observation 1.1: Instrumentation testing in CI is uncommon among CI-enabled repositories. Across N = 4,518 CIenabled repositories, 481 repositories (10.6%) execute Android

instrumentation tests in CI workflows under our repositorylevel adoption definition (Section III-B). This observation motivates the stakeholder implications in Section V. Observation 1.2: Adoption differs by primary language. Using GitHub’s primary language, Kotlin+Java repositories execute instrumentation tests in CI at 13.4% (386/2,886), whereas C-family-primary repositories (C/C++/Objective-C variants) do so at only 2.7% (10/365). This gap is statistically significant (χ2=34.26, p=4.82 × 10−9) and has a non-trivial proportion difference (Cohen’s h=0.42). Observation 1.3: Most adopters use a single environment style, and Community environments dominate. Most adopters use exactly one environment style (460/481 = 95.6%); mixed-style usage is uncommon (21/481 = 4.4%). Among all adopters (N=481), execution environments are dominated by Community wrappers/actions (251; 52.2% any-use) and Custom scripting (150; 31.2%), while GMD (16; 3.3%), Third Party device labs (32; 6.7%), and Real Device execution (2; 0.4%) are comparatively rare; 51 repositories (10.6%) are Unclassified. Table III summarizes these counts and highlights that dominance is likely driven by single-style usage rather than frequent configuration mixing.


![TABLE III](articles/a46/images/a46-007.png)

TABLE III: Distribution of execution-environment styles among CI instrumentation-test adopters (N=481), reported as Any-use (a repo uses the style in at least one workflow; multilabel) and Single-style (repos using exactly one style).

Style Any-use Single-style

Community 251 (52.2%) 232 (48.2%) Custom 150 (31.2%) 141 (29.3%) GMD 16 ( 3.3%) 7 ( 1.5%) Third Party 32 ( 6.7%) 27 ( 5.6%) Real Device 2 ( 0.4%) 2 ( 0.4%) Unclassified 51 (10.6%) 51 (10.6%)

Mixed-style repos (≥2 styles) – 21 (4.4%)

Observation 1.4: Execution style is strongly coupled with CI provider usage, and style strata differ sharply in activity/age. We stratify by execution style to compare CI-provider usage (Figure 2), restricting to single-style adopters (excluding Mixed and Real Device as rare cases in Observation 1.3). We include Unclassified as a separate style-not-observed category (i.e., confirmed execution but missing environment evidence).


[Source page 7]

Fig. 2: Dominant CI service provider by executionenvironment style among single-style adopters (excluding Real Device); repositories may use multiple CI services.

Figure 2 shows strong provider concentration by style: Community aligns almost exclusively with GitHub Actions, Custom aligns primarily with Travis CI, and GMD and Third Party also skew toward GitHub Actions but less strongly; Unclassified remains provider-skewed as well. These associations are statistically decisive when tested as provider presence (binary) by style, with large effects for GitHub Actions (χ2=289.31, p=2.19×10−61, Cramér’s V =0.795) and Travis CI (χ2=270.27, p=2.79 × 10−57, V =0.768). Beyond CI coupling, the dominant styles also differ sharply in repository characteristics: Community-style repositories are more active than Custom-style repositories, since it is statistically verified that they have significantly more pull requests and commits (one-sided Mann–Whitney U: pull requests p=1.77 × 10−17, δ=0.520; commits p=8.66 × 10−13, δ=0.436), while Custom-style repositories tend to be older (repo age p=1.88×10−19, δ = −0.552). These results suggest that execution-environment choice (or lack of observable evidence for it) co-occurs with broader CI platform choices and with recognizable differences in project maturity and activity. Observation 1.5: When observable, test invocation is overwhelmingly Gradle-based. Test invocation is explicitly observable in 360/481 adopters (74.8%). When observable, it is overwhelmingly Gradle-based (317/360 = 88.1% anyuse), with fewer repositories using provider CLIs (41/360 = 11.4%) or direct ADB/shell commands (7/360 = 1.9%). Mixed invocation mechanisms are rare (5/481 = 1.0% of adopters).

RQ1 Summary: CI instrumentation execution is rare and ecosystem-dependent, with much higher adoption in Kotlin/Java than C/C++. Among adopters, Community and Custom dominate with little mixing; environment choice aligns strongly with CI providers and differentiates project profiles (Community: more active; Custom: older). Observable invocations are overwhelmingly Gradle-based.


## B. RQ2 Results.

Observation 2.1: Custom-first histories converge to Community. Repositories tend to converge toward Community: although Custom is the most common entry state, Community becomes the dominant current state by the cutoff (Table IV). This shift matches the state machine: the dominant migration is Custom→Community (47/101 transitions), and departures

from Community (often via Mixed) frequently resolve back to Community (Figure 3). This observation motivates the stakeholder implications in Section V.


![TABLE IV](articles/a46/images/a46-008.png)

TABLE IV: RQ2 entry vs. current distribution (headline states; N=434).

State Entry Current

Community 192 (44.2%) 227 (52.3%) Custom 204 (47.0%) 147 (33.9%) Other (Mixed+GMD+ThirdParty) 38 ( 8.8%) 60 (13.8%)

Fig. 3: Episode-to-episode state machine of executionenvironment evolution (only the top-2 outgoing transitions per state are shown for readability). Edge labels: transition probability (p) and count (n).

Observation 2.2: Environment changes are rare, and migrations cluster in 2020–2022. Environment changes are uncommon: 354/434 repositories (81.6%) retain a single episode (no transition), and only 80/434 (18.4%) exhibit at least one transition (up to four episodes per repository). When transitions occur, they are temporally concentrated: 36/47 Custom→Community transitions (76.6%) begin in 2020–2022, suggesting a short migration wave rather than steady change. The same shift appears in the 3-year buckets, where early periods are dominated by Custom and Community rises sharply in 2020–2022 (Figure 4). This observation motivates the stakeholder implications in Section V.


![Fig. 4](articles/a46/images/a46-004.png)

Fig. 4: Time-sliced execution-style presence aggregated into 3-year buckets (style shares by bucket).

Note: Buckets are time-sliced style presence, while “entry” is repository-specific; many repositories first appear after 2016,


[Source page 8]

so their entry state can be Community even if early-year buckets are entirely Custom. Observation 2.3: Mixed is usually a transitional waypoint, not a destination. Mixed episodes (two or more concurrent styles) are rare overall but appear disproportionately around migrations. The state machine is consistent with Mixed functioning as a waypoint: Community→Mixed occurs 13 times and Mixed→Community occurs 8 times, while few repositories remain in Mixed at the cutoff (26/434, 6.0%). Mixed episodes most commonly represent Community+Custom (17/41, 41.5%) or Community+GMD (13/41, 31.7%), indicating that overlap typically occurs during adoption of community (and occasionally while integrating GMD).

RQ2 Summary: Execution environment changes are infrequent and predominantly move from Custom to Community, reflecting the dominant Custom→Community migration. Most projects never migrate, changes cluster in 2020–2022, and Mixed typically appears only as a brief transition state.


## C. RQ3 Results.

Observation 3.1: Adoption (add a style) motivations are dominated by test enablement and scope expansion. Across adoption (Added) commits with at least one selected intention label (multi-labeling possible), we observe that detected intentions concentrate primarily on (i) expanding test scope/capabilities and (ii) introducing/strengthening CI-backed tests (together 57.6% of detections; k = 167/290). The remaining detections are distributed across stability/performance work, CI/environment configuration cleanup, CI modernization, and release automation (Table V).


![TABLE V](articles/a46/images/a46-009.png)

TABLE V: motivation breakdown for adoption (Added) commits with non-empty intent_label_str (n = 261 labeled commits). Note: multi-labeling means total k (intentions) can exceed the number of labeled commits.

Detected intention (Added, selected labels) k (%) Expand test scope or capabilities 85 29.3 Introduce / strengthen CI-backed tests 82 28.3 Address performance or stability issues 41 14.1 Clean up or simplify CI / env. configuration 30 10.3 Automate or integrate release workflows 24 8.3 Migrate or modernise CI infrastructure 28 9.7 Total 290 100.0

Observation 3.2: Adoption motivation differs by environment style (evidence-backed detections). Using adoption (Added) boundary events with evidence-backed intention detections (non-zero text match), the intention distribution differs significantly by environment style (p = 7.09 × 10−6, V = 0.218). The most pronounced style-specific skews are summarized in Table VI: GMD adoption shows a stronger cleanup/simplification signal, ThirdParty adoption emphasizes expanding test scope/capabilities, and Community adoption is more frequently associated with CI migration/modernization.

Observation 3.3: Third Party styles in workflows are predominantly scheduled, while Community/Custom are mostly push- and PR-driven. Workflow triggers differ sharply by environment style (computed over all runs in each style: Third Party n=3,100, Community n=26,054, Custom n=363). Third Party runs are primarily scheduled (66.97%, i.e., 2,076/3,100), with fewer triggered by direct code pushes (24.06%, 746/3,100). In contrast, Community runs are mostly push-driven (79.30%, 20,662/26,054) with a smaller scheduled share (15.08%, 3,928/26,054). Custom is also largely push-driven (81.82%, 297/363) but shows a higher proportion of pull-request-triggered runs (17.08%, 62/363). This indicates that Third Party environments are often exercised in periodic (e.g., nightly/regression) workflows rather than interactive change-driven workflows, which is important context when interpreting performance and reliability differences across styles.

Observation 3.4: Third Party success rate is dominated by startup failures (vs. Community stability). success rate differs substantially by environment style (Table VII). Over Community runs (n=26,054), 65.25% succeed (17,000/26,054), with 23.42% failing (6,103/26,054) and 10.19% cancelled (2,656/26,054). In contrast, Third Party succeeds only 32.23% of the time (999/3,100) and is heavily impacted by environment startup failures (32.26%, 1,000/3,100), a mode that is essentially absent in Community (0.01%, 3/26,054). Even after excluding startup failures, Third Party’s success rate reaches only 47.57% (999/2,100), still well below Community (65.26%, 17,000/26,051). Consistent with the interpretation of startup failures, none of the runs labeled startup_failure exhibit any job/step execution trace in our step-level breakdown, indicating that these failures occur before workflow jobs begin. Since GMD is known to be uncommon overall (per our earlier RQs) and this dataset contains no GMD-only runs, we report the only GMD evidence available here: the mixed Community+GMD group (n=51). This observation motivates the stakeholder implications in Section V.

Observation 3.5: Third Party runs are ≈1.8x slower than Community and far more likely to exceed one hour. Runtime differs meaningfully by environment style (Table VIII). Runtime summaries are computed over runs with non-null duration (e.g., Community n=25,630; Third Party n=2,099). Community has a median runtime of 12.4 minutes, whereas Third Party has a median of 21.9 minutes (about 1.8x longer). This gap persists in the tail: the 95th percentile is 1.6 hours for Community versus 2.1 hours for Third Party. Long runs are also more frequent under Third Party, where 25.35% of runs exceed one hour (532/2,099) compared to 11.25% for Community (2,884/25,630). For Community+GMD (mixed, n=51), runtimes are shorter and tightly distributed (median 13.2 minutes), but due to the small sample, we treat this as descriptive rather than conclusive. This observation motivates the stakeholder implications in Section V.


[Source page 9]


![TABLE VI](articles/a46/images/a46-010.png)

TABLE VI: Style-specific intention skews for adoption (Added) boundary events with evidence-backed detections. Note: k counts detected intentions (not commits); n is the total number of intentions within each group.

Style Intention Style k/n (%) Others k/n (%) Stats GMD Clean up or simplify CI / environment configuration 7/26 (26.9) 32/333 (9.6) pFDR = 1.44 × 10−2; ϕ = 0.144 Third Party Expand test scope/capabilities 17/34 (50.0) 84/325 (25.8) pFDR = 6.95 × 10−3; ϕ = 0.157 Community Migrate/modernise CI infrastructure 37/220 (16.8) 5/139 (3.6) pFDR = 2.34 × 10−4; ϕ = 0.200


![TABLE VII](articles/a46/images/a46-011.png)

TABLE VII: success rate by environment style. Percentages are computed over the run counts. “Community+GMD” is a mixed-style label; this dataset contains no GMD-only runs.

Style Runs Success Failure Cancelled Startup Community 26,054 65.3% 23.4% 10.2% 0.0% Third Party 3,100 32.2% 34.5% 0.9% 32.3% Custom 363 70.3% 27.6% 2.2% 0.0% Community+GMD 51 88.2% 11.8% 0.0% 0.0%


![TABLE VIII](articles/a46/images/a46-012.png)

TABLE VIII: Runtime and queuing pressure by environment style. Runtime summaries are computed over runs with nonnull duration

Style Median P95 P99 Queue>0 Qmed (nz) Community 12.4m 1.6h 7.8h 4.00% 1.5h Third Party 21.9m 2.1h 6.0h 0.65% 7.0h Custom 23.1m 1.6h 10.3h 13.22% 3.0h Community+GMD 13.2m 21.2m 24.4m 0.00% –

Observation 3.6: Pressure mechanisms differ by style: Custom is rescheduling-heavy, while Third Party is runtime-heavy. We quantify “pressure” using (i) queuing/rescheduling delay (waiting time; Queue>0 in Table VIII) and (ii) long-run tail behavior. Custom shows the strongest rescheduling-driven pressure: 13.22% of runs have nonzero queuing delay (48/363), compared to 4.00% for Community (1,043/26,054) and 0.65% for Third Party (20/3,100); none for Community+GMD (n=51). In this dataset, nonzero waiting time occurs only on rerun attempts, indicating rerun rescheduling latency rather than general CI scheduler contention. By contrast, Third Party pressure is dominated by long-running jobs (Obs. 3.5). Where step traces are available (8,226 runs total; Third Party n=711, Community n=7,421, Custom n=79, Community+GMD n=15), provider steps account for essentially all extracted step time for Third Party. Custom allocates a larger share of extracted step time to local pipeline overhead (notably environment setup and artifact handling), consistent with its higher rescheduling burden. This observation motivates the stakeholder implications in Section V.

RQ3 Summary: Repositories change testing environments mainly to expand instrumentation testing, but each environment serves a distinct CI role: Community is the most reliable and efficient option for push/PR gating, Third Party fits scheduled regression despite higher failure rates and cost, and Custom provides flexibility but incurs frequent reruns, reflecting workflow pressure rather than runtime limits.


## V. IMPLICATIONS

Our findings offer implications for practitioners, tool builders, CI and ecosystem providers, and researchers.

Practitioners and tool builders can leverage the taxonomy as a practical diagnostic and decision aid grounded in observed trade-offs. Since CI execution is uncommon (Obs. 1.1), enabling CI runs is a key first step for many “Gradle-only” projects. Among adopters, Community is the dominant style and a frequent migration target (Obs. 1.3, Obs. 2.1), Custom offers flexibility but incurs higher rerun and rescheduling pressure (Obs. 3.6), and Third Party is typically used for scheduled workflows (Obs. 3.3) while carrying higher startup-failure risk and longer runtimes (Obs. 3.4–3.5). This guidance helps teams choose environment styles aligned with their operational goals and workflow constraints. CI and ecosystem providers can help reduce adoption friction (Obs. 1.1) and facilitate the common migration path toward community-style setups (Obs. 2.1–2.2) by providing robust, provider-agnostic templates and wrappers, improving onboarding and diagnostics for managed devices and device labs, and enhancing observability. In particular, better visibility can distinguish pre-job startup failures from actual test-execution failures (Obs. 3.4) and highlight where delays and pressure occur, whether from provider-side queuing, local setup overhead, or reruns (Obs. 3.5–3.6). This guidance can directly inform tooling and platform improvements to make CI instrumentation more reliable and accessible. Researchers can leverage our execution-environment taxonomy and longitudinal episode model (Obs. 1.3, Obs. 2.1– 2.3), boundary-intention signals (Obs. 3.1–3.2), and run/step metrics (Obs. 3.4–3.6) to investigate open questions in Android CI. These resources enable systematic study of why CI execution remains uncommon (Obs. 1.1), how environment choices affect reliability, runtime, and cost, and what drives migrations or persistent configurations. By providing structured, auditable evidence across CI and build layers, our dataset and models lay a foundation for deeper analyses of instrumentation-test adoption, operational trade-offs, and tool-supported improvements in CI practices.

VI. THREATS TO VALIDITY We outline threats to validity by construct, internal, and external validity and note mitigations. Construct validity. CI configurations can be indirect (wrappers, helper scripts, reusable components), and some repositories keep androidTest scaffolding without running instrumentation tests in CI. To reduce false positives, we require explicit in-repo evidence of CI execution and assign execution-environment styles only when workflows or referenced code clearly indicate them; ambiguous cases remain Unclassified, likely lowering style counts. Given that GMD configuration may reside in Gradle rather than workflows,


[Source page 10]

we supplement CI evidence with targeted build-layer mining for GMD signals. In addition, RQ3 intent labels are derived from episodeboundary commit/PR/issue text and are intentionally conservative, as many boundaries lack context or use generic phrasing. In our dataset, 276/524 boundary commits (52.7%) have at least one intent label; the rest are treated as unlabeled/unknown, not evidence of absent intent. This partial coverage can bias intent distributions, so we use intents only for aggregate trends and report confidence levels for labeled cases. RQ3 also uses workflow-run outcomes and step-level timing as proxies for reliability and cost. Outcomes can conflate causes (test flakiness, infrastructure issues, cancellations), and step-time attribution is heuristic; we use step breakdowns to support interpretation rather than as primary evidence. The “waiting” metric mainly reflects rerun rescheduling latency, which we interpret together with rerun attempts.

Internal validity. Our measurements reflect each repository’s default branch at crawl time; configurations may differ before or after that snapshot. Some CI logic may be external (e.g., organization workflows, composite actions, or external CI systems), which can hide test execution and cause undercounting, so our labels reflect observable, in-repo evidence. We scan workflow YAML plus referenced in-repo scripts/local actions when available and record SHAs for reproducibility. In addition, a small fraction of repositories could not be cloned due to availability or timeouts, which may introduce selection bias. We de-duplicate repositories and allow multilabel assignment when multiple environment styles appear, avoiding forced single-style labels when evidence supports more than one. We validate the CI instrumentation-test detection pipeline via a statistically grounded random sample (Section III-C). While the observed agreement provides an estimate of overall classification accuracy on the studied population, the sample size may not capture rare edge cases or subgroup-specific failure modes (e.g., uncommon CI providers, heavily indirect invocation through scripts/actions, or non-standard environment provisioning). Thus, residual misclassification risk may remain for atypical configurations. Performance analysis is also limited to GitHub Actions runs available via the API at collection time; retention limits, missing runs, or API restrictions may reduce coverage and bias results. These signals are best-effort indicators and should not be over-interpreted for fine-grained differences. Our evolution analysis (RQ2) mines default-branch history up to the cut-off date. Although we retrieve the necessary history for the repositories included in RQ2 (Section III-D), history-based analyses can still be affected by factors such as rewritten history (e.g., force-pushes), incomplete linkage between commits and PR/issue discussions, and changes that occur outside the default branch.

External validity. Our dataset is derived from public GitHub repositories selected using stars:>50, fork:false,

and archived:false (Section III-A). The stars:>50 threshold biases the sample toward more visible and mature open-source projects; consequently, adoption rates and CI maturity signals observed in this study may be higher than those in the long tail of smaller or less-maintained repositories. Our sampling frame targets open-source projects and may not generalize to private/industry apps with different CI constraints, device access, compliance requirements, and proprietary tooling. Operational trade-offs derived from GitHub Actions telemetry may not transfer to other CI services or device-lab ecosystems with different failure modes, scheduling policies, and runtime profiles. Moreover, repository-auditable artifacts may not fully expose environment setup when it is encapsulated in external marketplace actions or provided by self-hosted runners, which can limit the observability of execution-environment details even when instrumentation tests execute in CI.


## VII. CONCLUSION

We conducted a large-scale study of Android instrumentation testing in CI across 4,518 open-source repositories. Adoption is limited, often stopping at Gradle configuration without CI execution. Among CI adopters, Community and Custom dominate, while GMD and Third Party are rare. Execution environments change infrequently, but migrations typically move from Custom to Community, sometimes via brief mixed periods. Environment choice affects operational outcomes: Community offers the most reliable and efficient profile for push/PR gating, Third Party suits scheduled regression despite lower availability and higher cost, and Custom provides flexibility but experiences frequent reruns, reflecting workflow pressure. Our approach provides auditable, in-repo evidence of CI execution and environment style, though externalized configurations may remain unobserved.

Future work. Future research should expand support for reusable/composite CI abstractions, improve longitudinal reconstruction beyond default-branch snapshots, and add developer-feedback KPIs capturing when actionable signals appear and why delays occur. We also plan to connect environment styles to downstream quality and cost signals, and build lightweight tooling to help projects safely migrate from Custom to Community or GMD using profile-driven recommendations and guardrails.

ARTIFACTS AND REPLICABILITY.

The complete replication package, including all data, scripts, and step-by-step instructions for reproducing the results, is publicly available on Figshare: https://doi.org/10.6084/m9.fig share.30934721.

ACKNOWLEDGMENT

We acknowledge the support of the Natural Sciences and Engineering Research Council of Canada (NSERC), [RGPIN- 2021-03969].


[Source page 11]

REFERENCES

[1] Pingfan Kong, Li Li, Jun Gao, Kui Liu, Tegawendé F. Bissyandé, and Jacques Klein. Automated testing of Android apps: A systematic literature review. IEEE Transactions on Reliability, 68(1):45–66, 2019. [2] Fabiano Pecorelli, Gemma Catolino, Filomena Ferrucci, Andrea De Lucia, and Fabio Palomba. Software testing and Android applications: A large-scale empirical study. Empirical Software Engineering, 27(2):31, 2022. [3] Tarek Mahmud, Meiru Che, Anne H. H. Ngu, and Guowei Yang. Why Android app testing falls short: Empirical insights from open-source projects and a practitioner survey. Empirical Software Engineering, 30(6):163, 2025. [4] Qingzhou Luo, Farah Hariri, Lamyaa Eloussi, and Darko Marinov. An empirical analysis of flaky tests. In Proceedings of the 22nd ACM SIGSOFT International Symposium on the Foundations of Software Engineering, pages 643–653, 2014. [5] Wing Lam, Kıvanç Mu¸slu, Hitesh Sajnani, and Suresh Thummalapenta. A study on the lifecycle of flaky tests. In Proceedings of the 42nd International Conference on Software Engineering, pages 1471–1482, 2020. [6] Michael Hilton, Timothy Tunnell, Kevin Huang, Darko Marinov, and Danny Dig. Usage, costs, and benefits of continuous integration in opensource projects. In Proceedings of the 31st IEEE/ACM International Conference on Automated Software Engineering, pages 426–437, 2016. [7] Bogdan Vasilescu, Yue Yu, Huaimin Wang, Premkumar T. Devanbu, and Vladimir Filkov. Quality and productivity outcomes relating to continuous integration in GitHub. In Proceedings of the 10th Joint Meeting on Foundations of Software Engineering, pages 805–816, 2015. [8] Taher A. Ghaleb, Osamah Abduljalil, and Safwat Hassan. CI/CD configuration practices in open-source Android apps: An empirical study. ACM Transactions on Software Engineering and Methodology, 2025. [9] Fiorella Zampetti, Simone Scalabrino, and Rocco Oliveto. CI/CD pipelines evolution and restructuring. In Proceedings of the IEEE International Conference on Software Maintenance and Evolution, 2021. [10] Parisa Reza Mazrae, Tom Mens, Mahshid Golzadeh, and Alexandre Decan. On the usage, co-usage and migration of CI/CD tools: A qualitative analysis. Empirical Software Engineering, 2023. [11] Android Developers. Build instrumented tests, 2025. Accessed: 2025- 08-19. [12] Android Developers. AndroidJUnitRunner | test your app on android, 2025. Accessed: 2025-08-19. [13] Android Developers. Test from the command line, 2024. Accessed: 2025-08-19. [14] Android Developers. Run apps on the Android Emulator, 2024. Accessed: 2025-01-15. [15] ReactiveCircus. GitHub Action - Android Emulator Runner. Accessed: 2025-10-16. [16] Malinskiy. action-android. Accessed: 2025-10-16. [17] Android Developers. Scale your tests with build-managed devices, 2026. Accessed: 2025-10-16. [18] Google. Firebase test lab, 2025. Accessed: 2025-10-16. [19] Mattia Fazzini and Alessandro Orso. Managing app testing device clouds: Issues and opportunities. In Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering, pages 1257–1259, 2020. [20] Hao Lin, Jiaxing Qiu, Hongyi Wang, Zhenhua Li, Liangyi Gong, Di Gao, Yunhao Liu, Feng Qian, Zhao Zhang, Ping Yang, and Tianyin Xu. Virtual device farms for mobile app testing at scale: A pursuit for fidelity, efficiency, and accessibility. In Proceedings of the 29th Annual International Conference on Mobile Computing and Networking, 2023. [21] GitHub Docs. Workflow syntax for GitHub Actions, 2025. Accessed: 2025-12-15. [22] GitHub Docs. Using pre-written building blocks in your workflow, 2025. Documents that workflow steps can use actions defined in other public repositories or container images, which can encapsulate environment setup outside the caller repository. [23] GitHub Docs. Creating a composite action, 2025. Accessed: 2025-12- 15. [24] GitHub Docs. Reuse workflows, 2025. Accessed: 2025-12-15. [25] GitHub Docs. Self-hosted runners, 2025. Describes self-hosted runners and environment customization to run GitHub Actions jobs, which can make parts of environment setup external to repository artifacts.

[26] GitHub. GitHub Actions is generally available. GitHub Changelog, November 2019. [27] Lianyu Zheng, Shuang Li, Xi Huang, Jiangnan Huang, Bin Lin, Jinfu Chen, and Jifeng Xuan. Why do GitHub actions workflows fail? an empirical study. ACM Transactions on Software Engineering and Methodology, 2025. [28] Islem Bouzenia and Michael Pradel. Resource usage and optimization opportunities in workflows of GitHub actions. In Proceedings of the IEEE/ACM International Conference on Software Engineering, 2024. [29] Sakina Fatima, Taher A. Ghaleb, and Lionel Briand. Flakify: A blackbox, language model-based predictor for flaky tests. IEEE Transactions on Software Engineering, 49(4):1912–1927, 2023. [30] Swapna Thorve, Chandani Sreshtha, and Na Meng. An empirical study of flaky tests in Android apps. In Proceedings of the IEEE International Conference on Software Maintenance and Evolution, 2018. [31] Alan Romano, Zihe Song, Sampath Grandhi, Wei Yang, and Weihang Wang. An empirical analysis of UI-based flaky tests. In Proceedings of the IEEE/ACM International Conference on Software Engineering, 2021. [32] Valeria Pontillo, Fabio Palomba, and Filomena Ferrucci. Test code flakiness in mobile apps: The developer’s perspective. Information and Software Technology, 168:107394, 2024. [33] Taher A. Ghaleb, Safwat Hassan, and Ying Zou. Studying the interplay between the durations and breakages of continuous integration builds. IEEE Transactions on Software Engineering, 49(4):2476–2497, 2023. [34] Xiaoxin Zhou, Taher A. Ghaleb, and Safwat Hassan. Role of CI adoption in mobile app success: An empirical study of open-source Android projects. In Proceedings of the 23rd International Conference on Mining Software Repositories (MSR ’26), pages 1–12, New York, NY, USA, 2026. ACM. [35] Edward Abrokwah and Taher A. Ghaleb. An empirical study of complexity, heterogeneity, and compliance of GitHub Actions workflows. arXiv preprint arXiv:2507.18062, 2025. [36] Taher A Ghaleb and Dulina Rathnayake. Can LLMs write CI? a study on automatic generation of github actions configurations. In 2025 IEEE International Conference on Software Maintenance and Evolution (ICSME), pages 767–772. IEEE, 2025. [37] Md Nazmul Hossain and Taher A. Ghaleb. CIgrate: Automating CI service migration with large language models. arXiv preprint arXiv:2507.20402, 2025. [38] Nitika Chopra and Taher A. Ghaleb. From first use to final commit: Studying the evolution of multi-CI service adoption. In 2025 IEEE International Conference on Software Maintenance and Evolution (IC- SME), pages 773–778. IEEE, 2025. [39] Marcus Emmanuel Barnes, Taher A. Ghaleb, and Safwat Hassan. LogSieve: Task-aware CI log reduction for sustainable LLM-based analysis. In Proceedings of the 23rd International Conference on Mining Software Repositories (MSR ’26), pages 1–12, New York, NY, USA, 2026. ACM. [40] Marcus Emmanuel Barnes, Taher A. Ghaleb, and Safwat Hassan. Taskaware reduction for scalable llm-database systems. In 2025 IEEE International Conference on Collaborative Advances in Software and COmputiNg (CASCON), pages 631–635, 2025. [41] Jun-Wei Lin, Navid Salehnamadi, and Sam Malek. Test automation in open-source Android apps: A large-scale empirical study. In Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering, pages 1078–1089, 2020. [42] Tarek Mahmud, Meiru Che, Anne H. H. Ngu, and Guowei Yang. An empirical investigation on Android app testing practices. In Proceedings of the 2024 IEEE 35th International Symposium on Software Reliability Engineering, pages 355–366, 2024. [43] Dingbang Wang, Yu Zhao, Lu Xiao, and Tingting Yu. An empirical study of regression testing for Android apps in continuous integration environment. In Proceedings of the 2023 ACM/IEEE International Symposium on Empirical Software Engineering and Measurement, 2023. ESEM 2023. [44] GitHub Docs. Rest api endpoints for search, 2025. Accessed: 2025-12- 22. [45] Travis CI Documentation. Build an Android project, 2025. See “Default Test Commands”: for Gradle projects Travis CI runs gradle build connectedCheck (or ./gradlew build connectedCheck when gradlew is present).


[Source page 12]

[46] Junji Shimagaki, Yasutaka Kamei, Shane McIntosh, David Pursehouse, and Naoyasu Ubayashi. Why are commits being reverted? a comparative study of industrial and open source projects. In Proceedings of the 2016 IEEE International Conference on Software Maintenance and Evolution, pages 301–310, 2016. [47] Wil M. P. van der Aalst. Process Mining: Data Science in Action. Springer, 2 edition, 2016. [48] Andreas Mauczka, Markus Huber, Christian Schanes, Wolfgang Schramm, Mario Bernhart, and Thomas Grechenig. Tracing your maintenance work—a cross-project validation of an automated classification dictionary for commit messages. In International Conference on Fundamental Approaches to Software Engineering, pages 301–315. Springer, 2012. [49] Gerard Salton and Christopher Buckley. Term-weighting approaches in automatic text retrieval. Information Processing & Management, 24(5):513–523, 1988. [50] Karen Spärck Jones. A statistical interpretation of term specificity and its application in retrieval. Journal of Documentation, 28(1):11–21, 1972. [51] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze. Introduction to Information Retrieval. Cambridge University Press, Cambridge, UK, 2008. [52] Eirini Papagiannopoulou and Grigorios Tsoumakas. A review of keyphrase extraction, 2019. arXiv:1905.05044 [cs.IR]. [53] Karl Pearson. On the criterion that a given system of deviations from

the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling. The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 50:157–175, 1900. [54] Alan Agresti. Categorical Data Analysis. Wiley, 3 edition, 2013. [55] Jacob Cohen. Statistical Power Analysis for the Behavioral Sciences. Lawrence Erlbaum Associates, 2 edition, 1988. [56] Yoav Benjamini and Yosef Hochberg. Controlling the false discovery rate: A practical and powerful approach to multiple testing. Journal of the Royal Statistical Society: Series B (Methodological), 57(1):289–300, 1995. [57] Henry B. Mann and Donald R. Whitney. On a test of whether one of two random variables is stochastically larger than the other. The Annals of Mathematical Statistics, 18(1):50–60, 1947. [58] Norman Cliff. Dominance statistics: Ordinal analyses to answer ordinal questions. Psychological Bulletin, 114(3):494–509, 1993. [59] Jeanine Romano, Jeffrey D. Kromrey, Jesse Coraggio, Jeff Skowronek, and Lindsey Devine. Exploring methods for evaluating group differences on the NSSE and other surveys: Are the t-test and cohen’s d indices the most appropriate choices? In Proceedings of the Annual Meeting of the Southern Association for Institutional Research, 2006. Commonly cited thresholds for Cliff’s delta magnitude. [60] Pauli Virtanen et al. SciPy 1.0: Fundamental algorithms for scientific computing in python. Nature Methods, 17(3):261–272, 2020.
