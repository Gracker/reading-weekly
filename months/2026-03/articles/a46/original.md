# ARENA: A tool for measuring and analysing the energy efficiency of Android apps

Hina Anwar University of Tartu Tartu, Estonia hina.anwar@ut.ee

arXiv:2510.01754v1 [cs.SE] 2 Oct 2025

## ABSTRACT

To build energy-efficient apps, there is a need to estimate and analyze their energy consumption in typical usage scenarios. The energy consumption of Android apps could be estimated via software-based and hardware-based approaches. Software-based approaches, while easier to implement, are not as accurate as hardware-based approaches. The process of measuring the energy consumption of an Android app via a hardware-based approach typically involves 1) setting up a measurement environment, 2) executing the app under test on a mobile device, 3) recording current/voltage data via a hardware device to measure energy consumption, and 4) cleaning and aggregating data for analyses, reports, and visualizations. Specialized scripts are written for selected hardware and software components to ensure reliable energy measurements. The energy measurement process is repeated many times and aggregated to remove noise. These steps make the hardware-based energy measurement process time-consuming and not easy to adapt or reproduce. There is a lack of open-source tools available for developers and researchers to take reliable energy measurements via hardware devices. In this paper, we present and demonstrate ARENA, a support tool that enables developers and researchers to connect to a physical measurement device without leaving the comfort of their IDE. Developers could use ARENA during development to compare energy consumption between different apps or versions of the same app. ARENA calculates energy consumption on an Android smartphone by executing a test scenario on the app under development. Further, ARENA helps aggregate, statistically analyze, report, and visualize the data, allowing developers and researchers to dig into the data directly or visually. We implemented ARENA as an IntelliJ and Android Studio plugin. A video demonstrating the usage of ARENA is available at https://youtu.be/hgP5XL9SvRU.

## CCS CONCEPTS

• Software and its engineering →Software maintenance tools.

## KEYWORDS

Energy efficiency, Android apps, Green software, Energy consumption measurement, Plugin, Support tool, ARENA

## 1 INTRODUCTION

Portable devices such as mobile phones are popular. Over 1.9 billion mobile units were sold in 2018, and sales numbers are predicted to grow at a rate of 5% every year [2, 5]. The constant increase in the use of mobile phones results in more energy consumption. Thus, one must consider the environmental impact and CO2 footprint associated with it. Mobile phones are limited by their battery. Therefore, it is important that mobile apps are designed for energy-efficient usage. Based on recent studies, we know that user acceptance of energy-draining apps is low [3, 15, 16]. To make energy-efficient mobile apps, there is a need for tools that assist software practitioners in estimating the energy consumption of an app when it is running on a device.

The energy measurement and analysis process typically involves setting up an energy measurement environment, executing the app under test (AUT) on the mobile device, and recording current/voltage data, usually at the rate of 5KHz and above. Once the energy data is acquired, it needs to be cleaned from noise and aggregated over several samples to account for variations in energy consumption due to background processes in the mobile device. Further, data is visualized or statistically analyzed to discover significant variations in energy consumption. The energy measurements could be captured either via hardware-based approaches (e.g., using devices such as Monsoon power monitor¹) or via software-based approaches (e.g., such as PowerAPI²). As compared to software-based approaches, hardware-based approaches are more accurate in capturing energy measurements but at the same time more cumbersome to implement. Several empirical studies exist [6, 8, 12, 18] in which either one or both of these approaches are used to measure energy consumption of mobile apps. In each of these studies, the authors employ their own methods for measuring energy consumption, and most of the work is done manually or via specialized scripts. Therefore, it is difficult to compare and reproduce their results. Estimating the energy consumption of an Android app is challenging and resource-intensive. To overcome these problems, a systematic and fully/semi-automated process is needed to ensure that the measurements are performed consistently and reliably [10].

Previously, many tools have been developed to estimate energy consumption [7, 11, 13, 14, 19, 20] of apps. However, they target large-scale app store analysis after an app has been published, or they use outdated hardware for physical measurements. Few tools exist that help developers estimate the energy consumption of an app during development. Android Profiler within the Android Studio IDE estimates energy consumption via a software-based approach but does not provide a means to analyze and report the energy consumption between different apps, or different versions of the same app, via a hardware-based approach.

As the process of recording hardware-based energy measurement is lengthy with a steep learning curve. In this paper, we present an open-source tool ARENA (Analyzing eneRgy Efficiency in aNdroid Apps) to support the energy measurement and analysis process and to reduce the risks related to human errors. This tool integrates all the activities necessary to measure, statistically analyze and report (including result interpretations and visualization in the form of graphs) the energy consumption of Android apps.

In the rest of the paper, we describe ARENA’s architecture and explain how ARENA supports the energy measurement and analysis process. Then, we provide implementation details. Finally, we present ARENA in a typical usage scenario and conclude the paper.

1. https://www.monsoon.com/high-voltage-power-monitor

2. https://github.com/powerapi-ng/powerapi-scala

![Figure 1](images/a46-001.png)

Figure 1: An overview of the energy measurement and analysis process that is supported by ARENA

> Editorial transcription of labels and connections. Android application → Path to apk → Data collection. Android phone → Data files → Data collection. Deploy app + script runner → Android phone. Power monitor → Android phone. Power monitor → Measure Energy → Data collection. ARENA: Data collection → Pre-processing → Statistical analysis → Visualization.

## 2 ARENA ARCHITECTURE

In this section, we describe how ARENA supports the energy measurement and analysis process. Typically energy measurement and analysis process consist of four steps: 1) Data collection, 2) Data pre-processing, 3) Statistical Analysis and 4) Visualization. For each of the main steps in this process, there exists a corresponding component in ARENA. Fig. 1 gives an overview of the energy measurement and analysis process that is supported by ARENA.

### 2.1 Component 1: ExperimentRunner

The ARENA component ‘ExperimentRunner’ supports the first step of the energy measurement and analysis process, i.e., ‘Data collection’. During data collection, energy measurements are recorded several times to account for the underlying variations in energy consumption due to background processes in the mobile device. The energy measurements are controlled from the host computer via ‘ExperimentRunner’, which helps ARENA user to control activities required to set up and execute the experiment for data collection. ‘ExperimentRunner’ initializes the callback object to display output in the tool window. It also creates a directory where customized shell scripts will be created.

2.1.1 Experiment Setup. Before using the ARENA tool, the scope of the experiment, measurement environment settings, the AUT, and test scripts are prepared by the ARENA user. R version 3.4.3 or above and Rtools needs to be installed on the host computer. To measure hardware-based energy readings, ARENA is designed to be used with the Monsoon Power Monitor (MPM), a popular physical measurement device that has been used in various studies [4, 9, 17]. Therefore related libraries and Python packages³ need to be installed as per the user manual of MPM. The mobile phone on which the AUT will be executed should have Android 5.0 and above. The mobile phone is connected to the host computer with a USB cable via MPM disabling the USB phone charging once the energy measurement starts. ARENA user should check that the screen brightness is set to a minimum and only essential Android services are running on the phone. ‘ExperimentRunner’ checks if the mobile device is successfully connected to the host computer. Additionally, a script ‘start_power_monitor.py’ is generated, which initializes MPM runtime current limits, and enables the USB channel on MPM hardware. The serial number of MPM hardware can be configured in the ‘start_power_monitor.py’ script in the ARENA source code. ‘ExperimentRunner’ works with only one MPM at a time.

2.1.2 Experiment Execution. ‘ExperimentRunner’ creates customized scripts for experiment execution. These scripts include commands to clear battery statistics, memory statistics, network statistics and adb log files before each iteration of the experiment. We consider an iteration to be the execution of a test case on a mobile device once. Based on the AUT selected by the ARENA user, commands in shell scripts are customized to install and run the app (for baseline readings, these commands are not included). The script ‘start_power_monitor.py’ creates an instance of the sample engine class from the MPM Python library. By default, the current/voltage samples are saved as a Python list that can be retrieved with the getSamples() function. At the end of each iteration, the Python list is converted into a CSV file and saved on the host computer. MPM output files are checked for reliability based on the number of dropped samples. As MPM records samples at a rate of 5KHz, and assuming that AUT runs for more than one second, the ARENA user is given a warning to check current/voltage data if 1000 or more samples are dropped.

Once all scripts are ready, they are pushed to the mobile device along with the script-runner apk. Script-runner is a small app that comes with ARENA to automatically trigger AUT and related shell scripts on the mobile device. This app is a necessary overhead to save manual effort and to ensure that no problems are created during the experiment due to human error. ‘ExperimentRunner’ gives the options to the ARENA user to re-run the same iteration, run the next iteration, uninstall AUT from the mobile device, and clear data for AUT from the mobile device. The selected option is passed as a runtime argument to the script-runner app, which executes the relevant shell script on the mobile device.

After each iteration, data is retrieved from the device to the result folder on the host computer, and files are renamed as per iteration number. e.g. for the first iteration, the adb log file "logcat.txt" is renamed to "Logcat_R1" and so on. During the next iterations, settings are updated in the shell scripts (if needed).

3. https://figshare.com/s/9cdfc9f8b39411698afd

### 2.2 Component 2: CleanupRunner

The ARENA component ‘CleanupRunner’ supports the second step of the energy measurement and analysis process, i.e., ‘Data pre-processing’. ‘Cleanup-Runner’ renders the raw data files in a list in the tool window and performs cleaning/filtering on the selected files. PID (process-ID) and UID (user-ID) are extracted from the adb log files for each iteration of the experiment. The UID is used to extract relevant data from network statistics files. CPU and memory statistic files are filtered by app package name. For cleaning adb logs, UID, PID, and user-specified tags are used. As the format of adb log and statistic files in different Android versions is slightly different, to produce cleaned output files with a consistent format, the API version of the mobile device is used to implement the correct parser on the log and statistic files. Once the adb log and statistic files are cleaned, the timestamps from the cleaned adb log file are used to extract relevant current/voltage data in each iteration. The cleaned current/voltage file is used to calculate energy consumption in joules (J) of AUT in each iteration. An average of baseline energy is subtracted from the calculated energy consumption of AUT (under the assumption that an increase in energy consumption from the baseline is due to the execution of AUT). A data file named ‘data.csv’ is created containing the package name of AUT, energy (J), memory %, CPU %, and network statistics for each iteration. Another file named ‘average_data.csv’ is created with aggregated values for energy (J), memory %, CPU %, and network statistics of all iterations of AUT.

### 2.3 Component 3: AnalysisRunner

The ARENA component ‘AnalysisRunner’ supports the third step of the energy measurement and analysis process, i.e., ‘Statistical Analysis’. ‘AnalysisRunner’ populates the combo boxes for dependent, independent and filter variables in the tool window with column names from the selected CSV data files (the cleaned energy files produced by ‘CleanupRunner’ are used here). ‘AnalysisRunner’ provides detailed help text in the tool window to make it easier for the user to select a statistical analysis based on requirements and data type. Based on the ARENA user selection, the values of variables included in the analysis are updated in the relevant R scripts, which are then executed to produce a report containing the results of the selected statistical analysis and its interpretation.

### 2.4 Component 4: VisualizationRunner

The ARENA component ‘VisualizationRunner’ supports the fourth step of the energy measurement and analysis process, i.e., ‘Visualization’. ‘VisualizationRunner’ populates the combo boxes for dependent, independent, and filter variables in the tool window with column names from the selected CSV file. The type of the graph selected and the dependent, independent, and filter variables control how the data in the graph is displayed. ‘VisualizationRunner’ allows various graph configurations for each graph type in terms of label font, legend colours, graph title, graph size, sequence of labels on the x-axis, etc.

## 3 ARENA IMPLEMENTATION

ARENA is built for integration with IntelliJ IDEA and Android Studio IDE as a plugin. Functionalities of the plugin are implemented on widgets of the tool window (from here onwards referred to as ARENA interface). The plugin is implemented in Java. Each component in ARENA’s architecture corresponds to a tab on the ARENA interface. Based on the scope and requirements of the experiment, the ARENA user can set certain parameters on each tab to get the results. It is ideal to use the tabs in the ARENA interface iteratively as they are interrelated. However, if ARENA users want to reuse data of a particular process step or skip a process step, that is also permitted.

The first tab in the ARENA interface is ‘Data collection’, which corresponds to the ARENA component ‘ExperimentRunner’. Within this tab, ARENA users can perform two sets of activities, 1) configure experiment setup by selecting energy measurement mode, data collection phase and corresponding data files, and 2) control the experiment execution by configuring the experiment parameters such as number of iterations (a single iteration is the execution of test apk once, the choice of this value depends on the requirement of the experiment, however for the sake of sampling distribution a value between 10-30 is considered good), path to app apk, path to test apk, data path on mobile device, test class, test runner, re-run configuration (i.e., re-install app or clear data), results folder etc. The main output of this tab is the raw current/voltage data from MPM and corresponding adb logs and statistics from the mobile device.

The second tab in the ARENA interface is ‘Pre-processing’, which corresponds to the ARENA component ‘CleanupRunner’. The main outputs of this tab are the 1) filtered current/voltage data, adb logs and statistics⁴, and 2) calculated and aggregated energy and statistics data⁵.

The third tab in the ARENA interface is ‘Analysis’, which corresponds to the ARENA component ‘AnalysisRunner’. The main output of this tab is a report(s) in .docx format with the results of statistical analysis about the energy consumption of AUT (along with its interpretations).

The fourth tab in the ARENA interface is ‘Visualization’, which corresponds to the ARENA component ‘VisualizationRunner’. The main output of this tab is the graph of the selected type.

In all the tabs, hovering the mouse pointer on a widget of the interface shows a tool-tip with help text. Progress and error messages are shown either in the tool window terminal or via error labels.

## 4 ARENA IN PRACTICE

This section ties together all components described above and provide example usage. ARENA can be installed as an IntelliJ or Android Studio plugin using the package we provide on our bitbucket repository⁶. After installation, when a user opens a new or existing project, they can see the ARENA tab on the right side of the IDE.

### 4.1 Typical Usage Scenario

A typical usage scenario of ARENA begins with the source code of the AUT. The developer writes automated Android user interface tests for AUT using tools such as Espresso⁷. Next, the developer wants to assess AUT’s energy consumption to compare with the previous version of the same app or against a competitor app. The ARENA interface facilitates the developer to measure, aggregate, analyse, and visualize the energy consumption of AUT. Using the ‘Data collection’ tab, the energy data collection process is initiated. The corresponding adb logs and additional statistics (if selected), such as CPU, memory, network statistics, and trace files, are recorded and extracted from the mobile device. The energy data from MPM is automatically saved as a CSV file on the host computer. Using the ‘pre-processing’ tab, the raw energy data is cleaned and aggregated by matching it against the start and end timestamps found in the adb log files. Using the ‘Analysis’ tab, various statistical analyses (such as Summary statistics, Kruskal-Wallis, Spearman Correlation, ANOVA, etc.) could be performed on the data. After the analysis is complete, a detailed report of the analysis and the interpretation of the results is generated (in .docx format). Using the ‘Visualization’ tab, the data could be visualized by creating various graphs (such as scatter plot, box plot). In Fig. 2, we show the detailed workflow with included sub-steps supported by the ARENA tool. For the upper part of the workflow (labelled ‘Data collection’), Fig. 3 shows the corresponding ARENA interface⁸ in IntelliJ IDE.

4. Details of columns in filtered data file https://figshare.com/s/50c5732300315023b197

5. Details of columns in aggregated data file https://figshare.com/s/cbc2fd529b413e4dcbf1

6. https://bitbucket.org/hinaanwar2003/arena/src/master/ The plugin is packaged as a
zip file EnergyPlugin-1.0-SNAPSHOT.zip

7. https://developer.android.com/training/testing/espresso

8. See the detailed tool tutorial: https://figshare.com/s/4c4ec26fc0ec91fbad41

![Figure 2](images/a46-002.png)

Figure 2: Detailed workflow supported by ARENA tool

> Editorial transcription of labels and connections. Data Collection — select energy measurement mode → select stage of data collection → Choose data types (ADB Logs, CPU, Memory, network, and Battery Statistics, Trace Files) → Configure experiment parameters (# of runs, start, end, delay time, apk, test apk, re-run criteria, test class) → Start data collection → Application under test is executed → Stop data collection & pull data from device → Data saved on host computer. Clear app data/ re-install app → Next iteration → Start data collection.
>
> Pre-Processing — Load raw data → Enter package name, api version, start tag (optional), end tag (optional), stop time, analysis version, result folder → Save cleaned energy, memory, CPU, network data/statistics → Calculate and save Avg energy consumption and average of other statistics such as memory, CPU, network.
>
> Analysis — Choose data file → Select type of statistical analysis (Summary statistics, Kruskal-Wallis, Spearman Correlation, Pearson Correlation, ANOVA Test, Shapiro Test, and Pairwise t-test) → Enter dependent, independent, filter variable/column names (from drop down menu) → Generate report (.docx) containing analysis results and interpretations.
>
> Visualization — Choose data file → Choose graph type (box plot, dot plot, scatter plot, line plot, violin plot, bar plot, pie chart, and Bubble plot) → Choose property and filters for axes → Enter axes labels, graph caption and title → Enter graph size (width, height) → choose graph colors (optional) → Generate graph (png/.jpeg etc).

![Figure 3](images/a46-003.png)

Figure 3: ARENA interface

> Editorial transcription of labels and connections. ARENA / Data collection / Pre-processing / Analysis / Visualization. Experiment Setup. Energy measurement mode: Hardware based (selected), Software based. Data collection phase: Baseline, Application execution (selected). Choose additional data to be collected: Current/voltage data and ADB logs (checked), CPU statistics, Memory statistics, Network statistics, Battery statistics, Trace files (unchecked).
>
> Experiment Execution. Number of iterations, Choose app APK, Choose test APK, Data path on device (/sdcard/Download/), Test class, Test runner, Re-run configuration (Re-install app selected, Clear data unselected), Results folder, Total time (s), Start delay (s) 10. Start Data Collection, Re-run Iteration, Run Next Iteration, Pull Data, Stop Data Collection, Process Results, Reset. Terminal. Gradle, Ant, ARENA.

### 4.2 Application Example

We used ARENA in a study [1] to evaluate the energy consumption of commonly used third-party network libraries in Android apps. We made 45 versions of a custom app using selected third-party network libraries in different use cases. We used ARENA to measure the energy consumption of each version of the custom app by executing it on an Android device ten times. We recorded 450 energy measurements along with corresponding adb logs. Next, the recorded data was cleaned, aggregated, analyzed, and visualized using ARENA to identify the statistically significant changes in energy consumption of different third-party network libraries in different use cases. ARENA significantly reduced the time and effort required to measure and analyze the energy consumption of AUT. As the process described was controlled via ARENA, errors in measurement due to human error were also avoided.

## 5 CONCLUSION

This paper presents ARENA, a support tool for developers and researchers to compare energy consumption between versions of the same app or different apps. The energy consumption of the app can be measured using software or hardware-based approaches. Compared to software-based approaches, hardware-based approaches for collecting energy data are more accurate but difficult to apply. ARENA connects with one of the most widely used physical measurement devices (Monsoon Power Monitor) to capture energy data. ARENA provides an interface that is consistent with the IntelliJ and Android Studio IDEs. Furthermore, ARENA facilitates the aggregation, statistical analysis, reporting, and visualization of data. The implementation of ARENA is available at https://bitbucket.org/hinaanwar2003/arena.

## ACKNOWLEDGMENTS

This work is supported by the Estonian Center of Excellence in ICT research (EXCITE) and the Estonian state stipend for doctoral studies.

## REFERENCES

[1] Hina Anwar, Berker Demirer, Dietmar Pfahl, and Satish Srirama. Should energy consumption influence the choice of android third-party http libraries? In Proceedings of the IEEE/ACM 7th International Conference on Mobile Software Engineering and Systems, MOBILESoft ’20, page 87–97, New York, NY, USA, 2020. Association for Computing Machinery.

[2] Lotfi Belkhir and Ahmed Elmeligi. Assessing ICT global emissions footprint: Trends to 2040 & recommendations. Journal of Cleaner Production, 177:448–463, 2018.

[3] Shaiful Chowdhury, Stephanie Borle, Stephen Romansky, and Abram Hindle. GreenScaler: training software energy models with automatic test generation. Empirical Software Engineering, 24(4):1649–1692, August 2019.

[4] Dario Di Nucci, Fabio Palomba, Antonio Prota, Annibale Panichella, Andy Zaidman, and Andrea De Lucia. Software-based energy profiling of android apps: Simple, efficient and reliable? In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER), pages 103–114, 2017.

[5] Egham. Gartner says worldwide end-user device spending set to increase 7 percent in 2018; global device shipments are forecast to return to growth, 2018. [Online; accessed 2019-02-10].

[6] Abram Hindle. Green mining: a methodology of relating software change and configuration to power consumption. Empirical Software Engineering, 20(2):374– 409, April 2015.

[7] Abram Hindle, Alex Wilson, Kent Rasmussen, E. Jed Barlow, Joshua Charles Campbell, and Stephen Romansky. Greenminer: A hardware based mining software repositories software energy consumption framework. In Proceedings of the 11th Working Conference on Mining Software Repositories, MSR 2014, page 12–21, New York, NY, USA, 2014. Association for Computing Machinery.

[8] Eva Kern, Lorenz M. Hilty, Achim Guldner, Yuliyan V. Maksimov, Andreas Filler, Jens Gröger, and Stefan Naumann. Sustainable software products—towards assessment criteria for resource and energy efficiency. Future Generation Computer Systems, 86:199–210, 2018.

[9] Mario Linares-Vásquez, Gabriele Bavota, Carlos Bernal-Cárdenas, Rocco Oliveto, Massimiliano Di Penta, and Denys Poshyvanyk. Mining energy-greedy api usage patterns in android apps: An empirical study. In Proceedings of the 11th Working Conference on Mining Software Repositories, MSR 2014, page 2–11, New York, NY, USA, 2014. Association for Computing Machinery.

[10] Javier Mancebo, Félix García, and Coral Calero. A process for analysing the energy efficiency of software. Information and Software Technology, 134:106560, 2021.

[11] S. Murugesan and G. R. Gangadharan. Green Cloud Computing and Environmental Sustainability, pages 315–339. 2012.

[12] A. Noureddine, A. Bourdon, R. Rouvoy, and L. Seinturier. A preliminary study of the impact of software engineering on greenit. pages 21–27, 2012. cited By 56.

[13] W. Oliveira, R. Oliveira, and F. Castor. A study on the energy consumption of android app development approaches. In 2017 IEEE/ACM 14th International Conference on Mining Software Repositories (MSR), pages 42–52, 2017.

[14] Birgit Penzenstadler and Henning Femmer. A generic model for sustainability with process- and product-specific instances. In Proceedings of the 2013 Workshop on Green in/by Software Engineering, GIBSE ’13, page 3–8, New York, NY, USA, 2013. Association for Computing Machinery.

[15] Rui Pereira, Marco Couto, Francisco Ribeiro, Rui Rua, Jácome Cunha, João Paulo Fernandes, and João Saraiva. Energy efficiency across programming languages: How do energy, time, and memory relate? In Proceedings of the 10th ACM SIGPLAN International Conference on Software Language Engineering, SLE 2017, page 256–267, New York, NY, USA, 2017. Association for Computing Machinery.

[16] Gustavo Pinto and Fernando Castor. Energy efficiency: A new concern for application software developers. Commun. ACM, 60(12):68–75, November 2017.

[17] Gilson Rocha, Fernando Castor, and Gustavo Pinto. Comprehending energy behaviors of java i/o apis. In 2019 ACM/IEEE International Symposium on Empirical Software Engineering and Measurement (ESEM), pages 1–12, 2019.

[18] C. Sahin, F. Cayci, I.L.M. Gutiérrez, J. Clause, F. Kiamilev, L. Pollock, and K. Winbladh. Initial explorations on design pattern energy usage. pages 55–61, 2012. cited By 73.

[19] Nicolas Viennot, Edward Garcia, and Jason Nieh. A measurement study of google play. SIGMETRICS Perform. Eval. Rev., 42(1):221–233, June 2014.

[20] Haoyu Wang, Zhe Liu, Yao Guo, Xiangqun Chen, Miao Zhang, Guoai Xu, and Jason Hong. An explorative study of the mobile app ecosystem from app developers’ perspective. In Proceedings of the 26th International Conference on World Wide Web, WWW ’17, page 163–172, Republic and Canton of Geneva, CHE, 2017. International World Wide Web Conferences Steering Committee.
