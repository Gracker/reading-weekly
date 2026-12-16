[Source page 1]

# Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps

SAMUELE DORIA, University of Padua, Italy ELEONORA LOSIOUK, University of Padua, Italy

Dynamically executing specific target methods in Android applications remains a critical and unresolved challenge. Despite notable advancements in GUI testing, current tools are insufficient for reliably driving execution toward specific target methods. To address this challenge, we present GAPS (Graph-based Automated Path Synthesizer), the first system that leverages static, method-guided call graph reconstruction to guide the dynamic, interaction-driven execution of an Android app. GAPS performs a lightweight backward traversal of the call graph, guided by data-flow analysis, to reconstruct paths reaching the target methods. These paths are then translated into instructions that guide runtime app exploration. On the AndroTest benchmark, GAPS statically identifies paths towards 88.24% of the target methods, averaging just 4.27 seconds per app, and reaching 57.44% of them through dynamic analysis. This performance exceeds the state-of-the-art tools’ one: the model-based GUI tester APE reaches only 12.82%, the hybrid tool GoalExplorer reaches 9.69%, and the LLM-based Guardian reaches 17.12%. Finally, we applied GAPS to the 50 most downloaded apps from the Google Play Store, achieving an average static analysis time of 278.9 seconds to reconstruct paths towards 62.03% of the target methods and reaching 59.86% of them through dynamic analysis.

ACM Reference Format: Samuele Doria and Eleonora Losiouk. 2026. Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps. 1, 1 (January 2026), 21 pages. https://doi.org/10. 1145/nnnnnnn.nnnnnnn

1 Introduction Android dynamic analysis is a methodology that examines an Android app’s behavior during its runtime execution. It can be used to verify security vulnerabilities, measure performance, and detect malicious activities. Complementary to static analysis, which inspects the app without executing it, dynamic analysis involves running the app in a controlled environment, such as a real device, an emulator, while monitoring its interactions with the system, network, and other components. Even though some apps, such as the Android Operating System (OS) services, can come without a Graphical User Interface (GUI), most apps require interaction with the available GUI components to change their status. Thus, dynamic analysis for Android apps mainly involves GUI testing tools. This choice already comes with an important limitation: such tools are able to reach only code within a GUI component and not any code inside an app. In fact, proving the reachability of an app target method is still an open research question [11, 35, 52].

Authors’ Contact Information: Samuele Doria, sdoria@math.unipd.it, University of Padua, Padova, Italy; Eleonora Losiouk, eleonora.losiouk@unipd.it, University of Padua, Padova, Italy.

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. © 2026 Copyright held by the owner/author(s). Publication rights licensed to ACM. ACM XXXX-XXXX/2026/1-ART https://doi.org/10.1145/nnnnnnn.nnnnnnn

, Vol. 1, No. 1, Article . Publication date: January 2026.

arXiv:2511.23213v2  [cs.SE]  20 Jan 2026


[Source page 2]

2 Samuele Doria and Eleonora Losiouk

The evolution of Android GUI testing tools has progressed through various phases, each one employing an increasingly sophisticated approach. The very first ones were pseudo-random input generators, such as Monkey [20], which lack an understanding of the app’s semantics and UI hierarchy, thus being inefficient for deep functional testing, but very useful for finding shallow random crashes in an app. Then, GUI testers started embedding models, such as finite state machines, to better reproduce common interaction scenarios and maximize exploration. Notably, APE [21] is a model-guided GUI testing tool that has been recognized in prior studies for its effectiveness in improving code coverage and detecting GUI-related bugs [1, 48, 49]. A hybrid solution, Goal- Explorer [24], builds a Screen Transition Graph (STG) to statically map relationships between activities and then guides automatic interaction using Stoat [46]. The advent of machine learning and deep learning techniques paved the way for GUI testers to autonomously discover new test paths, guided by optimization algorithms [37]. Finally, the introduction of Large Language Models (LLMs) enabled GUI testers to leverage semantic and contextual information to solve tasks more closely aligned with those performed by humans. Among recent advancements, Guardian [36] stands out for leveraging LLMs to guide UI exploration, showing competitive results across task completion benchmarks. Despite the multiple contributions in the field of Android automatic interaction [9, 11, 12, 28, 30, 47], the efforts made so far have been mainly driven by either increasing the app code coverage or by replacing a real user in the completion of a task (e.g., “add an event to the calendar app”). In this paper, we present our solution designed to provide dynamic method-level reachability through the following intuition: every target method should be reached by traversing a path that connects an app entry point to it. Such a path can be statically precomputed and then used to guide the dynamic analysis until the target method is reached. At first, we evaluated the performance (i.e., the ability to reach a target method) of the best stateof-the-art tools designed for Android GUI interaction and call graph reconstruction. In particular, we randomly selected 50 target methods in each app among the 56 open-source ones from the AndroTest [11] dataset1, a standard benchmark in the field of Android automatic interaction, still used by current state-of-the-art [1, 9, 11, 12, 28, 30, 47]. We then tested the performance of the selected tools. We started with the GUI testers, evaluating their ability to dynamically reach the target methods within a 5-minute timeout for each app, over three runs: on average, Guardian [36] was able to execute only 17.12% of the target methods, while APE [21] and GoalExplorer [24] just 12.82% and 9.69% respectively, within the same time limit. In terms of call graph reconstruction, we chose FlowDroid [6], the best static analysis tool for such a purpose [39], and DroidReach [8], the only available static path reconstruction tool: FlowDroid was able to generate paths towards 58.81% of the target methods, DroidReach towards 9.48% of the methods. Our findings confirm the lack of both static and dynamic solutions for reaching a target method in an app. To this end, we design GAPS (Graph-based Automated Path Synthesizer), a framework relying on static analysis to guide the dynamic execution until a target method is reached in an Android app. Statically, GAPS performs target-oriented, context-sensitive call graph construction via backward traversal, rather than whole-program analysis, restricting its analysis to the subset of the program relevant to a given target method. It uses data-flow analysis techniques, such as points-to-analysis and constant propagation, to statically reconstruct partial execution paths using backward traversal from a target method, resolve conditional statements, and identify triggering UI elements. These results are translated into high-level interaction instructions that dynamically drive the app to execute the desired behavior.

1https://github.com/samudoria/GAPS/tree/main/evaluation_data/androtest_results

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 3]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps3

Considering AndroTest, GAPS can generate at least one path for 88.24% of the target methods and automatically traverse such paths, reaching 57.44% of the target methods at runtime. Our static analysis module has an average completion time of 4.27 seconds, while our dynamic one never exceeded the 5 minutes timeout set. Additionally, we evaluated GAPS in a real-world security oriented scenario: we ran a rule-based static analyzer, called SPECK [45], to identify potential vulnerabilities, and their corresponding method locations, in the 50 most downloaded apps from the Google Play Store. We then assessed the reachability of these methods through GAPS, generating paths towards 62.03% of the target methods in an average of 278.9 seconds and dynamically reaching 59.86% of them. The contributions of the paper are the following:

• We design GAPS, a novel approach that leverages static analysis to guide dynamic analysis and ensure method-level reachability in Android apps. We release the framework, evaluation data, and setup in open source2. • We evaluate GAPS on AndroTest, the state-of-the-art dataset for automatic interaction of Android apps. GAPS is able to generate at least one path towards 88.24% of the target methods in 4.27 seconds on average, and to dynamically reach 57.44% of them, without ever exceeding the 5-minute timeout. • We used GAPS in a real-world use case scenario to measure the reachability of potentially vulnerable methods in the 50 most downloaded apps from the Google Play Store. With an average static analysis time of 278.9 seconds we were able to statically compute the paths for 62.03% of the target methods and to dynamically reach 59.86% of them.

2 Background In this section, we describe the main methodologies used for automatically interacting with an Android app and for statically reconstructing its call graph.


## 2.1 GUI-Based Test Input Generators

Dynamic test input generators, often called GUI testers, explore Android apps by interacting with their GUIs. Their core functionality relies on repeatedly querying the device for the current view hierarchy, which is retrieved in XML format and lists all the interactable UI elements on the screen, such as buttons, checkboxes, text fields, and menus. Each GUI tester uses this structured representation to decide which element to interact with next. This decision process is guided by a strategy that may be pseudo-random (e.g., Monkey [20]), model-based (e.g., APE [21]), machinelearning based (e.g., ARES [37]), or semantic (e.g., Guardian [36]). GUI testers are typically designed to maximize code coverage or detect UI-related bugs. Pseudorandom strategies rapidly issue events for lightweight testing, while model-based and machinelearning based tools interact heuristically with the UI, often guided by internal models of app states or by optimization algorithms, and prioritize breadth and novelty of interactions rather than triggering specific behaviors. LLM-based tools follow a different paradigm. These systems are provided with a high-level task description (e.g., “save a note in the app”) and operate as agents that reason over the app’s interface to complete the task. Leveraging an LLM, they attempt to interpret screen layouts and prior interactions to plan and execute the sequence of actions. Despite these advances, GUI testers, whether coverage-oriented or goal-driven, are fundamentally limited in their ability to consistently and specifically reach methods within an app, resulting in an

2https://github.com/samudoria/GAPS/

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 4]

4 Samuele Doria and Eleonora Losiouk

inefficient exploration. Moreover, they are unable to reach methods that are not embedded in a GUI component (e.g., a library method).

2.2 Call Graph Generation Call graphs are a core building block of static program analysis, since they capture the method invocation relationships within an app. In Android, call graph construction is especially challenging due to the platform’s event-driven architecture, components’ lifecycles, Inter-Component Communication (ICC), and dynamic behavior such as reflection. Several tools, such as FlowDroid [6] and Amandroid [50], attempt to build inter-procedural call graphs using context- and flow-sensitive analysis. These tools are computationally intensive and face scalability challenges due to their exhaustive exploration of all app edges. For instance, a previous study [7] reported that even with 730GB of RAM and 24 hours of analysis time, FlowDroid failed to analyze certain applications. Additionally, Android call graphs are known to suffer from unsoundness, with missing or incorrect edges caused by unresolved dynamic behavior [39]. More specifically, many state-changing events for an Android app are not declared in its code, but are instead part of the Android framework, which implicitly invokes callback methods, such as onCreate, onClick [9, 10]. In addition, Android apps consist of multiple interacting components (i.e., Activities, Services, and BroadcastReceivers), each governed by its own lifecycle. Accurately modeling these lifecycles and their transitions is critical for generating meaningful call graphs; however, it is also challenging since they involve implicit invocations and asynchronous handlers that cannot be statically resolved. ICC introduces further complexity, as components interact by sending Intent messages that dynamically determine the control flow across components. Without proper modeling of ICC, the resulting call graph is incomplete and may miss valid transitions altogether [25]. Finally, static analysis must also consider conditional logic: even when a path exists between an entry point and a method, it may be guarded by a conditional statement. Altogether, these challenges make it clear that full call graph construction for Android apps is not only resource-intensive but also fundamentally limited in terms of soundness and precision [39]. Moreover, complete call graph construction is not always necessary or even desirable when the analysis goal is to verify the reachability of a specific method. A full call graph introduces the risk of path explosion, particularly in large applications with deeply nested lifecycles, asynchronous flows, and extensive library usage.

3 Related Work In this section, we discuss current state-of-the-art research related to GUI testers, call graph generation, and hybrid analysis.

3.1 GUI Testers Automated GUI testing for Android has been approached with various techniques, but generally shares the goals of maximizing code coverage and finding UI bugs. Android’s built-in Monkey tool [20] is the archetype of random GUI testing. It simply issues pseudo-random UI and system events with minimal configuration, making it extremely easy to use. Variants like SmartMonkey [22] and Dynodroid [28] are built on Monkey by adding simple heuristics to reduce wasted inputs. While random testers are scalable and easy to deploy, their lack of app-state awareness often leads to shallow coverage and repeated interactions with the same screens. Model-based approaches construct an explicit GUI model (e.g., a finite state machine or transition graph) and systematically explore it. Notably, APE [21] extends Monkey-like random testing with adaptive heuristics to improve coverage and efficiency. However, the models built at runtime are

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 5]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps5

often incomplete or imprecise; they are unable to reason about internal logic and do not support ICC. Reinforcement learning (RL) has been applied to adaptively guide GUI exploration. ARES [37] and Q-Testing [34] train models with rewards for novel screens and crashes, thus learning to prioritize unexplored transitions and incrementally improve coverage and bug discovery. According to recent works [1, 48, 49], APE is recognized as one of the best-performing GUI testing tools. In subsection 4.2, we compared GAPS against APE, and our empirical evaluation shows that APE was able to reach only 12.82% of the target methods, in contrast to 57.44% achieved by GAPS.


## 3.2 LLM UI Automation

A rising trend in Android UI automation is to rely on LLMs to automatically interact with the device screen and complete a task specified by the user. GPTDroid [27] supplies the LLM with additional contextual information from the view hierarchy, along with a functionality-aware memory that maintains knowledge about past interactions. Autodroid [51] incorporates an initial random UI interaction to provide contextual information to the LLM, thereby enhancing its performance. However, this approach is neither exhaustive nor scalable for larger applications. VisionTasker [42] employs a different approach, utilizing an object detection model to identify UI elements in screenshots taken from the device. Although this strategy is more resistant to missing or misaligned elements, it is limited by what is currently shown on the screen and cannot properly process dynamic screens (e.g., games) or slow-loading apps. Guardian [36] has a replanning strategy that prevents invalid or repeated selection of GUI elements. This approach, coupled with state restoration, allows Guardian to favor app exploration. In subsection 4.2, we evaluated Guardian’s effectiveness in reaching targeted methods within AndroTest applications, achieving an average reachability of only 17.12% over three runs.

3.3 Call Graph Generation FlowDroid [6] is a taint analysis tool that generates the app’s call graph to discover privacy and security leaks between defined sources and sinks. FlowDroid constructs a call graph using Soot [43] and performs a flow- and context-sensitive analysis. However, FlowDroid did not model ICC in its initial version, leaving an essential contribution to call graphs unaddressed. This was later introduced with the integration of IccTA [25]. Similarly, Amandroid [50] is a taint analysis tool that builds an inter-procedural call graph and computes points-to information for all objects of an app component. FlowDroid and Amandroid employ data-flow analysis techniques to construct a call graph using a forward-visit approach, where every branch is visited during the process. In addition, this approach has proven to be resource-intensive when integrated with the increasing complexity of apps [7]. GAPS aims for a more scalable approach: we build a partial inter-procedural call graph backward, starting from a target method invocation, to limit processing overhead. DroidReach [8] is the only known path reconstruction tool. Its path reconstruction techniques rely on generating a complete call graph using either the Androguard call graph creation tool [4] or FlowDroid. In subsection 4.3, we compare GAPS against DroidReach and FlowDroid. In both cases, GAPS’s static analysis module proved to be faster and more effective in generating paths towards target methods compared to its counterparts. Additionally, it provides specific app entry points, execution paths to satisfy conditional statements, and corresponding GUI events to guide automated interaction.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 6]

6 Samuele Doria and Eleonora Losiouk

3.4 Hybrid analysis Andrubis [26] is a hybrid analysis tool created for detecting Android malware. Andrubis’ static analysis retrieves meta information (e.g., permissions, components, package name) and examines the Dalvik bytecode to extract a complete list of Java objects and methods. Subsequently, dynamic analysis is aided by information previously collected to interact with known entry points and measure code coverage, but it is not ultimately guided by the data collected during static analysis. AndroPyTool [31] is another malware detection tool that combines static and dynamic analysis. It utilizes Androguard to extract essential features (e.g., package name, permissions, opcodes, API calls), and FlowDroid to perform taint analysis. Samples are run inside a sandbox. However, dynamic analysis is not assisted by static analysis; instead, they are included as separate contributions in the output. GAPS aims to use static analysis information to provide path-sensitive instructions and guide automatic interaction. Evodroid [29] proposes an evolutionary approach to the system testing of Android apps. It builds a Control Graph Model consisting of code segments used during GUI exercising to increase coverage. GAPS, instead, proposes a targeted approach to reach a specific method inside the app. Furthermore, Evodroid bases its static analysis on MoDisco [17], which requires the source code of the app to be provided; however, this is not always possible for most apps on the Google Play Store. GAPS can analyze any APK and DEX files as input and does not require the source code to operate. LetterBomb [19] employs a hybrid approach for automatically generating exploits for Android apps, specifically targeting Inter-Component Communication (ICC) vulnerabilities. The methodology combines a path-sensitive symbolic execution-based static analysis with software instrumentation and test oracles to identify and exploit weaknesses in the ICC interface. GAPS differs from LetterBomb in that it performs static analysis without relying on symbolic execution, which is known to be computationally expensive and often impractical for large, real-world apps. Instead, GAPS uses a lightweight static approach to reconstruct paths to a target method and then translates them into high-level instructions to guide UI exploration. GoalExplorer [24] is a hybrid system for automated, goal-driven exploration of Android applications. Its core idea is to first statically model the app’s UI screens and the transitions between them by combining results from modified versions of FlowDroid [6] and BackStage [23], creating an STG. This STG is then used to guide dynamic exploration, allowing the tool to navigate to a specific target of interest, such as an Android activity, an API call, or a program statement. In subsection 4.2, we compared GoalExplorer against GAPS, and it only achieved 9.69% of the target methods on average across three distinct runs.

4 Motivation

To better understand the limitations of existing tools and evaluate the effectiveness of our approach, we structure our study around four research questions:

• RQ1: How effective are GUI testers at triggering the execution of target methods? • RQ2: How effective is static analysis in reconstructing a path towards a method? • RQ3: How does GAPS perform compared to state-of-the-art approaches? • RQ4: Can GAPS be applied to real-world apps?

4.1 Datasets & Setup For the first three research questions (RQ1–RQ3), we used 56 applications from the AndroTest benchmark, for which we collected the apps’ latest version. These apps were instrumented using AndroLogs [41] to measure method reachability by logging every time a method was executed. For each app, we randomly selected a consistent set of 50 target methods to be reached during testing, out of which only 34.39% are located inside an Activity.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 7]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps7

For the final research question (RQ4), we selected the top 50 most downloaded apps from the Google Play Store. Static analysis experiments are performed on a CloudLab [16] Ubuntu 22.04 machine with 64 GB of RAM, while dynamic ones are performed on an x86-64 emulator running Android 13 and Pixel 2 with Android 11 when an ARM architecture is required.

4.2 RQ1: GUI testers’ effectiveness for dynamically executing target methods To evaluate the effectiveness of GUI testers in dynamically executing targeted methods within Android applications, we selected APE, recognized as one of the best-performing tools in recent studies [1, 48, 49], and Guardian, an LLM-based UI exploration tool that has outperformed other task-guided approaches [36]. We also compared against GoalExplorer [24], a hybrid analysis tool that statically builds an STG to guide the Stoat [46] stochastic GUI testing. The experiment was conducted using the AndroTest benchmark. Each app was executed for five minutes across three independent runs. We chose a 5-minute timeout for all competing tools, including GAPS, to ensure an efficient dynamic analysis. Previous works [38, 40] chose the same threshold. During execution, logs were collected to verify the dynamic reachability of the target methods. To execute Guardian, we tasked the LLM model to “interact with the application to maximize exploration”. Considering the set of 50 target methods for each app, over three runs, GoalExplorer executed an average of 9.69% methods, APE 12.82%, and Guardian 17.12%. These results demonstrate the differences in usability among the three techniques: APE can rapidly generate GUI events, but struggles to consistently build app states that facilitate the discovery of more hidden parts of the app code. GoalExplorer uses the STG to guide Stoat by flagging activities when a target API is invoked. However, it faces limitations when the target methods reside in third-party libraries or when control-flow conditions are involved, as these often require more complex interactions beyond merely reaching the target activity. Finally, Guardian leverages the LLM’s decision-making capabilities to systematically interact with UI elements in a goal-oriented manner, enabling it to uncover more comprehensive execution paths. Despite this, its average capability to execute target methods remains low, highlighting that semantic planning alone is insufficient without deeper control-flow awareness.

RQ1: GUI testers effectiveness for dynamically executing target methods

Our evaluation highlights the limitations of dynamic interaction tools in executing target methods. Both APE and Guardian show low success rates, with GoalExplorer reaching only 9.69%, APE 12.82%, and Guardian 17.12% of the predefined target methods across three runs. These findings highlight the need for a hybrid strategy that integrates dynamic execution with path-sensitive static guidance.


## 4.3 RQ2: Path reconstruction through static analysis

We evaluated the effectiveness of static analysis tools in identifying paths to target methods using FlowDroid [6] and DroidReach [8]. FlowDroid is a well-established static analyzer that is actively maintained and was recently recognized as the best-performing tool for call graph generation [39]. DroidReach, on the other hand, is the only available tool that reconstructs paths by leveraging call graphs generated via AndroGuard [4], applying graph-search algorithms to assess method reachability. In our setup, we improved DroidReach by restricting entry points to only exported components, whereas the original configuration considers all manifest-declared components as potential entry points. We note that DroidReach also supports FlowDroid-generated call graphs,

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 8]

8 Samuele Doria and Eleonora Losiouk

but relies on an outdated version; thus, we excluded that option and ran the tools independently for comparison. We used FlowDroid in its Class Hierarchy Analysis (CHA) configuration, following a recent comparison study [39], which demonstrated that this setting yields superior results compared to other strategies and tools. We also intended to include GoalExplorer in our static analysis comparison. However, GoalExplorer’s output is limited to the STG, which flags target activities but does not report the number of target APIs that were actually found. In addition, the tool currently suffers from broken Maven dependencies, which prevented us from customizing it to produce the statistics required for a fair comparison. As a result, we had to rely on the prebuilt executable released in 2024, which restricted our ability to adapt or extend the tool for our evaluation. Experiments were conducted using the AndroTest benchmark. For each application, 50 randomly selected target methods were used. After execution, we examined the resulting call graphs and computed whether the target methods were included in the static paths. Our results show that both tools face limitations. FlowDroid was able to generate paths towards only 58.81% of the target methods, while DroidReach performed worse, i.e., just 9.48%. In terms of performance, FlowDroid had an average analysis time of 35.06 seconds, compared to 23.46 seconds for DroidReach. Importantly, neither tool handles conditional logic along paths, meaning that reachability is assessed without validating whether the conditions required to execute those paths can actually be satisfied. Furthermore, the entry points used by both tools are either artificial or overly broad. More specifically, FlowDroid constructs a synthetic dummyMain method to simulate execution, but it provides no instructions for how to drive it or interpret paths from it. DroidReach, via AndroGuard, restricts itself to exported components declared in the manifest. Since Android applications can have programmatically defined entry points, this simplification may lead to missing relevant execution paths entirely.

RQ2: Path reconstruction through static analysis

Static analysis tools fail to build paths towards a substantial portion of the target methods: FlowDroid’s generated paths reach only 58.81% of the methods, while DroidReach only reaches the 9.48%. These findings demonstrate that current call graph generation tools are ineffective for target-method reachability, underscoring the need for more focused and goal-driven approaches.

5 Design In this section, we provide an illustrative example that will be used to explain how GAPS works. Specifically, we first describe an illustrative example to describe how GAPS’ static analysis preprocessing works and how its output guides the automatic interaction.

5.1 Illustrative Example Here, we provide an example that will help describe each GAPS component. Furthermore, even with a simple example, it will be possible to immediately grasp the complexity of generating guidance for automatic interaction through static analysis. In our example, we aim to create a path to reach the target_method in ActivityA from one of the app’s entry points, such as the MainActivity with its lifecycle. In Listing 1, the MainActivity triggers the display of ActivityA (6 - 9) when the corresponding button is clicked (6). The button click triggers the creation of an Intent message (7) in the callback and dispatches it through the startActivity API (8).

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 9]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps9

Furthermore, a BroadcastReceiver component is registered (5) and can be contacted by sending an Intent message by specifying the com.example.SET_ACCESS action.

1 class MainActivity extends AppCompatActivity {

2 Button buttonMain = findViewById(button_main);

3

4 public void onStart () {

5 registerReceiver(new AccessReceiver (), new IntentFilter(``com.example. SET_ACCESS ''));

6 buttonMain.setOnClickListener ((view) -> {

7 Intent myIntent = new Intent(MainActivity.this , ActivityA.class);

8 startActivity(myIntent);

9 });

10 }

11 }


![Listing 1](articles/a44/images/a44-005.png)

Listing 1. The MainActivity starts ActivityA and registers AccessReceiver.

In Listing 2, ActivityA invokes the target method (8) when a button is tapped (6), provided a conditional check in the onClick callback (7), involving the access variable, evaluates to true.

1 class ActivityA extends AppCompatActivity {

2 Button buttonA = findViewById(button_a);

3 public static boolean access = false;

4

5 public void onStart () {

6 buttonA.setOnClickListener ((view) -> {

7 if(access == true){

8 target_method ();

9 }

10 });

11 }

12 }


![Listing 2](articles/a44/images/a44-006.png)

Listing 2. ActivityA contains the invocation to target_method.

Finally, in Listing 3, the AccessReceiver class directly controls the invocation of the target method. Upon being contacted, it sets the access variable to true (3), thus affecting the required conditional statement.

1 class AccessReceiver extends BroadcastReceiver {

2 public void onReceive(Context context , Intent intent) {

3 ActivityA.access = true;

4 }

5 }


![Listing 3](articles/a44/images/a44-007.png)

Listing 3. AccessReceiver sets the access variable to true.

5.2 Overview The static phase in GAPS is designed to identify and reconstruct feasible execution paths that lead from application entry points to a specified target method, while also extracting contextual information necessary to guide subsequent dynamic interaction. This component operates with the goal of avoiding full call graph construction by focusing only on paths relevant to the target. To describe how GAPS statically analyzes applications, we use the illustrative example described

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 10]

10 Samuele Doria and Eleonora Losiouk

in subsection 5.1. The objective is to synthesize one or more execution plans that guide the app toward invoking target_method in ActivityA. The first step is entry point resolution. GAPS identifies all externally invocable components by inspecting the application manifest and component declarations in an effort to map the app’s ICC. In this case, it recognizes both the MainActivity and the AccessReceiver component, the latter being contacted from outside the app via the broadcast action com.example.SET_ACCESS. The data-flow analysis behind this procedure is described in subsection 5.3. Next, GAPS builds feasible paths between entry points and the target method using a lightweight, context-sensitive analysis. For each path, it performs backward slicing from the target method and tracks relevant control-flow transitions. More specifically, a partial call graph is built by concatenating method invocations, involving both explicit and implicit invocations. More details are provided in subsection 5.4. In this example, it reconstructs the sequence from target_method(), which is nested within a conditional branch and triggered by the click of the buttonA graphical element. Going further, ActivityA.onStart is only executed through the startActivity(Intent), further nested in the buttonMain click in MainActivity.onStart. When a conditional statement is encountered, as in line 7 of Listing 2, where access must be true, GAPS analyzes what influences its satisfiability. By performing data-flow analysis through a combination of constant propagation and points-to-analysis, it discovers that the static field ActivityA.access is set to true inside the onReceive method of AccessReceiver. Crucially, this receiver is registered in MainActivity.onStart, and it can be invoked externally by sending a broadcast intent. This process is further described in subsection 5.5. To ensure that the conditional check in ActivityA evaluates to true at runtime, GAPS includes a trigger for contacting the AccessReceiver as part of the execution plan. Furthermore, GUI analysis detects that both buttonMain and buttonA are connected to relevant method calls via click listeners, and therefore must be interacted with during execution. GAPS performs data-flow analysis to retrieve the identifiers of GUI widgets. Specifically, it analyzes how the widget objects are initialized in the code, tracing their definitions to locate calls to findViewById. In our example, buttonMain and buttonA are both assigned through such calls, and the argument to each function (i.e., button_main and button_a) is recorded as the identifier of the corresponding UI element. Design choices around this process are explained in subsection 5.6. Finally, GAPS synthesizes a high-level instruction sequence to guide the dynamic phase. This plan includes: (i) sending a broadcast Intent with action com.example.SET_ACCESS to invoke AccessReceiver, (ii) clicking GUI element with ID button_main in MainActivity to launch ActivityA, and (iii) clicking GUI element with ID button_a in ActivityA to reach target_method. The plan also tracks that the condition access == true must hold when the final interaction occurs.

5.3 Mapping Inter-Component Communication GAPS employs a strategy to map ICC based on the understanding that sending an Intent object implies passing it as an argument to a specific Android API call. The primary objective is to extract information regarding both the sender and receiver of the message exchanged through ICC. This way, exported components can be used as app entry points during dynamic interaction, either explicitly (via a fully qualified class name) or implicitly (through an action field). As shown in Algorithm 1, the initial step undertaken by GAPS involves the static retrieval of all ICC information attributed to the components. Initially, the input components are inspected to determine whether they are exported or associated with intent filters (2-9), allowing GAPS to identify valid application entry points beyond the main activity. Next, the system analyzes dynamically registered BroadcastReceivers (10), such as

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 11]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 11

Algorithm 1: ICC Mapping

Input: components: Declared components from the manifest and code Output: icc: Mapping of components to intent actions, class names, and paths

1 icc ←empty dictionary

2 foreach 𝑐𝑜𝑚𝑝∈𝑐𝑜𝑚𝑝𝑜𝑛𝑒𝑛𝑡𝑠do

3 if 𝑖𝑠_𝑒𝑥𝑝𝑜𝑟𝑡𝑒𝑑(𝑐𝑜𝑚𝑝) then

4 icc[comp] ←comp.name

5 end

6 if ℎ𝑎𝑠_𝑖𝑛𝑡𝑒𝑛𝑡_𝑓𝑖𝑙𝑡𝑒𝑟(𝑐𝑜𝑚𝑝) then

7 icc[comp] ←comp.intent_actions

8 end

9 end

10 dynamic_receivers ←find_dynamic_receivers()

11 foreach 𝑟𝑒𝑐𝑣∈𝑑𝑦𝑛𝑎𝑚𝑖𝑐_𝑟𝑒𝑐𝑒𝑖𝑣𝑒𝑟𝑠do

12 reg_paths ←get_registration_paths(recv)

13 info ←data_flow_analyze(recv, reg_paths)

14 if 𝑖𝑛𝑓𝑜contains action then

15 icc[recv.class] ←info.action

16 end

17 end

18 icc_paths ←find_icc_related_paths()

19 foreach 𝑝𝑎𝑡ℎ∈𝑖𝑐𝑐_𝑝𝑎𝑡ℎ𝑠do

20 intent ←analyze_intent(path)

21 target ←data_flow_resolve(intent)

22 if 𝑡𝑎𝑟𝑔𝑒𝑡is not null then

23 icc[target] ←path

24 end

25 end

26 return 𝑖𝑐𝑐

the one defined in Listing 3, which can be programmatically created and thus require data-flow analysis to be mapped. The function find_dynamic_receivers (10-12) first locates code sections that register these components, and then applies data-flow analysis (13) to extract the relevant metadata–specifically, the class names and associated IntentFilter objects. An IntentFilter defines invocation parameters such as the action, which is critical for triggering the corresponding receiver (15). This information is used to populate the icc dictionary, which maps destination components to their respective action values or fully qualified class name. To comprehensively model all dynamically reachable components, GAPS proceeds to analyze paths involving intercomponent communication (19-25). This involves inspecting the construction of Intent objects (20) and applying data-flow analysis to resolve their targets (21). These resolved paths are incorporated into the same icc data structure (23), enabling GAPS to link ICC operations to execution flows. In the illustrative example, the MainActivity uses the registerReceiver method to instantiate a broadcast receiver that will accept an intent with the “com.example.SET_ACCESS” action, as defined by the corresponding IntentFilter. Additionally, the startActivity API allows starting the ActivityA.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 12]

12 Samuele Doria and Eleonora Losiouk


## 5.4 Backward Generation of the Call Graph

GAPS adopts a goal-directed, demand-driven approach to call graph construction that diverges from traditional whole-program analyses, such as those used by Flowdroid. Instead of building a complete call graph upfront, GAPS performs a targeted, backward traversal starting from a specified method of interest. This traversal is both inter-procedural and context-sensitive, collecting only those method calls that lie along feasible paths leading to the target. The resulting structure is a partial call graph slice that is sufficient for reachability purposes but avoids the scalability bottlenecks of global analyses. GAPS also incorporates data-flow analysis to capture branch conditions and control dependencies, which are essential for reconstructing realistic execution paths, as well as actionable entry points and GUI event identifiers. The pseudocode for the partial call graph generation can be consulted in Algorithm 2. The process begins with the target method and iteratively traverses backward through its potential callers. This is implemented using a queue of nodes to process (2 and 3), where the current node being processed is removed from a queue (6) and all its statically discoverable callers are identified via find_new_nodes (10). These new nodes are added to the call graph and appended to the queue (11). When an entry point is encountered, it serves to terminate the backward traversal, and no further predecessor nodes are added. Then, nodes that are processed are added to the seen_nodes set (12), to avoid reprocessing and ensure termination (7). This backward expansion continues until no new nodes are found. At that point, the constructed call graph contains a slice of the original application call graph that is specifically focused on reaching the target. Once the partial call graph is complete, GAPS invokes a depth-first traversal (dfs_visit) (14) to extract all feasible paths from known application entry points to the target method. These paths are further enriched by resolving conditional branches (16 and 17) and detecting associated GUI elements (18), which are necessary to trigger the GUI events.


## 5.5 Linking paths that satisfy conditional statements

During path reconstruction, as mentioned in subsection 5.4, it is possible to analyze the conditional statements and retrieve paths that satisfy them. Currently, GAPS supports conditional statements that involve: (i) variables, primitive types (e.g., int, String, float), (ii) objects, which can be compared against null, (iii) methods by considering their return values. GAPS combines point-to-analysis and constant-propagation to retrieve the parties concerned and the constant values they can assume. More specifically, points-to analysis is a static program analysis technique used to determine the set of memory locations (objects or variables) that a pointer or reference variable may refer to, while constant propagation is a compiler optimization technique that aims to replace variables with their constant values whenever possible. Algorithm 3 illustrates how they are used to retrieve paths that satisfy conditional statements. Initially, the conditional statement and its containing path are supplied in input. The algorithm begins by extracting the left and right operands (lhs and rhs, respectively) from the conditional expression (1). For each operand, it performs points-to analysis to trace where the variable or reference may have originated in the program (2 and 3). These origin points are then used for constant propagation, which computes all possible constant values the operands may hold, along with the paths where these values are assigned (4 and 5). Once the constant values and their corresponding assignment paths are obtained, the algorithm performs a pairwise comparison of all value combinations (7-13). For each combination, it merges the two associated assignment paths with the current path context and verifies whether the condition could evaluate to true (9). If the condition is satisfiable under that value pair, the merged path is added to the output list of

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 13]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 13


![Algorithm 2](articles/a44/images/a44-002.png)

Algorithm 2: Partial call graph generation

Input: target_method: Target method Output: result_paths: Set of paths inter-procedurally reconstructed

1 result_paths ←set()

2 nodes_queue ←queue()

3 nodes_queue.add(target_method)

4 seen_nodes ←set()

5 cg ←graph()

6 foreach 𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒∈𝑛𝑜𝑑𝑒𝑠_𝑞𝑢𝑒𝑢𝑒do

7 if 𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒∈𝑠𝑒𝑒𝑛_𝑛𝑜𝑑𝑒𝑠then

8 continue

9 end

10 new_nodes ←find_new_nodes(𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒)

11 current_node ←add_new_nodes(𝑛𝑒𝑤_𝑛𝑜𝑑𝑒𝑠, 𝑐𝑔, 𝑛𝑜𝑑𝑒𝑠_𝑞𝑢𝑒𝑢𝑒)

12 seen_nodes.add(𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒)

13 end

14 result_paths ←dfs_visit(𝑐𝑔, 𝑡𝑎𝑟𝑔𝑒𝑡_𝑚𝑒𝑡ℎ𝑜𝑑)

15 foreach 𝑝𝑎𝑡ℎ∈𝑟𝑒𝑠𝑢𝑙𝑡_𝑝𝑎𝑡ℎ𝑠do

16 conditional_paths ←find_conditional_paths(𝑝𝑎𝑡ℎ)

17 path ←merge_paths(𝑝𝑎𝑡ℎ, 𝑐𝑜𝑛𝑑𝑖𝑡𝑖𝑜𝑛𝑎𝑙_𝑝𝑎𝑡ℎ𝑠)

18 path ←find_GUI_elements(𝑝𝑎𝑡ℎ)

19 end

20 return 𝑟𝑒𝑠𝑢𝑙𝑡_𝑝𝑎𝑡ℎ𝑠

feasible, conditionally valid paths (10-11). The resulting branch_paths captures all statically inferred control-flow paths that satisfy the given conditional statement. The illustrative example contains a conditional statement involving the access variable, which will be analyzed to identify the paths that set its value to true. This happens by contacting the AccessReceiver component. A separate path will be reconstructed and prepended to the main one to reproduce this.

5.6 GUI Event Retrieval To support guided dynamic execution, GAPS must identify the specific GUI elements responsible for triggering event handlers within the app. This enables the generation of interaction plans that accurately simulate user actions. The retrieval of these GUI elements is performed statically and relies on a layered application of points-to analysis. Algorithm 4 illustrates the procedure. The process begins by detecting GUI event handlers, such as those associated with callbacks like onClick() or onItemSelected(), that happen in a recognized activity. GAPS scans the paths for listener registrations, including explicit calls to methods like setOnClickListener(). Once a handler is found, points-to analysis is used to resolve the Android object instance linked to the callback (2), such as a Button, MenuItem, or other view element. After identifying the GUI object, the paths in which it is involved are retrieved (3), and an iterative round of points-to analysis is used to trace its instantiation back to common methods, such as findViewById(). From this trace, GAPS extracts the associated resource identifier (e.g., button_main) by analyzing the arguments passed to the call (5). The final outcome of this analysis is a list mapping the activity and the view

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 14]

14 Samuele Doria and Eleonora Losiouk


![Algorithm 3](articles/a44/images/a44-003.png)

Algorithm 3: Conditional Statement Resolution

Input: cond: The conditional statement to analyze path: The execution path containing the conditional statement Output: branch_paths: List of paths annotated with the conditional outcome

1 lhs, rhs ←extract_operands(cond)

2 lhs_points ←points_to_analysis(lhs, path)

3 rhs_points ←points_to_analysis(rhs, path)

4 lhs_vals, lhs_paths ←constant_propagation(lhs_points)

5 rhs_vals, rhs_paths ←constant_propagation(rhs_points)

6 branch_paths ←empty list

7 foreach 𝑣𝑎𝑙_𝑙, 𝑝_𝑙∈(𝑙ℎ𝑠_𝑣𝑎𝑙𝑠,𝑙ℎ𝑠_𝑝𝑎𝑡ℎ𝑠) do

8 foreach 𝑣𝑎𝑙_𝑟, 𝑝_𝑟∈(𝑟ℎ𝑠_𝑣𝑎𝑙𝑠,𝑟ℎ𝑠_𝑝𝑎𝑡ℎ𝑠) do

9 if 𝑣𝑒𝑟𝑖𝑓𝑦_𝑐𝑜𝑛𝑑𝑖𝑡𝑖𝑜𝑛(𝑣𝑎𝑙_𝑙, 𝑣𝑎𝑙_𝑟,𝑐𝑜𝑛𝑑) then

10 merged_path ←merge_paths(p_l, p_r, path)

11 branch_paths.add(merged_path)

12 end

13 end

14 end

15 return 𝑏𝑟𝑎𝑛𝑐ℎ_𝑝𝑎𝑡ℎ𝑠

identifier, representing a GUI event. These events are later embedded into high-level interaction instructions, allowing the dynamic executor to match statically derived GUI elements with actual runtime views.


![Algorithm 4](articles/a44/images/a44-004.png)

Algorithm 4: GUI Event Resolution

Input: handler: GUI event handler method activity: Activity where GUI event occurs path: Execution path containing the event registration Output: gui_bindings: Mapping from activity to resource ID

1 gui_bindings ←empty list

2 gui_obj ←points_to_analysis(handler, path)

3 gui_obj_paths ←find_paths(gui_obj)

4 foreach 𝑝𝑎𝑡ℎ∈𝑔𝑢𝑖_𝑜𝑏𝑗_𝑝𝑎𝑡ℎ𝑠do

5 gui_id ←points_to_analysis(path)

6 gui_bindings.append(activity, gui_id)

7 end

8 return 𝑔𝑢𝑖_𝑏𝑖𝑛𝑑𝑖𝑛𝑔𝑠

In the illustrative example, this process allows for the retrieval of the required interactions along the paths. More specifically, the GUI event related to ID button_main in MainActivity to launch ActivityA, and the one in ActivityA related to ID button_a.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 15]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 15

6 Implementation

In this section, we provide more details about GAPS’ implementation, including call graph generation and path reconstruction, retrieval of Graphical Elements’ IDs, and the automatic interaction module.


## 6.1 Call Graph Generation and Path Reconstruction

At its core, GAPS uses the Androguard [2] Python library to load and analyze the APK or DEX files in input through the AnalyzeAPK and AnalyzeDex [3] built-in functions. Then, GAPS analyzes the MethodAnalysis construct for each method to access its basic blocks. Every basic block obtained is represented by a sequence of smali instructions, an intermediate representation of the app bytecode. Internally, GAPS uses the networkx [33] Python library to create and model the graph. Subsequently, we use the all_shortest_paths [32] method from the networkx library to retrieve the paths connecting the source nodes and the entry points. Since solving implicit flows is still considered an open research problem [39] that falls out of the scope of this paper, we have added callback mappings provided by popular works in Android static analyzers, such as EdgeMiner [10] and Soot [43] through its virtual edges [44]. In this way, we can find the corresponding constructor or method initializer and partially solve implicit flows. Data-flow analysis is performed following the smali code representation, which provides a rigorous register-based syntax that we have modeled to adapt the points-to analysis and constant propagation. For example, to track the transition to a new activity, when an Intent is constructed, the last argument passed to the constructor corresponds to the destination activity, which matches the last register in smali syntax. This data-flow-aware analysis is also essential for linking paths that satisfy conditional statements. Moreover, through constant propagation, a conditional statement involving primitive-type variables, objects, or method return values is translated to compare constant values to test its satisfiability.


## 6.2 Static Output and Dynamic Guidance

GAPS uses Apktool [5] to decompile apps and retrieve GUI resource IDs during static analysis. To convert them from the smali numerical representation, GAPS consults a file generated by Apktool called public.xml, where they can be converted into a literal one. GAPS can generate high-level instructions in JSON files, consisting of actionable entry points and sequences of graphical element IDs to interact with, along with the Activity name where they reside. Additionally, a call sequence is also included. These results can be used in two ways. First, they can serve as the standalone output of the static analysis phase: for each target method, GAPS lists all the paths found during analysis, together with their reconstructed call sequence and the corresponding high-level interaction plan. Second, they can directly guide dynamic analysis. In this case, each plan begins with instructions that can be executed through adb to send an Intent and trigger the correct entry point discovered during the static analysis. The plan then continues with a sequence of UI element IDs and the Activity in which they appear, specifying the concrete actions to perform on the app interface in order to reach the target method. When conditional statements are resolved during the static phase, the relative call sequences and their associated high-level instructions are prepended to the plan, ensuring that the conditions are satisfied before continuing with the UI interactions.


## 6.3 Automatic Interaction

The high-level instructions generated through the static analysis allow for dynamic traversal of the paths by (i) using one of the app’s entry points and (ii) graphically interacting with the GUI. More specifically, the GAPS dynamic module relies on the AndroidViewClient [13] Python library to find the graphical elements through the findViewById [14] and touch [15] APIs, given their literal

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 16]

16 Samuele Doria and Eleonora Losiouk

identifiers, and subsequently interact with them. Additionally, Frida [18], a dynamic instrumentation framework, can be used to apply a hook on the target method and get a confirmation when it is executed. The previous approach comes with some limitations for apps that display unpredictable elements in an overlay on the screen. For example, many apps can display dynamically rendered content or require the input of textual information. To address the unpredictability of some apps’ UI components, we integrated Guardian [36] in the GAPS’ automatic interaction module: when GAPS cannot locate an activity or widget on the screen, Guardian guides the interaction with the app until both the widget and the activity appear, enabling GAPS to resume its automatic interaction under path guidance. This choice is motivated by the comparison in subsection 4.2, where Guardian outperformed APE and GoalExplorer, thanks to its LLM capabilities, which enable goal-driven interaction planning and more effective UI navigation, including the generation of textual input. For instance, applications that require semantic planning, such as Yahtzee, where the number of rounds and players must be specified in the very first activity, are better suited for exploration through LLM-based UI interaction tools like Guardian. We include Guardian as an optional component, which can be disabled or replaced with more advanced tools as they become available in the future. Furthermore, GAPS uses memorization to save the sequence of GUI events performed by Guardian when it is able to transition between two activities, allowing GAPS to reproduce the steps independently.

7 Results In this section, we present the results of our experimental evaluation of GAPS. In subsection 7.1, we compare GAPS against representative static and dynamic tools using the AndroTest benchmark, evaluating both its static path synthesis and dynamic guided execution capabilities. Finally, in subsection 7.2, we present a case study on 50 real-world apps, by using GAPS to execute possible vulnerable methods identified through SPECK [45], a rule-based static analyzer.


## 7.1 RQ3: Comparison of GAPS with State-of-Art Tools

To evaluate GAPS’ capability to statically generate paths towards target methods and to dynamically execute them, we compare it against two static analyzers (FlowDroid and DroidReach) and three dynamic GUI testers (GoalExplorer, APE, and Guardian). Our evaluation involves both static and dynamic configurations: the static one measures the percentage of methods for which GAPS can generate paths, while the dynamic one measures actual runtime method execution. Table 1 presents a comparative analysis, in terms of target-method reachability and average analysis time, for static and dynamic tools. GAPS significantly outperforms both classes of tools. Its static module is able to generate paths towards 88.24% of methods. Furthermore, GAPS’ static analysis time, on average, is 81.8% and 87.8% faster compared to DroidReach and FlowDroid, respectively. Meanwhile, its dynamic module, guided by the statically precomputed paths, can execute 57.44% of target methods, substantially outperforming both APE and Guardian. On average, Guardian was invoked four times per app, contributing to reaching 9.3% of the methods. Thus, this confirms that GAPS primarily relies on its static analysis module for guidance, with Guardian used only as a fallback.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 17]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 17


![Table 1](articles/a44/images/a44-008.png)

Table 1. Comparison of GAPS with static and dynamic analysis tools. For static tools, the reachability refers to the number of target methods for which a path has been statically generated. For dynamic tools, the reachability refers to the number of target methods executed at runtime.

Tool Reachability (%) Avg. Analysis Time

Static Analysis Tools

DroidReach 9.48% 23.46 seconds FlowDroid 58.81% 35.06 seconds GAPS (static) 88.24% 4.27 seconds

Dynamic Interaction Tools

GoalExplorer 9.69% 00:05:00 (Timeout) APE 12.82% 00:05:00 (Timeout) Guardian 17.12% 00:05:00 (Timeout) GAPS (dynamic) 57.44% 00:03:15

RQ3: Comparison of GAPS with State-of-Art Tools

GAPS outperforms static and dynamic state-of-the-art tools both in terms of analysis time and target-method reachability. Its static phase generates paths towards 88.24% of target methods with an average analysis time of 4.27 seconds, while the dynamic execution triggers 57.44% of the methods.


## 7.2 RQ4: GAPS’ Usage on Real-World Apps

To evaluate GAPS on real-world apps, we launched it over the 50 most downloaded apps from the Google Play Store, collected in August 2025 (the full list of apps and the results can be found in our repository3). It should be noted that, in this case, AndroLogs [41] failed to repackage the real-world apps to add code coverage feedback. Alternatively, we used GAPS’ Frida integration to hook the target methods and log whenever they were executed. GAPS generated paths towards 62.03% of the target methods, with an average analysis time of 278.9 seconds (less than 5 minutes) per app. This performance highlights GAPS ability to scale to large, complex applications while maintaining efficiency. The lower performance compared to the one achieved on the AndroTest benchmark can be attributed to the increased complexity and obfuscation techniques employed in commercial apps, as well as the use of third-party frameworks, which obscure traditional control-flow patterns. During dynamic analysis, GAPS successfully executed 59.86% of the target methods. The performance gap between the static and dynamic modules arises from challenges such as reconstructing a complex app state (e.g., performing an app payment), dynamic UI rendering, and need for specific input data.

3https://github.com/samudoria/GAPS/tree/main/evaluation_data/real_world_apps_results

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 18]

18 Samuele Doria and Eleonora Losiouk

RQ4: GAPS’ Usage on Real-World Apps

GAPS was evaluated on 50 top Google Play Store apps, demonstrating practical utility and scalability in real-world scenarios. The tool generated paths towards 62.03% of the target methods with an average analysis time of 278.9 seconds (less than 5 minutes per app), and dynamically executed 59.86% of them.


## 7.3 Discussion and Limitations

While GAPS demonstrates significant improvements in targeted method reachability, it comes with some limitations. First, its reliance on static bytecode analysis restricts its effectiveness for apps built with frameworks like Flutter or React Native, where the app’s logic resides outside traditional Dalvik code. Furthermore, apps with an obfuscated call graph can lead to path explosion and significantly slow down analysis time, as evidenced by the higher analysis times of real-world apps. Another obstacle to path reconstruction is dead code located in libraries, which can worsen GAPS’ performance. Finally, call graph generation is known to suffer from unsoundness [39], caused by untracked implicit flows. GAPS uses the same callback mappings used by FlowDroid [6] and Soot [43], and also includes those generated by EdgeMiner [10], but might still suffer from unsoundness when an unexpected implicit flow is met. The analysis of the Android Framework to identify implicit edges for static analysis tools is an orthogonal problem that falls outside the scope of this work. Our current approach does not support Jetpack Compose. Unlike XML-based layouts, Jetpack Compose defines UI elements directly in Kotlin code and attaches event handlers through lambdas rather than OnClickListener objects. Furthermore, UI state can change dynamically through recomposition. These differences make data-flow analysis for Jetpack Compose more complex. Extending static analysis to reliably extract GUI elements and events from Jetpack Compose remains an open research problem, and we consider this an important direction for future work. In some cases, we cannot dynamically execute target methods, even though GAPS has built a static path. Complex interactions might be required to fully traverse a path: Hot Death and Yahtzee are games where some of the randomly selected target methods can only be reached upon winning a game. Finally, most apps have paths with intent filters as an entry point, which can have permissions or be owned by the system (e.g., BOOT_COMPLETED), or could require data to be passed along with the Intent. Retrieving the required data parameters and automatically generating Intents is an orthogonal problem to dynamic analysis, which falls outside the scope of this paper. Despite these challenges, GAPS’ hybrid approach strikes a balance between precision and scalability, providing a practical foundation for future enhancements.

8 Conclusions In this paper, we present GAPS, a framework designed for statically reconstructing paths that guide the dynamic analysis until the target method is executed. In our evaluation, we show that GAPS can reconstruct at least one path for 88.24% of the target methods and traverse 57.44% of such paths in apps belonging to the AndroTest benchmark, with an average analysis time of 4.27 seconds. In contrast, state-of-the-art tools achieve significantly lower performance in static path reconstruction and dynamic method reachability: GoalExplorer (9.69%), APE (12.82%), Guardian (17.12%), FlowDroid (58.81%), DroidReach (9.48%), with longer or less targeted analysis phases. On the other hand, the results on the real-world apps dataset report that GAPS can reconstruct paths for 62.03% of the target methods, averaging an analysis time of 278.9 seconds per app, and dynamically executing 59.86% of them.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 19]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 19

Overall, we can conclude that GAPS can bridge the gap between static and dynamic analyses, guiding targeted app exploration and addressing the method reachability problem.

9 Data Availability We release GAPS’ source code, its evaluation data, and setup in open-source 4. Additionally, we have included instructions to reproduce GAPS’ results on the AndroTest benchmark.


## References

[1] Faridah Akinotcho, Lili Wei, and Julia Rubin. 2025. Mobile Application Coverage: The 30% Curse and Ways Forward. In 2025 IEEE/ACM 47th International Conference on Software Engineering (ICSE). IEEE Computer Society, 679–679. [2] Androguard. 2025. Androguard. https://github.com/androguard/androguard. Accessed: 2026-01-21. [3] Androguard. 2025. Androguard - AnalyzeAPK function. https://androguard.readthedocs.io/en/latest/intro/ gettingstarted.html?highlight=AnalyzeAPK#using-androlyze-and-the-python-api. Accessed: 2026-01-21. [4] Androguard. 2025. Call-graph generation with Androguard. https://androguard.readthedocs.io/en/latest/tools/androcg. html. Accessed: 2026-01-21. [5] APKTool. 2025. APKTool. https://apktool.org/. Accessed: 2026-01-21. [6] Steven Arzt, Siegfried Rasthofer, Christian Fritz, Eric Bodden, Alexandre Bartel, Jacques Klein, Yves Le Traon, Damien Octeau, and Patrick McDaniel. 2014. FlowDroid: Precise Context, Flow, Field, Object-Sensitive and Lifecycle-Aware Taint Analysis for Android Apps. AMC SIGPLAN Notices 49, 6 (jun 2014), 259–269. doi:10.1145/2666356.2594299 [7] Vitalii Avdiienko, Konstantin Kuznetsov, Alessandra Gorla, Andreas Zeller, Steven Arzt, Siegfried Rasthofer, and Eric Bodden. 2015. Mining Apps for Abnormal Usage of Sensitive Data. 1 (2015), 426–436. doi:10.1109/ICSE.2015.61 [8] Luca Borzacchiello, Emilio Coppa, Davide Maiorca, Andrea Columbu, Camil Demetrescu, and Giorgio Giacinto. 2022. Reach Me if You Can: On Native Vulnerability Reachability in Android Apps. (2022), 701–722. [9] Priyanka Bose, Dipanjan Das, Saastha Vasan, Sebastiano Mariani, Ilya Grishchenko, Andrea Continella, Antonio Bianchi, Christopher Kruegel, and Giovanni Vigna. 2023. Columbus: Android App Testing Through Systematic Callback Exploration. (2023), 1381–1392. doi:10.1109/ICSE48619.2023.00121 [10] Yinzhi Cao, Yanick Fratantonio, Antonio Bianchi, Manuel Egele, Christopher Kruegel, Giovanni Vigna, and Yan Chen. 2015. EdgeMiner: Automatically Detecting Implicit Control Flow Transitions through the Android Framework. (February 2015). [11] Shauvik Roy Choudhary, Alessandra Gorla, and Alessandro Orso. 2015. Automated Test Input Generation for Android: Are We There Yet? (2015), 429–440. doi:10.1109/ASE.2015.89 [12] Zhen Dong, Marcel Böhme, Lucia Cojocaru, and Abhik Roychoudhury. 2020. Time-Travel Testing of Android Apps. (2020), 481–492. doi:10.1145/3377811.3380402 [13] dtmilano. 2025. AndroidViewClient. https://github.com/dtmilano/AndroidViewClient. Accessed: 2026-01-21. [14] dtmilano. 2025. "findViewById" method in the AndroidViewClient library. https://dtmilano.github.io/ AndroidViewClient/index.html#com.dtmilano.android.viewclient.ViewClient.findViewById. Accessed: 2026-01-21. [15] dtmilano. 2025. "touch" method in the AndroidViewClient library. https://dtmilano.github.io/AndroidViewClient/ index.html#com.dtmilano.android.viewclient.View.touch. Accessed: 2026-01-21. [16] Dmitry Duplyakin, Robert Ricci, Aleksander Maricq, Gary Wong, Jonathon Duerig, Eric Eide, Leigh Stoller, Mike Hibler, David Johnson, Kirk Webb, Aditya Akella, Kuangching Wang, Glenn Ricart, Larry Landweber, Chip Elliott, Michael Zink, Emmanuel Cecchet, Snigdhaswin Kar, and Prabodh Mishra. 2019. The Design and Operation of CloudLab. (July 2019), 1–14. https://www.flux.utah.edu/paper/duplyakin-atc19 [17] Eclipse. 2025. MoDisco. https://eclipse.dev/MoDisco/. Accessed: 2026-01-21. [18] Frida. 2025. Frida. https://frida.re/. Accessed: 2026-01-21. [19] Joshua Garcia, Mahmoud Hammad, Negar Ghorbani, and Sam Malek. 2017. Automatic generation of inter-component communication exploits for android applications. In Proceedings of the 2017 11th Joint Meeting on Foundations of Software Engineering. 661–671. [20] Google. 2025. Monkey. https://developer.android.com/studio/test/other-testing-tools/monkey. Accessed: 2026-01-21. [21] Tianxiao Gu, Chengnian Sun, Xiaoxing Ma, Chun Cao, Chang Xu, Yuan Yao, Qirun Zhang, Jian Lu, and Zhendong Su. 2019. Practical GUI Testing of Android Applications Via Model Abstraction and Refinement. (2019), 269–280. doi:10.1109/ICSE.2019.00042 [22] LV Haoyin. 2017. Automatic android application GUI testing—A random walk approach. (2017), 72–76. [23] Konstantin Kuznetsov, Vitalii Avdiienko, Alessandra Gorla, and Andreas Zeller. 2018. Analyzing the user interface of android apps. In Proceedings of the 5th International Conference on Mobile Software Engineering and Systems. 84–87.

4https://github.com/samudoria/GAPS/

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 20]

20 Samuele Doria and Eleonora Losiouk

[24] Duling Lai and Julia Rubin. 2019. Goal-driven exploration for android applications. In 2019 34th IEEE/ACM International Conference on Automated Software Engineering (ASE). IEEE, 115–127. [25] Li Li, Alexandre Bartel, Tegawendé F. Bissyandé, Jacques Klein, Yves Le Traon, Steven Arzt, Siegfried Rasthofer, Eric Bodden, Damien Octeau, and Patrick McDaniel. 2015. IccTA: Detecting Inter-Component Privacy Leaks in Android Apps. 1 (2015), 280–291. doi:10.1109/ICSE.2015.48 [26] Martina Lindorfer, Matthias Neugschwandtner, Lukas Weichselbaum, Yanick Fratantonio, Victor Van Der Veen, and Christian Platzer. 2014. Andrubis–1,000,000 apps later: A view on current Android malware behaviors. (2014), 3–17. [27] Zhe Liu, Chunyang Chen, Junjie Wang, Mengzhuo Chen, Boyu Wu, Xing Che, Dandan Wang, and Qing Wang. 2024. Make LLM a Testing Expert: Bringing Human-like Interaction to Mobile GUI Testing via Functionality-aware Decisions. , Article 100 (2024), 13 pages. doi:10.1145/3597503.3639180 [28] Aravind Machiry, Rohan Tahiliani, and Mayur Naik. 2013. Dynodroid: An Input Generation System for Android Apps. (2013), 224–234. doi:10.1145/2491411.2491450 [29] Riyadh Mahmood, Nariman Mirzaei, and Sam Malek. 2014. Evodroid: Segmented evolutionary testing of android apps. (2014), 599–609. [30] Ke Mao, Mark Harman, and Yue Jia. 2016. Sapienz: Multi-Objective Automated Testing for Android Applications. (2016), 94–105. doi:10.1145/2931037.2931054 [31] Alejandro Martín, Raúl Lara-Cabrera, and David Camacho. 2018. A new tool for static and dynamic Android malware analysis. (2018), 509–516. [32] NetworkX. 2025. "all_shortest_paths" method in networkx documentation. https://networkx.org/documentation/ stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.generic.all_shortest_paths.html. Accessed: 2026-01-21. [33] NetworkX. 2025. networkx. https://networkx.org/. Accessed: 2026-01-21. [34] Minxue Pan, An Huang, Guoxin Wang, Tian Zhang, and Xuandong Li. 2020. Reinforcement learning based curiositydriven testing of android applications. (2020), 153–164. [35] Amogh Pradeep, Álvaro Feal, Julien Gamba, Ashwin Rao, Martina Lindorfer, Narseo Vallina-Rodriguez, and David Choffnes. 2022. Not Your Average App: A Large-scale Privacy Analysis of Android Browsers. (2022). arXiv:2212.03615 [cs.CR] doi:10.56553/popets-2023-0003 [36] Dezhi Ran, Hao Wang, Zihe Song, Mengzhou Wu, Yuan Cao, Ying Zhang, Wei Yang, and Tao Xie. 2024. Guardian: A Runtime Framework for LLM-Based UI Exploration. (2024), 958–970. doi:10.1145/3650212.3680334 [37] Andrea Romdhana, Alessio Merlo, Mariano Ceccato, and Paolo Tonella. 2022. Deep Reinforcement Learning for Black-Box Testing of Android Apps. ACM Transactions on Software Engineering and Methodology 31, 4, Article 65 (jul 2022), 29 pages. doi:10.1145/3502868 [38] Antonio Ruggia, Eleonora Losiouk, Luca Verderame, Mauro Conti, and Alessio Merlo. 2021. Repack me if you can: An anti-repackaging solution based on android virtualization. In Proceedings of the 37th Annual Computer Security Applications Conference. 970–981. [39] Jordan Samhi, René Just, Tegawendé F. Bissyandé, Michael D. Ernst, and Jacques Klein. 2024. Call Graph Soundness in Android Static Analysis. (2024), 945–957. doi:10.1145/3650212.3680333 [40] Jordan Samhi, Marc Miltenberger, Marco Alecci, Steven Arzt, Tegawendé Bissyandé, and Jacques Klein. 2025. Do you have 5 min? Improving Call Graph Analysis with Runtime Information. In Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering. 540–544. [41] Jordan Samhi and Andreas Zeller. 2024. AndroLog: Android Instrumentation and Code Coverage Analysis. (2024), 597–601. [42] Yunpeng Song, Yiheng Bian, Yongtao Tang, Guiyu Ma, and Zhongmin Cai. 2024. VisionTasker: Mobile Task Automation Using Vision Based UI Understanding and LLM Task Planning. , Article 49 (2024), 17 pages. doi:10.1145/3654777.3676386 [43] Soot. 2025. Soot. https://soot-oss.github.io/soot/. Accessed: 2026-01-21. [44] Soot. 2025. Soot virtual edges. https://github.com/soot-oss/soot/blob/cbea60f0d2a8562f37a34906fa9e3ff7363b5f8d/src/ main/resources/virtualedges.xml. Accessed: 2026-01-21. [45] SPRITZ. 2025. SPECK. https://github.com/SPRITZ-Research-Group/SPECK. Accessed: 2026-01-21. [46] Ting Su, Guozhu Meng, Yuting Chen, Ke Wu, Weiming Yang, Yao Yao, Geguang Pu, Yang Liu, and Zhendong Su. 2017. Guided, stochastic model-based GUI testing of Android apps. In Proceedings of the 2017 11th joint meeting on foundations of software engineering. 245–256. [47] Ting Su, Guozhu Meng, Yuting Chen, Ke Wu, Weiming Yang, Yao Yao, Geguang Pu, Yang Liu, and Zhendong Su. 2017. Guided, stochastic model-based GUI testing of Android apps. (2017), 245–256. doi:10.1145/3106237.3106298 [48] Ting Su, Jue Wang, and Zhendong Su. 2021. Benchmarking automated gui testing for android against real-world bugs. (2021), 119–130. [49] Wenyu Wang, Wing Lam, and Tao Xie. 2021. An infrastructure approach to improving effectiveness of Android UI testing tools. (2021), 165–176.

, Vol. 1, No. 1, Article . Publication date: January 2026.


[Source page 21]

Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps 21

[50] Fengguo Wei, Sankardas Roy, Xinming Ou, and Robby. 2018. Amandroid: A Precise and General Inter-Component Data Flow Analysis Framework for Security Vetting of Android Apps. ACM Transactions On Privacy and Security 21, 3, Article 14 (apr 2018), 32 pages. doi:10.1145/3183575 [51] Hao Wen, Yuanchun Li, Guohong Liu, Shanhui Zhao, Tao Yu, Toby Jia-Jun Li, Shiqi Jiang, Yunhao Liu, Yaqin Zhang, and Yunxin Liu. 2024. AutoDroid: LLM-powered Task Automation in Android. (2024), 543–557. doi:10.1145/3636534.3649379 [52] Xia Zeng, Dengfeng Li, Wujie Zheng, Fan Xia, Yuetang Deng, Wing Lam, Wei Yang, and Tao Xie. 2016. Automated Test Input Generation for Android: Are We Really There yet in an Industrial Case? (2016), 987–992. doi:10.1145/2950290. 2983958

, Vol. 1, No. 1, Article . Publication date: January 2026.
