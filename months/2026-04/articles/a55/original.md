[Source page 1]

# LAMeD: LLM-generated Annotations for Memory Leak Detection

Ekaterina Shemetova katyacyfra@gmail.com St. Petersburg University St. Petersburg, Russia

Anton Alekseev PDMI RAS St. Petersburg University St. Petersburg, Russia KSTU n. a. I. Razzakov Bishkek, Kyrgyzstan


## Alexey Rukhovich AI Foundation and Algorithm Lab Moscow, Russia

arXiv:2505.02376v1  [cs.SE]  5 May 2025


## Vadim Lomshakov PDMI RAS St. Petersburg, Russia


## Abstract

Static analysis tools are widely used to detect software bugs and vulnerabilities but often struggle with scalability and efficiency in complex codebases. Traditional approaches rely on manually crafted annotations—labeling functions as sources or sinks—to track data flows, e.g., ensuring that allocated memory is eventually freed, and code analysis tools such as CodeQL, Infer, or Cooddy can use function specifications, but manual annotation is laborious and error-prone, especially for large or third-party libraries. We present LAMeD (LLM-generated Annotations for Memory leak Detection), a novel approach that leverages large language models (LLMs) to automatically generate function-specific annotations. When integrated with analyzers such as Cooddy, LAMeD significantly improves memory leak detection and reduces path explosion. We also suggest directions for extending LAMeD to broader code analysis.

CCS Concepts

• Software and its engineering →Software verification; Automated static analysis; • Computing methodologies →Natural language processing.

Keywords

Software testing, Static Analysis, Memory leak detection, Annotation generation, Large language models

ACM Reference Format: Ekaterina Shemetova, Ilya Shenbin, Ivan Smirnov, Anton Alekseev, Alexey Rukhovich, Sergey Nikolenko, Vadim Lomshakov, and Irina Piontkovskaya. 2018. LAMeD: LLM-generated Annotations for Memory Leak Detection. In . ACM, New York, NY, USA, 10 pages. https://doi.org/XXXXXXX.XXXXXXX

Conference’17, July 2017, Washington, DC, USA © 2018 Copyright held by the owner/author(s). Publication rights licensed to ACM. This is the author’s version of the work. It is posted here for your personal use. Not for redistribution. The definitive Version of Record was published in , https: //doi.org/XXXXXXX.XXXXXXX.


## Ilya Shenbin PDMI RAS St. Petersburg, Russia


## Ivan Smirnov ITMO University St. Petersburg, Russia

Sergey Nikolenko St. Petersburg Department of the Steklov Institute of Mathematics St. Petersburg, Russia


## Irina Piontkovskaya AI Foundation and Algorithm Lab Moscow, Russia

1 Introduction

Memory leaks are a critical class of software defects that waste system resources, degrade performance, and can lead to system failures. Consequences can be severe and affect millions of users, including the gradual slowdown of web browsers or high-profile incidents like the 2012 AWS outage1, which websites Reddit and Foursquare among others, or the 2017 Bitcoin crash due to an alleged memory leak2. Vulnerabilities like OpenSSL’s Heartbleed [22] show how improper memory management can lead to catastrophic outcomes. Memory leaks are notoriously hard to detect, often requiring sophisticated techniques beyond manual inspection. Several automated approaches have been developed to aid in this process, including binary analysis, which focuses on examining compiled code to identify abnormal memory usage patterns, source-code-based analysis, which inspects source code and uses symbolic reasoning and data flow analysis to evaluate potential states without executing them, and dynamic program analysis, which integrates runtime execution with symbolic methods. Despite their strengths, these methods have limitations when dealing with large codebases and complex memory management systems. Static analysis methods are effective at uncovering subtle errors by systematically exploring various program paths, but they typically depend on rule-based annotations that designate functions as memory allocation sources or deallocation sinks, and are vulnerable to path explosion, an exponential growth in execution paths in complex systems. Many static memory leak detectors, including CodeQL, Semgrep, and Cooddy, rely on rules and specifications— hereafter called annotations—to mark functions as allocation or deallocation points. For instance, CodeQL enables custom allocation models (e.g., for OpenSSL functions such as CRYPTO_malloc and CRYPTO_zalloc) to refine its analysis. Similarly, Cooddy uses structured annotations (as shown in Fig. 1) to indicate whether memory is allocated or freed. Although some tools can derive these annotations automatically, doing so remains challenging due to the

1https://techcrunch.com/2012/10/27/amazon-web-services-outage-caused-bymemory-leak-and-failure-in-monitoring-alarm/ 2https://www.testbytes.net/blog/12-software-bugs-that-caused-epic-failure/


[Source page 2]

Conference’17, July 2017, Washington, DC, USA Shemetova et al.

Data Annotation name

"operator delete[](_ZdaPvRKSt9nothrow_t)":[[],[],["FreeSink::3"]]

Function signature Mangled function signature (optional)

Annotations for returned value

Annotations for parameter №1

Annotations for parameter №2


![Figure 1](articles/a55/images/a55-001.png)

Figure 1: Annotating an “operator delete[](void*, std:: nothrow_t const&)” function (from Cooddy docs; FreeSink means freeing a variable with a free function of “type 3”).

need for heuristics that vary across codebases. For example, CodeQL marks a function as allocating based on its name and signature, missing many functions. Kernel memory leak detector K-Meld [23] uses kernel-specific heuristics and context-aware rule mining to detect functions of interest. Manual annotation by domain experts remains common despite its limited scalability and accuracy. To address these problems, in this work we introduce LAMeD (LLM-generated Annotations for Memory leak Detection), a novel approach that employs large language models (LLMs) to automatically generate tool-specific annotations for C/C++ functions, thereby enhancing memory leak detection, especially in complex, challenging codebases. LAMeD is designed to overcome key challenges in static analysis such as path explosion and the high overhead of manual annotation. Specifically, we address the following research questions:

RQ1: How do LLM-generated annotations compare with manual and heuristic-based annotations? RQ2: Can LLM-generated annotations improve the accuracy of real-life memory leak detection? RQ3: How do LLM-generated annotations influence the number of warnings reported by the analyzer as compared to the “no annotations” setting? Our experimental evaluation shows that integrating LLM-generated annotations with static analysis tools increases real-life memory leak detections in complex codebases for both of the two considered static code analyzers. However, for some projects the number of the analyzers warnings significantly grows as a result. The rest of the paper is structured as follows: Section 2 provides background on static analysis and LLMs, Section 3 outlines our proposed approach, Section 4 presents a motivating example, Section 5 shows our comprehensive evaluation study and discusses its results, Section 6 reviews related research, and Section 7 concludes the paper and suggests directions for future work.

2 Preliminaries

In this section, we review the necessary background for this work, focusing on static program analysis for memory leak detection and using large language models (LLMs) for source code analysis.


## 2.1 Static Program Analysis

Static analysis encompasses a wide range of techniques that inspect source or object code without executing it. These methods are known to be effective in identifying deep-seated bugs, such as memory leaks, that often elude conventional testing methods. However, two key challenges remain:

• scalability: as codebases increase in size and complexity, the number of potential execution paths grows exponentially, and this path explosion makes it computationally expensive— or even infeasible—to examine every possible path; • need for customization: out-of-the-box static analysis tools come with built-in rules that often fail to capture the behaviors of a specific codebase; to improve accuracy, users have to supply custom annotations (e.g., designating certain functions as sources for data input or memory allocation and others as sinks for deallocation); this is critical for memory leak detection since standard functions such as malloc and free are often found only deep in the call stack, obscured by custom or external memory management routines, leading to key paths being overlooked and memory leaks missed.


## 2.2 LLMs for Source Code Analysis

Large Language Models (LLMs) are Transformer-based [62] architectures trained on massive datasets, including natural language and code. While originally developed for natural language processing, modern LLMs such as OpenAI’s Codex, Meta’s CodeLlama [56], DeepSeek-Coder [31], and Codestral3 have shown exceptional capabilities in understanding and reasoning about code, solving tasks such as code generation, completion, and repair. They offer several important advantages for code analysis:

• automated annotation: LLMs can generate function-specific annotations that guide static analyzers, effectively reducing the number of paths that need to be explored and addressing the path explosion problem; • tailored insights: by understanding the context and relationships between functions, LLMs produce annotations that are more comprehensive and accurate than manual efforts; • adaptability: operating effectively in zero-shot or few-shot settings, LLMs can adapt to new codebases without extensive fine-tuning; their ability to process natural language comments and documentation further enables them to infer programmer intent, which is especially useful for legacy code with sparse documentation.

3 Motivation and Idea

In this section, we present the core motivation behind integrating LLMs with static analysis for memory leak detection, illustrate the limitations of existing methods, and introduce our approach. Static code analyzers typically rely on predefined rules or “hints” called annotations to identify key code elements—functions, variables, and data flows—that may indicate potential vulnerabilities. E.g., marking certain functions as sources (e.g., those allocating memory via malloc) and sinks (that perform deallocation via free) can guide analyzers in detecting memory leaks, increasing the number of true positive detections by making the search process more precise and automatically excluding irrelevant paths. In mission-critical projects, annotations are typically written manually by specialists. However, manual annotation is both laborious and error-prone, and does not scale well to ever-evolving codebases in real-world projects, where custom memory management functions are common. These limitations motivate a more automated approach.

3https://mistral.ai/news/codestral/


[Source page 3]

LAMeD: LLM-Generated Annotations for Memory Leak Detection Conference’17, July 2017, Washington, DC, USA

Inspired by advances in natural language processing, where human annotation is increasingly supplemented by generative models [3, 42, 43, 50], we propose to leverage LLMs trained on public source code (see Section 6 and surveys [36, 70]) to generate custom, analyzer-specific annotations for functions in the codebase. Our approach is based on the premise that LLMs trained on vast code repositories can reliably identify code segments responsible for memory allocation and deallocation even in the presence of nonstandard structures or unconventional naming conventions. Unlike traditional formal methods, LLMs can use variable names, function names, and inline comments in their reasoning, yielding flexible and context-aware annotations. In this work, we present a proof of concept for this approach by focusing on prompt-based annotation generation without model fine-tuning. Our results, presented in Section 5, show encouraging results. The proposed approach can be structured as the pipeline shown in Fig. 2:

(1) extract the call graph and source code of all functions (and macros, if relevant) from the codebase; (2) extract context information from neighbors in the call graph; (3) prompt the LLM with the source code of each function and its call graph context to identify variables and arguments involved in memory [de]allocation, in JSON format [53]; (4) convert LLM outputs into function-specific annotations (the annotation set for some functions may be, and often is, empty); (5) provide generated annotations to the memory leak detector (either in its configuration or in the code itself); (6) execute the analysis with annotations.

Since querying an LLM incurs a significant cost, the annotation generation is less frequent—e.g., after major code changes—and its results are reused across many analysis runs. Similarly, call graph construction is done incrementally to reduce overhead; see Section 4 for an illustrative example. We begin by preprocessing the code by splitting it into individual functions and constructing a call graph to provide contextual information for each function. Using the Joern engine [38], we extract caller-callee relationships, function code, and other pertinent data to enrich the LLM prompts. For each function, we perform a two-step LLM query:

• initial query: we prompt the LLM (see Listing 1) with the function’s source code, optionally supplemented by the source of its callees, to obtain basic details such as argument names, the return variable, and variables holding pointers to newly allocated or freed memory; • post-processing: for functions flagged as allocating, we further validate that the memory is allocated to a new variable (and not merely assigned to an existing object or structure) by prompting the LLM again (see Listing 2); this prompt includes the source code of the function, its callees, and the relevant structure and argument names.

Finally, the LLM’s output is transformed into a JSON format compatible with the static analysis tool.

4 Illustrative Example

A memory leak occurs when a program allocates memory that is never subsequently released, eventually leading to resource depletion. Consider the example in Listing 3, which demonstrates a real


![Listing 1](articles/a55/images/a55-003.png)

Listing 1: Prompt template for annotation generation. {code} is the source code of the function and {func_name} is its name (without arguments).

You are a C developer. Your task is to answer the following questions about a code snippet. Which variables contain pointers to the memory allocated in function {func_name}? Put the answer in the "allocated_variables" field. Which variables contain pointers to the memory deallocated in function {func_name}? Put the answer in the "deallocated_variables" field. Return the final answer as a short JSON object.

# code {code}


![Listing 2](articles/a55/images/a55-004.png)

Listing 2: Prompt template for an additional check; {source} is the source code of the function and its callees, {func_name}, name of the function, {structure}, name of the structure passed by reference, {variable_name}, name of the argument.

You are a C developer. Your task is to answer the following question about a code snippet. Does the returned value of the function {func_name} point to the part of {structure} structure which is passed as an argument {variable_name}?

Give a detailed answer in JSON format without any comments.

{source}

memory leak that was fixed in the libsolv library4. In this case, memory is allocated to the variable leadsigchksum by the function solv_chksum_create, but the corresponding deallocation is omitted at line 1900, resulting in a leak. The typical strategy for detecting such leaks involves tracing the data flow from the allocation point to the program’s exit or deallocation routines. Standard analyzers often identify allocation functions such as malloc or realloc. However, when custom allocation functions such as solv_chksum_create are used, the analyzer must inspect not only the function itself but also its callees to confirm that the allocated memory is eventually freed. This task becomes even more challenging when the function is part of a third-party library that is not readily available for analysis. To mitigate these challenges, the analyzer’s configuration can be augmented with additional information about the custom functions. For instance, annotating the solv_chksum_create function as an allocating function (see Listing 4) guides the Cooddy analyzer to check that the memory returned by this function is properly deallocated. This targeted annotation compensates for the limitations of generic heuristics, ensuring that critical memory leaks are not overlooked even in complex codebases.

5 Evaluation

In this section, we present our experimental setup and show how LLM-based annotation generation enhances memory leak detection by static analysis tools. We measure both the accuracy of the annotations in identifying memory leaks and their impact on the overall performance of the analyzers. We compare the LLM-enhanced versions of CodeQL and Cooddy against their baseline configurations

4https://github.com/openSUSE/libsolv/commit/98a75959e13699e2ef35b0b011a88a6d224f227e#diff- 06a5bd14eb15124f5d8d2e346f7226cb8b4ec47b8a205a77fb51c276f227781eL1900


[Source page 4]

Conference’17, July 2017, Washington, DC, USA Shemetova et al.

Call graph

Building For all functions in the codebase

For all functions in the codebase


```text
void *
foobar(size_t len)
{
```

Memorize the code:


```text
void *
foobar(size_t len)
{
  void *r =
  malloc(len ? 
         len : 
         1);
  if (!r)
    solv_oom(0, len);
...
...
```


```text
 void *r = 
 malloc(len ? len : 1);
 if (!r)
   solv_oom(0, len);
 return r;
}
```

source

fname

foobar

context

...

LLM's output Function

Prompt


![Listing 3](articles/a55/images/a55-005.png)

Listing 3: Code demonstrating a memory leak vulnerability in the libsolv library.

1890 ... 1891 /* process lead */ 1892 if (chksumtype) 1893 chksumh = solv_chksum_create(chksumtype); 1894 if ((flags & RPM_ADD_WITH_LEADSIGID) != 0) 1895 leadsigchksumh = solv_chksum_create(REPOKEY_TYPE_MD5); 1896 if (fread(lead, 96 + 16, 1, fp) != 1 || getu32(lead) != 0xedabeedb) 1897 { 1898 pool_error(pool, -1, "%s:␣not␣a␣rpm", rpm); 1899 fclose(fp); 1900 return 0; 1901 } 1902 ...

Listing 4: A sample Cooddy annotation for the solv_chksum_create function from libsolv, which hints that the returned value should be deallocated.


![Listing 4](articles/a55/images/a55-006.png)


1 "solv_chksum_create(solv_chksum_create)": [ 2 [ 3 "AllocSource::1" 4 ], 5 [] 6 ]

using two datasets: a manually annotated cJSON library and a reallife memory leak dataset drawn from several C projects.


## 5.1 Experimental Setup

5.1.1 Static Analysis Tools. In our experiments, we used three static analysis tools: CodeQL5, Cooddy6, and Infer. CodeQL is an industry-leading semantic code analysis engine with a wide array of built-in rules and queries for code analysis, as well as facilities for creating custom rules. In our experiments with CodeQL, we extended the set of CodeQL’s C/C++ models7 by incorporating custom memory models derived from our annotated function descriptions. For leak detection, we used the built-in query sets

5https://codeql.github.com/ 6An open source version at https://github.com/program-analysis-team/cooddy 7https://github.com/github/codeql/tree/main/cpp/ql/lib/ext

Analyzer

Repository

Adding  to the config


```text
 { 
  ... 
  "foobar": { 
   "return":
      ["AllocSource"],
   "param1":
      [], 
  }, 
  ... 
 }
```


```text
{
 "allocated_variables":
   ["r"],
 "deallocated_variables":
   [],
 "arguments":
   ["len"],
 "returning_variable":
   ["r"]
 }
```

LLM

Annotations list


![Figure 2](articles/a55/images/a55-002.png)

Figure 2: The proposed LLM-enhanced memory leak detection pipeline.

MemoryNeverFreed.ql8 and MemoryMayNotBeFreed.ql9, which operate in conjunction with our custom (generated) and built-in C/C++ models. Additionally, CodeQL includes a heuristic named HeuristicAllocationFunctionByName10 for recognizing additional allocation functions, which we also executed separately. Cooddy is a less widely known tool11, an extensible static code analysis engine designed for C/C++/Java. Cooddy can perform both data flow analysis (DFA) and static symbolic execution (SSE). It provides a set of checkers for various common faults and allows to add custom checkers. For memory leak detection, we used the built-in MemoryAndResourceLeakChecker12, configuring it with function annotations AllocSource for allocation functions and FreeSink for deallocation functions13. For a comparative analysis of LLM-enhanced and “vanilla” versions of Cooddy and CodeQL, we conduct experiments using the widely adopted open-source static analyzer, Infer, which targets a broad range of potential faults across a number of programming languages (see Section 6.1.2 for more references). We used Infer’s Pulse analyzer, focusing only on detections labeled as MEMORY_LEAK_C. For each project, we supplied a compile_commands.json file, automatically generated via CMake or Bear [49] depending on the project’s build configuration, and executed the “infer run” command, indicating that only Pulse analyzer is to be used and providing the path to the compilation database.

5.1.2 Data. Since we use the LLM in a zero-shot setting, we only describe the datasets we have used for evaluation. Issues that are our main focus in this study are hard to find and reproduce, and

8https://github.com/github/codeql/blob/main/cpp/ql/src/Critical/ MemoryNeverFreed.ql 9https://github.com/github/codeql/blob/main/cpp/ql/src/Critical/ MemoryMayNotBeFreed.ql 10https://github.com/github/codeql/blob/631ccdf380d12ae0d4720d2e9e1c32be6bca1693/ cpp/ql/lib/semmle/code/cpp/models/implementations/Allocation.qll#L365 11See documentation at https://github.com/program-analysis-team/cooddy/tree/ master/docs and in the work [28]. 12https://github.com/program-analysis-team/cooddy/blob/master/docs/ MemoryAndResourceLeakChecker.md 13https://github.com/program-analysis-team/cooddy/blob/master/docs/Annotations. md


[Source page 5]

LAMeD: LLM-Generated Annotations for Memory Leak Detection Conference’17, July 2017, Washington, DC, USA

here we present our attempt to overcome this problem and evaluate the proposed approach from different perspectives. We construct datasets that would allow to study several aspects of LLM-enhanced static analysis targeted at memory leak detection.

Manually annotated cJSON library. Five authors of this paper labeled 30+ methods of the open source cJSON library each with indicators whether the function’s arguments or returned values should or should not be annotated as allocating or deallocating memory. Note that annotation guidelines cannot be complete (otherwise this task would be easy to solve via formal rule-based methods); annotators were instructed to choose functions that are used in the project as constructor/destructor-like functions and carefully analyze their usage: if a function allocates memory that should be deallocated separately, then the function is labeled as an allocating function. Initial manual annotations were reviewed, and especially ambiguous cases were resolved by an expert annotator (one of the authors). The resulting dataset corresponds to the latest version of the cJSON repository’s master branch,14 and comprises 152 functions, each optionally annotated with the tags AllocSource or FreeSink. None of the functions have both tags, 44 functions were marked as performing memory allocation (AllocSource), 11 as performing deallocation (FreeSink), and the remaining 97 functions were left unlabeled. The purpose of this annotation scheme is to check whether LAMeD can find all allocating/deallocating functions. Also, it is important not to mark redundant functions since this may lead to a lot of false positives in the analysis. We use this manually labeled dataset to compare different LLM models and context settings. The best configuration in terms of precision/recall was then used to generate annotations for static code analysis tools on our real-life memory leak dataset described below.

Real-life memory leak dataset. To evaluate the approach on realworld memory leaks, we selected several C projects from the DiverseVul [15] vulnerabilities dataset based on two criteria: easy compilation in modern environments (without complex setups involving outdated dependencies) and documented resolved memory leak issues available on GitHub. For each selected case, we have manually chosen memory leaks (“target bugs”) that have been reported, confirmed, and fixed by developers. Each memory leak is associated with its own “fixing” commit, and the repository state corresponding to the parent commit was included to the dataset. Project-specific statistics are summarized in Table 1. The table shows the average number of functions per repository (computed with Joern), the number of target bugs for each project (one bug corresponds to one version of the repository), and results of the analyzers (CodeQL, Cooddy, Infer) without any customization on the dataset. While reliably quantifying false-positive rates of memory leak detectors is challenging in such a scenario—additional, unrelated memory issues may exist—this dataset allows to verify if a detector can identify known memory leaks. Moreover, realworld memory-related bugs typically represent more challenging detection scenarios.

14https://github.com/DaveGamble/cJSON/tree/12c4bf1986c288950a3d06da757109a6aa1ece38.


![Table 1](articles/a55/images/a55-007.png)

Table 1: Real life memory leaks dataset and analyzer results.

Project # of functions # of target bugs # of target bugs found CodeQL Cooddy Infer

cjson 152 6 0 0 0 curl 2250 14 2 1 0 libsolv 1513 5 0 1 1 libtiff 1103 9 2 3 1 libxml2 2695 4 0 0 0 rabbitmq-c 274 2 1 0 0 libssh2 473 3 0 0 0

Total 8460 43 5 5 2


## 5.2 Annotation Quality

5.2.1 cJSON Results. To compare LLM-based annotations, we used the manually annotated cJSON library (Section 5.1.2). We tested three LLMs: Codestral [2], Qwen2.5-Coder-32B [37] and DeepSeekR1- 70B [30]15. In our experiments, these models provided responses that were properly structured (as JSON) and were consistent across different queries; meanwhile, the content quality of those responses was also significantly ahead of their alternatives. Apart from that, we prioritized working with models that could be deployed and queried offline in a local network, since processing proprietary code via an external service may not be feasible for projects with security restrictions. On this step, we evaluate of the impact of additional context and filtering on the LLMs’ performance in the task of annotation generation. The metrics were calculated based on the manual labeling, and the resulting comparison is shown in Table 2. We count as a true positive (TP) a function that was annotated and correctly marked in terms of whether it allocates or deallocates. A function is considered to be a false positive (FP) if it was annotated with a different label. The false negative cases (FN) are functions that were not annotated with LLM (had an empty label set) but were annotated in the ground truth dataset. We computed the Precision and Recall metrics as follows:

Precision = TP TP + FP, Recall = TP TP + FN. (1)

In our comparison, we considered different configurations: functions provided in prompts enriched with called functions (callees) as context and without; moreover, we tested how post-filtering affects the results. Based on the comparison, models provide different total numbers of generated annotations; DeepSeek-R1-70B tends to generate more than others. Thus, it expectedly delivers the highest recall value 0.646 and the lowest precision value 0.574. Post-filtering allows to decrease the total number of annotated functions by about 20-25% and noticeably increase precision for every run. Besides, additional context worked differently for the models, and it was only with Qwen2.5-Coder-32B that adding the context increased the precision. The model with the largest number of parameters, DeepSeek-R1- 70B, did not provide the better results in comparison, which can

15Llama distillation of the R1 model available at https://huggingface.co/deepseekai/DeepSeek-R1-Distill-Llama-70B


[Source page 6]

Conference’17, July 2017, Washington, DC, USA Shemetova et al.


![Table 2](articles/a55/images/a55-008.png)

Table 2: LLM-based annotations on cJSON: true positives (TP), false positives (FP), false negatives (FN), precision and recall; CE — context-enriched, PF — post-filtered, # — total annotations generated.

Model CE PF TP FP FN Prec Rec #

DeepSeek-R1-70B — — 31 23 17 0.574 0.646 54 — ✓ 30 12 18 0.714 0.625 42 ✓ — 29 23 18 0.558 0.617 52 ✓ ✓ 28 13 19 0.683 0.596 41

Codestral — — 28 12 20 0.7 0.583 40 — ✓ 28 2 20 0.933 0.583 31 ✓ — 23 14 24 0.622 0.489 37 ✓ ✓ 22 6 25 0.786 0.468 28

Qwen2.5-Coder-32B — — 31 12 16 0.721 0.66 43 — ✓ 29 3 18 0.906 0.617 32 ✓ — 28 10 20 0.737 0.583 38 ✓ ✓ 27 2 21 0.931 0.562 29

be connected with the code-related training of two other models. The results for Codestral and Qwen2.5-Coder are close in average for the task, but Codestral has fewer parameters (22B) and is thus faster during inference, which may be important for large-scale use cases of LLM-based annotations. For this reason, we chose to perform real-life memory leak detection quality estimation with the Codestral model with post-filtering.

5.2.2 CodeQL heuristic vs. LAMeD annotations. CodeQL has its own heuristic HeuristicAllocationFunctionByName16 for recognizing additional allocation functions. According to the documentation, it requires that (1) the word alloc appears in the function name, (2) the function returns a pointer type, and (3) there is be a unique parameter of unsigned integer type. We have generated annotations with CodeQL for projects from our real-life dataset and checked the intersection sizes with LAMeDgenerated annotations. The resulting comparison is shown in Table 3. The second and third column show the average number of generated annotations per project by LAMeD and CodeQL respectively, the column “𝐴LAMeD ∩𝐴CodeQL” shows the average number of common annotations in LAMeD and CodeQL generated sets. The number of LAMeD-generated annotations significantly exceeds the number of CodeQL heuristic annotations on all projects since CodeQL uses only one heuristic (such as function naming and signature) while LAMeD can consider a large variety of cases. For most projects, LAMeD was able to find all allocation functions that were found by CodeQL, but in the case of cJSON and libxml2, LAMeD was not able to recognize some “low-level” allocation functions such as cJSON_malloc and myMallocFunc, seemingly due to the fact that those functions do not directly contain variables that hold pointers to allocated memory. At the same time, CodeQL annotated them correctly based on the name and signature.

16https://github.com/github/codeql/blob/631ccdf380d12ae0d4720d2e9e1c32be6bca1693/ cpp/ql/lib/semmle/code/cpp/models/implementations/Allocation.qll#L365

Table 3: CodeQL vs. LAMeD annotation sets.


![Table 3](articles/a55/images/a55-009.png)


Project LAMeD CodeQL 𝐴LAMeD ∩𝐴CodeQL

cjson 24 1 0 curl 117 1 1 libsolv 88 2 2 libtiff 18 0 0 libxml2 91 7 0 rabbitmq-c 10 1 1 libssh2 27 3 1


## 5.3 Real-Life Memory Leak Detection Quality

To check the impact of generated annotations on real memory leak detection by static code analyzers, we consider two important characteristics: the number of target bugs found and the number of analyzer warnings (with and without annotations). We have generated annotations for each repository in our reallife bug dataset; then, CodeQL and Cooddy were configured with generated annotations and run separately on each repository. Then we manually checked reports considering target files containing the target bug to confirm that the analyzer has found the bug. CodeQL uses its own annotations, generated by HeuristicAllocationFunction- ByName in both (no annotation/annotation settings). Also, CodeQL custom memory models use allocation functions in the assumption that the memory is always allocated to the returned value, so the LAMeD-generated annotation without this property were removed from consideration. Cooddy allows fine-grained configuration considering variables to which memory is allocated to, so we used the full set of annotations with it. The results of CodeQL and Cooddy are shown in Table 4. LAMeDgenerated annotations help increase the number of found bugs in different projects for both Cooddy and CodeQL. Interestingly, no bug was found in libxml2 despite the large number of annotations. The number of analyzer warnings with annotations increased significantly compared to the “without annotations” setting for both analyzers. It is easy to see a direct relationship between the number of annotations and number of warnings. Note also that some sets of annotations are more effective than others, e.g., cjson, libtiff, libssh2 annotations do not lead to a huge number of warnings but help find more bugs compared to the “no annotations” settings.


## 5.4 Discussion

Combining the semantic code understanding of LLMs with reliability of formal code analysis is an important and promising area of the research. Usually, formal methods are used to check the quality of LLM-generated code; our LAMeD approach works in the opposite direction, utilizing LLMs to improve the coverage and efficiency of a formal code analyzer. We chose Codestral as a backbone model for LAMeD based on annotated cJSON library functions and carried out a number of experiments on a real-life dataset as shown above. Few-shot prompting allows to increase the quality of LLM predictions on the target dataset. In this work, we focused on zero-shot prompts to compare results across different repositories without the impact of examples from specific ones. We have arrived at the following conclusions.


[Source page 7]

LAMeD: LLM-Generated Annotations for Memory Leak Detection Conference’17, July 2017, Washington, DC, USA


![Table 4](articles/a55/images/a55-010.png)

Table 4: CodeQL and Cooddy memory real leak detection results with and without LAMeD-generated annotations.

Project Avg. annot. Target bugs found Avg. analyzer warnings no ann. ann. no ann. ann.

CodeQL

cjson 24 0 1 0 29 curl 117 2 3 13 222 libsolv 88 0 1 28 158 libtiff 18 2 2 65 83 libxml2 91 0 0 5 118 rabbitmq-c 10 1 1 13 8 libssh2 27 0 2 15 35 Total 375 5 10 139 653

Cooddy

cjson 24 0 3 0 9 curl 137 1 2 47 102 libsolv 103 1 1 13 115 libtiff 24 3 4 13 26 libxml2 120 0 0 8 114 rabbitmq-c 10 0 0 1 4 libssh2 53 0 0 4 21 Total 471 5 10 86 391

First, we wanted to find out whether LLM prompting can be used as an aid or a replacement for a security specialist annotating sources and sinks for memory allocation-related processes in code. According to the manually annotated cJSON library, we can conclude that LLMs provide adequate precision and allow for making annotations more efficient since expert help will be needed less. Based on a comparison of LLM-generated and an analyzer’s heuristic-based annotations, such as CodeQL, we can answer RQ1: we have found that LLMs allow to annotate more complex functions based on the context such as solv_chksum_create, while they can ignore allocation functions such as cJSON_malloc, which can be labeled by simple name and signature-based heuristics. As for the impact of the annotations on the memory leak detection quality (RQ2), the total number of detected bugs not previously found by the tool has increased on average. Given that our approach is arguably straightforward, this inspires optimism. It is important to note, however, that the extensive number of annotated function marked by LLM may increase the number of found bugs but the price to pay for that is high: the number of analyzer warnings can increase drastically (RQ3). In practice, it can be a problem for large codebases: modern static analyzers suffer from a high rate of false positives by default without any specific annotations/configuration. The growth in the number of warnings using annotations can be explained by (1) false positive allocation functions in the annotation set, when the analyzer starts to expect deallocation which is really not required; moreover, every single call of such function yields a false positive warning; (2) the principle of operation of the analyzers themselves—even for perfect annotations false positives are possible, for example when the same function is

used both for separate memory allocation (creates some object that should be destructed by its deallocation function) and for allocation as a part of more complicated structure (e.g., the allocated object is added to a queue-like object, then deallocated together with it by queue destructor). In the first case, object allocation requires its own deallocation, while in the second case it does not. Importantly, in cases with a large number of annotated functions an analyzer’s performance may get worse depending on the analyzer architecture. However, we believe that there is an effective tradeoff between the number and completeness of the annotated functions and the memory leak detection effectiveness.

6 Related Work

In this section, we review research relevant to our study, starting with traditional, non-neural approaches to automated memory leak detection—covering both binary and source code analysis methods— and then surveying work that leverages large language models (LLMs) in source code analysis.


## 6.1 Memory Leak Detection before LLMs

6.1.1 Binary Analysis. Binary analysis tools for memory management are essential for languages and environments where unused memory cleanup (garbage collection) might not happen automatically. The most popular memory analysis tool for C/C++ is Valgrind [51], which can run the code in a “controllable” debugger-like environment and help identify memory leaks, uninitialized memory use, and invalid memory access among other issues. Valgrind’s dynamic analysis is especially valuable in cases when the memory leak has already somehow revealed itself or for proactive memory testing during the development process. However, these scenarios are not in the focus of our study; our primary goal is “scanning” the whole codebase for potential problems. Other notable binary analyzers include Dr. Memory17 [8], PurifyPlus18, Insure++19, Intel Inspector20, and others. Binary analysis can employ statistical methods such as PCA [45] and other machine learning techniques to uncover anomalies in memory access patterns [29, 47]. Address- Sanitizer [57] (integrated into GCC and CLang; LeakSanitizer is integrated into AddressSanitizer) works at the level of source code and needs to be enabled during compilation. Electric Fence21 represents another example of binary analysis; it hooks into memory allocation calls but does not annotate the binary itself; one could call it a runtime memory protection tool. Recently, attempts have been made to combine binary analysis with LLMs, e.g., the ChatWithBinary tool22, but this field is still at its infancy.

6.1.2 Source code Analysis. Tools from this class work directly with the project’s code and do not require runtime execution of the programmed logic. These tools are more suitable for a broad scan of the project for memory-related problems, e.g. as a part of a standard continuous integration pipeline, and hence are more relevant for the

17https://github.com/DynamoRIO/drmemory 18https://www.unicomsi.com/products/purifyplus/ 19https://www.parasoft.com/products/parasoft-insure/ 20https://www.intel.com/content/www/us/en/developer/tools/oneapi/inspector.html 21https://packages.ubuntu.com/en/electric-fence 22https://github.com/Protosec-Research/ChatWithBinary


[Source page 8]

Conference’17, July 2017, Washington, DC, USA Shemetova et al.

present work. Important tools from this class include Infer23 [6, 10– 13, 21, 52, 55], including its Inferbo library [68] for buffer overrun analysis, and the line of research based on static value-flow analysis (SVF) [33, 58–60, 67]. Industrial solutions for code-based analysis include Coverity24, SMOKE [24], Sparrow25 [39], KLEE [9], Clang Static Analyzer26 [17], and others. K-Meld [23] proposes a Linux-kernel-scale approach to memory leak detection with a static kernel memory leak detector that constructs a whole-program representation (using LLVM IR and interprocedural control-flow analysis) to automatically identify memory allocation functions and their corresponding deallocation functions via a usage- and structure-aware analysis coupled with contextaware rule mining. It employs an ownership reasoning mechanism that uses enhanced escape analysis to determine when allocated objects escape (i.e., have their ownership transferred) and identifies consumer functions (callees that free or universally consume an object) to decide which code context is responsible for each memory release. K-Meld statically checks each allocation site’s control flow for missing deallocation calls by pattern-matching common error-cleanup sequences. K-Meld discovered 218 new memory leak bugs (41 assigned CVEs) in the Linux kernel, with 115 of these leaks found in specialized modules thus demonstrating its effectiveness in detecting leaks across even heavily customized kernel components. The code has been published by the authors27, but appears to lack files needed to apply it to other codebases28. A more recent approach to memory leak detection called Memory Leak Hunter [5] proposes to (1) build a special “ProcedureGraph” structure combining the data flow information and the call graph, (2) annotate the functions of the codebase via a limited number of rules into 7 categories, and to exclude false positive detections via directed symbolic execution, using a version of KLEE [9] modified for this purpose; the authors posit that this is the key step in false alarm removal. Its main differences from our work are that Memory Leak Hunter relies on KLEE’s dynamic symbolic execution (while we have focused on static analysis), is strictly formal (does not use any insights from natural language or prior code knowledge whatsoever), and is very task-specific. Moreover, some important implementation details (such as exact rules for annotating the methods) have not been published yet29.


## 6.2 LLMs for Source Code

AI-powered approaches to source code analysis span several decades, and the same could be said about AI for applied software engineering [18]. However, it is only with the introduction of Transformerbased [62] contextualized word embeddings [19, 26] and, later, large generative language models [1, 7, 54] and “AI assistants” for software developers based on the latter that the field has gained unprecedented attention from the research community. Here we focus on the segment of this domain relevant to our study: research connecting LLMs and methods of formal code analysis.

23https://fbinfer.com/ 24https://www.synopsys.com/software-integrity/static-analysis-tools-sast/coverity. html 25https://github.com/ropas/sparrow 26https://clang-analyzer.llvm.org/ 27https://github.com/Navidem/k-meld. 28We were not able to run the K-Meld tool or obtain these files from the authors. 29The code is not publicly available as of early 2025.

6.2.1 LLMs and Static Code Analysis. There is a line of research where LLMs and static code analysis methods work together, combining semantic code understanding of LLMs with exact knowledge provided by traditional methods. LLMs were used to enhance the traditional approach for the tasks of inferring error specifications in C code [14] and for code revision generation [63]. An interesting special case is the fault localization task, where the objective is to detect the part of the code responsible for the bug [40, 66]. This type of code analysis has not been widely adopted by the industry so far because existing static analysis methods cannot provide helpful explanations of the root cause of the bug, and large language models have a potential to fix this drawback. LLMs have been successfully applied for automated program repair (APR), when the exact bug position is known, and the objective is to generate the bug fixing patch [35, 71]. At the same time, bug localization and vulnerability detection appear to be much harder for LLMs. Multiple recent studies demonstrate that LLM performance here is currently limited [4, 25], and novel research directions are required to improve LLM performance in this potentially very useful application [20, 27, 61]. Static analysis tools improve the above solutions providing structured code information to the LLM context, which is especially important in the case of a large codebase [16, 65, 69]. In [41], LLM were used to filter false warnings of static analysis tools. Recently, LLM-based agentic tools gained popularity for complex code analysis tasks due to their multi-strategy nature [34]. GPT-4 was applied to emulate pseudocode execution for fault localization through static analysis steps such as code retrieval and call graph reconstruction [32]. Skip-analyzer [48], a two-stage agentic ChatGPT-based tool, detects bugs like resource leaks and null pointer dereferences, filtering out false positives. Its resource leak dataset contains 46 instances collected by the Infer analyzer, demonstrating GPT-4’s efficiency for resource leak detection. Similarly, the work [64] employs LLM prompts to locate resource acquisition and release, then analyzing execution paths between these points. In contrast, we propose combining LLMs with existing static analyzers during a function-level annotation stage, specifically targeting memory leaks. Our approach demonstrates effectiveness on both extensive synthetic datasets and real-world open-source projects. A few works have introduced combinations of LLMs with code analysis engines, using LLMs to locate critical sections in code, reduce the symbolic engine load, or infer conclusions about undecided paths [44]; in Liu et al. [46], LLM generates function properties descriptions for further processing by symbolic engine, which is then applied to smart contract verification.

7 Conclusion

In this work, we have presented LAMeD, a novel approach to automatically generating annotations for functions in source code that we have shown to be helpful for memory leak detection. Our experiments show that LLM-generated annotations are very precise (Codestral on manually labeled cJSON has precision 0.933); however, the recall score is lower, on average only approaching 0.6, which means that more functions could be annotated as sources or sinks. Moreover, generated annotations improve the memory leak detection accuracy for both CodeQL and Cooddy analyzers in almost


[Source page 9]

LAMeD: LLM-Generated Annotations for Memory Leak Detection Conference’17, July 2017, Washington, DC, USA

all projects. The total number of warnings generated by both analyzers has notably increased after using LAMeD annotations. Note, however, that such a boost was observed not for all projects. We believe that we have only scratched the surface of what can be done in this approach. First, it appears potentially beneficial to generate meaningful annotations for functions that are called yet not implemented in the codebase, in particular items imported from external libraries. Second, as a step particularly useful for the software engineering community, one could execute LLM-based generation of memory-related annotations for functions in the most widely used open source libraries (such as, e.g., openssl). Thus, prepared (and then manually validated) configuration files would provide an analyzer with much more information for reasoning and inevitably allow it to reduce the percentage of false positive detections: analyzers commonly “expect the worst” from calls of external items and hence produce a large number of false alarms. As future work, in addition to memory leak detection, we posit that LLMs could be employed to detect other critical software bugs, such as buffer overflows or race conditions. Our preliminary experiments (not reported in this work) confirm the feasibility of this approach, which could extend the utility of LLMs in static analysis across a broader range of defects, significantly improving software reliability. Additionally, apart from bugs and vulnerabilities detectable by available tools such as Infer, CodeQL, Coverity, Cooddy, and others, one could consider using a similar LLM-enriched approach to the errors for which formal analysis techniques without human work might arguably be insufficient.

8 Data Availability

We are releasing supplementary materials needed to replicate the results of this work, including fully manually annotated functions of the open source cJSON library, real-life memory leaks collected from GitHub for analyzers’ capability evaluation, and prompts we have used for LLMs, anonymously on Zenodo30. We plan to make an official open release upon acceptance.


## References

[1] Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774 (2023). [2] Mistral AI. 2024. Codestral-22B-v0.1: A 22-Billion-Parameter Model for Code Generation. https://huggingface.co/mistralai/Codestral-22B-v0.1 Accessed: 2025-03-23. [3] Meysam Alizadeh, Maël Kubli, Zeynab Samei, Shirin Dehghani, Mohammadmasiha Zahedivafa, Juan Diego Bermeo, Maria Korobeynikova, and Fabrizio Gilardi. 2024. Open-Source LLMs for Text Annotation: A Practical Guide for Model Setting and Fine-Tuning. arXiv:2307.02179 [cs.CL] https://arxiv.org/abs/ 2307.02179 [4] Abhinav Anand, Shweta Verma, Krishna Narasimhan, and Mira Mezini. 2024. A Critical Study of What Code-LLMs (Do Not) Learn. arXiv:2406.11930 [cs.SE] https://arxiv.org/abs/2406.11930 [5] Hayk Aslanyan, Hovhannes Movsisyan, Hripsime Hovhannisyan, Zhora Gevorgyan, Ruslan Mkoyan, Arutyun Avetisyan, and Sevak Sargsyan. 2024. Combining Static Analysis with Directed Symbolic Execution for Scalable and Accurate Memory Leak Detection. IEEE Access (2024). [6] Sam Blackshear and PW O’Hearn. 2017. Open-sourcing RacerD: fast static race detection at scale. code.facebook.com blog post (2017). [7] Tom B Brown. 2020. Language models are few-shot learners. arXiv preprint arXiv:2005.14165 (2020).

30https://zenodo.org/communities/llm-4-lsr

[8] Derek Bruening and Qin Zhao. 2011. Practical memory checking with Dr. Memory. In International Symposium on Code Generation and Optimization (CGO 2011). IEEE, 213–223. [9] Cristian Cadar, Daniel Dunbar, Dawson R Engler, et al. 2008. Klee: unassisted and automatic generation of high-coverage tests for complex systems programs.. In OSDI, Vol. 8. 209–224. [10] Cristiano Calcagno and Dino Distefano. 2011. Infer: An Automatic Program Verifier for Memory Safety of C Programs. In NASA Formal Methods, Mihaela Bobaru, Klaus Havelund, Gerard J. Holzmann, and Rajeev Joshi (Eds.). Springer Berlin Heidelberg, Berlin, Heidelberg, 459–465. [11] Cristiano Calcagno, Dino Distefano, Peter O’Hearn, and Hongseok Yang. 2009. Compositional shape analysis by means of bi-abduction. In Proceedings of the 36th annual ACM SIGPLAN-SIGACT symposium on Principles of programming languages. 289–300. [12] Cristiano Calcagno, Dino Distefano, and Peter O’Hearn. 2015. Open-sourcing Facebook Infer: Identify bugs before you ship. code. facebook. com blog post 11 (2015). [13] Cristiano Calcagno, Dino Distefano, Peter W. O’Hearn, and Hongseok Yang. 2011. Compositional Shape Analysis by Means of Bi-Abduction. J. ACM 58, 6, Article 26 (dec 2011), 66 pages. https://doi.org/10.1145/2049697.2049700 [14] Patrick J Chapman, Cindy Rubio-González, and Aditya V Thakur. 2024. Interleaving Static Analysis and LLM Prompting. In Proceedings of the 13th ACM SIGPLAN International Workshop on the State Of the Art in Program Analysis. 9–17. [15] Yizheng Chen, Zhoujie Ding, Lamya Alowain, Xinyun Chen, and David Wagner. 2023. DiverseVul: A new vulnerable source code dataset for deep learning based vulnerability detection. In Proceedings of the 26th International Symposium on Research in Attacks, Intrusions and Defenses. 654–668. [16] Yuxiao Chen, Jingzheng Wu, Xiang Ling, Changjiang Li, Zhiqing Rui, Tianyue Luo, and Yanjun Wu. 2024. When Large Language Models Confront Repository- Level Automatic Program Repair: How Well They Done?. In Proceedings of the 2024 IEEE/ACM 46th International Conference on Software Engineering: Companion Proceedings. 459–471. [17] Clang Team. 2024. Clang Static Analyzer. LLVM Project. https://clang-analyzer. llvm.org/ Accessed: 2024-08-23. [18] Dennis de Champeaux, Hermann Kaindl, Joachim Laubsch, and Albert Schappert. 1994. Artificial intelligence for object-oriented software engineering. In Addendum to the proceedings on Object-oriented programming systems, languages, and applications (Addendum). 127–130. [19] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers). 4171–4186. [20] Yangruibo Ding, Yanjun Fu, Omniyyah Ibrahim, Chawin Sitawarin, Xinyun Chen, Basel Alomair, David Wagner, Baishakhi Ray, and Yizheng Chen. 2024. Vulnerability detection with code language models: How far are we? arXiv preprint arXiv:2403.18624 (2024). [21] Dino Distefano, Manuel Fähndrich, Francesco Logozzo, and Peter W O’Hearn. 2019. Scaling static analyses at Facebook. Commun. ACM 62, 8 (2019), 62–70. [22] Zakir Durumeric, Frank Li, James Kasten, Johanna Amann, Jethro Beekman, Mathias Payer, Nicolas Weaver, David Adrian, Vern Paxson, Michael Bailey, and J. Alex Halderman. 2014. The Matter of Heartbleed. In Proceedings of the 2014 Conference on Internet Measurement Conference (Vancouver, BC, Canada) (IMC ’14). Association for Computing Machinery, New York, NY, USA, 475–488. https://doi.org/10.1145/2663716.2663755 [23] Navid Emamdoost, Qiushi Wu, Kangjie Lu, and Stephen McCamant. 2021. Detecting kernel memory leaks in specialized modules with ownership reasoning. In The 2021 Annual Network and Distributed System Security Symposium (NDSS’21). [24] Gang Fan, Rongxin Wu, Qingkai Shi, Xiao Xiao, Jinguo Zhou, and Charles Zhang. 2019. Smoke: scalable path-sensitive memory leak detection for millions of lines of code. In 2019 IEEE/ACM 41st International Conference on Software Engineering (ICSE). IEEE, 72–82. [25] Chongzhou Fang, Ning Miao, Shaurya Srivastav, Jialin Liu, Ruoyu Zhang, Ruijie Fang, Asmita, Ryan Tsang, Najmeh Nazari, Han Wang, and Houman Homayoun. 2024. Large Language Models for Code Analysis: Do LLMs Really Do Their Job? arXiv:2310.12357 [cs.SE] https://arxiv.org/abs/2310.12357 [26] Zhangyin Feng, Daya Guo, Duyu Tang, Nan Duan, Xiaocheng Feng, Ming Gong, Linjun Shou, Bing Qin, Ting Liu, Daxin Jiang, et al. 2020. CodeBERT: A Pre- Trained Model for Programming and Natural Languages. In Findings of the Association for Computational Linguistics: EMNLP 2020. 1536–1547. [27] Zeyu Gao, Hao Wang, Yuchen Zhou, Wenyu Zhu, and Chao Zhang. 2023. How far have we gone in vulnerability detection using large language models. arXiv preprint arXiv:2311.12420 (2023). [28] Alexander Yurievich Gerasimov, Alexey Alexeyevich Kanakhin, Petr Alekseevich Privalov, Andrey Alexandrovich Zhukov, and Evgenii Arkadievich Kaminskii. 2022. Case study: Source code static analysis for performance issues detection. Proceedings of the Institute for System Programming of the RAS (Proceedings of ISP RAS) 34, 4 (2022), 7–20.


[Source page 10]

Conference’17, July 2017, Washington, DC, USA Shemetova et al.

[29] Seyed Mohammad Ghaffarian and Hamid Reza Shahriari. 2017. Software Vulnerability Analysis and Discovery Using Machine-Learning and Data-Mining Techniques: A Survey. ACM Comput. Surv. 50, 4, Article 56 (aug 2017), 36 pages. https://doi.org/10.1145/3092566 [30] Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Ruoyu Zhang, Runxin Xu, Qihao Zhu, Shirong Ma, Peiyi Wang, Xiao Bi, et al. 2025. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement learning. arXiv preprint arXiv:2501.12948 (2025). [31] Daya Guo, Qihao Zhu, Dejian Yang, Zhenda Xie, Kai Dong, Wentao Zhang, Guanting Chen, Xiao Bi, Yu Wu, YK Li, et al. 2024. DeepSeek-Coder: When the Large Language Model Meets Programming–The Rise of Code Intelligence. arXiv preprint arXiv:2401.14196 (2024). [32] Yu Hao, Weiteng Chen, Ziqiao Zhou, and Weidong Cui. 2023. E&V: Prompting Large Language Models to Perform Static Analysis by Pseudo-code Execution and Verification. CoRR abs/2312.08477 (2023). https://doi.org/10.48550/ARXIV. 2312.08477 arXiv:2312.08477 [33] Ben Hardekopf and Calvin Lin. 2011. Flow-sensitive pointer analysis for millions of lines of code. In Proceedings of the 9th Annual IEEE/ACM International Symposium on Code Generation and Optimization (CGO ’11). IEEE Computer Society, USA, 289–298. [34] Junda He, Christoph Treude, and David Lo. 2025. LLM-Based Multi-Agent Systems for Software Engineering: Literature Review, Vision and the Road Ahead. ACM Trans. Softw. Eng. Methodol. (Jan. 2025). https://doi.org/10.1145/3712003 Just Accepted. [35] Soneya Binta Hossain, Nan Jiang, Qiang Zhou, Xiaopeng Li, Wen-Hao Chiang, Yingjun Lyu, Hoan Nguyen, and Omer Tripp. 2024. A deep dive into large language models for automated bug localization and repair. Proceedings of the ACM on Software Engineering 1, FSE (2024), 1471–1493. [36] Binyuan Hui. 2023. An awesome and curated list of best code-LLM for research. [37] Binyuan Hui, Jian Yang, Zeyu Cui, Jiaxi Yang, Dayiheng Liu, Lei Zhang, Tianyu Liu, Jiajun Zhang, Bowen Yu, Keming Lu, et al. 2024. Qwen2. 5-coder technical report. arXiv preprint arXiv:2409.12186 (2024). [38] joern.io. 2024. Joern: The Bug Hunter’s Workbench. https://github.com/joernio/ joern [39] Yungbum Jung and Kwangkeun Yi. 2008. Practical memory leak detector based on parameterized procedural summaries. In Proceedings of the 7th international symposium on Memory management. 131–140. [40] Sungmin Kang, Gabin An, and Shin Yoo. 2024. A quantitative and qualitative evaluation of LLM-based explainable fault localization. Proceedings of the ACM on Software Engineering 1, FSE (2024), 1424–1446. [41] Anant Kharkar, Roshanak Zilouchian Moghaddam, Matthew Jin, Xiaoyu Liu, Xin Shi, Colin Clement, and Neel Sundaresan. 2022. Learning to reduce false positives in analytic bug detectors. In Proceedings of the 44th International Conference on Software Engineering (Pittsburgh, Pennsylvania) (ICSE ’22). Association for Computing Machinery, New York, NY, USA, 1307–1316. https://doi.org/10.1145/ 3510003.3510153 [42] Hannah Kim, Kushan Mitra, Rafael Li Chen, Sajjadur Rahman, and Dan Zhang. 2024. MEGAnno+: A Human-LLM Collaborative Annotation System. arXiv:2402.18050 [cs.CL] https://arxiv.org/abs/2402.18050 [43] Harrison Lee, Samrat Phatale, Hassan Mansoor, Thomas Mesnard, Johan Ferret, Kellie Lu, Colton Bishop, Ethan Hall, Victor Carbune, Abhinav Rastogi, et al. 2023. Rlaif: Scaling reinforcement learning from human feedback with ai feedback. arXiv preprint arXiv:2309.00267 (2023). [44] Haonan Li, Yu Hao, Yizhuo Zhai, and Zhiyun Qian. 2024. Enhancing Static Analysis for Practical Bug Detection: An LLM-Integrated Approach. Proceedings of the ACM on Programming Languages 8, OOPSLA1 (2024), 474–499. [45] Wen Li, Haipeng Cai, Yulei Sui, and David Manz. 2020. PCA: memory leak detection using partial call-path analysis. In Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 1621–1625. [46] Ye Liu, Yue Xue, Daoyuan Wu, Yuqiang Sun, Yi Li, Miaolei Shi, and Yang Liu. 2024. PropertyGPT: LLM-driven Formal Verification of Smart Contracts through Retrieval-Augmented Property Generation. arXiv preprint arXiv:2405.02580 (2024). [47] Yanling Luo, Jiawei Wan, and Shengqin She. 2022. Software Security Vulnerability Mining Based on Deep Learning. In Application of Intelligent Systems in Multimodal Information Analytics, Vijayan Sugumaran, A. G. Sreedevi, and Zheng Xu (Eds.). Springer International Publishing, Cham, 536–543. [48] Mohammad Mahdi Mohajer, Reem Aleithan, Nima Shiri Harzevili, Moshi Wei, Alvine Boaye Belle, Hung Viet Pham, and Song Wang. 2023. SkipAnalyzer: An Embodied Agent for Code Analysis with Large Language Models. CoRR abs/2310.18532 (2023). https://doi.org/10.48550/ARXIV.2310.18532 arXiv:2310.18532 [49] László Nagy. 2025. Bear: A tool that generates a compilation database for clang tooling. https://github.com/rizsotto/Bear Accessed: 2025-03-23. [50] Arbi Haza Nasution and Aytug Onan. 2024. ChatGPT Label: Comparing the Quality of Human-Generated and LLM-Generated Annotations in Low-resource Language NLP Tasks. IEEE Access (2024).

[51] Nicholas Nethercote and Julian Seward. 2007. Valgrind: a framework for heavyweight dynamic binary instrumentation. ACM Sigplan notices 42, 6 (2007), 89–100. [52] Peter O’Hearn. 2019. Separation logic. Commun. ACM 62, 2 (2019), 86–95. [53] Felipe Pezoa, Juan L Reutter, Fernando Suarez, Martín Ugarte, and Domagoj Vrgoč. 2016. Foundations of JSON schema. In Proceedings of the 25th International Conference on World Wide Web. International World Wide Web Conferences Steering Committee, 263–273. [54] Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. 2019. Language models are unsupervised multitask learners. OpenAI blog 1, 8 (2019), 9. [55] John C Reynolds. 2002. Separation logic: A logic for shared mutable data structures. In Proceedings 17th Annual IEEE Symposium on Logic in Computer Science. IEEE, 55–74. [56] Baptiste Roziere, Jonas Gehring, Fabian Gloeckle, Sten Sootla, Itai Gat, Xiaoqing Ellen Tan, Yossi Adi, Jingyu Liu, Romain Sauvestre, Tal Remez, et al. 2023. Code llama: Open foundation models for code. arXiv preprint arXiv:2308.12950 (2023). [57] Konstantin Serebryany, Derek Bruening, Alexander Potapenko, and Dmitriy Vyukov. 2012. {AddressSanitizer}: A fast address sanity checker. In 2012 USENIX annual technical conference (USENIX ATC 12). 309–318. [58] Yulei Sui, Peng Di, and Jingling Xue. 2016. Sparse flow-sensitive pointer analysis for multithreaded programs. In Proceedings of the 2016 International Symposium on Code Generation and Optimization (Barcelona, Spain) (CGO ’16). Association for Computing Machinery, New York, NY, USA, 160–170. https://doi.org/10. 1145/2854038.2854043 [59] Yulei Sui and Jingling Xue. 2016. SVF: interprocedural static value-flow analysis in LLVM. In Proceedings of the 25th international conference on compiler construction. 265–266. [60] Yulei Sui, Ding Ye, and Jingling Xue. 2012. Static memory leak detection using fullsparse value-flow analysis. In Proceedings of the 2012 International Symposium on Software Testing and Analysis (Minneapolis, MN, USA) (ISSTA 2012). Association for Computing Machinery, New York, NY, USA, 254–264. https://doi.org/10. 1145/2338965.2336784 [61] Yuqiang Sun, Daoyuan Wu, Yue Xue, Han Liu, Wei Ma, Lyuye Zhang, Miaolei Shi, and Yang Liu. 2024. LLM4Vuln: A Unified Evaluation Framework for Decoupling and Enhancing LLMs’ Vulnerability Reasoning. arXiv preprint arXiv:2401.16185 (2024). [62] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. 2017. Attention is all you need. In Proceedings of the 31st International Conference on Neural Information Processing Systems (Long Beach, California, USA) (NIPS’17). Curran Associates Inc., Red Hook, NY, USA, 6000–6010. [63] Nalin Wadhwa, Jui Pradhan, Atharv Sonwane, Surya Prakash Sahu, Nagarajan Natarajan, Aditya Kanade, Suresh Parthasarathy, and Sriram Rajamani. 2024. CORE: Resolving Code Quality Issues using LLMs. Proceedings of the ACM on Software Engineering 1, FSE (2024), 789–811. [64] Chong Wang, Jianan Liu, Xin Peng, Yang Liu, and Yiling Lou. 2025. Boosting Static Resource Leak Detection via LLM-based Resource-Oriented Intention Inference. Proceedings of the 47th International Conference on Software Engineering (2025). [65] Jin Wang, Zishan Huang, Hengli Liu, Nianyi Yang, and Yinhao Xiao. 2023. Defecthunter: A novel llm-driven boosted-conformer-based code vulnerability detection mechanism. arXiv preprint arXiv:2309.15324 (2023). [66] Jiwei Yan, Jinhao Huang, Chunrong Fang, Jun Yan, and Jian Zhang. 2024. Better Debugging: Combining Static Analysis and LLMs for Explainable Crashing Fault Localization. arXiv preprint arXiv:2408.12070 (2024). [67] Ding Ye, Yulei Sui, and Jingling Xue. 2014. Accelerating Dynamic Detection of Uses of Undefined Values with Static Value-Flow Analysis. In Proceedings of Annual IEEE/ACM International Symposium on Code Generation and Optimization (Orlando, FL, USA) (CGO ’14). Association for Computing Machinery, New York, NY, USA, 154–164. https://doi.org/10.1145/2581122.2544154 [68] Kwangkeun Yi. 2017. Inferbo: Infer-based buffer overrun analyzer. Meta Research. Retrieved Feburary 6 (2017), 2023. https://research.facebook.com/blog/2017/2/ inferbo-infer-based-buffer-overrun-analyzer/ [69] Jie Zhang, Haoyu Bu, Hui Wen, Yu Chen, Lun Li, and Hongsong Zhu. 2024. When llms meet cybersecurity: A systematic literature review. arXiv preprint arXiv:2405.03644 (2024). [70] Ziyin Zhang, Chaoyu Chen, Bingchang Liu, Cong Liao, Zi Gong, Hang Yu, Jianguo Li, and Rui Wang. 2024. Unifying the Perspectives of NLP and Software Engineering: A Survey on Language Models for Code. arXiv:2311.07989 [cs.CL] https://arxiv.org/abs/2311.07989 [71] Xin Zhou, Sicong Cao, Xiaobing Sun, and David Lo. 2024. Large language model for vulnerability detection and repair: Literature review and the road ahead. ACM Transactions on Software Engineering and Methodology (2024).
