[Source page 1]

# Empirical Software Engineering manuscript No. (will be inserted by the editor)

LeakGuard: Detecting Memory Leaks Accurately and Scalably

Hongliang Liang · Luming Yin · Guohao Wu · Yuxiang Li · Qiuping Yi · Lei Wang

arXiv:2504.04422v1  [cs.CR]  6 Apr 2025

Received: date / Accepted: date

Abstract Memory leaks are prevalent in various real-world software projects, thereby leading to serious attacks like denial-of-service. Though prior methods for detecting memory leaks made significant advance, they often suffer from low accuracy and weak scalability for testing large and complex programs. In this paper we present LeakGuard, a memory leak detection tool which provides satisfactory balance of accuracy and scalability. For accuracy, LeakGuard analyzes the behaviors of library and developer-defined memory allocation and deallocation functions in a path-sensitive manner and generates function summaries for them in a bottom-up approach. Additionally, we develop a pointer escape analysis technique to model the transfer of pointer ownership. For scalability, LeakGuard examines each function of interest independently by using its function summary and under-constrained symbolic execution technique, which effectively mitigates path explosion problem. Our extensive evaluation on 18 real-world software projects and standard benchmark datasets demonstrates that LeakGuard achieves significant advancements in multiple aspects: it exhibits superior MAD function identification capability compared to Goshawk, outperforms five state-of-the-art methods in defect detection accuracy, and successfully identifies 129 previously undetected memory leak bugs, all of which have been independently verified and confirmed by the respective development teams.

Keywords Memory Leaks, Under-Constrained Symbolic Execution, Pointer Escape Analysis

Hongliang Liang (Corresponding author) TSIS Lab., Beijing University of Posts and Telecommunications E-mail: hliang@bupt.edu.cn

Luming Yin TSIS Lab., Beijing University of Posts and Telecommunications E-mail: lumingying@bupt.edu.cn

Guohao Wu TSIS Lab., Beijing University of Posts and Telecommunications E-mail: guohaowu@bupt.edu.cn

Yuxiang Li TSIS Lab., Beijing University of Posts and Telecommunications E-mail: liyuxiang@bupt.edu.cn

Qiuping Yi TSIS Lab., Beijing University of Posts and Telecommunications E-mail: yiqiuping@bupt.edu.cn

Lei Wang TSIS Lab., Beijing University of Posts and Telecommunications E-mail: wangcppclei@gmail.com


[Source page 2]

2 Hongliang Liang et al.

1 Introduction

Memory leaks refer to situations where a memory regions dynamically allocated by functions such as malloc, calloc, or the new operator, is not properly released after their use. These unused memory regions cannot be reclaimed by the operating system, leading to depletion of system resources. Memory leak bugs in programs can be maliciously exploited by attackers, potentially resulting in denial-of-service attacks. Research shows that many small or uncommon memory leak defects can also lead to similar consequences (Cantrill, 2003). As of July 2024, there are over 1,700 CVEs (Common Vulnerabilities and Exposures) related to memory leaks. Memory leaks have become a significant factor compromising the security of computer systems. Except for the standard functions like malloc or free, in real-world programs, developers often write their own MAD functions that manage multiple memory objects by invoking standard functions directly or indirectly. The identification of memory allocation/deallocation (MAD for short) functions is crucial in memory leak detection. Prior studies make significant advances in detecting memory leaks though they are limited in either accuracy or scalability. For example, K- MELD (Emamdoost et al., 2021) assumes that developers often check the success of MAD functions, and has demonstrated its effectiveness on the Linux Kernel. SinkFinder (Bian et al., 2020) identifies potential bugs or issues by focusing only on the data flow between specific pairs of functions. MiROK (Wang et al., 2023) mines abstract resource operation knowledge (Abs-RAR pairs) from Java code using rule-based and learning-based strategies, and then instantiates them into concrete RAR pairs to build a comprehensive pool for enhanced resource leak detection. MLEE (Wang, 2021) assumes that memory leak bugs often occur in early-exit (E-E) paths of a program. It detects memory leak bugs by cross-checking the differences in memory freeing operations between E-E paths and normal paths in Linux kernel. Unfortunately, these assumptions are not always true in real-world software projects and hence limited their scalability. In contrast, NLP-EYE (Wang et al., 2019) employs data flow analysis and function summary to accurately model customized MAD functions. Based on NLP-EYE, Goshawk (Lyu et al., 2022) can detect Use-After-Free (UAF) and Double-Free (DF) vulnerabilities in large-scale software. Goshawk generates summaries for MAD functions in a path-insensitive manner. Initially, it uses an AI model to filter functions related to memory allocation/deallocation based on function names and parameter lists. Then, it applies a path-insensitive data flow analysis method to identify memory management functions and generate summaries, including information about the memory objects allocated/deallocated by these functions. However, this approach may overlook some genuine MAD functions during the AI filtering stage. Moreover, due to the path-insensitive nature of the data flow analysis, it fails to effectively address pointer aliasing issues, leading to a higher rate of false positives in the generated function summaries. Moreover, it does not consider the path conditions of memory object allocation/deallocation, leading to a higher false positive rate in practical detection. SMOKE (Fan et al., 2019) uses path-sensitive analysis to detect memory leak bugs, and then confirms the results via an SMT solver. However, its modeling of library functions is not precise, and it suffers from inaccurate pointer analysis, thereby resulting in over 40% false-negative (Aslanyan et al., 2022). To mitigate the above issues, we present LeakGuard, a memory leak detection tool which provides satisfactory balance of accuracy and scalability. Specifically, we first use a path-sensitive approach to accurately identify MAD functions in the program and the memory objects managed by them, and then generate function summaries for these functions. Then we filter out the caller functions of the MAD functions for later symbolic execution. Finally we perform path-sensitive analysis on these caller functions via under-constrained symbolic execution (Ramos and Engler, 2015) to detect memory leak bugs. Additionally, we develop a pointer escape analysis technique to model the transfer of pointer ownership. In extensive experiments conducted on 18 real-world software projects, including OpenSSL, MySQL, and the Linux Kernel, LeakGuard demonstrated superior capability in generating MAD function summaries compared to Goshawk and outperformed five state-of-the-art methods—Clang Static Analyzer (CSA), Infer, CppCheck, SMOKE, and SVF—in defect detection. Moreover, it identified 129 previously unknown memory leak bugs, all of which have been confirmed by the respective developers.


[Source page 3]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 3

1 // openssl/crypto/x509/v3 addr.c

2 static int make addressPrefix(IPAddressOrRange ∗∗ result, unsigned char ∗addr, const int prefixlen, const int afilen ){

3 ...

4 IPAddressOrRange ∗aor = IPAddressOrRange new();

5

6 if ( prefixlen < 0 || prefixlen > (afilen ∗8))

7 return 0;

8 if (aor == NULL)

9 return 0;

10 aor−>type = IPAddressOrRange addressPrefix;

11 ...

12 err :

13 IPAddressOrRange free(aor);

14 return 0;

15 }

16

17 IPAddressOrRange ∗IPAddressOrRange new(void){

18 return (IPAddressOrRange ∗)ASN1 item new(& IPAddressOrRange it);

19 }


![Fig. 1](articles/a54/images/a54-001.png)

Fig. 1 A memory leak in OpenSSL found by LeakGuard

Our contributions are summarized as follows.

20 // openssl/crypto/asn1/tasn new.c

21 ASN1 VALUE ∗ASN1 item new(const ASN1 ITEM ∗it){

22 ASN1 VALUE ∗ret = NULL;

23 if (ASN1 item ex new(&ret, it) > 0)

24 return ret ;

25 return NULL;

26 }

27

28 int ASN1 item ex new(ASN1 VALUE ∗∗pval, const

ASN1 ITEM ∗it){

29 return asn1 item ex new(pval, it);

30 }

31

32 static int asn1 item ex new(ASN1 VALUE ∗∗pval, const

ASN1 ITEM ∗it) {

33 ...

34 switch ( it−>itype) {

35 case ASN1 ITYPE CHOICE:

36 ...

37 ∗pval = calloc(1, it−>size);

38 if (!∗pval) goto memerr;

39 ...

40 }

– We first identify MAD functions in a bottom-up manner based on the function call graph and generate function summaries for each of them, thereby enhancing the accuracy. Next we analyze the caller functions of each MAD function by using under-constrained symbolic execution, which facilitates the scalability . – We propose a pointer escape analysis strategy for memory leak, which identify three pointer escape scenarios as follows. A pointer pointing to a dynamic memory object is 1) returned by a function; 2) assigned to function parameters; or 3) assigned to a global variable or a member of a global structures. Accordingly we achieve effective results by employing data flow analysis technique. – We implemented the aforementioned techniques in LeakGuard and evaluated its effectiveness on 18 real-world software projects, including OpenSSL, MySQL, and the Linux Kernel. Experimental results demonstrate that LeakGuard surpasses the state-of-the-art method Goshawk in identifying MAD functions and outperforms five advanced memory leak detection tools—Clang Static Analyzer, Infer, CppCheck, SMOKE, and SVF—in defect detection. Furthermore, Leak- Guard detected 129 previously unknown memory leak vulnerabilities, all of which have been confirmed by the respective developers. – We build a benchmark that contains 129 real memory leak bugs in real-world open-source software projects. We make our tool and benchmark publicly available to facilitate future researches.

2 Motivation

In this section, we describe the limitations of prior methods to detect memory leak by using a motivating example. Figure 1 shows a code snippet in OpenSSL. In the make addressPrefix function, a pointer variable aor points to a memory region returned by the function IPAddressOrRange new (Line 4). In fact, the functions IPAddressOrRange new, ASN1 item new, ASN1 item ex new, and asn1 item ex new will be called in order before the desired memory is allocated by the library function calloc (Line 37). However, if the condition at Line 6 which has nothing to do with aor is true, the make addressPrefix function returns directly and thus results in a memory leak bug.


[Source page 4]

4 Hongliang Liang et al.

Unfortunately, three state-of-the-art static analysis tools, CSA, Infer, and CppCheck, failed to detect this bug. Firstly, these industrial-grade analysis tools prioritize efficiency. To address the path explosion problem and complete large-scale project analysis within time limits, they restrict path depth and node count during analysis and may use path-insensitive techniques. As a result, some deep-seated bugs, such as this memory leak, are overlooked. Secondly, all three tools model memory allocation/deallocation (MAD) based on standard library functions. In the example code, the memory leak occurs in the make addressPrefix function, while the calloc library function is four levels away in the call chain. This call chain involves complex program semantics like loops and switches. The imprecise MAD behavior modeling in these tools thus decreases the analysis accuracy. Actually this bug was found by LeakGuard and confirmed by OpenSSL developers.

3 Approach


## 3.1 Formalization of memory leak

Below we formally describe the functions regarding memory and pointer operations in Linear Temporal Logic (LTL), considering the ownership and reference count of a memory region. The formula explanation of atomic propositions and operators is as follows.

– allocate(p): Allocates memory at address p. – free(p): Frees the memory pointed to by p. – owns(X, p): Entity X (e.g., caller, global variable) owns the memory at p. – transfer ownership(X, p): Transfers ownership of the memory at p to entity X. – shared(p, n): The reference count of the memory at p is n. – F(ϕ) (Eventually): ϕ will hold at some future time. – G(ϕ) (Globally): ϕ holds for all future time.


## 3.1.1 Allocation Return with Ownership & RefCount (AROR)

The function returns a dynamically allocated pointer, transferring ownership to the caller and initializing the reference count to 1. The reference count is initialized to 1 on allocation. Each copy of p increments the reference count (+1), and each release decrements it (-1). Memory is freed when the reference count reaches 0. Its LTL formula is defined as:

∧G (free(p) ↔shared(p, 0))


## 3.1.2 Inner Allocation Return with Ownership & RefCount (IAROR)

∃p·F (allocate(p) ∧shared(p, 1) ∧F (return(p) ∧transfer ownership(caller, p)))

The function returns a pointer containing an inner structure allocation. The parent pointer owns the memory, and reference counts manage cascade deallocation. Deallocating the parent pointer p decrements the reference count of the inner pointer q (-1). Memory for q is freed when its reference count reaches 0. Its LTL formula is defined as:

∧G (free(p) →(shared(q, n) ∧shared(q, n −1)))

∃p, q·F (allocate(q) ∧shared(q, 1) ∧F (return(p) ∧(q = p + offset) ∧owns(p, q)))


[Source page 5]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 5


## 3.1.3 Deallocation of Argument with Ownership & RefCount (DAOR)

The function takes ownership of an argument pointer and directly releases its memory, resetting the reference count to 0. The function resets the reference count of p to 0 and frees it. The caller relinquishes ownership of p. Its LTL formula is defined as:


## 3.1.4 Deallocation of Argument Offset with Ownership & RefCount (DAOOR)

∀p · G (call(f) ∧arg(p) →F (shared(p, 0) ∧free(p) ∧¬owns(caller, p)))

The function releases memory at an offset of the argument pointer while retaining ownership of the parent pointer. Only the offset pointer’s reference count is decremented (-1). The parent pointer p retains its ownership and reference count. Its LTL formula is defined as:

∀p· G (call(f) ∧arg(p) ∧shared(p + offset, n) →


## 3.1.5 Allocation in Global with Ownership & RefCount (AGOR)

F (free(p + offset) ∧shared(p + offset, n −1) ∧owns(caller, p)))

The function stores allocated memory in a global variable, managed via reference counting. The global variable increments the reference count (+1) when holding p. Memory is freed when the global reference count reaches 0. Its LTL formula is defined as:

∃p·F (allocate(p) ∧shared(p, 1) ∧F (store(global, p) ∧owns(global, p)))∧G (free(p) ↔shared(p, 0))


## 3.1.6 Deallocation of Global with Ownership & RefCount (DAGOR)

The function releases memory held by a global variable and resets its reference count to 0. Its LTL formula is defined as:


## 3.1.7 Argument Copy with RefCount (ACR)

∀p · G (owns(global, p) →F (free(p) ∧shared(p, 0)))

The function copies a pointer to an argument or a global, updating reference counts. The source pointer p increments its reference count (+1). Its LTL formula is defined as:

∀p, q · G (copy(p, q) →F (shared(p, n) ∧shared(p, n + 1)))

By applying the above formulas, our approach can 1) reduce false positives as ownership rules eliminate irrelevant deallocation checks, 2) support for complex patterns because shared memory, nested structures, and global ownership are handled rigorously.


## 3.2 Overview

LeakGuard aims to detect memory leak in a scalable and accurate way. Its workflow consists of four phases, as shown in Figure 2. Phase 1: Preprocessing the software project under test. Real-world software projects usually consist of lots of code files and build files which contain rules and commands to build the whole project. e.g., CMake/Make files. When building the project, LeakGuard records the compilation process into a compilation database for later use. thereby supporting for analyzing lots of opensource software projects.


[Source page 6]

6 Hongliang Liang et al.

Software

Project

Preproccessing Modeling MAD

Functions

Database

Cmake

File

Standard

MAD Functions

Fig. 2 Overview of LeakGuard


![Fig. 2](articles/a54/images/a54-002.png)


Function Summaries

Identifying Caller Functions

Detecting Memory Leaks Compilation

Caller Functions

Function Summaries

Bug Report

Phase 2: Modeling MAD Functions. In real-world programs, an MAD function may be a standard library function or a customized (i.e., developer-defined) one that allocates/deallocates memory. A library MAD function directly performs MAD operations, whereas a custom MAD function may invoke a or multiple library MAD functions. Stand MAD functions are a prior and easily identified. We regard standard library MAD functions as predefined domain knowledge and encapsulate them within the tool as function summaries. To detect custom MAD functions, we implement an iterative process that starts by querying the call graph to identify all callers of known MAD functions. Subsequently, we employ path-sensitive data flow analysis to pinpoint MAD functions within these caller functions and refine their corresponding function summaries. This cycle continues iteratively until no additional summaries are incorporated. Phase 3: Identifying Caller Functions of MAD functions. Based on the fact that a program doesn’t expose memory leak if it has no MAD operations, the necessary condition for a memory leak bug is a call at least to an MAD function. In other words, memory leak bugs can only occur in functions that call an MAD functions. In this step, we filter out all caller functions of the identified MAD functions by traversing the program call graph. Phase 4: Detecting Memory Leaks. In this step, we perform path-sensitive analysis on these caller functions to detect memory leaks through under-constrained symbolic execution (Ramos and Engler, 2015). Specifically, LeakGuard tracks the dynamic allocation and release of memory objects and uses a memory leak checker to detect related defects, and verifies the feasibility of bug-triggering paths via an SMT solver, thus ensuring detection accuracy. Moreover, we developed a pointer escape analysis mechanism based on data flow analysis, which can effectively track the escape behavior of dynamic memory and hence reduce false positives. In this way, LeakGuard effectively avoids the exploration of unnecessary paths and alleviate the path explosion problem, thereby ensuring its scalability.


## 3.3 Modeling MAD Functions

Goshawk (Lyu et al., 2022) abstracts the memory management behavior of MAD functions through function summaries and incorporates these summaries to model memory management behavior during symbolic execution, thereby effectively simplifying the path exploration process. Goshawk has successfully applied the aforementioned methodology to the detection of Use-After-Free (UAF) and Double-Free (DF) vulnerabilities, achieving promising results. Compared to the aforementioned two types of defects, memory leak defects are more significantly impacted by inaccuracies in function summarization. For instance, when a function is mistakenly identified as a memory allocation function, this misclassification does not generate any false positives for UAF or DF defects. However, in the case of memory leak detection, each invocation of the erroneously classified function in the program will result in a corresponding false positive report of a memory leak. This heightened sensitivity to summarization inaccuracies underscores the critical need for precise function characterization in memory leak detection methodologies. During the function summary generation phase, Goshawk first uses natural language processing to filter potential MAD functions based on function names and parameter information. It then employs a path-insensitive data flow analysis method to identify MAD functions within these functions. However, this method has certain limitations. Specifically, during the natural language processing phase, it may miss


[Source page 7]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 7

actual MAD functions. Additionally, the path-insensitive data flow analysis struggles to accurately model pointer assignment behaviors and has limited capabilities in pointer alias analysis. As a result, false positives and false negatives often occur when identifying memory objects managed by MAD functions. Furthermore, in real-world application scenarios, most memory allocation and deallocation operations are closely related to runtime parameters, whereas Goshawk currently simplifies these memory management operations by assuming they are executed unconditionally. This oversimplification further reduces the accuracy of the analysis. In light of the aforementioned considerations, the current function summarization methodologies prove inadequate for meeting the requirements of memory leak detection. Effective identification of memory leak defects necessitates precise function summaries that accurately capture and represent memory management behaviors. We propose a bottom-up path-sensitive data flow analysis based on the function call graph to generate function summaries and obtain the complete set of memory objects managed by these functions. The process of generating MAD function summaries is iterative. It begins with predefined MAD seed functions, which are stored in the system as prior knowledge. These seed functions are typically standard library functions used for memory allocation and deallocation. We traverse the call graph to identify the callers of these known MAD functions and perform path-sensitive data flow analysis on them. This analysis helps determine whether the callers qualify as MAD functions, and their function summaries are updated accordingly. The process continues iteratively until all MAD functions are identified. In each iteration of the process, we determine whether the callers of the existing MAD functions are also MAD functions. To optimize analysis time and reduce redundant computations, we do not analyze all the callers of the already identified MAD functions. Instead, we focus on the callers of MAD functions that were newly identified in the previous iteration or those whose allocated or deallocated memory objects have increased. This targeted approach effectively streamlines the data flow analysis by concentrating on the most relevant functions. In the process of generating memory allocation function summaries, we model the memory allocation behavior in the target function based on the currently identified memory allocation functions. At the same time, we track the propagation of dynamic memory throughout the program using path-sensitive symbolic execution techniques. When dynamic memory is returned as a function return value or passed as a function parameter out of the target function along any execution path, the current function is identified as a MAD function. We then record its name and the allocated memory objects and incorporate this information into the function summary. In the process of generating memory deallocation function summaries, we adopt a path-sensitive approach to track each parameter within the target function. If, along any execution path, a parameter is passed to a known deallocation function recorded in the function summary, the target function is identified as a memory deallocation function. Subsequently, we record the name of the target function and the index of the memory object released within its parameters, and write this information into the function summary. Our data flow analysis is both path-sensitive and field-sensitive, which means our tool can accurately distinguish memory allocation across different program paths while precisely identifying the nested relationships among members within structures. Customized MAD functions and standard library MAD functions are not independent; instead, the memory management functionality of customized MAD functions is typically realized through the invocation of standard library MAD functions. In some cases, developers design customized MAD functions to maintain high cohesion by consolidating multiple memory allocation/deallocation operations with similar functionality into a single function. This design approach contributes to the widespread presence of customized MAD functions within the program. Notably, our tool can effectively handle nested MAD functions, in other words, a memory object managed by an outer MAD function contains those managed by all callee MAD functions. Once a function is identified as an MAD function through data flow analysis, we store its name, characteristics, and the complete set of allocated/deallocated objects in the form of a function summary. The function summary mainly include the function’s name, its properties, and the


[Source page 8]

8 Hongliang Liang et al.

1 // FFmpeg/fftools/ffmpeg dec.c

2 static int dec alloc(DecoderPriv ∗∗pdec, Scheduler ∗sch, int send end ts){

3 DecoderPriv ∗dp;

4 ...

5 dp = av mallocz(sizeof(∗dp));

6 if (!dp) return AVERROR(ENOMEM);

7 dp−>frame = av frame alloc();

8 if (!dp−>frame) goto fail;

9 dp−>pkt = av packet alloc();

10 if (!dp−>pkt) goto fail;

11 ...

12 ∗pdec = dp;

13 return 0;

14 fail :

15 dec free ((Decoder∗∗)&dp);

16 return ret >= 0 ? AVERROR(ENOMEM) : ret;

17 }

Fig. 3 Code snippet from FFmpeg project


![Fig. 3](articles/a54/images/a54-003.png)


set of objects it operates on. For instance, as shown in Figure 3, dec alloc is a custom MAD function in FFmpeg project, where a variable dp points to a memory region allocated by the function av mallocz. Subsequently, its two members dp->frame and dp->pkt point to memory regions allocated by the functions av frame alloc and av packet alloc, respectively. Finally, dp is assigned as the value of the function parameter pdec. In this way, the memory allocated by the dec alloc function can be passed to its caller functions. Accordingly, the function summary generated by LeakGuard is {"name": "dec_alloc", "function_type": "Allocator", " ret_objects": [], "para_objects": ["pdec", "pdec->frame", "pdec->pkt"]}.


## 3.4 Identifying Caller Functions of MAD functions

All MAD functions, including both standard and custom functions, have now been identified. Based on the fact that a function exhibiting memory leaks must call at least one allocation-type function, we can assume that a function that does not call any MAD functions will not exhibit memory leaks. In other words, we can safely exclude these functions. Therefore, at this stage, we first generate the call graph for the target program. Subsequently, based on the function call graph and MAD function summaries, we filter out the set of functions that do not need to be explored by the under-constrained symbolic execution engine. The under-constrained symbolic execution technique allows us to freely choose entry points without starting exploration from the main function, which lays the foundation for excluding certain functions from exploration. Equally important as the under-constrained symbolic execution technique is the MAD function summarization technique. It abstracts memory allocation/deallocation behavior at a higher function level, helping us identify developer-defined MAD functions, which in turn allows us to exclude functions that do not perform memory allocation/deallocation, thereby reducing the exploration space for symbolic execution.


## 3.5 Detecting Memory Leaks

To check whether a caller function identified above contains memory leak, LeakGuard performs path-sensitive analysis on it via under-constraint symbolic execution (Ramos and Engler, 2015). Under-constrained symbolic execution allows exploration starting from specific functions, performing symbolic execution and constraint solving even in the absence of complete constraint collection. This approach effectively balances the accuracy and scalability of the detection. Based on underconstrained symbolic execution, LeakGuard directly executes a caller function of interest within the program, effectively skipping the costly path prefix from main to this function, which reduces the


[Source page 9]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 9

1 // openssl/ssl/quic/quic trace.c

2 static int frame ack(BIO ∗bio, PACKET ∗pkt) {

3 OSSL QUIC FRAME ACK ack;

4 OSSL QUIC ACK RANGE ∗ack ranges = NULL;

5 uint64 t total ranges = 0;

6 if (!ossl quic wire peek frame ack num ranges(pkt, &total ranges)

7 || total ranges > SIZE MAX / sizeof(ack ranges[0])

8 || (ack ranges = OPENSSL zalloc(sizeof(ack ranges[0]) ∗(size t)total ranges)) == NULL)

9 return 0;

10 ack.ack ranges = ack ranges;

11 ack.num ack ranges = (size t)total ranges;

12 if (!ossl quic wire decode frame ack(pkt, 0, &ack, NULL))

13 return 0;

14 ...

15 OPENSSL free(ack ranges);

16 return 1;

17 }

Fig. 4 Code snippet from OpenSSL project


![Fig. 4](articles/a54/images/a54-004.png)


number and length of execution paths that must be explored. Additionally, LeakGuard leverages the ability of under-constrained symbolic execution to limit the exploration depth of function call chains, ensuring that only a manageable number of layers are analyzed for each function call. The combination of entry-point optimization and depth control significantly improves analysis efficiency while maintaining high coverage of code regions where memory leaks may occur. Figure 5 shows a code snippet in OpenSSL, which contains a real memory leak bug. In the frame ack function, a pointer variable ack ranges points to a memory region allocated by an MAD function OPENSSL zalloc (Line 8), which is deallocated at by the OPENSSL free (Line 15). However, frame ack function will exit if the condition at the line 12 is evaluated to be true, without releasing the memory region pointed to by ack ranges. Based on the path-sensitive analysis, Leak- Guard detected this bug and reported the trigger condition: the ossl quic wire peek frame ack num ranges function returns zero and the ossl quic wire peek frame ack num ranges function also returns zero. OPENSSL zalloc is a customed MAD function, which internally invokes standard library MAD functions to perform dynamic memory allocation. When LeakGuard encounters the OPENSSL zalloc function at the outermost layer, it can model the behavior of this function by reading the summary generated during the MAD summary generation phase, without the need to delve into the function itself. This method effectively reduces the complexity of data flow exploration and addresses the issue of standard library MAD functions being deeply embedded within the call chain, which prevents them from being explored and modeled. Moreover, we establish a set of rules to identify memory leak bugs as follows: (1) When a pointer variable that points to a dynamically allocated memory region goes out of scope and ceases to exist, the memory region it points to has not been released. (2) The dynamically allocated memory region pointed to by the pointer variable in Rule 1 has not been passed outside the scope by being added to a global list, assigned to an external parameter, or returned as a return value. When a pointer variable exits its scope but the memory object it points to is not deallocated, the first rule holds while this does not necessarily indicate a memory leak. This is because the memory object may have been reassigned to another variable before the pointer’s scope ended. Specifically, ownership of the memory could have been transferred to a variable outside the scope prior to the pointer’s destruction. According to the second rule, a memory leak is only considered if the allocated memory has not been reassigned outside the scope. This reassignment, known as pointer escape, can occur in three scenarios: (1) the memory is returned as a return value, (2) the memory is assigned to a function parameter or a global variable, or (3) the memory is added to a global data structure like a list. For the first two scenarios, we analyze the pointer’s data flow to determine if it is returned or reassigned. In the third scenario, based on our observation that developers of real-world software often abstract such operations into independent functions with names including terms like add, insert or create and take as an argument the pointer to the


[Source page 10]

10 Hongliang Liang et al.

global structure, we analyze these functions independently to accurately model their behavior and identify potential pointer escapes.

The key to implementing the aforementioned rules is modeling MAD functions, as detailed in Section 3.3. LeakGuard models the behavior of MAD functions by reading the summaries generated during the MAD function modeling phase. In the MAD function summary generation phase, pathsensitive analysis is employed, which accurately models pointer assignment operations, thereby enhancing the accuracy of the generated summaries. However, the generated function summaries do not include conditional information related to memory management operations, as many of these operations depend on complex runtime parameters. Including such conditions in the summaries would significantly increase their complexity.

In real-world programs, many custom MAD functions do not perform memory allocation or deallocation unconditionally. Instead, these operations are often determined by runtime parameters. For instance, a MAD allocation function may allocate multiple memory objects, and developers can control which specific objects are allocated by passing allocation flags as arguments to the function. This approach is commonly employed when integrating multiple similar yet not entirely identical memory allocation requirements into a single MAD function, thereby enhancing code reusability and modularity. During the memory leak detection process, the symbolic execution engine relies on function summaries to model memory management behaviors. Failure to incorporate pathsensitive information during the modeling of memory objects can lead to false positives in the detection results.

Based on the above analysis, it is crucial to account for the conditions under which memory management operations occur during the symbolic execution phase. If all memory management behaviors in an MAD function are unconditional, the symbolic execution engine will model these behaviors directly at the outermost layer based on the function summary. However, if some memory management operations in the summary are conditional, the engine will increase the exploration depth of the function call, collecting path constraints for each sub-MAD function invoked within the function. When the engine encounters an MAD function inside the function, it will recursively perform the above checks until path constraint collection is complete. Notably, the engine only performs deep exploration of the MAD function call chain. For other function calls within the MAD function that are not related to the invocation of sub-MAD functions, the engine does not increase the exploration depth. This feature is enabled by the under-constrained symbolic execution technique used by the engine, which allows flexible setting of exploration depth and enables the engine to utilize existing constraints to solve path feasibility when constraints are insufficient. In this way, the engine can collect the path constraints for each memory management operation without triggering path explosion issues, thereby accurately modeling memory management behaviors.

Specifically, during the MAD function modeling phase, we systematically record whether dynamic memory allocations or deallocations within the function are unconditional. When the symbolic execution engine encounters an MAD function where all memory objects are unconditionally allocated or deallocated, it directly models the corresponding memory management behaviors based on the function summary. However, if the MAD function summary indicates that certain memory management behaviors depend on runtime parameters, the engine will increase the exploration depth for both the function and its sub-MAD functions. It then performs constraint solving on the feasibility of memory management behaviors based on relevant path constraints, thereby eliminating infeasible memory management operations under the current path. This approach enables precise modeling of memory objects.

Previous methods, such as (Shi et al., 2018; Fan et al., 2019; Emamdoost et al., 2021), typically stop tracking the data flow of a pointer once it is added to a global data structure and assume that such paths are not potential sources of memory leaks. Unlike these approaches, LeakGuard offers a more precise modeling of the memory state of global variables, thereby improving the detection of memory leaks involving global data structures.


[Source page 11]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 11

4 Evaluation


## 4.1 Implementation

LeakGuard is implemented based on LLVM 20.0.0 and Clang Static Analyzer (CSA) 20.0.0.Specifically, we generate a function call graph by leveraging the RecursiveASTVisitor in the CSA and generate function summaries by using its path-sensitive callback functions, such as checkPreStmt, checkBind, and checkPostCall, in order to accurately capture a function’s memory related behaviors. To identify functions where memory leaks may occur, we developed a filtering program in Python that reads the call graph and MAD function summaries, filters out the callers of MAD functions, and stores this information in text format in a local directory. Additionally, we incorporated a filtering mechanism into the CSA engine, which excludes functions unrelated to memory operations by reading and identifying the callers of MAD functions. Finally, a memory leak checker is developed to read the generated function summaries, perform pointer escape analysis, and enforce memory leak detection rules.


## 4.2 Research Questions

In our empirical experiments, we want to answer the following research questions:

– RQ1: Is LeakGuard effective in detecting memory leak bugs in the Juliet test suite and realworld software projects, compared to five state-of-the-art tools: CSA, Infer, CppCheck, SMOKE, and SVF? – RQ2: Is LeakGuard efficient for testing large-scale complex software projects? – RQ3: Can LeakGuard generate accurate function summaries compare to similar tools like Goshawk?

The experiments were conducted on an Intel Xeon server with 32 cores and 128 GB of memory, running Ubuntu 20.04. Each experiment was ran three times with 32 hours as time limit and average values are reported.


## 4.3 Benchmarks and Baseline Tools

As shown in Table 1, we use the latest versions (as of March 2025) of 18 widely used software projects as our benchmarks, whose code base is over 70MLoC. On one hand, these programs are widely used and most of them have more than 10k stars on GitHub. On the other hand, they are extensively tested by other tools, e.g., Coverity (Imtiaz et al., 2019) and SMOKE (Fan et al., 2019). Moreover, the types of these programs contain process monitor, text editor, browser, database and operating system kernel and so on, and their code sizes vary from 32 to 27,852 KLoC, which is a good reflection of software diversity. Additionally, to accurately evaluate the detection capability of the testing tools, we selected the Juliet test suite as a benchmark. The Juliet C/C++ test suite is a systematically constructed collection of 64,099 small-scale test programs, covering 118 types of software weaknesses, including memory leaks, null pointer dereferences, unhandled exceptions, command injection, and deadlocks, among other common software defects. For our evaluation, we utilized the memory leak test cases from this test suite (i.e., the CWE-401 folder) as our test set. We use CSA, Infer, and CppCheck as baseline tools to examine the 18 real-world programs mentioned above, as these open-source tools are capable of detecting memory leaks in various practical software projects and are actively under development. To compare with SMOKE, we evaluated LeakGuard against the same benchmark programs used in SMOKE because SMOKE is developed based on an outdated version of LLVM (3.6), which cannot compile most of these programs successfully. Additionally, we selected CSA, Infer, and SVF as baseline tools to examine the test cases related to memory leak defects in the Juliet test suite. The effectiveness of these tools was evaluated by calculating their recall and false positive rates.


[Source page 12]

12 Hongliang Liang et al.


## 4.4 RQ1: The effectiveness of LeakGuard

We tested 18 real-world programs from the benchmark test set using CSA, Infer, CppCheck, and LeakGuard. Each detected bug was initially reviewed by two of the authors. Confirmed bugs were then reported to the corresponding developers through GitHub issues or other bug-report channels. The numbers of confirmed bugs by developers are shown in Table 1. Note that 1) all bugs were discovered for the first time. 2) for multiple memory leaks that are detected in different paths but point to the same memory region, we take them as the same bug and report only once.


![Table 1](articles/a54/images/a54-006.png)

Table 1 Memory Leak bugs Detected by LeakGuard, CSA, Infer, and CppCheck

Software Type Version KLoC LeakGuard CSA Infer CppCheck Htop Utils 3.3.0 32 1 1 0 0 Tmux Utils 3.4 70 10 1 2 0 Openssl Network 3.3.1 1226 26 6 3 0 FFmpeg Video/Audio 7.0 1295 4 0 0 0 MySQL Database 8.0.39 5640 20 8 5 0 Blender Graphics 3.6.9 6321 7 2 0 0 Wine Emulator 9.3 5597 6 4 0 1 FireFox Browser 112.0.2 14349 3 3 2 0 nanomq Messaging 0.21.10 519 8 2 5 0 vim Editor 9.1.0099 414 13 0 0 0 redis Database 7.2.4 204 2 0 0 0 PHP Interpreter 8.2.19 1274 4 1 1 0 swoole Network 5.1.3 138 1 1 1 0 icu4c Internationalization 75 988 12 8 3 0 zstd Compression 1.5.6 94 1 1 0 0 FreeRDP Network 3.6.3 463 5 2 1 0 godot Game Engine 4.4 4516 5 4 2 0 Linux Kernel Operating System 6.9 27852 1 0 0 0 Total - - 70992 129 44 25 1

Although these real-world software projects were tested extensively by well-known commercial tools like Coverity, LeakGuard detected 129 previously unknown memory leak bugs in these projects, all of which were confirmed by the respective developers. In contrast, CSA, Infer, and CppCheck could only identify 44, 25, and 1 of the 129 bugs, respectively, further demonstrating the effectiveness and scalability of LeakGuard. We analyzed the reasons why the three aforementioned comparison tools failed to detect the majority of memory leak defects. CppCheck uses a path-insensitive detection method in its analysis, which relies on syntax and program structure to analyze memory management behaviors. It does not differentiate between the specific conditions of each execution path in the program. As a result, CppCheck may not fully capture memory allocation/release behaviors under complex control flows. Additionally, CppCheck lacks a comprehensive cross-translation unit detection mechanism, whereas the data flows of the majority of the 129 defects involve multiple translation units. CSA employs symbolic execution technology to detect memory leak defects. However, to balance detection efficiency, CSA typically imposes limitations on the depth of analysis during the detection process, particularly on the depth of function call chain analysis. Many of the aforementioned defects are triggered under relatively complex conditions, where the functions responsible for memory allocation and release operations involved in the memory leaks are deeply embedded within complex call chains. This structural complexity hinders CSA from accurately modeling the semantic behavior of these functions, thereby leading to the omission of such defects in the analysis results. Infer employs abstract interpretation technology during program analysis. In its interprocedural detection process, Infer discards certain complex path constraints and cannot precisely handle the propagation of these constraints in complex contexts. Additionally, the tool approximates program statements during the detection process, leading to semantic loss. The errors introduced by such approximations increase sharply with deeper call chains and larger analysis scales, ultimately re-


[Source page 13]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 13

ducing the modeling precision.Therefore, when using Infer to detect the aforementioned defects, the tool may fail to identify those defects characterized by complex execution paths and triggering conditions spanning multiple functions due to semantic loss caused by program abstraction. To facilitate future research, we have developed a memory leak detection benchmark that includes all 129 real bugs discovered by LeakGuard, as well as the false positives reported by the tool. These false positives have been cross-validated by three of the authors. Due to the application of under-constrained symbolic execution, LeakGuard may generate a certain number of false positives caused by incomplete path constraint collection. However, the overall false positive rate remains below 40%, and the defect reports provide detailed defect-triggering paths, ensuring a high level of user-friendliness. For each real bug, the benchmark includes an HTML-formatted analysis report, which clearly presents the software version, the paths triggering the bug, feedback from the corresponding developers, and the patch to fix the bug. SMOKE was built on LLVM 3.6, which cannot compile the latest versions of the 18 software projects in Table 1. As a result, we did not use SMOKE to analyze these programs. To compare the detection capabilities of LeakGuard and SMOKE, we applied LeakGuard to the test set used by SMOKE. The selection criteria for the test set are as follows:

– LeakGuard utilizes LLVM 20 as its compiler version. Since some test cases in SMOKE’s test set are incompatible with this version and cannot be compiled successfully, we excluded these cases from our evaluation. – If a software project in SMOKE’s test set is already included in the 18 open-source programs we analyzed (albeit with a different version), we do not perform redundant testing. Instead, we directly use the defect detection results for its latest version. In this case, the number of defects detected by LeakGuard represents newly identified memory leaks in the software that were not detected by SMOKE, as all defects found by SMOKE in the tested version have already been fixed by the developers. There are two possible reasons why SMOKE failed to detect these defects: (1) the defects had not yet been introduced at the time of SMOKE’s testing, or (2) SMOKE missed these defects. We have distinguished between these two cases in the test results. – For the remaining test cases, LeakGuard analyzes the same software versions as those used by SMOKE. The detected defects are manually verified and compared with SMOKE’s results.

The defect detection performance of LeakGuard and SMOKE on the test set is presented in Table 3. The ”Consistency” column indicates whether the software version used in LeakGuard’s analysis matches the version employed by SMOKE. The ”Exist” column quantifies the number of defects detected by LeakGuard that are present in the SMOKE test set. When the software version analyzed by LeakGuard aligns with that of the SMOKE test set, all defects identified by LeakGuard are inherently present in the SMOKE test set. In instances where the versions diverge, we meticulously examine the introduction timeline of each defect to ascertain its presence in the SMOKE test set or its subsequent introduction in later versions of the SMOKE test set. When the tested version is consistent with SMOKE’s version, since the software version is relatively outdated, the detected defects are manually confirmed by our team. When the versions are inconsistent, LeakGuard checks the latest version of the software, and the detected memory leak defects are reported to the developers for confirmation. When LeakGuard detects memory leak defects in real programs with versions inconsistent with the SMOKE test set, it indicates that the defect is newly discovered and was not detected by SMOKE, as all defects found by SMOKE have already been fixed in that version. The experimental results demonstrate that when analyzing software versions consistent with the SMOKE test set, LeakGuard not only achieves complete coverage of all defects identified by SMOKE but also detects additional memory leak defects. A representative case is observed in httpd (version 2.4.29), where LeakGuard identified five memory leak defects, compared to only one detected by SMOKE. This notable difference in detection outcomes clearly demonstrates Leak- Guard’s superior detection sensitivity and enhanced defect identification capabilities. Moreover, for software versions inconsistent with the SMOKE test set, LeakGuard also demonstrated superior detection capabilities by successfully identifying multiple previously unknown defects. A particularly compelling case is observed in OpenSSL, where SMOKE identified only four memory leak


[Source page 14]

14 Hongliang Liang et al.

defects, whereas LeakGuard uncovered 26 previously undetected memory leak defects in the latest OpenSSL (version 3.3.1) . It is noteworthy that these 26 defects do not include the 4 defects detected by SMOKE, as these 4 defects had already been resolved in this version. Among these 26 defects, 5 were introduced during the SMOKE testing phase but were not successfully detected by SMOKE. Through a systematic analysis of defect introduction timelines in version-mismatched scenarios, LeakGuard identified a total of 82 defects in the latest versions. Notably, 23 of these defects were present during SMOKE testing but remained undetected, while the remaining 57 defects were introduced in subsequent versions after the SMOKE test set. The successful detection of these defects by LeakGuard underscores its superior capability and advanced performance in defect identification.

To evaluate the false negative and false positive rates of LeakGuard, we selected test cases from the CWE-401 (memory leak) category of the Juliet Test Suite. This category comprises 1,364 independent test units, each consisting of one positive case and one negative case. For comparative analysis, we also included three widely used static analysis tools: Clang Static Analyzer (CSA), Infer, and SVF. The results of this evaluation are presented in Table 2.

As shown in the table, LeakGuard achieved the highest performance among all tested tools, correctly identifying 1,336 out of 1,364 memory leak cases, with no false positives, and only 28 false negatives. In contrast, CSA, Infer, and SVF all exhibited significantly higher false positive and false negative rates. Specifically, CSA detected 490 true positives with 192 false positives; Infer detected 320 true positives and 250 false positives; and SVF found 520 true positives with 750 false positives.

LeakGuard produced no false positives during the evaluation, indicating its high precision and effective semantic modeling of MAD function behaviors. In contrast, the false positives observed in other tools are primarily due to incomplete or inaccurate semantic modeling of C/C++ features. For instance, Infer is unable to precisely evaluate path branch conditions during abstract interpretation, leading to semantic loss. CSA sacrifices precision in path condition evaluation for performance reasons, resulting in inaccurate judgments in complex branches or cross-translation-unit scenarios. Similarly, SVF employs sparse value flow analysis, which prioritizes memory-related semantics but lacks precision in other critical areas, leading to frequent misjudgments.

Regarding false negatives, we manually investigated the 28 cases missed by LeakGuard and found that these omissions were primarily due to limitations in the tool’s analysis framework, which failed to cover rare or edge-case usage patterns. Notably, other tools also exhibited high false negative rates, with approximately 80% of the false negatives attributed to unmodeled defect-triggering scenarios, particularly those involving complex interprocedural flows or edge-case resource handling.

The experimental results indicate that LeakGuard performs best on the Juliet Test Suite. Its high F1 score reflects a balanced performance in both precision and recall, achieving high recall while producing no false positives. LeakGuard outperforms the three comparative tools, all of which are constrained by incomplete or inaccurate semantic modeling of C/C++ features and path conditions.


![Table 2](articles/a54/images/a54-007.png)

Table 2 Testing Results of LeakGuard, CSA, Infer, and SVF on the Juliet Test Suite

Tool TP FP TN FN F1 Score LeakGuard 1336 0 1364 28 0.990 CSA 490 192 1172 874 0.479 Infer 320 250 1114 1044 0.331 SVF 520 750 614 844 0.395


[Source page 15]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 15


![Table 3](articles/a54/images/a54-008.png)

Table 3 Comparison of Detection Capabilities Between LeakGuard and SMOKE

Software Type Version Consistency LeakGuard SMOKE Exist bftpd FTP Server 4.6 Yes 1 1 1 htop Utils 3.3.0 No 1 1 1 Memcached Caching System 1.5.4 Yes 1 1 1 caffe Machine Learning 1.0 Yes 0 0 0 LAME Audio Encoding 3.100 Yes 0 0 0 zlib Compression 1.2.13 Yes 0 0 0 tmux Utils 3.4 No 10 7 0 httpd Web Server 2.4.29 Yes 5 1 5 OpenSSL Security 3.3.1 No 26 4 5 FFmpeg Video/Audio 7.0 No 4 0 2 Godot Game Engine 4.4 No 5 6 0 MySQL Database 8.0.39 No 20 14 8 Blender Graphics 3.6.9 No 7 6 3 Wine Emulator 9.3 No 6 20 4 FireFox Browser 112.0.2 No 3 66 0 Total - - - 82 - 23


## 4.5 RQ2: The scalability of LeakGuard

The scalability of LeakGuard essentially comes from its ability to mitigate the path explosion problem during symbolic execution. The stronger LeakGuard is at mitigating the path explosion issue, the shorter the time required to detect the same project, thus enhancing LeakGuard’s scalability for large-scale programs. In our work, under-constrained symbolic execution and the filtering of potential memory leak functions based on the call graph are key to achieving high scalability. Under-constrained symbolic execution helps the tool avoid exploring predecessor paths, while filtering based on the call graph allows symbolic execution to bypass exploring every single function.

In this experiment, we measured the time taken by LeakGuard and three baseline tools to detect the benchmark programs. Moreover, to demonstrate the contribution of filtering potential memory-leak functions, we disabled the module of identification of caller functions in LeakGurad (we call the variant as LeakGuard-icf) and measured its time cost when analyzing all benchmark programs. Table 4 shows the experimental results.


![Table 4](articles/a54/images/a54-009.png)

Table 4 Comparison of Analysis time cost by LeakGuard, CSA, Infer, and CppCheck (seconds)

Software CSA Infer CppCheck LeakGuard LeakGuard-icf Htop 46 27 1 84 86 Tmux 274 128 27 209 333 Openssl 437 836 10 1117 1185 FFmpeg 651 1416 147 946 1507 MySQL 65316 18404 374 48204 75015 Blender 17036 6838 70 24664 33019 Wine 1695 3495 193 3530 5092 FireFox 22286 14957 4977 31811 37678 nanomq 64 157 2 141 146 vim 205 14498 109 320 419 redis 87 204 8 288 302 PHP 601 559 86 680 928 swoole 367 95 1 474 476 icu4c 749 353 31 876 916 zstd 162 75 4 118 191 FreeRDP 250 588 5 224 356 godot 51604 19762 498 6691 109970 Linux Kernel 28963 3069 252 14009 41874 Total 190793 85461 6795 134386 309493 Average 10600 4748 378 7466 17194 Speedup 1.42 0.64 0.05 1.00 2.30


[Source page 16]

16 Hongliang Liang et al.

For each software project, LeakGuard finished its detection within 14 hours, ranging from 84 seconds (for Htop) at least to 13.4 hours (for MySQL) at most, which demonstrates the efficiency of our approach. On average, LeakGuard is 1.42× faster than CSA, Infer is 1.56× faster than LeakGuard, and CppCheck is 20× faster than LeakGuard. Specifically, CSA is faster than Leak- Guard for 12 programs and slower for 6 programs, Infer is faster for 13 programs and slower for 5 programs, while CppCheck is faster than LeakGuard for all the tested programs. The reasons behind are that 1) LeakGuard is slower than CSA on the projects that have lots of caller functions of MAD functions, e.g., OpenSSL and Firefox, because LeakGuard spends more time on modeling the memory objects. 2) Infer is faster than LeakGuard on those large-scale projects, e.g., MySQL, Blender, Firefox and Linux Kernel, because Infer exploits abstract interpretation without symbolically executing the program like LeakGuard. Infer’s detection speed on the Wine project is similar to that of LeakGuard because not all files in Wine were analyzed. some files were ignored. In fact, the root cause is that Clang currently cannot built the entire Wine project. 3) CppCheck uses a path-insensitive detection method and limits its analysis to a single translation unit. This approach sacrifices detection capability in exchange for improved detection speed. We observed that LeakGuard significantly benefited from the MAD function caller filtering feature when analyzing the Godot project, reducing the detection time by 94% compared to LeakGuard-icf. Without considering the pruning effect of the MAD function caller filtering feature, LeakGuard-icf required relatively more time to analyze FFmpeg, Godot, MySQL, and Blender compared to other projects of similar scale. This is because these projects involve game engines, audio processing, and data processing, introducing a large number of graphics rendering, audio handling, and data modeling operations in the source code. The numerous macro definitions, interprocedural calls, and complex branching statements in the code further increased the detection time for the analysis engine. Moreover, identifying caller functions contributes much to the efficiency of LeakGuard, resulting in a 0.43× (i.e., 1/2.30) speedup. For example, LeakGuard and LeakGuard-icf spent 3.9 hours and 11.6 hours on detecting Linux Kernel respectively. The reason behind is that only 36% of all functions in Linux Kernel calls an MAD function. Furthermore, LeakGuard-icf can also detect all of 129 real bugs found in the RQ1, which indicates that identifying caller functions is a satisfied optimization without hindering the detection effectiveness. To evaluate the performance overhead of each stage in LeakGuard, we broke down and recorded the time consumption for four key analysis phases, as shown in Table 5. These stages include Preprocessing, Modeling MAD Functions, Identifying Caller Functions, and Detecting Memory Leaks. The table presents the time spent on each stage across multiple software projects, along with the total time and percentage contribution of each phase. As shown in the table, the memory leak detection stage dominates the total analysis time, accounting for 78.53% of the overall runtime. This is because the stage involves symbolic execution and complex path exploration, which are time-consuming. The second most time-consuming phase is modeling MAD functions, taking up 18.26% of the total time. This duration reflects the computational cost of summarizing memory-related behaviors within functions. In contrast, the time required for preprocessing and identifying caller functions is significantly lower, accounting for only 3.12% and 0.10% of the total time, respectively, indicating their limited impact on overall performance. Notably, for software systems such as OpenSSL, PHP, and the Linux Kernel, a considerable portion of the total analysis time is spent on modeling MAD functions, primarily due to the large number of such functions present in these codebases. Overall, the module responsible for identifying the callers of MAD functions proves to be highly effective: it consumes only 0.1% of the total analysis time while significantly reducing the detection time of LeakGuard by enabling early pruning of irrelevant paths. Nevertheless, even with the pruning optimization introduced by this module, the memory leak detection phase remains the primary performance bottleneck. Additionally, although the process of modeling MAD functions still incurs significant overhead, accounting for one-fifth of the total analysis time, this stage effectively enhances the tool’s understanding of MAD function behavior, thereby improving the accuracy of detection.


[Source page 17]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 17


![Table 5](articles/a54/images/a54-010.png)

Table 5 Comparison of Analysis Time Cost by LeakGuard for Different Stages (in seconds)

Software Preproccessing Modeling MAD Functions Identifying Caller Functions Detecting Memory Leaks Htop 1 39 1 43 Tmux 1 74 1 133 Openssl 29 455 2 631 FFmpeg 13 427 3 503 MySQL 411 2511 10 45272 Blender 665 3422 13 20564 Wine 581 1932 19 998 FireFox 1075 4925 44 25767 nanomq 7 46 1 87 vim 12 93 1 214 redis 106 57 1 124 PHP 34 356 3 287 Swoole 17 99 1 357 icu4c 68 236 1 571 zstd 3 11 1 103 FreeRDP 12 96 2 114 Godot 682 3515 16 2478 Linux Kernel 471 6244 13 7281 Total 4188 24538 133 105527 Percentage (%) 3.12% 18.26% 0.10% 78.53%


## 4.6 RQ3: The capability of LeakGuard in generating MAD function summaries

The identification of MAD function summaries plays a critical role in the overall process by enabling more accurate recognition of a function’s memory management behavior. This step helps optimize the analysis efficiency, allowing LeakGuard to focus on memory-relevant functions, thereby improving the scalability and precision of memory leak detection. To evaluate LeakGuard’s capability in MAD function summary identification, we compared it with Goshawk, a state-of-the-art tool to generate function summaries. The experiment was conducted on six real-world programs, and we compared the number of MAD functions identified by both tools. The test results, as shown in Table 6, indicate that LeakGuard generates function summaries using a bottom-up approach based on the call graph and path-sensitive analysis. In the six real-world programs tested, LeakGuard identified 3,083 memory allocation functions and 3,631 memory deallocation functions, whereas Goshawk identified only 1,589 memory allocation functions and 1,469 memory deallocation functions. LeakGuard identified 94% more memory allocation functions and 147% more memory deallocation functions than Goshawk. This improvement can be attributed to LeakGuard’s use of path-sensitive function summary generation, which effectively handles pointer aliasing issues, allowing for accurate tracking of pointer variables. In comparison, Goshawk’s function summary generation exhibits certain underreporting and false positives, leading to inaccurate results. Specifically, Goshawk fails to identify some true MAD functions during the NLP-assisted classification phase. Moreover, the path-insensitive traversal method employed in the data flow analysis phase fails to effectively handle complex program data flows and pointer aliasing issues, resulting in both underreporting and false positives, thereby reducing the accuracy of the results. We identified two main reasons why LeakGuard was able to recognize more MAD functions than Goshawk: 1) Some MAD functions do not exhibit typical memory allocation/release characteristics in their names, which led Goshawk to exclude them from being classified as potential MAD functions for data flow analysis. 2) Goshawk’s path-insensitive analysis method during data flow analysis is unable to track certain complex pointer data flows, preventing it from identifying these functions as MAD functions. Figure 5 illustrates a memory allocation function named ACLMergeSelectorArguments in Redis, as identified by LeakGuard. In the fifth line of this function, a pointer variable named acl args is defined and allocated dynamic memory through the zmalloc function. Subsequently, the dynamically allocated memory region pointed to by this variable is returned at line 1131. Goshawk failed


[Source page 18]

18 Hongliang Liang et al.


![Table 6](articles/a54/images/a54-011.png)

Table 6 Results of customized MAD functions and excluded functions during analysis

Program Allocators Deallocators Allocators Deallocators (LeakGuard) (LeakGuard) (Goshawk) (Goshawk) Htop 96 171 32 49 Tmux 406 362 38 95 Openssl 1445 1643 1058 970 vim 701 835 93 129 zstd 96 73 42 56 redis 339 547 326 170 Total 3083 3631 1589 1469

1 // redis/src/acl.c

2 sds ∗ACLMergeSelectorArguments(sds ∗argv, int argc, int ∗merged argc, int ∗invalid idx) {

3 ∗merged argc = 0;

4 int open bracket start = −1;

5 sds ∗acl args = (sds ∗) zmalloc(sizeof (sds) ∗argc);

6 ...

7 if (open bracket start != −1) {

8 for (int i = 0; i < ∗merged argc; i++) sdsfree(acl args[i ]) ;

9 zfree ( acl args );

10 sdsfree ( selector );

11 if ( invalid idx ) ∗invalid idx = open bracket start;

12 return NULL;

13 }

14 return acl args ;

15 }

Fig. 5 Code snippet from redis project


![Fig. 5](articles/a54/images/a54-005.png)


to identify this function due to its omission during the natural language processing phase, where it was not classified as a potential memory allocation function, thereby precluding any data flow analysis from being conducted on it. Moreover, based on the identification of MAD functions, we improved LeakGuard ’s detection efficiency by excluding 408,550 (i.e., 32.7%) function calls unrelated to memory operations, which do not invoke MAD functions. For instance, during the analysis of the Linux kernel, LeakGuard excluded 64% of the functions.


## 4.7 Limitations

Our approach may contain false positives due to the following reasons. LeakGuard performs underconstrained symbolic execution independently on a function, without collecting path constraints from the path prefix of the function. This approach reduces the exploration space and simplifies analysis while may miss relevant constraints from prior functions. From the viewpoint of detecting memory leaks, constraints from the path prefix are of limited benefit and significantly increase path complexity, though there are some cases where such constraints might be useful. Consequently, the insufficient constraints during symbolic execution may result in false positives. Moreover, LeakGuard incorporates several optimization strategies to enhance its scalability for large-scale programs. For example, it limits loop unrolling to three iterations and avoids inlining functions that have over 100 basic blocks. These strategies significantly reduce analysis time, whereas they may also lead to potential loss of program semantics, which may also result in false positives.

5 RELATED WORK

In this section, we discuss related work of detecting memory leaks from two perspectives, i.e., static and dynamic detection methods.


[Source page 19]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 19


## 5.1 Static Memory Leak Detection

Some tools, e.g., Sparrow (Jung and Yi, 2008), Infer (Harmim et al., 2019), employ abstract interpretation and model checking to detect multiples kinds of bugs like memory leak. Some methods leverage symbolic execution for memory leak detection. KLEE (Cadar et al., 2008) is a well-known symbolic executor. By extending its MemoryObject module to record the allocation/release of dynamic memory objects, KLEE is capable of detecting memory leaks. Aslanyan et al. (Aslanyan et al., 2024) first uses a context-sensitive, flow-sensitive, and field-sensitive static analysis to filter out potential memory leak bugs, then leverages KLEE (Cadar et al., 2008) to validate them. SAT- URN (Xie and Aiken, 2005) treats memory leaks as Boolean satisfiability problems and employs constraint solvers to detect memory leak bugs. Coverity (Imtiaz et al., 2019) detects bugs in a program, including memory leaks, by utilizing data flow analysis, symbolic execution, and pattern matching. Several methods, e.g., SABER (Sui et al., 2014), FASTCHECK (Sui et al., 2012), PIN- POINT (Shi et al., 2018), and SMOKE (Fan et al., 2019), simplify memory leak detection to the reachability problem on a sparse value flow graph. They focus on the data flow of heap objects and exclude the influence of irrelevant program statements. PCA (Li et al., 2020) performs Andersen’s pointer analysis (Andersen, 1994) to derive points-to sets and constructs a call graph to recover indirect calls. To detect memory leaks, PCA builds a data dependence graph and checks if any reachable node from a memory allocation instruction has a corresponding ”free” instruction; if not, it finds a memory leak. Hector (Saha et al., 2013) checks for memory leaks by identifying behavior inconsistencies within a function. It raises a warning when a resource is released on some paths of the function but not on others. CLOUSEAU (Heine and Lam, 2006, 2003) identifies memory leaks using a practical memory ownership model. Abstract interpretation methods and graph reachability methods are based on a simplified program model for improving efficiency, which leads to inaccuracy as shown in our RQ1 experiment. Symbolic execution based techniques offer comprehensive exploration of programs and show better accuracy, though the challenge of path explosion limits their scalability as shown in our RQ2 experiment. By contrast, LeakGuard combines under-constrained symbolic execution and function summary to enhance its accuracy, and further leverages path pruning to avoid exploring irrelevant paths, thereby alleviating the path explosion problem.


## 5.2 Dynamic Memory Leak Detection

Some methods (Hastings, 1992) (Serebryany et al., 2012)leverage source code instrumentation technique to detect memory leaks. For example, Purify (Hastings, 1992) inserts additional checking instructions directly into the source code of program under test, and tracks the usage of memory objects during execution. Some tools (Nethercote and Seward, 2007; Bruening and Zhao, 2011) exploits binary code instrumentation for memory leak detection. For instance, the memcheck tool in Valgrind (Nethercote and Seward, 2007) analyzes a binary program via dynamic binary instrumentation and memory state tracking during executing the program. Dr.Memory (Bruening and Zhao, 2011) employs binary instrumentation to detect memory-related errors on both Windows and Linux platforms. Moreover, Sniper (Jung et al., 2014) utilizes performance monitoring unit in CPU for instruction sampling and statistical analysis to track object staleness, enabling memory leak detection. Lee et al. (Lee et al., 2014) propose a deep learning framework that models heap objects and contains context information in order to detect memory leak bugs. Compared to static analysis methods, it is difficult to achieve high coverage for dynamic methods. Additionally, generating inputs that trigger a potential bug is a challenge, especially when the triggering conditions are complex or even difficult to solve.

6 CONCLUSION

We propose a memory leak detection method that balances accuracy and scalability well by combining under-constrained symbolic execution, function summary and pointer escape analysis. We


[Source page 20]

20 Hongliang Liang et al.

implemented our method in a tool called LeakGuard and evaluated it on the latest versions of 18 well-known open-source software projects. Experimental results demonstrate that LeakGuard outperforms five state-of-the-art methods, namely CSA, Infer, CppCheck, SMOKE and SVF, while also surpassing Goshawk in terms of summary generation capabilities. LeakGuard completed the inspection of over 70 million lines of code within 37.3 hours and discovered 129 previously undetected memory leak bugs, all of which were confirmed by the corresponding developers.

Data Availability

Our tool and benchmarks are publicly available at https://gitee.com/yin-luming/leak_guard_ tool.

Conflict of interest

The authors declare that they have no conflict of interest.


## References

Andersen LO (1994) Program analysis and specialization for the c programming language Aslanyan H, Gevorgyan Z, Mkoyan R, Movsisyan H, Sahakyan V, Sargsyan S (2022) Static analysis methods for memory leak detection: A survey. In: 2022 Ivannikov Memorial Workshop (IVMEM), IEEE, pp 1–6 Aslanyan H, Movsisyan H, Hovhannisyan H, Gevorgyan Z, Mkoyan R, Avetisyan A, Sargsyan S (2024) Combining static analysis with directed symbolic execution for scalable and accurate memory leak detection. IEEE Access Bian P, Liang B, Huang J, Shi W, Wang X, Zhang J (2020) Sinkfinder: harvesting hundreds of unknown interesting function pairs with just one seed. In: Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering, pp 1101–1113 Bruening D, Zhao Q (2011) Practical memory checking with dr. memory. In: International Symposium on Code Generation and Optimization (CGO 2011), IEEE, pp 213–223 Cadar C, Dunbar D, Engler DR, et al. (2008) Klee: unassisted and automatic generation of highcoverage tests for complex systems programs. In: OSDI, vol 8, pp 209–224 Cantrill BM (2003) Method and apparatus for post-mortem kernel memory leak detection. US Patent 6,523,141 Emamdoost N, Wu Q, Lu K, McCamant S (2021) Detecting kernel memory leaks in specialized modules with ownership reasoning. In: The 2021 Annual Network and Distributed System Security Symposium (NDSS’21) Fan G, Wu R, Shi Q, Xiao X, Zhou J, Zhang C (2019) Smoke: scalable path-sensitive memory leak detection for millions of lines of code. In: 2019 IEEE/ACM 41st International Conference on Software Engineering (ICSE), IEEE, pp 72–82 Harmim D, Marcin V, Pavela O (2019) Scalable static analysis using facebook infer. I, VI-B Hastings R (1992) Purify: Fast detection of memory leaks and access errors. In: Proceedings of the USENIX Winter’92 Conference, pp 125–136 Heine DL, Lam MS (2003) A practical flow-sensitive and context-sensitive c and c++ memory leak detector. In: Proceedings of the ACM SIGPLAN 2003 conference on Programming language design and implementation, pp 168–181 Heine DL, Lam MS (2006) Static detection of leaks in polymorphic containers. In: Proceedings of the 28th international conference on Software engineering, pp 252–261 Imtiaz N, Murphy B, Williams L (2019) How do developers act on static analysis alerts? an empirical study of coverity usage. In: 2019 IEEE 30th International Symposium on Software Reliability Engineering (ISSRE), IEEE, pp 323–333


[Source page 21]

LeakGuard: Detecting Memory Leaks Accurately and Scalably 21

Jung C, Lee S, Raman E, Pande S (2014) Automated memory leak detection for production use. In: Proceedings of the 36th International Conference on Software Engineering, pp 825–836 Jung Y, Yi K (2008) Practical memory leak detector based on parameterized procedural summaries. In: Proceedings of the 7th international symposium on Memory management, pp 131–140 Lee S, Jung C, Pande S (2014) Detecting memory leaks through introspective dynamic behavior modelling using machine learning. In: Proceedings of the 36th International Conference on Software Engineering, pp 814–824 Li W, Cai H, Sui Y, Manz D (2020) Pca: memory leak detection using partial call-path analysis. In: Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering, pp 1621–1625 Lyu Y, Fang Y, Zhang Y, Sun Q, Ma S, Bertino E, Lu K, Li J (2022) Goshawk: Hunting memory corruptions via structure-aware and object-centric memory operation synopsis. In: 2022 IEEE Symposium on Security and Privacy (SP), IEEE, pp 2096–2113 Nethercote N, Seward J (2007) Valgrind: a framework for heavyweight dynamic binary instrumentation. ACM Sigplan notices 42(6):89–100 Ramos DA, Engler D (2015) Under-Constrained Symbolic Execution: Correctness Checking for Real Code. pp 49–64, URL https://www.usenix.org/conference/usenixsecurity15/ technical-sessions/presentation/ramos Saha S, Lozi JP, Thomas G, Lawall JL, Muller G (2013) Hector: Detecting resource-release omission faults in error-handling code for systems software. In: 2013 43rd Annual IEEE/IFIP International Conference on Dependable Systems and Networks (DSN), IEEE, pp 1–12 Serebryany K, Bruening D, Potapenko A, Vyukov D (2012) Addresssanitizer: A fast address sanity checker. In: 2012 USENIX annual technical conference (USENIX ATC 12), pp 309–318 Shi Q, Xiao X, Wu R, Zhou J, Fan G, Zhang C (2018) Pinpoint: Fast and precise sparse value flow analysis for million lines of code. In: Proceedings of the 39th ACM SIGPLAN Conference on Programming Language Design and Implementation, pp 693–706 Sui Y, Ye D, Xue J (2012) Static memory leak detection using full-sparse value-flow analysis. In: Proceedings of the 2012 International Symposium on Software Testing and Analysis, pp 254–264 Sui Y, Ye D, Xue J (2014) Detecting memory leaks statically with full-sparse value-flow analysis. IEEE Transactions on Software Engineering 40(2):107–122 Wang C, Lou Y, Peng X, Liu J, Zou B (2023) Mining resource-operation knowledge to support resource leak detection. In: Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering, pp 986–998 Wang J, Ma S, Zhang Y, Li J, Ma Z, Mai L, Chen T, Gu D (2019) Nlp-eye: Detecting memory corruptions via semantic-aware memory operation function identification. In: 22nd International Symposium on Research in Attacks, Intrusions and Defenses (RAID 2019), pp 309–321 Wang W (2021) Mlee: Effective detection of memory leaks on early-exit paths in os kernels. In: 2021 USENIX Annual Technical Conference (USENIX ATC 21), pp 31–45 Xie Y, Aiken A (2005) Context-and path-sensitive memory leak detection. In: Proceedings of the 10th European software engineering conference held jointly with 13th ACM SIGSOFT international symposium on Foundations of software engineering, pp 115–125
