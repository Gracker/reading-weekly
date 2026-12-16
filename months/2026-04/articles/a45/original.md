[Source page 1]

# GUIWatcher: Automatically Detecting GUI Lags by Analyzing Mobile Application Screencasts

Wei Liu1, Feng Lin1, Linqiang Guo1, Tse-Hsun (Peter) Chen1, Ahmed E. Hassan2

1Software PErformance, Analysis, and Reliability (SPEAR) lab, Concordia University, Montreal, Canada 2Software Analysis and Intelligence Lab (SAIL), Queen’s University w_liu201@encs.concordia.ca, feng.lin@mail.concordia.ca, g_linqia@live.concordia.ca peterc@encs.concordia.ca, ahmed@cs.queensu.ca

Abstract—The Graphical User Interface (GUI) plays a central role in mobile applications, directly affecting usability and user satisfaction. Poor GUI performance, such as lag or unresponsiveness, can lead to negative user experience and decreased mobile application (app) ratings. In this paper, we present GUIWatcher, a framework designed to detect GUI lags by analyzing screencasts recorded during mobile app testing. GUIWatcher uses computer vision techniques to identify three types of lag-inducing frames (i.e., janky frames, long loading frames, and frozen frames) and prioritizes the most severe ones that significantly impact user experience. Our approach was evaluated using real-world mobile application tests, achieving high accuracy in detecting GUI lags in screencasts, with an average precision of 0.91 and recall of 0.96. The comprehensive bug reports generated from the lags detected by GUIWatcher help developers focus on the more critical issues and debug them efficiently. Additionally, GUIWatcher has been deployed in a real-world production environment, continuously monitoring app performance and successfully identifying critical GUI performance issues. By offering a practical solution for identifying and addressing GUI lags, GUIWatcher contributes to enhancing user satisfaction and the overall quality of mobile apps. Index Terms—mobile apps, GUI lag, performance.

arXiv:2502.04202v1  [cs.SE]  6 Feb 2025


## I. INTRODUCTION

Non-functional performance characteristics, particularly the responsiveness and smoothness of the Graphical User Interface (GUI), are critical to user satisfaction with mobile applications [1, 2, 3]. As mobile devices have become more powerful and widely used, user expectations for seamless performance have risen accordingly. Performance issues like GUI lags can significantly and directly impact users’ perceptions of an app’s quality. Frequent or severe lags may cause users to abandon the app and leave extremely negative reviews, ultimately damaging the app’s ratings and overall reputation. Despite this growing emphasis on performance, conventional GUI testing tools often fall short in detecting issues that align with users’ perceptions of lag. While some studies employ static analysis of source code to identify performance issues in mobile applications [4, 5, 6, 7, 8, 9], the issues identified by these methods may not accurately reflect users’ experiences of unresponsiveness. Additionally, static analysis tools depend heavily on known performance patterns, limiting their applicability in real-world scenarios. Other traditional approaches commonly focus on low-level metrics like CPU

and memory usage, which do not necessarily correlate with perceived performance issues [10, 11, 12]. Screencasts are recordings of a mobile device’s screen during app usage or GUI testing. Analyzing screencasts offers a direct way to identify potential GUI performance issues, such as lag, from the user’s perspective. These screencasts capture the exact sequence of individual frames rendered by the mobile system, with each frame representing a static UI image at a specific time point marked by a timestamp. This creates a rich data source for performance analysis. However, manually reviewing screencasts to determine whether the app is slow or experiencing lagging is both time-consuming and labor-intensive. For a one-minute screencast recorded at 60 Hz, reviewers must examine 3,600 frames individually to pinpoint the issues for further analysis. This process becomes even more infeasible in a Continuous Integration (CI) setting, where frequent code updates and automated testing produce a large volume of screencasts. To address these challenges, we collaborated with Company A to develop GUIWatcher, a framework that uses computer vision techniques to automatically detect GUI lags from mobile application screencasts—lags that users perceive as performance delays or a lack of smoothness during app usage. These screencasts provide direct insight into how applications behave from the end user’s perspective, making them ideal for identifying performance issues. While minor lags might be acceptable from a company’s standpoint, severe lags can significantly harm user experience. GUIWatcher further identifies these critical GUI lags, enabling companies to address high-impact issues before they affect a broader user base. GUIWatcher is a framework composed of two key components: (1) GUI Testing & Video Capture and (2) Detection of GUI Performance lags. In the first component, we conduct GUI tests on mobile applications to simulate user interactions, such as tapping. During these tests, we record screencasts that capture the mobile device’s screen. To minimize additional performance overhead during testing and recording, we use external hardware to record the screencast efficiently. In the second component, we implement a rule-based approach that combines image similarity and object detection techniques to identify three types of GUI lags: (1) Janky Frames—dropped frames that disrupt the smoothness of the UI, (2) Long Loading Frames—frames that indicate long resource loading, causing


[Source page 2]

bad user experience, and (3) Frozen Frames—frames where the UI appears unresponsive, giving the impression of a freeze in user interaction. We begin by applying the image similarity techniques of Structural Similarity Index Measure (SSIM) [13] to the screencast to extract static frames (i.e., frames that do not change) to narrow the analysis scope and improve efficiency. Since users perceive these static frames as unchanged for an extended period, they may create a sense of lag and indicate potential performance issues. Next, we classify the static frames into potentially problematic frames that may signify GUI lags. To assess these frames, we calculate their duration by measuring the intervals between their presentation times. If any interval exceeds 100 milliseconds (set based on HCI studies [14, 15, 16, 17]), we classify it as a GUI lag caused by janky frames. We then distinguish long loading frames from frozen frames based on their content. Long loading frames typically contain a placeholder representing content that has yet to be loaded, serving a visual cue to users that loading is in progress. To differentiate between these frame types, we fine-tune a pre-trained YOLO [18] object detection model using a dataset of images we collected and manually labeled for any placeholders. Using the fine-tuned YOLO model, we identify placeholders within the frames. If placeholders are detected and the total duration exceeds one second, we classify it as a GUI lag caused by long loading frames. Conversely, if no placeholders are detected and the total duration exceeds 100 milliseconds, we classify it as a GUI lag caused by frozen frames. By combining these techniques with predefined rules based on thresholds from prior HCI studies [14, 15, 16, 17], GUIWatcher effectively detects the three types of GUI lags. Furthermore, GUIWatcher distinguishes severe GUI lags based on the duration of these problematic frames, highlighting those that significantly degrade the user experience. To evaluate the effectiveness of GUIWatcher, we conducted experiments using a dataset of real-world testing results, specifically mobile screencasts collected from the Continuous Integration (CI) test runs at company A. The evaluation results show that GUIWatcher achieves an average precision of 0.91 and recall of 0.96 in detecting GUI lags. Furthermore, we deployed GUIWatcher in a real-world production environment, which is part of the CI to analyze screencasts to monitor app performance. GUIWatcher has successfully identified many severe GUI lags. Positive feedback confirms that the comprehensive bug reports generated from these lags provide developers with actionable insights for debugging and locating performance issues. The reports also help them prioritize fixing critical issues that have a larger impact on user experiences. The main contributions of this paper are as follows:

• We present GUIWatcher, a GUI performance testing framework that effectively detects user-centric GUI lags by analyzing mobile screencasts.

• GUIWatcher analyzes various factors, such as user interactions (e.g., lags during scrolling can be more impactful to human perception), duration and frequency of lags, and

visual context (e.g., GUI elements experience lags), to help developers prioritize performance issues that directly impact user experience.

• We evaluate GUIWatcher using real-world testing results, achieving an average precision of 0.91 and recall of 0.96 in detecting GUI lags.

• We deployed and integrated GUIWatcher into the CI pipeline at company A to continuously monitor the GUI performance of mobile applications. We also discussed the positive feedback we received. In short, we hope our successful industry collaboration can inspire practitioners and researchers working on this direction. Future studies may consider adopting more user-centered approaches in their performance testing processes. Paper organization. Section II provides background on mobile screencasts and outlines three types of GUI lags. Section III details our approach. Section IV evaluates our approach using real-world testing results, while Section V discusses its production impact. Section VI discusses related work and Section VII concludes the paper.


## II. BACKGROUND

In this section, we first provide background information on mobile screencasts that capture the rendered GUI as videos. Next, we discuss the details of three types of GUI lags and how we determine if a lag affects the user-perceived quality.


## A. Mobile Testing and Screencasts

Users expect mobile applications to be smooth and responsive, as performance issues, such as slow loading times or an unresponsive GUI, can significantly degrade the user experience, leading to low app ratings or even uninstallation [3, 19]. Consequently, GUI-based mobile testing is essential for ensuring app quality as it reflects actual app usage. Developers typically write test scripts or utilize automated testing tools, such as Monkey [20], to simulate user interactions and mimic app usage. After test execution, developers analyze the performance metrics (e.g., CPU usage and memory consumption) and running logs collected during testing to identify potential performance issues. However, these metrics often fail to capture the user’s real experience. For instance, high CPU utilization does not always correlate with perceivable lags, and logs may overlook visual issues. In contrast, screencasts provide a visual recording of the app’s behavior, allowing for a more comprehensive user experience analysis. By analyzing screencasts recorded during automated tests, we can better uncover user-perceived performance issues. A mobile screencast is a recording that captures the behavior of applications on a mobile device’s screen in response to a user’s actions (e.g., tapping). It consists of a sequence of individual frames, each representing a static UI image at a specific time point, marked by a timestamp. Screencasts are often recorded at the same frame rate as the device [21]. Each time the screen updates, a new frame is captured. For instance, mobile devices typically operate at a standard frame rate of 60 Frames Per Second (FPS) [22], which means that


[Source page 3]

𝑓2 PTS = 16ms

𝑓3 PTS = 33ms

𝑓1 PTS = 0ms

𝑓4 PTS = 50ms

𝑓5 PTS = 66ms

𝑓6 PTS = 83ms

𝑓7 PTS = 100ms

𝑓8 PTS = 116ms

𝑓9 PTS = 133ms


![Fig. 1](articles/a45/images/a45-001.png)

Fig. 1: A sequence of frames in a recorded screencast, with each frame annotated by index (e.g, f1) and PTS.

the screencast is also recorded at 60 FPS, with approximately 16.7 milliseconds [23] between consecutive frames. Therefore, screencast playbacks reflect what users see on the mobile device, and analyzing the screencast can help identify performance issues (e.g., lags) that occur during app usage. Figure 1 illustrates a screencast composed of 9 frames, each annotated with a timestamp indicating its Presentation Time Stamp (PTS). For example, frame 1 (f1) is shown at timestamp 0 ms, followed by frame 2 (f2) at timestamp 16 ms, and so on, creating a seamless transition that users perceive as smooth application performance. However, if these transitions are not rendered smoothly, they can result in noticeable GUI lags.

B. Three Types of GUI Lags that Indicate Possible Performance Issues

In our collaboration with Company A, we uncovered three distinct types of GUI lags that significantly impacted the user experience: janky frames, long loading frames, and frozen frames. These performance issues reflect GUI lags and negatively impact user-perceived app quality. Every GUI lag is annotated as an interval [fstart, fend], where fstart and fend denote the start and end frame indices of the lag within the screencast (i.e., a sequence of frames). For the lag to be perceptible to end-users, the frames before and after the interval need to exhibit continuous transition, which allows users to perceive the lag in the transition frames. Below, we discuss the three types of GUI lags that we studied. 1) Janky Frames: Mobile OSes like Android render the UI by generating and displaying frames on the screen. Ideally, a mobile app should run at a consistent frame rate of 60 Frames Per Second (FPS). However, if the app experiences slow UI rendering, the system may be forced to skip some frames, causing a recurring flicker on the screen known as jank [24]. This jank can lead to an unstable frame rate and increased latency [25], resulting in a bad user experience. For instance, as illustrated in Figure 2a, the Android system renders a sequence of frames. After rendering frame 2, the system skips or delays the rendering of subsequent frames. Consequently, at the 33ms and 50ms timestamps, the content of frame 2 remains displayed on the screen, as no new frames are rendered (indicated by the images surrounded by dotted lines). Frame 3 is only rendered and displayed on the

𝑓1 PTS = 0ms

𝑓2 PTS = 16ms

𝑓3 PTS = 66ms

𝑓4 PTS = 83ms

(a) Janky frames between [f2, f3]

𝑓1 𝑓5 𝑓4 𝑓2 𝑓3 𝑓6

(b) Long loading frames between [f2, f4]

𝑓1 𝑓5 𝑓4 𝑓2 𝑓3 𝑓6 (c) Frozen frames between [f2, f4]

Fig. 2: Three types of GUI lags.

screen until the timestamp reaches 66ms. As a result, users may perceive the screen as stuck between 16ms and 66ms timestamps, as the screen display does not change, leading to a noticeable lag. Thus, the frames [f2, f3] are identified as janky frames. 2) Long Loading Frames: Mobile apps need to load essential resources, such as images, to display various content and enhance the user experience. However, if loading and displaying take too long, end-users may experience more challenges as page resources load gradually [26]. For example, inefficient or improper image loading and display operations can severely impact app performance [6, 8], potentially leading to long loading frames that affect the user-perceived quality of


[Source page 4]

the app. As shown in Figure 2b, an image placeholder begins to appear in frame f2 and is not fully filled with an image until frame f5, exhibiting three consecutive loading frames. If the number of consecutive loading frames is large, the user may feel the app is unresponsive. 3) Frozen Frames: Responsiveness is a fundamental metric that significantly impacts user experience [19]. However, certain performance anti-patterns, such as accessing data on the UI thread, can cause screen frames to appear sluggish or frozen, adversely affecting users’ perception of the app’s performance [5]. These data access operations can be computation-intensive and time-consuming, making the UI unresponsive until the data is retrieved, causing frozen frames. For example, in Figure 2c, the page scrolls accordingly when the user scrolls up on the screen. However, the frames [f2, f4] remain frozen during this transition, which negatively impacts the user experience and reflects potential performance issues.


## C. Determining if GUI Lags Affect the User-perceived Quality

Assessing whether GUI lags impact the user-perceived quality of an app is crucial for maintaining a smooth, responsive experience that satisfies users. However, not all GUI lags are equally noticeable or problematic. Short and minor lags often go unnoticed and do not affect how users perceive the quality of an app [27]. Therefore, determining the threshold at which lags become perceptible and affect user satisfaction is key to prioritizing performance improvements. Research in Human-Computer Interaction (HCI) and user experience design shows that UI feedback should occur within 100ms (approximately six frames at a 60Hz refresh rate) to ensure a smooth experience [14, 15, 16, 17]. Therefore, we follow the guideline and set 100ms as the threshold for identifying GUI lags caused by janky frames or frozen frames. On the other hand, the image loading time in mobile applications can vary significantly depending on factors such as image size, image format, network situation, and other related variables. Hence, we set the threshold for long loading frames to one second.


## III. APPROACH

Manually analyzing screencasts to identify GUI lags is a time-consuming and labor-intensive process that becomes nearly impossible as the complexity and number of mobile apps grow. With apps typically generating thousands of frames in a one-minute interaction, manually reviewing these frames to detect performance issues, such as janky, long loading, and frozen frames, is inefficient and error-prone. To address these challenges, we collaborated with our industry partner, Company A, to propose an automated approach for analyzing screencasts to detect GUI lags efficiently and accurately. Figure 3 presents the overall architecture of the framework based on our approach, GUIWatcher. It comprises two main components: GUI Testing & Video Capture and Detection of GUI lags. GUIWatcher has been fully integrated into Company A’s development workflow as part of the continuous testing and quality assurance processes. The CI

pipeline triggers GUIWatcher every time the automated tests finish executing to generate a GUI lag detection report. To date, GUIWatcher has successfully detected and helped resolve many performance issues. Below, we discuss GUIWatcher in detail.


## A. GUI Testing & Video Capture

As illustrated in Figure 3, our approach utilizes GUI screencasts (i.e., a sequence of frames) as input for detecting GUI lags. The process begins with capturing these GUI screencasts from real mobile applications during GUI testing. During test execution, the tests automatically trigger the screen recording process. We record the screencasts at full Frames Per Second (FPS) to comprehensively analyze every screen change in response to user operations (e.g., tapping). To minimize the performance overhead during the recording process, we use specialized external hardware that captures and saves each frame as the mobile device renders it to the screen. Using such hardware minimizes the performance impact of screen recording and ensures that the recorded screencasts accurately reflect what human eyes would see. Once recorded, the screencasts are stored as video files for subsequent analysis.


## B. Detection of GUI Lags

1) Lag Detector: This phase aims to automatically detect GUI lags from screencasts. The output includes detailed information about the detected GUI lags, such as the screencast name, the type of GUI lags, the start and end frame indices of the lag within the screencast, and the duration of the laginducing frames. As illustrated in Figure 4, we first extract the static frames (i.e., frames that end users perceive as unchanged for some time) from the given screencast, which may or may not potentially be GUI lags. This approach helps focus the subsequent analysis on specific time frames of the screencast to speed up analysis. Inspired by prior studies [28, 29], we employ the Structural Similarity Index Measure (SSIM) [13], a highly effective image similarity technique that reflects human perception, to segment the screencasts and identify static frames. For every frame in the screencast, we calculate the similarity score relative to the previous frame. If the similarity score exceeds a predefined threshold, it indicates no human perceivable change compared to the prior frame. As an example, in Figure 4, frame f3 to f6 have a similarity score that exceeds the predefined threshold, indicating there are static frames from f2 to f6 (frame f2 is included because it is the first frame that shows no subsequent change). After extracting these static frames, we apply rule-based performance bug detection approaches to identify the three types of GUI lags discussed in Section II. Janky Frames. Jank occurs when frames are skipped or delayed, causing the screen to display the content of a previous frame. This makes users perceive the screen as momentarily stuck, as the display fails to update as expected. We detect jank by identifying frames where the interval between two rendered frames exceeds 16.7 milliseconds, corresponding to a standard


[Source page 5]


## A. GUI Testing & Video Capture B. Detection of GUI Lags

Screencast

Record GUI Lag Detector

frames in a screencast

𝑓2 𝑓6 𝑓5 𝑓3 𝑓4 𝑓7 𝑓1

similarity

static frames

𝑓2 𝑓5 𝑓3 𝑓4 𝑓6

fine-tuned YOLO model

Janky Frames Frozen Frames Long Loading Frames

absence of placeholder

any interval > 100ms presence of placeholder

total duration > 100ms

total duration > 1s

Fig. 4: An illustration of GUI lag detection.

frame rate of 60 frames per second (FPS). To implement this detection, we traverse all static frames to retrieve their presentation times and calculate the interval between consecutive frames by subtracting their presentation times. If any interval exceeds 16.7 milliseconds, a jank is detected. Additionally, if any interval exceeds 100 milliseconds, indicating the skipping of six frames (as discussed in Section II), we classify it as a GUI lag caused by janky frames. The indices of the consecutive frames are marked as the start and end frames of the janky frames, annotated as an interval [fstart, fend].

Long Loading Frames. Long loading frames indicate resource loading, which can significantly disrupt the user experience by causing noticeable delays. Typically, a placeholder in the frame represents content that has yet to be loaded, serving a visual cue to users that loading is in progress. Figure 5 presents examples of frames containing placeholders. To identify these loading frames, we use a fine-tuned object detection model to detect placeholders within the frames. We first build a

GUI lags

screencast type 𝒇𝒔𝒕𝒂𝒓𝒕 𝒇𝒆𝒏𝒅duration

Severe

1

Threshold-based

lags

Prioritizer

2

…


![Fig. 3](articles/a45/images/a45-003.png)

Fig. 3: The overall architecture of GUIWatcher.


![Fig. 5](articles/a45/images/a45-005.png)

Fig. 5: Examples of frames containing placeholders.

dataset of images by collecting numerous mobile screenshots (i.e., images) and manually labeling any placeholders. Then, we fine-tune the pre-trained YOLO [18] model using this dataset. YOLO is a computer vision-based object detection model pre-trained with images from various sources, such as ImageNet [30]. However, its training data does not involve any context information about mobile app screens. The fine-tuning process optimizes the model’s parameters with our mobile app data, enabling it to accurately detect the existence and location of placeholders in images. We evaluate the fine-tuned YOLO model and find that it achieves high precision and recall in detecting the placeholders. Specifically, we focus on the first frame of the static frames (i.e., consecutive frames with SSIM scores larger than a threshold). If a placeholder is detected by the fine-tuned YOLO model on the first frame and the duration between the first frame and the last frame exceeds one second (calculated by subtracting their respective presentation times), we classify this scenario as a GUI lag caused by long loading frames. The indices of the first and last frame in the static frames are marked as the start and end frames of the long loading frames, denoted as the interval [fstart, fend].

Frozen Frames. Frozen frames occur when the content displayed on the screen becomes unresponsive, resulting in a stop where no changes happen on the screen. Unlike long loading frames, frozen frames do not contain explicit placeholders indicating resource loading. In contrast to janky frames, which happen when the frame rate drops inconsistently due to app overload, frozen frames represent a loss of responsiveness caused by a hang that temporarily locks up the app. We want to categorize the detected GUI lags into the corresponding


[Source page 6]

type for better bug triage. Hence, to identify frozen frames, we employ the same fine-tuned YOLO [18] model to check for the presence of placeholders in the first frame of the static frames. If the placeholder is absent and the duration between the first frame and last frame exceeds 100 milliseconds (calculated by subtracting their respective presentation times), we classify these static frames as frozen frames. The indices of the first and last frame in the static frames are marked as the start and end frames of the frozen frames, denoted as the interval [fstart, fend]. 2) Prioritizing Severe GUI Lags: Our approach can detect numerous instances of GUI lags. However, one issue is that some lags may be short (e.g., at the boundary of the 100ms threshold), while some may be long and significantly impact end users’ experiences. Moreover, the severe lags are more likely to indicate underlying performance issues. For instance, consider a scenario where a user clicks a button in a mobile application, but the screen transition is delayed by several seconds. Such a delay could signal inefficiencies in the rendering process or problems within the app’s underlying logic, both of which are key performance-related issues affecting the GUI. We categorize these prolonged lags as “severe GUI lag” as they significantly degrade the user experience and might indicate deeper performance bottlenecks that require immediate attention. We employ a threshold-based approach to prioritize severe GUI lags because it provides a simple yet effective method for distinguishing between minor and major delays. The lag duration is the key feature influencing user perception of GUI performance. Therefore, we establish duration thresholds to classify any GUI lag exceeding these limits as severe. After consulting with user experience experts at Company A, we set three duration thresholds: tjanky, tload, and tfrozen, which correspond to janky frames, long loading frames, and frozen frames, respectively. Any detected GUI lag exceeding these thresholds is considered severe lag by GUIWatcher and will undergo in-depth investigation. Although we cannot share the exact values of these duration thresholds due to the Non-Disclosure Agreement (NDA), practitioners willing to implement and deploy GUIWatcher can set their thresholds according to their specific requirements.


## C. Efficiency of GUIWatcher and Recording Overhead

To minimize the overhead associated with screen recording on the mobile devices under test, we utilize external hardware for recording in controlled settings. Due to the NDA, we cannot disclose the implementation details of the recording process. Nevertheless, to measure the recording overhead, we monitor performance metrics (e.g., response time, CPU utilization, memory consumption, and frame rates) to compare the performance before and after integrating the hardware for screen recording. After the integration, we observed no degradation in performance, as the performance metrics remained nearly the same (at most 10ms or so difference in response time). This indicates that the overhead is technically not human-observable, and analyzing the screencasts can ac-

curately reflect users’ perceptions of performance and GUI lags.


## IV. EVALUATION


## A. Experimental setup

1) Collecting Dataset from Real-World Testing Results: To effectively detect and analyze GUI performance issues, we have deployed our tool, GUIWatcher, in a real-world production environment within the Continuous Integration (CI) pipeline of Company A. This integration enables automated data collection from CI test runs, which are executed regularly as part of the company’s quality assurance process. During each test run, GUIWatcher captures screencasts of the mobile application under various usage scenarios, simulating real user interactions such as tapping, scrolling, and navigation. For each CI test run, the tool records detailed screencasts at the native frame rate of the device, typically 60 frames per second, allowing for precise detection of even subtle lags. The recorded data includes timestamps for each frame, system resource usage (e.g., CPU and memory consumption), and any detected lag instances classified into three categories: janky frames, long loading frames, and frozen frames. By capturing this comprehensive dataset, we can analyze the occurrence, duration, and frequency of different types of GUI lags in a variety of testing scenarios. 2) Labeling Ground Truth Dataset: To create the ground truth dataset to evaluate GUIWatcher, we involved five user experience experts from Company A. These experts were selected based on their extensive experience in mobile application testing. Each expert independently watched the screencast playback and reviewed the corresponding images to identify lags. They assessed the screencast to determine if the lag was noticeable enough to affect the user experience, marking the exact start and end frames for each instance where a GUI lag was observed. Any GUI lag instance identified by at least one expert was classified as an issue. This approach allowed us to capture even subtle lags that may not affect all users equally but could still detract from the overall user experience. For each detected lag, the experts marked the relevant frames and provided details on the perceived severity based on both the type of lag and its duration.


## B. Accuracy of GUIWatcher in Detecting GUI Lags

We use the dataset collected and labeled by the user experience experts as the ground truth for evaluation. In the context of a screencast, an instance GUI lag is considered correctly located by GUIWatcher if and only if it matches a lag (annotated as [fstart, fend]) in the ground truth, with identical start and end frame indices (i.e, the same fstart and fend values). To evaluate the effectiveness of GUIWatcher in detecting GUI lags, We employ precision, recall, and F1-score:

• Precision is the fraction of correctly identified GUI lags out of all instances that GUIWatcher identified as GUI lags. It is defined as:

Precision = #Correctly identified GUI lags

#Identified GUI lags (1)


[Source page 7]


![TABLE I](articles/a45/images/a45-007.png)

TABLE I: Results of GUIWatcher in detecting performance GUI lags across different lag types.

Lag type Precision Recall F1-Score

Janky frames 0.92 0.98 0.95 Long Loading frames 0.91 0.96 0.93 Frozen frames 0.91 0.95 0.93

Average Across Types 0.91 0.96 0.94

• Recall is the fraction of correctly identified GUI lags out of the total number of actual GUI lags. It is defined as:

Recall = #Correctly Identified GUI lags

#Actual GUI lags (2)

• The F1-score is the harmonic mean of precision and recall:

F1 = 2 × Precision × Recall

Precision + Recall (3)

Table I presents the results of detecting GUI performance lags using GUIWatcher, demonstrating its high level of accuracy in detecting these lags. The precision for detecting the three types of GUI lags ranges from 0.91 to 0.92, while recall ranges from 0.95 to 0.98, and the F1-score ranges from 0.93 to 0.95. Overall, GUIWatcher achieves high average precision of 0.91 and recall of 0.96 across all lag types. Even though GUIWatcher achieves high precision and recall, there are still some missed or incorrectly detected cases. Hence, we conduct further analysis on such cases. We found that certain factors contribute to these inaccuracies. Primarily, our approach uses a threshold of 100 milliseconds based on prior HCI studies [14, 15] to determine the shortest duration that users can typically perceive a lag caused by janky frames. While this threshold works well in most scenarios, it is still possible to lead to missed detection or false positives. For example, janky frames with a duration under 100 milliseconds may still be perceptible when they occur in scenarios with frequent or complex screen changes, such as during video playback or fast-paced animations. In these cases, even slight irregularities become noticeable to users, but GUIWatcher may not flag them due to the short duration. Similarly, certain long loading frames and frozen frames that exceed the thresholds might not be detected as high-severity issues when users have context-specific expectations of delay, such as when waiting for large media files or complex images to load. In these instances, users anticipate the delay, which reduces their perception of it as a performance issue, yet GUIWatcher might flag it as a severe lag based on the duration alone. This analysis indicates that to further improve detection accuracy, GUIWatcher needs to go beyond a simple time threshold and incorporate additional factors such as the type of user interaction, the visual prominence of the lagging element, and the expected behavior of certain app functionalities. By integrating these contextual cues, GUIWatcher can more effectively capture the GUI lags that are most likely to affect user satisfaction.

We find that GUIWatcher achieves an average precision and recall of 0.91 and 0.96 on detecting GUI lags from screencasts. Our analysis finds that incorporating additional app context may further improve detection results.


## C. Reporting Performance Bugs Based on GUIWatcher’s Results

We applied the GUIWatcher to screencasts recorded during real-world mobile app testing, successfully identifying many instances of severe GUI lags with high precision and recall. These detected lag instances are particularly valuable for reporting performance bugs, as they indicate potential issues and provide developers with actionable insights for debugging and locating performance problems. Below, we outline how we prioritize the severe lags identified by GUIWatcher and generate corresponding performance bug reports. We prioritize the identified severe lags based on their frequency, duration, user interaction, and visual context to ensure effective ranking, as higher-ranked lags are more likely to be perceived as performance issues. 1) Frequency: Each severe lag is assigned a rank level, with more frequent occurrences receiving a higher rank. For example, janky frames that occur repeatedly are flagged as a high-priority issue due to their potential to disrupt user interactions consistently. 2) Duration: The longer the duration of the severe lags, the higher their rank. For example, load frames that persist for extended periods are prioritized over those with shorter duration. 3) User Interaction: Lags during high-interaction events receive higher priority. Users are less likely to tolerate delays in response to direct interactions, such as scrolling. 4) Visual Context: We also consider the visual prominence of each lagging element. Loading frames affecting a major visual component on the screen, such as the main content area, are prioritized over those impacting minor or secondary elements. After prioritizing the identified severe lags, we generate comprehensive bug reports that include the following information:

• Test Scenario: The specific test case and user interaction that trigger the lag.

• Type and Ranking: The lag type (janky, long loading, or frozen frames) along with its ranking.

• Frequency and Duration: Metrics on how often the lag occurred and its duration, helping developers to understand the impact and consistency of the issue.

• Context: Information on where the lag occurred, including the start and end frames, the user interaction involved, and the affected element.

• System and Resource Data: Performance metrics such as CPU and memory usage during the lag to assist in diagnosing underlying causes.

• Screencast Segment: A video snippet of the affected frames, enabling developers to visually assess the lag’s impact on user experience. We received positive feedback from the developers on the performance bug reports based on the lags. They confirmed


[Source page 8]

that the top-ranked bug reports have a larger impact on user satisfaction. Thus, ranked bug reports help developers focus on the most user-centric issues. The comprehensive information provided, such as the specific test scenario, user interactions, and the frequency of the lags, greatly assists developers in reproducing bugs and identifying their root cause.

Positive practitioner feedback confirms that the comprehensive bug reports generated from the lags detected by GUIWatcher help developers focus on the more critical issues and debug them efficiently.


## V. PRODUCTION IMPACT AND DISCUSSION

Figure 6 provides an illustration of GUIWatcher’s result presentation. Due to the NDA, we cannot show the actual user interface of GUIWatcher, but we hope to provide an illustrative example. GUIWatcher’s report shows the detected GUI lags, their corresponding types, start and end times (and the frames), duration, and severity. The detection report is linked to the screencast and also shows the user interaction of the tests when recording the screencast. Once a user wants to investigate one specific GUI lag, GUIWatcher shows the recorded screencast and the corresponding frames that experience a lag. This process significantly facilitates the analysis. We received much positive feedback from practitioners after deploying GUIWatcher in production. Below, we discuss the feedback we received that we hope can inspire other practitioners and future research.


## A. Effectiveness of GUIWatcher in Detecting User-Centric Issues

GUIWatcher has been consistently operating online for a while. With each code update, we execute automated GUI tests on the mobile device and record the resulting screencasts, which are then analyzed by GUIWatcher. In our evaluation, GUIWatcher successfully identified critical instances of GUI lag, most of which have been validated by developers in follow-up assessments. This capability is invaluable in identifying user-experienced performance issues that conventional metrics, such as CPU or memory usage, often fail to capture. Unlike traditional metrics-based tools, GUIWatcher’s focus on perceptible lag types (i.e., janky, long loading, and frozen frames) ensures that it captures issues aligned with what users actually notice during interactions. Developers have noted that this capability helps them address performance issues that conventional tools might overlook, particularly those that influence user perception and satisfaction. For instance, GUIWatcher has proven effective in highlighting minor yet impactful lags that occur during high-interaction events, such as tapping or scrolling, which can lead to noticeable disruptions if left unaddressed. This user-centric approach to performance monitoring has proven instrumental in helping teams prioritize fixes based on real-world impact, making GUIWatcher an essential tool for enhancing the responsiveness and fluidity of mobile applications.


## B. Usefulness of GUIWatcher

GUIWatcher Enhances Debugging Efficiency. GUIWatcher significantly enhances debugging efficiency by providing comprehensive information about detected lags, helping developers identify potential performance issues. GUIWatcher accurately indicates the locations and types of GUI lags within screencasts, user operations (e.g., tapping, swiping, scrolling), and specific test scenarios, offering insights into how these lags occur. By focusing on user-perceived lags, developers can better understand how these lags directly impact users. Additionally, prioritizing these lags allows developers to concentrate on the most critical user experience issues. As one practitioner stated, “The comprehensive reports have drastically reduced our debugging time and helped us focus on the critical performance issues that matter most to our users.” GUIWatcher Enhances Continuous Performance Monitoring. GUIWatcher is vital in monitoring mobile app performance from the GUI perspective. By testing different versions of an application and examining the distribution of detected GUI lags, developers can identify performance degradation and evaluate whether user-centric performance has declined over time. Additionally, GUIWatcher ’s integration with Continuous Integration (CI) pipelines enables automated GUI performance monitoring with every build, helping teams catch regressions early in the development cycle. As one practitioner noted, “GUIWatcher has become an integral part of our CI pipeline. Its reports allow us to quickly identify and address new performance lags introduced by recent changes, enabling us to deliver smoother experiences with each release.” GUIWatcher’s regular reporting helps practitioners track performance trends, identify recurring issues, and proactively address potential bottlenecks before they affect users.


## C. Flexibility of GUIWatcher

GUIWatcher demonstrates strong adaptability in both GUI Testing and Lag Detection. It supports mobile screencasts recorded from various testing methods, whether through manual testing or automated GUI testing tools, ensuring compatibility with diverse testing practices. Furthermore, GUIWatcher is highly adaptable across multiple platforms and GUI applications, including Android, iOS, and TV. Minimal adjustments, such as fine-tuning detection thresholds, are required for it to work effectively across platforms. Currently, we are working closely with practitioners to adapt GUIWatcher to other UIcentric testing on various platforms.


## VI. RELATED WORK

In this section, we discuss the works related to our paper.


## A. Empirical studies on Mobile Performance

Several empirical studies [4, 31, 7] have investigated and categorized performance issues in mobile applications. Liu et al. [4] categorized performance issues into three main categories: GUI lag, memory bloat, and energy leaks. Notably, GUI lag accounted for over 75% of the performance issues,


[Source page 9]

Page 1

Screencast: XXX

User Operation: Tapping

App: XXX Test Case: Tapping the title

GUI Lag Type

Start Time (ms)

End Time (ms)

Long loading frames

907

2157


## ...

890 907

924

800

Operations

Duration (ms)

Severity

•••

1250

Low


## ...

2157

2174 2191


![Fig. 6](articles/a45/images/a45-006.png)

Fig. 6: An illustrative interface of GUIWatcher. Due to the NDA, we cannot show the actual interface of GUIWatcher. However, to better showcase GUIWatcher, we created an illustration of how the result may be presented. GUIWatcher’s report shows the detected GUI lags, their corresponding types, start and end times (and the frames), duration, and severity.

significantly reducing app responsiveness. Rua et al. [31] examined how semantic code changes impact performance metrics like energy usage, runtime, and memory consumption. Their findings revealed inconsistencies between these metrics and the priorities set by Android Lint. These studies highlight the need for more advanced tools and techniques to accurately detect and address performance issues in mobile applications, ultimately improving user experience and app reliability.


## B. Detecting Mobile Performance Issues

Many studies have used static analysis of source code to detect performance issues in mobile applications [4, 5, 6, 7, 8, 9]. Specifically, some studies [4, 5, 9] focus on statically analyzing the source code to identify performance issues based on performance patterns, while others [6, 8] target inefficient image displaying issues. Static analysis tools like Android Lint [32], FindBugs [33], PMD [34] are also used for detecting performance issues. However, the issues identified through static analysis may not accurately reflect the user’s experiences of app unresponsiveness. Moreover, static analysis tools rely heavily on known performance patterns, reducing their effectiveness in real-world scenarios. Other profiling tools, such as Android Debug Bridge (adb) [11] and Perfetto [12], monitor system metrics like CPU and memory usage to detect performance issues. While these metrics provide valuable insights into system performance, they do not always reflect the responsiveness of the user interface (UI) [10], making it difficult to identify userperceived issues such as GUI lags. Researchers have also developed dynamic instrumentation tools like AppInsight [35], PerfProbe [36], AppSPIN [37] to collect system performance

metrics and program events (e.g., user inputs, network events, UI thread activity) to detect performance issue. They still struggle to capture the full scope of user-perceived responsiveness. In contrast, our approach analyzes mobile screencasts, which provide direct insight into how applications behave from the end user’s perspective, making them ideal for identifying performance issue, particularly those related to UI responsiveness.


## C. Computer Vision in Mobile Testing

As computer vision techniques evolve, they have been applied to enhance the efficiency and accuracy of mobile app testing. Some studies have employed these techniques to support testing by improving exploration efficiency [29], recording and replaying tests [38, 28], and enabling crossplatform testing [39, 40]. In contrast, our approach focuses on analyzing the results (i.e., mobile screencasts) of GUI testing to detect performance issues, thus expanding the mobile testing. Other studies have used computer vision techniques to analyze the mobile screenshot or screencast for detecting visual issues in mobile application GUIs. For example, some studies [41, 42, 43, 44] focus on identifying UI design issues by checking for compliance with design guidelines or intended designs. Additionally, other research addresses GUI-related bugs, such as UI display issues [45], data inconsistency bugs [46], and text glitches in game app GUIs [47]. In contrast, our work specifically applies computer vision techniques to analyze mobile screencasts to detect user-perceived GUI lags that affect user experiences.


[Source page 10]


## VII. CONCLUSION

In this paper, we presented GUIWatcher, a novel framework designed to detect GUI lags in mobile applications. GUI- Watcher identifies user-perceived performance issues, such as janky frames, long loading frames, and frozen frames, by analyzing screencasts directly from the end user perspective. Unlike traditional performance analysis tools that depend on system-level metrics, GUIWatcher offers a user-centered approach that aligns more closely with real-world user experiences. Through our collaboration with Company A, we successfully integrated GUIWatcher into a production environment, enabling continuous monitoring of GUI performance as part of their CI pipeline. The evaluation demonstrated GUIWatcher’s high precision and recall. We also discuss how GUIWatcher helps developers prioritize fixes by providing detailed information on each lag’s type, duration, and context. We hope this work can inspire practitioners and researchers to adopt more user-centered approaches in their performance testing processes.


## VIII. ACKNOWLEDGEMENT

We want to thank Company A for providing access to the enterprise systems we used in our case study. The findings and opinions expressed in this paper are those of the authors and do not necessarily represent or reflect those of Company A and/or its subsidiaries and affiliation. Our results do not in any way reflect the quality of Company A’s products.

REFERENCES [1] H. Khalid, E. Shihab, M. Nagappan, and A. E. Hassan, “What do mobile app users complain about?” IEEE Software, vol. 32, no. 3, pp. 70–77, 2015. [2] W. Luiz, F. Viegas, R. Alencar, F. Mourão, T. Salles, D. Carvalho, M. A. Gonçalves, and L. Rocha, “A feature-oriented sentiment rating for mobile app reviews,” in Proceedings of the 2018 World Wide Web Conference, ser. WWW ’18. Republic and Canton of Geneva, CHE: International World Wide Web Conferences Steering Committee, 2018, p. 1909–1918. [3] W. T. Nakamura, E. C. de Oliveira, E. H. de Oliveira, D. Redmiles, and T. Conte, “What factors affect the ux in mobile apps? a systematic mapping study on the analysis of app store reviews,” Journal of Systems and Software, vol. 193, p. 111462, 2022. [4] Y. Liu, C. Xu, and S.-C. Cheung, “Characterizing and detecting performance bugs for smartphone applications,” in Proceedings of the 36th International Conference on Software Engineering, ser. ICSE 2014. New York, NY, USA: Association for Computing Machinery, 2014, p. 1013–1024. [5] S. S. Afjehei, T.-H. P. Chen, and N. Tsantalis, “iperfdetector: Characterizing and detecting performance anti-patterns in ios applications,” Empirical Software Engineering, vol. 24, no. 6, pp. 3484–3513, dec 2019. [6] W. Li, Y. Jiang, C. Xu, Y. Liu, X. Ma, and J. Lü, “Characterizing and detecting inefficient image displaying issues in android apps,” in 2019 IEEE 26th International Conference on Software Analysis, Evolution and Reengineering (SANER), 2019, pp. 355–365. [7] T. Das, M. D. Penta, and I. Malavolta, “Characterizing the evolution of statically-detectable performance issues of android apps,” Empirical Software Engineering, vol. 25, no. 4, pp. 2748–2808, 2020. [8] W. Song, M. Han, and J. Huang, “Imgdroid: Detecting image loading defects in android applications,” in Proceedings of the 43rd International Conference on Software Engineering, ser. ICSE ’21. IEEE Press, 2021, p. 823–834. [9] B. Cui, M. Wang, C. Zhang, J. Yan, J. Yan, and J. Zhang, “Detection of java basic thread misuses based on static event analysis,” in 2023 38th IEEE/ACM International Conference on Automated Software Engineering (ASE), 2023, pp. 1049–1060.

[10] J. Fu, Y. Wang, Y. Zhou, and X. Wang, “How resource utilization influences ui responsiveness of android software,” Information and Software Technology, vol. 141, p. 106728, 2022. [11] A. Developer. Android debug bridge (adb). Accessed: Auguest 2024. [Online]. Available: https://developer.android.com/tools/adb [12] Google. Perfetto - system profiling, app tracing and trace analysis. Accessed: Auguest 2024. [Online]. Available: https://perfetto.dev/ [13] Z. Wang, A. Bovik, H. Sheikh, and E. Simoncelli, “Image quality assessment: from error visibility to structural similarity,” IEEE Transactions on Image Processing, vol. 13, no. 4, pp. 600–612, 2004. [14] R. B. Miller, “Response time in man-computer conversational transactions,” in Proceedings of the December 9-11, 1968, Fall Joint Computer Conference, Part I, ser. AFIPS ’68 (Fall, part I). New York, NY, USA: Association for Computing Machinery, 1968, p. 267–277. [15] J. Nielsen, Usability Engineering. San Francisco, CA, USA: Morgan Kaufmann Publishers Inc., 1994. [16] B. Fitzpatrick. (2010) Writing zippy android apps. Accessed: Auguest 2024. [Online]. Available: https://docs.huihoo.com/google/io/ 2010/android-writing-zippy-android-apps.pdf [17] M. Willocx, J. Vossaert, and V. Naessens, “Comparing performance parameters of mobile app development strategies,” in Proceedings of the International Conference on Mobile Software Engineering and Systems, ser. MOBILESoft ’16. New York, NY, USA: Association for Computing Machinery, 2016, p. 38–47. [18] Ultralytics. yolov. Accessed: Auguest 2024. [Online]. Available: https://docs.ultralytics.com/ [19] M. Hort, M. Kechagia, F. Sarro, and M. Harman, “A survey of performance optimization for mobile applications,” IEEE Transactions on Software Engineering, vol. 48, no. 8, pp. 2879–2904, 2022. [20] Google. (2023) Ui/application exerciser monkey. [Online]. Available: https://developer.android.com/studio/test/other-testing-tools/monkey [21] S. Overflow. What is the frame rate of screen record. Accessed: Auguest 2024. [Online]. Available: https://stackoverflow.com/questions/ 29546743/what-is-the-frame-rate-of-screen-record/44523688 [22] A. Developers. Frame rate. [Online]. Available: https://developer. android.com/media/optimize/performance/frame-rate [23] G. for Developers. Android performance patterns: Why 60fps? Accessed: Auguest 2024. [Online]. Available: https://www.youtube. com/watch?v=CaMTIgxCSqU [24] Google. Ui jank detection. Accessed: June 2024. [Online]. Available: https://developer.android.com/studio/profile/jank-detection/ [25] Android jank detection with frametimeline. Accessed: June 2024. [Online]. Available: https://perfetto.dev/docs/data-sources/frametimeline [26] web.dev. (2024) Why does speed matter? [Online]. Available: https://web.dev/learn/performance/why-speed-matters [27] D. Sillars, High Performance Android Apps: Improve Ratings with Speed, Optimizations, and Testing. O’Reilly Media, Inc., 2015. [28] S. Feng, C. Chen, and Z. Xing, “Video2action: Reducing human interactions in action annotation of app tutorial videos,” in Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology, ser. UIST ’23. New York, NY, USA: Association for Computing Machinery, 2023. [29] S. Feng, M. Xie, and C. Chen, “Efficiency matters: Speeding up automated testing with gui rendering inference,” in Proceedings of the 45th International Conference on Software Engineering, ser. ICSE ’23. IEEE Press, 2023, p. 906–918. [Online]. Available: https://doi.org/10.1109/ICSE48619.2023.00084 [30] O. Russakovsky, J. Deng, H. Su, J. Krause, S. Satheesh, S. Ma, Z. Huang, A. Karpathy, A. Khosla, M. Bernstein, A. C. Berg, and L. Fei-Fei, “ImageNet Large Scale Visual Recognition Challenge,” International Journal of Computer Vision (IJCV), vol. 115, no. 3, pp. 211–252, 2015. [31] R. Rua and J. a. Saraiva, “A large-scale empirical study on mobile performance: energy, run-time and memory,” Empirical Softw. Engg., vol. 29, no. 1, Dec. 2023. [32] A. Developers. Improve your code with lint checks. Accessed: Auguest 2024. [Online]. Available: https://developer.android.com/studio/write/ lint [33] FindBugs. Find bugs in java programs. Accessed: Auguest 2024. [Online]. Available: https://findbugs.sourceforge.net/ [34] PMD. Pmd an extensible cross-language static code analyzer. Accessed: Auguest 2024. [Online]. Available: https://pmd.github.io/ [35] L. Ravindranath, J. Padhye, S. Agarwal, R. Mahajan, I. Obermiller, and S. Shayandeh, “Appinsight: mobile app performance monitoring in the


[Source page 11]

wild,” in Proceedings of the 10th USENIX Conference on Operating Systems Design and Implementation, ser. OSDI’12. USA: USENIX Association, 2012, p. 107–120. [36] D. K. Hong, A. Nikravesh, Z. M. Mao, M. Ketkar, and M. Kishinevsky, “Perfprobe: A systematic, cross-layer performance diagnosis framework for mobile platforms,” in 2019 IEEE/ACM 6th International Conference on Mobile Software Engineering and Systems (MOBILESoft), 2019, pp. 50–61. [37] Z. Lei, W. Zhao, Z. Ding, M. Xia, and Z. Qi, “Appspin: reconfigurationbased responsiveness testing and diagnosing for android apps,” Automated Software Engg., vol. 29, no. 2, Nov. 2022. [38] C. Bernal-Cárdenas, N. Cooper, K. Moran, O. Chaparro, A. Marcus, and D. Poshyvanyk, “Translating video recordings of mobile app usages into replayable scenarios,” in Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering, ser. ICSE ’20. New York, NY, USA: Association for Computing Machinery, 2020, p. 309–321. [39] S. Yu, C. Fang, X. Li, Y. Ling, Z. Chen, and Z. Su, “Effective, platformindependent gui testing via image embedding and reinforcement learning,” ACM Trans. Softw. Eng. Methodol., jun 2024, just Accepted. [40] S. Yu, C. Fang, Y. Yun, and Y. Feng, “Layout and image recognition driving cross-platform automated mobile testing,” in Proceedings of the 43rd International Conference on Software Engineering, ser. ICSE ’21. IEEE Press, 2021, p. 1561–1571. [41] K. Moran, B. Li, C. Bernal-Cárdenas, D. Jelf, and D. Poshyvanyk, “Automated reporting of gui design violations for mobile apps,” in Proceedings of the 40th International Conference on Software Engineering, ser. ICSE ’18. New York, NY, USA: Association for Computing Machinery, 2018, p. 165–175. [42] D. Zhao, Z. Xing, C. Chen, X. Xu, L. Zhu, G. Li, and J. Wang, “Seenomaly: vision-based linting of gui animation effects against design-

don’t guidelines,” in Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering, ser. ICSE ’20. New York, NY, USA: Association for Computing Machinery, 2020, p. 1286–1297. [43] B. Yang, Z. Xing, X. Xia, C. Chen, D. Ye, and S. Li, “Don’t do that! hunting down visual design smells in complex uis against design guidelines,” in Proceedings of the 43rd International Conference on Software Engineering, ser. ICSE ’21. IEEE Press, 2021, p. 761–772. [44] A. Krishna Vajjala, S. M. H. Mansur, J. Jose, and K. Moran, “Motorease: Automated detection of motor impairment accessibility issues in mobile app uis,” in Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, ser. ICSE ’24. New York, NY, USA: Association for Computing Machinery, 2024. [45] Z. Liu, C. Chen, J. Wang, Y. Huang, J. Hu, and Q. Wang, “Owl eyes: spotting ui display issues via visual understanding,” in Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering, ser. ASE ’20. New York, NY, USA: Association for Computing Machinery, 2021, p. 398–409. [46] Y. Hu, H. Jin, X. Wang, J. Gu, S. Guo, C. Chen, X. Wang, and Y. Zhou, “Autoconsis: Automatic gui-driven data inconsistency detection of mobile apps,” in Proceedings of the 46th International Conference on Software Engineering: Software Engineering in Practice, ser. ICSE- SEIP ’24. New York, NY, USA: Association for Computing Machinery, 2024, p. 137–146. [47] X. Liang, J. Qi, Y. Gao, C. Peng, and P. Yang, “Ag3: Automated game gui text glitch detection based on computer vision,” in Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering, ser. ESEC/FSE 2023. New York, NY, USA: Association for Computing Machinery, 2023, p. 1879–1890.
