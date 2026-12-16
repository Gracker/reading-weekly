
[Source page 1]

Human–AI Collaboration for Scaling Agile Regression Testing: An Agentic-AI Teammate from Manual to Automated Testing

Moustapha El Outmani1 , Manthan Venkataramana Shenoy1 , Ahmad Hatahet1 , Andreas Rausch1 Tim Niklas Kniep2, Thomas Raddatz2, and Benjamin King2

1 Institute for Software and Systems Engineering, Technical University of Clausthal, Adolph-Roemer-Straße 2A, 38678 Clausthal-Zellerfeld, Germany @tu-clausthal.de https://www.isse.tu-clausthal.de/ 2 Hacon Ingenieurgesellschaft mbH – A Siemens Company, Lister Str. 15, 30163 Hannover, Germany info@Hacon.de https://www.Hacon.de/

Abstract. Automated regression testing is essential for maintaining rapid, high-quality delivery in Agile and Scrum organizations. Many teams, including Hacon (a Siemens company), face a persistent gap: val-idated test specifications accumulate faster than they are automated, limiting regression coverage and increasing manual work. This paper re-ports an exploratory industrial case study of the Hacon Test Automation Copilot, an agentic AI system that generates system-level regression test scripts from validated specifications using retrieval-augmented genera-tion and a multi-agent workflow. Integrated with Hacon’s CI pipelines, the Copilot operates asynchronously as a "silent AI teammate", pro-ducing candidate scripts for human review. Mixed-method evaluation shows the AI accelerates script authoring and increases throughput, with 30–50% code reuse. However, human review remains necessary for main-tainability and correct domain interpretation. Clear specifications, ex-plicit governance, and ongoing human–AI collaboration are critical. We conclude with lessons for scaling regression automation and enabling ef-fective human–AI teaming in Agile settings.

Keywords: Agile, Scrum, Regression Testing, Test Automation, Hu-man–AI Collaboration, Agentic AI, Continuous Integration

## 1 Introduction

Agile software teams rely on continuous integration and automated regression testing to maintain quality while delivering features at speed [9,4,5]. Yet, in large-scale environments such as Hacon (a Siemens company), the pace of evolving re-quirements and ongoing feature development outstrips the capacity to automate regression tests, resulting in a persistent gap between the volume of manual test specifications and the rate at which they are converted into executable scripts.

arXiv:2603.08190v2 [cs.SE] 13 Apr 2026

[Source page 2]

2 M. El Outmani et al.

This gap not only limits regression coverage and leads to increased manual test-ing effort in sprint releases, challenging the core agile principles of rapid feedback and sustainable delivery. While recent advances in large language models (LLMs) and agentic AI offer promising capabilities for code and test generation [1], there is limited industry guidance on integrating such tools into agile test engineering. Existing research often overlooks the nuanced requirements of regression test suites and rarely addresses the human factors of collaboration, review, and governance in real-world teams [7,10,2,6]. This paper presents an exploratory industrial case study with Hacon’s agile test engineering team, examining the introduction of an agentic AI system for automated test script generation and its integration into the team’s workflow. We address the following research question:

RQ: How does integrating an agentic AI system for automated test generation affect productivity, test script quality, and human–AI collaboration within an agile testing team?

We introduce an agentic AI teammate that generates executable system test scripts from validated specifications using retrieval-augmented generation (RAG) and a bounded multi-agent workflow, integrated with Hacon’s CI pipelines and supporting human review and artifact governance. Evaluation is based on artifact analysis and practitioner feedback. Our contributions are: (C1) We present the design of an agentic AI system that transforms validated manual test specifications into executable regression test scripts within an agile testing workflow. (C2) We describe governance, col-laboration, and review practices for integrating an AI teammate into agile test engineering workflows. (C3) We empirically evaluate the impact of this approach on productivity, test script quality, and human–AI collaboration through an in-dustrial case study. The rest of the paper is structured as follows: Section 2 describes the in-dustrial context and the manual-to-automated testing bottleneck at Hacon. Sec-tion 3 presents the architecture of the Hacon Test Automation Copilot. Section 4 explains how the Copilot is integrated into the agile testing workflow and how human–AI collaboration is organized. Section 5 reports the empirical evaluation and key findings from the industrial case study. Section 6 discusses implications, limitations, and directions for future work.

## 2 Industrial Context and Problem Statement

Large industrial software organizations developing complex, long-lived systems increasingly rely on automated regression testing to manage scale and frequent change [8,11,3]. Hacon (a Siemens company) represents such an industrial set-ting, developing large-scale transportation planning and scheduling software within a mature agile development organization, delivering frequent releases

[Source page 3]

An Agentic-AI Teammate from Manual to Automated Testing 3

through short development sprints supported by robust CI pipelines and es-tablished system-level test automation. In this environment, regression testing involves repeatedly executing system-level tests to ensure that newly introduced changes do not break existing functionality. These tests are continuously inte-grated and executed within the shared CI pipeline, with the studied test engi-neering team collaborating closely with development teams throughout the agile development process. Within Hacon’s testing workflow, test specifications are first created and validated by test engineers before being manually translated into executable automation scripts. This translation step requires significant engineering effort and domain expertise, resulting in a bottleneck where the number of validated test specifications grows faster than the team’s capacity to automate them.

**Fig. 1: Growth of manual and automated system tests across monthly releases in 2025. Manual tests dominate the regression suite, while automated coverage increases gradually, illustrating the persistent gap between manual specifications and automated scripts.**

![Fig. 1](articles/a55/images/a55-001.png)

Despite continuous investment in automation and dedicated test engineering teams, Hacon faces a persistent challenge: manual test specifications continue to outpace the rate at which they are automated. As shown in Figure 1, automated test coverage increases steadily by 1–2% per release, yet manual tests still account for 82–87% of the total, with their absolute number growing by 10–20% per release. This ongoing automation gap results in increased manual testing effort in the regression suite and slower feedback cycles, motivating the need for AI-assisted approaches that can accelerate script creation while upholding Hacon’s high standards for quality, maintainability, and governance.

## 3 System Architecture: Hacon Test Automation Copilot

To address the automation bottleneck described in Section 2, we developed the Hacon Test Automation Copilot, an agentic AI system that generates executable

[Source page 4]

4 M. El Outmani et al.

system-level test scripts from validated specifications. The Copilot operates as an asynchronous, batch-oriented collaborator, preparing candidate automation artifacts ahead of sprint activities and integrating with Hacon’s continuous in-tegration (CI) workflow. Test specifications are placed in a designated input folder and processed via a command-line trigger. As shown in Figure 2, the Copilot processes each specification and produces review-ready artifacts: the generated script, Jenkins execution logs, structured summaries, and execution traces in MLflow. Test en-gineers review these outputs to decide on acceptance, refactoring, or rewriting before adding scripts to the regression suite.

**Fig. 2: Overview of the Hacon Test Automation Copilot architecture and its in-teraction with test engineers. The system generates candidate test scripts from validated specifications, executes them in the CI environment, evaluates the results, and produces review-ready artifacts for human validation before inte-gration into the regression suite.**

![Fig. 2](articles/a55/images/a55-002.png)

The Copilot’s architecture implements a bounded generation–execution–evaluation loop, orchestrated to respect iteration limits and CI resource availability. Within each cycle, a Generator agent uses retrieval-augmented generation (RAG) over historical specification–script pairs to create candidate test scripts. These are executed in a Jenkins environment, with the application under test and logs collected. An Evaluator agent analyzes execution logs for syntactical and se-mantic correctness, coverage, and improvement potential. A Reporter agent consolidates results into structured summaries and execution reports for both test managers and engineers. All traces are recorded in MLflow for traceability. By operating asynchronously and autonomously, the agentic AI teammate generates candidate automation artifacts in advance, allowing engineers to re-view them without interrupting ongoing development activities. The system is configurable and supports maintainability by expanding the RAG base and up-

[Source page 5]

An Agentic-AI Teammate from Manual to Automated Testing 5

dating prompts. The architecture is designed for seamless integration and future extensibility.

## 4 Integration and Human–AI Collaboration in the Agile Testing Workflow

The Copilot was integrated into Hacon’s agile testing workflow as a silent AI teammate, operating asynchronously to generate candidate automation scripts before each sprint. This fits the team’s sprint-based process, where regression tests must be ready and validated quickly. Instead of continuous interaction, the Copilot produces first-draft artifacts for later review and refinement by test engineers prior to inclusion in the regression suite. Test specifications, created and validated by engineers and managers, are exported as input to the Copilot. The AI system generates candidate scripts, which the test automation team reviews at the sprint’s start. This setup lets the AI handle repetitive script generation and initial validation, while engineers focus on interpretation, refinement, and approval. Engineers review artifacts and execution evidence to ensure tests match the intended behavior. Scripts are modified or rewritten as needed before acceptance. Governance is ensured by explicit human oversight and artifact traceabil-ity. The Copilot has bounded autonomy: it cannot add scripts to the regression suite without human approval, and all outputs are recorded. This review process keeps automated test generation aligned with quality standards and maintains accountability.

## 5 Evaluation and Results

This section presents the empirical evaluation of the agentic AI system’s impact on productivity, test script quality, and human–AI collaboration in Hacon’s agile test engineering workflow.

## Study Design and Data Collection

The evaluation was conducted over a four-week period with Hacon’s test engi-neering team (five engineers). We selected 61 test specifications (Xray format), spanning six functional areas and varying in complexity (2–18 steps per case, story point estimates 3–8, and pre-rated input clarity from A to D). For each, the Copilot generated an initial test script, which was then reviewed and refactored by a human engineer. Data collection included:

– Structured Survey: Engineers rated each script using a standardized form, assessing block-level correctness, overall quality, readability, usability, and test smells (1–5 Likert scale), and provided open-text recommendations. The survey also covered the clarity, completeness, accuracy, and actionability of the generated markdown reports.

[Source page 6]

6 M. El Outmani et al.

– Artifact Comparison: For a focused subset of approximately 20 represen-tative cases, two expert test engineers conducted a detailed artifact compar-ison. Using version control, they systematically compared the AI-generated scripts to the final, human-corrected versions, assessing semantic equivalence, maintainability, and recurring issues.

## Key Results and Insights

1. Productivity Artifact comparison revealed that, on average, 30–50% of the AI-generated code per script was retained unchanged by test engineers. This indicates that the AI teammate can provide a substantial head start in script authoring, reducing the time required to move from specification to executable test.

2. Test Script Quality Most AI-generated scripts needed moderate to major hu-man edits: of 49 scripts, 15 were fully rewritten, 20 required major, 13 medium, and 1 minor changes. Common issues included: ‘...test data should be external-ized...’, ‘...unnecessary imports...’. Typical issues were hardcoded data (31/49), redundant imports (29/49), unused objects (23/49), and missing or incorrect validations (over 30 cases). These issues primarily affected maintainability, read-ability, and long-term usability rather than basic functional correctness. Such quality concerns are critical in Agile and Scrum environments, where regression suites must remain stable, maintainable, and easy to evolve alongside frequent releases.

3. Human–AI Collaboration Version control analysis of all corrected scripts, to-gether with qualitative feedback, highlighted a dynamic collaboration pattern. Engineers frequently replaced AI-generated code blocks with established, trusted snippets from previous projects, even when the AI’s logic was technically cor-rect. This behavior reflected a preference for familiar and maintainable code. The artifact comparison further showed that the AI’s literal interpretation of specifications—stemming from the fact that test specs were designed for hu-mans who intuitively know what to ignore or adapt. Human review remained essential, especially to address implicit domain knowledge and ensure production readiness.

## 6 Discussion, Lessons Learned & Future work

Discussion. This exploratory industrial case study shows that integrating an agentic AI teammate into an Agile regression testing workflow can accelerate the conversion of validated test specifications into automated scripts, but it also exposes significant limitations. While the AI system provided a measurable productivity boost—helpful in about 30% of evaluated cases—most generated scripts required moderate to major human intervention before they could be used in the regression suite. Client feedback highlighted that the agent often

[Source page 7]

An Agentic-AI Teammate from Manual to Automated Testing 7

produced solutions that were “technically correct, which in this case is a bad kind of correct,” meaning the scripts met the literal requirements but failed to align with maintainability and domain-specific expectations valued by Agile and XP teams. The client also questioned the representativeness of the test set, the completeness of test descriptions, and identified the need for further evaluation and possibly explicit Framework domain convention support. These points chal-lenge the generalizability of our findings and suggest that the effectiveness of AI-driven automation is highly dependent on the quality and clarity of input specifications, as well as on ongoing human review. The results also surfaced key assumptions that do not always hold in real-world Scrum and Agile environments. The AI system’s performance relied on the premise that test specs are complete, data is fully known and available, and ex-isting automation scripts are both accurate and stable—assumptions that prac-titioners recognized as fragile. The agent’s literal approach exposed ambiguities and gaps that human testers routinely resolve using tacit knowledge, reinforcing that human oversight remains indispensable for ensuring semantic correctness, maintainability, and trust in the regression suite. While the client’s goal is to close the automation gap with lower cost and moderate investment by “automat-ing the automation with AI,” our findings indicate that sustainable gains require not only technical advances but also improved specification practices and explicit human–AI collaboration. Future work should focus on co-adaptation: enhancing AI capabilities through feedback and better prompts, and supporting teams in authoring clearer, more actionable test specifications.

## Lessons Learned. key lessons emerged from deployment and evaluation:

– Specification Clarity is Foundational: AI effectiveness depends on clear, complete specifications. Human engineers routinely bridge gaps using tacit knowledge, but the AI requires unambiguous, comprehensive instructions. – AI Follows, Humans Lead: The AI’s literal interpretation of specifications can lead to “technically correct” but contextually inappropriate solutions, underscoring the need for domain-informed review. – Human Review Is Indispensable: Despite automation, human oversight is indispensable for ensuring semantic correctness, maintainability, and trust in the regression suite. – Assumptions Must Be Challenged: The project surfaced several im-plicit assumptions—about test set representativeness, data availability, and maintenance effort—that require ongoing scrutiny as the system evolves. – Co-Adaptation is Key: Sustainable productivity gains will require both improved AI adaptation (via better prompts, feedback loops, and semantic evaluation) and changes in human practices (such as specification authoring and review routines).

Limitations. The study is limited to one company, a small team, and a spe-cific set of scripts. Results may not generalize to other settings. Practitioner feedback may be biased, and the evaluation period was short. Technical choices in orchestration, prompt engineering, and integration may affect reproducibility.

[Source page 8]

## 8 M. El Outmani et al.

Future Work. Future work will focus on co-adaptation between humans and AI. We plan to (1) improve AI adaptation by integrating expert feedback and adding specialized agents for semantic evaluation, and (2) support teams in stan-dardizing specification practices and authoring clearer test steps. These steps aim to further reduce the gap between specifications and scripts, and to strengthen human–AI collaboration for more effective and scalable regression automation.

Acknowledgments. We gratefully acknowledge the partnership and support of Ha-con (a Siemens company) in providing the industrial context, data, and invaluable practitioner feedback for this study. Their collaborative engagement was essential to the system’s deployment and evaluation.

## Disclosure of Interests. All authors declare that they have no conflicts of interest.

## References

1. Augusto, C., Bertolino, A., De Angelis, G., Lonetti, F., Morán, J.: Large language models for software testing: A research roadmap. arXiv preprint arXiv:2509.25043 (2025) 2. Böckeler, B.: Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl — martinfowler.com. https://martinfowler.com/articles/exploring-gen-ai/ sdd-3-tools.html, [Accessed 21-01-2026] 3. Dingsøyr, T., Nerur, S., Balijepally, V., Moe, N.: A decade of agile methodologies: Towards explaining agile software development. Journal of Systems and Software 85, 1213–1221 (06 2012). https://doi.org/10.1016/j.jss.2012.02.033 4. Forsgren, N., Humble, J., Kim, G.: Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations. IT Rev-olution (2018), https://books.google.de/books?id=Kax-DwAAQBAJ 5. Kim, G., Behr, K., Spafford, G.: The Phoenix Project: A Novel about IT, De-vOps, and Helping Your Business Win. The Phoenix Project, IT Revolution (2018), https://books.google.de/books?id=H6x-DwAAQBAJ 6. Ndukwe, N.: Software Testing Metrics That Matter: From Defect Density to Compliance Reporting in Enterprises — qodo.ai. https://www.qodo.ai/blog/ software-testing-metrics/, [Accessed 21-01-2026] 7. Neumann, M., Bischof, L., Hinz, N.E., Stockmann, L., Schrader, D., Ahaus, A.C., Demirci, E.C., Gabel, B., Rauschenberger, M., Diebold, P., et al.: Between policy and practice: Genai adoption in agile software development teams. arXiv preprint arXiv:2601.07051 (2026) 8. Rothermel, G., Harrold, M.J.: A safe, efficient regression test selection technique. ACM Trans. Softw. Eng. Methodol. 6(2), 173–210 (Apr 1997). https://doi.org/ 10.1145/248233.248262, https://doi.org/10.1145/248233.248262 9. Schwaber, K., Beedle, M.: Agile Software Development with Scrum. Prentice Hall PTR, USA, 1st edn. (2001) 10. Tawosi, V., Ramani, K., Alamir, S., Liu, X.: Almas: an autonomous llm-based multi-agent software engineering framework. arXiv preprint arXiv:2510.03463 (2025) 11. Yoo, S., Harman, M.: Regression testing minimization, selection and prioritization: a survey. Softw. Test. Verif. Reliab. 22(2), 67–120 (Mar 2012). https://doi.org/ 10.1002/stv.430, https://doi.org/10.1002/stv.430
