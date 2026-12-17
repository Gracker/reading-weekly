
[Source page 1]

Understanding Build Reproducibility in the F-Droid Ecosystem

Denise Nanni denise.nanni@telecom-paris.fr LTCI, Télécom Paris, Institut Polytechnique de Paris Palaiseau, France

Julien Malka julien.malka@telecom-paris.fr LTCI, Télécom Paris, Institut Polytechnique de Paris Palaiseau, France

Stefano Zacchiroli stefano.zacchiroli@telecom-paris.fr LTCI, Télécom Paris, Institut Polytechnique de Paris Palaiseau, France

Théo Zimmermann theo.zimmermann@telecom-paris.fr LTCI, Télécom Paris, Institut Polytechnique de Paris Palaiseau, France

Gabriele D’Angelo g.dangelo@unibo.it University of Bologna Bologna, Italy

Abstract

The security of open source applications benefits considerably from the possibility of rebuilding their source and verifying the out-put. F-Droid, a prominent distribution for open source Android applications, systematically rebuilds them from source and tests their bitwise reproducibility at app publishing time. However, F-Droid offers no guarantee that app reproducibility will continue to hold in the future. As software ecosystems evolve, reproducibility may degrade, with potential negative consequences for software preservation and security. We present the first empirical study of build reproducibility in the F-Droid app ecosystem. Analyzing historical reproducibility logs, we find that the overall bitwise reproducibility rate has been steadily increasing over time (as new versions of apps are published). We then evaluate how reproducibility holds in time for fixed app versions, by attempting to rebuild 18 904 app versions that F-Droid had previously confirmed bitwise reproducible, published between September 2018 and February 2026, achieving an 83% rebuild suc-cess rate, and identify missing dependencies as the dominant cause of failure, accounting for 76% of non-rebuildable cases. Among suc-cessfully rebuilt apps, 94% are also bitwise reproducible—i.e., they still yield bitwise identical artifacts upon rebuild. Together, these results show that while bitwise reproducibility largely holds for apps that can be rebuilt, rebuildability itself is highly sensitive to temporal decay.

Keywords

Reproducible Builds, reproducibility, rebuildability, Android, F-Droid

ACM Reference Format: Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo. 2026. Understanding Build Reproducibility in the F-Droid Ecosys-tem. In ACM Conference on Reproducibility and Replicability (ACM REP ’26), July 20–22, 2026, Delft, Netherlands. ACM, New York, NY, USA, 12 pages. https://doi.org/10.1145/3820002.3828593

This work is licensed under a Creative Commons Attribution 4.0 International License. ACM REP ’26, Delft, Netherlands © 2026 Copyright held by the owner/author(s). ACM ISBN 979-8-4007-2778-8/2026/07 https://doi.org/10.1145/3820002.3828593

## 1 Introduction

In order to reach its end users, a software component must first be built from its source code and then distributed to the devices on which it will run. In Free and Open Source Software (FOSS) ecosys-tems, these steps are typically performed by third parties known as software distributions. This model greatly simplifies software installation, as distributions provide binaries that users can easily download, install, and execute without requiring deep technical knowledge. However, it also introduces a trust relationship between users and software distributions. In a general case, users have no practical way to verify that a distributed binary executable was indeed produced from the corresponding source code. This concern is part of the broader problem of software supply chain security, which has received increasing attention in recent years due to the security risks associated with complex dependency chains or build infrastructures and a number of high-profile attacks [2, 23]. Reproducible builds have long been considered by both practi-tioners and researchers as a practical solution to this problem [9]. A software component is said to be bitwise reproducible if indepen-dent parties can rebuild it from the same source code and obtain a bitwise identical binary. This property enables third parties to ver-ify that distributed binaries correspond exactly to their published sources, thereby eliminating the need to blindly trust the entities performing the build and distribution steps. Beyond supply chain verification, rebuildability and bitwise reproducibility also play an important role in long-term software preservation, as they enable software artifacts to be reconstructed and validated years after their original publication. Despite these advantages, the adoption of reproducible builds in large-scale software ecosystems tooling to improve software supply chain security still faces practical challenges. Achieving bitwise reproducibility often requires careful engineering, as build processes, compilers, and packaging tools may introduce sources of non-determinism. Over the past decade, the Reproducible Builds project [1] has worked to identify and eliminate such issues across the FOSS ecosystems. While previous research has extensively stud-ied the technical challenges involved in achieving high bitwise reproducibility rates [3, 4, 12, 21], reproducibility is typically eval-uated only at the time a package is built. In practice, however, software ecosystems evolve continuously: build environments, com-pilers, dependencies, and packaging infrastructures change over

arXiv:2607.01890v1 [cs.SE] 2 Jul 2026

[Source page 2]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

time. As a result, software that was once reproducible may later become non-rebuildable or fail reproducibility checks. This tempo-ral degradation of reproducibility has important implications for both software preservation and supply chain security, as when a software artifact previously known to be reproducible fails a re-producibility check, it may indicate a potential compromise in the software supply chain. Despite its practical importance, the long-term stability of rebuildability and reproducibility has received little attention in the literature. In this work, we investigate this problem in the context of An-droid applications distributed through the F-Droid ecosystem. F-Droid1 is a FOSS distribution (app store) for Android that builds applications directly from their source code. Founded in 2010, the project introduced automated builds early in its development, gener-ating historical build data exploitable for research purposes. Appli-cations are included in the repository only if they can be successfully rebuilt from source by F-Droid’s infrastructure. Besides perform-ing reproducibility verification at publication time, F-Droid has several times performed distribution-wide reproducibility checks of historical artifacts, yielding valuable data points to study how reproducibility decays in time. We distinguish reproducibility over time from reproducibility in time, addressing the first by examining the reproducibility status of apps across their version history, and the second by determining whether reproducibility of a version holds as time passes. Leverag-ing F-Droid historical metadata, we perform the first reproducibility study that complements historical reproducibility data with a large scale experimental study, by rebuilding 18 904 historical versions of applications that were successfully tested for reproducibility between September 2018 and February 2026. Our goal is to under-stand how reproducibility evolves and to identify the factors that cause previously reproducible software to become non-rebuildable or non-reproducible. We address the following research questions:

• RQ1: How does the rate of bitwise reproducibility of apps published in the F-Droid store (as computed at the time of publication) evolve over time? In the following, we refer to this aspect as reproducibility over time. • RQ2: Do F-Droid apps that were bitwise reproducible at a given (past) point in time remain bitwise reproducible later? We refer to this aspect as reproducibility in time.

Results. Our study shows that while the overall bitwise repro-ducibility rate in the F-Droid ecosystem has increased over time, rebuildability of historical applications degrades as build environ-ments evolve. A large majority of successfully rebuilt applications remain bitwise reproducible, but missing or unavailable dependen-cies represent the dominant cause of rebuild failures.

Paper structure. Section 2 presents the related work. Section 3 provides the necessary background on Android applications, re-producible builds and F-Droid ecosystem. The methodology of our research is described in Section 4, while the results are presented in Section 5 and Section 6. Finally, we discuss the implications of our findings in Section 7, and the threats to validity in Section 8, then concluding in Section 9.

1https://f-droid.org/.

## 2 Related work

To the best of our knowledge, this paper is the first to look at the evo-lution of build reproducibility in the context of F-Droid. However, there are previous studies looking at forms of reproducibility in the Android ecosystem, and more generally in the Java ecosystem. This is also the first paper which both analyzes historical reproducibility results from a distribution infrastructure and performs large-scale rebuilding to evaluate how reproducibility holds in time. In this section, we put this work in the context of reproducibility research in the Android ecosystem, in the Java ecosystem and in the broader FOSS ecosystem.

## 2.1 Reproducibility in the Android ecosystem

Pöll and Roland [17] conducted a study on the reproducibility of build artifacts derived from the Android Open Source Project. In their work, they claim that perfect bitwise reproducibility is too hard to achieve in the current state of the Android ecosystem, and they propose a notion of “accountable builds”, where legitimate deviations are permitted. Our work focuses on strict bitwise repro-ducibility, but we measure it on a set of Android applications that are maintained by a group who has devoted efforts to achieve it, whereas the study of Pöll and Roland was focused in particular on firmware images.

## 2.2 Reproducibility in the Java ecosystem

In the broader Java ecosystem, there have been some efforts related to reproducibility of Maven packages through the Reproducible Central project [13]. Keshani et al. [8] have explored methods to automatically make it possible to reproduce Maven packages, even when the authors of the package did not explicitly make efforts to achieve it. More work has been done since then in the same direction [7]. To further improve reproducibility of Maven packages, Sharma et al. [21] evaluated canonicalization, a technique that transforms the build output by normalizing the non-deterministic parts, which then increases the reproducibility rate of packages that would otherwise not be bitwise reproducible. This technique is conceptually similar to the notion of “accountable builds” by Pöll and Roland [17].

## 2.3 Reproducibility in the broader FOSS ecosystem

The first efforts around bitwise reproducibility were focused on the Debian distribution, and led to the creation of the Reproducible Builds project [19], which many other distributions and projects have joined, including F-Droid. Bajaj et al. [3] have used historical data from the Debian distri-bution to analyze the causes of unreproducibility in their packages, and how they were fixed over time. We share with this work the methodology of analyzing historical data to understand the evo-lution of reproducibility, but we complement it with a large-scale rebuilding of historical versions of apps to evaluate how repro-ducibility holds in time. Several recent studies have performed large-scale builds to eval-uate reproducibility. This was the case of several of the above-mentioned studies in the Java ecosystem, but also of Randrianaina et al. [18], where the authors study the impact of configuration

[Source page 3]

Understanding Build Reproducibility in the F-Droid Ecosystem ACM REP ’26, July 20–22, 2026, Delft, Netherlands

options on reproducibility in the Linux kernel, and, most notably, of Benedetti et al. [4], where the authors rebuild a large set of pack-ages from various language ecosystems. These studies, however, do not focus on the temporal degradation of reproducibility. The only study that studied bitwise reproducibility in time is by Malka et al. [12], where the authors rebuilt Nix packages from the period 2017–2023, compared them with historical build outputs, and observed good reproducibility results which increase over time. However, the authors did not have historical reproducibility data to compare with, and so they cannot know for certain if the increase in reproducibility they observe is only due to a positive historical evolution of reproducibility in the Nix package repository, or if it is also the consequence of a temporal degradation of reproducibility. The authors also analyze rebuildability, but in their case, they obtain a rebuildability rate which is always above 99%, whereas in our case, we observe that rebuildability degrades much more over time, and that the main difficulty to preserve bitwise reproducibility in time for F-Droid is to be able to rebuild the app in the first place. This is likely related to the properties of Nix which allow to better preserve the build environment in time, as was empirically tested in a previous study by the same authors [11].

3 Background 3.1 Android applications

Android2 is a widespread Linux-based operating system for mobile devices, deployed by various manufacturers across a highly het-erogeneous hardware landscape. It natively supports C/C++ code, but the most used programming languages in Android develop-ment are Java and Kotlin, with the latter becoming the new stan-dard since 2019. Apps can also be developed using cross-platform frameworks, such as Flutter (Dart), React Native (JavaScript), and others [16]. When using external frameworks, the application is typically wrapped in a Java or native code layer that enables its execution on the device. Development is primarily conducted by using tools that allow compiling, building, testing, and debugging the code. Compiling Java-based code requires the use of the Java Development Kit (JDK), while the Android Software Development Kit (SDK) provides the tools necessary to package the application.

Build systems and dependency management. Build systems auto-mate and ease the pipeline by managing dependencies, compilation phases, and packaging. The standard build system for Android is Gradle, which was used by 95% of Android apps in 2022, according to Liu et al. [10]. These systems are highly configurable, which introduces high variability in build tasks. A primary function of modern build systems is dependency man-agement. Applications often consist of more than 50% third-party code [24]. Consequently, the dependency graph can grow exception-ally large due to transitive dependencies. Libraries can be specified using pinned versions, version ranges, or simply the latest release and the build system is responsible for resolving and fetching these dependencies based on the provided requirements. Dependency resolution works on the complete dependency graph, including

2https://www.android.com/.

transitive dependencies, and can encounter conflicts. Dynamic con-flict resolution policies can lead to inconsistent version selection, introducing a significant source of build non-determinism [15].

Android artifacts. In Android, compilation of an application re-sults in a binary artifact, the Android Package (APK). The APK is used to distribute and install the app into the devices, and contains necessary information for the app execution. At its core, an APK is a compressed archive containing the compiled code, the resources and assets of the app, and some metadata. Its binary representation depends on packaging details such as file ordering and compression. The distribution phase requires APKs to be signed, a mandatory Android prerequisite for installation. The APK signature is obtained by encrypting with asymmetric cryptography the hash digest of the unsigned artifact. The signature and the corresponding certificate are attached to the APK, and they are used to verify and compare APKs.

## 3.2 F-Droid ecosystem

F-Droid is a community-maintained distribution of FOSS apps on Android, consisting of two components: a package manager (the F-Droid client app) and an app repository (a hosted collection of APKs). Unlike commercial platforms such as the Google Play Store, F-Droid focuses on providing a transparent, privacy-respecting environment that leaves users in full control of their devices. As a third-party app store, it acts as an intermediary; the client app fetches metadata from the repository, and manages the installa-tion and lifecycle of apps on the device. The F-Droid project ensures trust by rebuilding apps from their source code—rather than accept-ing pre-compiled binaries—and explicitly flagging “anti-features” such as non-free or tracking software.

F-Droid data. Each app of F-Droid’s repository is described by a YAML file in the metadata directory of fdroiddata, Listing 1 shows the general structure. Attributes range from general app information to build-specific instructions. The Builds key contains app versions: every release must have a version name, a unique version code in the app scope and a commit reference, that can be either a hash or a tag. The build process of each release can be customized to suit more complex set-ups, for instance by defining bash commands to install additional specific dependencies, such as the required JDK.

F-Droid server. App lifecycles are managed by fdroidserver. The build command loads app metadata, applies version-specific configurations and performs the build. Prior to compilation, the scanning step enforces F-Droid policy by inspecting the source code and failing if requirements are unmet. The checks cover the presence of pre-built libraries, proprietary or non-free code patterns, and the sources used to fetch dependencies. For Gradle-based builds, the system is configured to use the gradlew-fdroid wrapper, a custom utility that ensures the use of specific Gradle versions, and checks their integrity by verifying the checksum. A successful build yields the artifacts, specifically the APK and the build log. The build can be performed either locally or on a virtualized build server using the --server flag. When this flag is applied, the host machine starts a Vagrant virtual machine (the build server) from a basebox, uploads the necessary data (e.g., metadata, libraries, and

[Source page 4]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

1 WebSite: https://example.f-droid.app

2 SourceCode: https://gitlab.com/APPLICATION_UPSTREAM/

ExampleCom

3

4 RepoType: git

5 Repo: https://gitlab.com/APPLICATION_UPSTREAM/

ExampleCom

6 Binaries: https://gitlab.com/APPLICATION_UPSTREAM/

ExampleCom/-/releases/v

7

8 Builds:

9 - versionName: '1.0'

10 versionCode: 123

11 # Use the commit hash which the App should be

built from

12 commit: d94b5f7ec7c6d7602c78a5e9b8a5b8c94d093eda

13 # Where build.gradle is:

14 subdir: app

15 sudo:

16 - echo "deb https://deb.debian.org/debian trixie

main" > /etc/apt/sources.list.d/trixie. list

17 - apt -get update

18 - apt -get install -y -t trixie openjdk -21-jdk -

headless

19 - update -alternatives --auto java

20 gradle:

21 - yes

22

23 # The keys to be used for signing the APK

24 AllowedAPKSigningKeys: aaaaaaaaaaaaaaaaaaaa

## Listing 1: App metadata template

source code), and initiates the build. The host uses the --on-server flag to notify the guest environment that the process is executing within an isolated, single-use VM. F-Droid provides provisioning scripts that generate a Debian basebox, which serves as a standard, disposable environment for each build. Because major Debian re-leases ship with a specific default Java version, updating the F-Droid basebox to a new Debian major release may alter the default Java environment. At the time of writing, the latest F-Droid server release is version 2.4.3, which utilizes Debian 13 Trixie with support for Java 21.

Packages listing. To list all available packages, F-Droid provides JSON-structured index files containing general and version-specific metadata. The indexes are split between the main repository, which populates the mobile client and website by default, and an archive. This archive serves as a legacy repository and must be explicitly enabled in the mobile client to be displayed.

## 3.3 Reproducible builds

The Reproducible Builds project aims to increase the adoption of bitwise reproducibility in the FOSS community. Many recognized projects such as Debian, NixOS and F-Droid are actively involved, advocating for the widespread availability of reproducible software. The term “reproducibility” in the context of software builds refers to the property of being able to recreate a process or an artifact multiple times with identical outputs. This concept applies both to the configuration of build environments and to the artifacts they produce. In general, a build environment is reproducible when it is defined so that it can be deterministically recreated, with ex-actly the same configurations, components and variables. Build reproducibility encompasses two related but distinct properties:

rebuildability and bitwise reproducibility. An app is rebuildable if it is possible to create the artifact, and it is bitwise reproducible if artifacts generated in independent build executions are bit-by-bit identical. These properties are important for software preservation and security: the former ensures software is preserved in time, en-abling later auditing, while the latter increases trust in the software supply chain by means of third-party verification of distributed artifacts. Meaningful verification requires consistent source code and deterministic build instructions to guarantee identical binaries across varying environments.

Reproducibility in F-Droid. F-Droid supports reproducible builds through two mechanisms, depending on app metadata. Apps explicitly marked as reproducible are verified during the build process. This requires either a URL to the upstream binary artifact or the inclusion of signing keys and signature files, enabling an automatic comparison between the locally built artifact and the upstream version. If reproducibility fails at this stage, the app is not published. An independent verification server tests all apps post-publication, including those already verified during the build process. This ser-vice rebuilds applications from source, compares the resulting arti-facts with those distributed in the repository, and publishes repro-ducibility logs. Although officially described as a work in progress, the verification server has been operational since 2018 and main-tains an extensive history of reproducibility logs. Verification results are distributed as JSON files, both as a global list per package and as individual test records. Each test log includes the verification date, outcome, and any associated error messages. For failed tests, a separate Diffoscope3 report provides a detailed analysis of the differences. Resource-intensive packages may be explicitly marked as ignored and are excluded from verification.

## 4 Methodology

The two research questions introduced in Section 1 study build reproducibility at different times: over time, from historical data, and in time, by rebuilding fixed package versions and re-testing their bitwise reproducibility. We run the latter study on a subset of the catalog only—the packages last known to be bitwise reproducible. We refine the two questions into the following sub-questions, which the remainder of the paper answers in turn:

• RQ1.1: How does bitwise reproducibility evolve over time? • RQ1.2: Do new versions of apps remain reproducible? • RQ2.1: Are historically-bitwise-reproducible apps rebuildable today? • RQ2.2: What are the causes of rebuild failures? • RQ2.3: Are rebuilt apps yielding identical binaries compared to the historical builds?

## 4.1 Data collection

To create our dataset, we collected data from the F-Droid app catalog and reproducibility logs. We downloaded the index files of the repository and the archive on 17 February 2026. We flattened and merged both indexes into a comprehensive dataset containing package data such as version

3https://diffoscope.org/.

[Source page 5]

Understanding Build Reproducibility in the F-Droid Ecosystem ACM REP ’26, July 20–22, 2026, Delft, Netherlands

codes and publication dates. We then enriched this dataset with metadata from fdroiddata, incorporating build-specific attributes for each version, such as the binaries URL. We identified a discrepancy where 61 packages existed only in the metadata and 245 only in the index (accounting for 0.35% of the total). The metadata contains the full historical list of packages ever published, while the index contains only the subset that can still be retrieved from the app page. The missing index entries correspond to packages that were never published to the website because of build failures or reproducibility issues; they remain listed in the metadata, marked as disabled, but are not shown in the client. Some apps have been renamed over time, leaving an entry in the index without any correspondence in the metadata. F-Droid provides a list of reproducibility data as a JSON file on the verification server page, but we chose to crawl4 every version log individually, since we found that the index was missing some entries. We built our dataset of reproducibility logs and integrated it into the previous dataset. We found 5309 packages with duplicate reproducibility logs. We removed the duplicates, keeping the earliest attempts for the historical analysis, to better represent the status in the past, and the most recent attempts for the build reproducibility experiment, to avoid considering packages that regressed (more details can be found in Section 5.1). The final dataset consisted of 80 139 package versions. Further refinement of the experiment’s dataset involved filtering out packages with missing reproducibility data (44 967) or marked as non-reproducible (16 263), as well as removing those marked as disabled (12)—as this status implies they were not buildable by F-Droid in the first place—and packages whose metadata lacked the RepoType field (42), which is required to determine the appropriate version control system to retrieve the source code. The rebuild dataset comprised 18 904 package versions.

## 4.2 Historical data analysis

We analyzed historical trends in bitwise reproducibility across pack-age versions. First, we assessed data availability by quantifying missing logs and their distribution. For packages with available data, we examined version histories and release dates to compute the reproducibility rate, defined as the ratio of reproducible pack-ages to the total in each time slice. For each interval, we determine a package’s status from its latest release, i.e., the version a typical user would rely on at that time. To evaluate the persistence of bitwise reproducibility, we de-fine reproducibility capacity as the number of packages that were (bitwise) reproducible at least once, and observed reproducibility as those reproducible at a given time; their difference represents regressions. We further analyzed reproducibility transitions, ex-cluding missing data and considering only observed status changes. We classified packages into six archetypes grouped by stabil-ity: (i) stable—status unchanged (always reproducible or never re-producible); (ii) semi-stable—at most two transitions (regressed, regressed but fixed, improved); and (iii) unstable—more than two transitions (volatile, with repeated oscillations).

4Using the reference URL https://verification.f-droid.org/<package-name>_<version-code>.apk.json.

## Table 1: Infrastructure operating system lifecycle with corre-sponding F-Droid server version tag.

OS version Time period Server tag

Debian 9 (Stretch) Prior to 03 Sep 2021 2.1.2 Debian 11 (Bullseye) 03 Sep 2021 – 13 Mar 2024 2.2.2 Debian 12 (Bookworm) 14 Mar 2024 – 17 Jan 2026 2.4.3 Debian 13 (Trixie) 18 Jan 2026 – Present 2.4.35

## 4.3 Rebuilding historical applications

To answer RQ2.1, we rebuilt apps from the F-Droid catalog to verify their rebuildability. We relied on the VM-based configuration of F-Droid server, which ensures clean builds, and ran it on a cloud backend so that multiple builds could proceed in parallel. Each app must be compiled in an environment as close as possible to the original one (including the Java version) to be meaningfully tested for reproducibility. Achieving this required modifying both the F-Droid server source code and the virtual machine images, as the rest of this section describes: identifying the Debian basebox to use for each app, repli-cating the app legacy build environment, and aligning the build process with that environment.

4.3.1 Debian version identification. Each Debian release ships with a default JDK version, which is the one F-Droid uses for its builds. An incompatible JDK can cause build or reproducibility failures. For this reason, it is important to select the correct basebox, which also determines the Java version. However, F-Droid keeps no explicit record of this: each app is simply built in the environment active when it was published. F-Droid maintainers periodically update the Debian version used for the basebox. According to the history of fdroidserver, in the considered time span, four different Debian releases were used: Stretch (9), Bullseye (11), Bookworm (12), and Trixie (13). We therefore infer the basebox of each app from its publication date, using the time intervals shown in Table 1. This ignores the gray areas around Debian transitions, but approximates the original environment well enough to rebuild a large number of apps without manually checking each one. This heuristic occasionally fails to identify the correct version, in particular for packages published around the transition dates, which may have been built with different baseboxes due to pro-cessing delays. Additionally, some apps’ metadata specified custom commands that assumed certain configurations in the build server that were not compatible with the identified basebox. In those edge cases, we manually checked the logs to identify the correct require-ments and retried the build by explicitly setting the basebox to use.

4.3.2 Legacy environment replication. Since we considered only packages with successful reproducibility logs, the oldest in our sample dates from 2018. Recreating an environment this old is challenging: the source code may no longer be compatible with current tooling, and any substantial deviation from the original

5For provisioning, we used revision bc3d22f4b2ba0dac595966e4d32acb23349ace37 since there was no explicitly tagged version.

[Source page 6]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

**Figure 1: Comparison between F-Droid build process and our customization.**

![Figure 1](articles/a08/images/a08-001.png)

environment can break reproducibility. We therefore provisioned one basebox per Debian release directly from the corresponding Debian image, using the server provisioning scripts mapped from versions in Table 1. Adapting these scripts to our cloud backend required a few fixes: retaining packages that the minimal-image scripts purge but that our cloud VMs need, pulling packages from archive.debian.org for the archived Debian 9 and 11 releases (in-cluding working around expired certificates), and downloading the SDKs during provisioning on Debian 9, whose scripts assumed Vagrant shared folders, a feature unavailable in our cloud.

4.3.3 Build process customization. When invoked with --server, the build command delegates execution to a VM and, by default, uploads its own source code along with the required metadata and libraries. This is problematic for legacy environments: the latest F-Droid server code does not even run on the Python 2 default of Debian 9. To work around this, we cloned each server release separately and modified the build command to upload the ver-sion matching the identified Debian release (Table 1), so that the fdroidserver running in the VM matches its target environment. Figure 1 illustrates the differences between the F-Droid build pro-cess and our customization. Two further adjustments let legacy servers accept current data. Because the build command parses the entire, ever-growing meta-data file before selecting a single version, newer fields or formats can make an old server reject an otherwise-valid historical build; we relaxed the parsers of legacy versions to tolerate these non-build-related changes. We also handled the Gradle wrapper as each release expected, copying it from the matching server clone, since Debian 9 and 11 did not pre-provision it in the basebox.

## 4.4 Build failures evaluation

We determined build-failure causes by applying regular-expression heuristics to the log files. We designed these expressions incremen-tally, inspecting samples of logs by hand and identifying common patterns for the most frequent causes of failure. We then organized the causes into a taxonomy and used it to analyze the distribution of failures and the most common issues that arise when rebuild-ing historical applications. We grouped the various errors into six categories. Two categories refer to unavailability of software; in

particular, missing dependencies comprises all errors related to the unavailability of components, while missing source code represents the unavailability of an app’s source code. The other categories focus on build errors: compilation errors of any nature, component version mismatches, which refer to failures caused by incompati-ble versions, and build environment errors, which identify failures caused by limitations in the environment (e.g., process out of disk space or memory). The other category contains the remaining errors that do not fit into the other categories.

## 4.5 Bitwise reproducibility verification

We assessed bitwise reproducibility with the embedded verification where available, and tested the remaining packages with the verify command of the F-Droid server. F-Droid server does not retain the APKs produced by failed builds, whether due to an actual build failure or a post-build issue (e.g., missing upstream binaries for reproducibility comparison). We therefore modified the F-Droid server to retain the APK even when a build fails, to ensure that we could test all packages for bitwise reproducibility. To further understand the causes of reproducibility failures, we generated Diffoscope reports and performed a qualitative analysis by inspecting the reports of 20 packages randomly sampled from the set of reproducibility failures. We also analyzed a random sample of 20 Diffoscope outputs from the historical reproducibility logs to compare the causes of failures between the historical and rebuilt packages, and determine whether the same issues persist or if new ones arise upon rebuilds.

## 5 Results: historical data analysis

In this section, we present the results of the analysis of the historical data on reproducibility in F-Droid.

## 5.1 RQ1.1: How does bitwise reproducibility evolve over time?

To understand the historical trend of reproducibility within the F-Droid repository, we first examined the annual distribution of reproducibility data.

[Source page 7]

Understanding Build Reproducibility in the F-Droid Ecosystem ACM REP ’26, July 20–22, 2026, Delft, Netherlands

**Figure 2: Yearly distribution of reproducibility data and the percentage of missing data.**

![Figure 2](articles/a08/images/a08-003.png)

As illustrated in Figure 2, while data gaps are prevalent in older packages, a sharp decline in missing data during 2021–2022 corre-lates with a simultaneous increase in ignored builds. This suggests the verification server lacked the computational capacity and his-torical coverage of the primary build server in the past, while in 2025 it became able to cover the vast majority of the packages. We then investigated the presence of duplicate reproducibility logs. While recent duplicate attempts occurred close in time, 4878 packages published prior to 2021 registered a second attempt on a single day in 2021. Because reproducibility tests systematically generated Diffoscope artifacts only from 2021 onward, we hypothe-size that the entire repository was retested to retroactively provide these comparisons for all packages. Notably, the two verification attempts yielded different results in many cases. Figure 3 compares the app reproducibility rates of the first and second attempts over time. To compute these rates, we treated each month as a snapshot of the repository, evaluating the status of the latest release for each app; if an app had no new release in a given month, its previous status was carried forward. The upward slope observed between 2016 and 2018 can be at-tributed to two factors: F-Droid’s increasing effort to encourage reproducible builds, and temporal proximity. Rebuilds executed closer to their original release are more likely to fetch identical dependencies and build environments, thereby achieving higher reproducibility rates. Observing the results from the rebuild in 2021, it would seem that F-Droid unintentionally conducted a study on reproducibility in time. According to the latest results, the rate of reproducibility dropped to zero for packages prior to the first quarter of 2018, suggesting that all applications three or more years old became unreproducible. However, we suspect that this drop could be partly caused by changes in the verification criteria, particularly a tooling update, which may have introduced incompatibilities with older packages and caused them to incorrectly fail the reproducibility test.

**Figure 3: Monthly trend of reproducibility rate over time, comparing the results of the first and second attempts. For each month, reproducibility of an app is represented by its latest version’s reproducibility result.**

![Figure 3](articles/a08/images/a08-004.png)

**Figure 4: Monthly trend of reproducibility capacity versus observed status.**

![Figure 4](articles/a08/images/a08-005.png)

## 5.2 RQ1.2: Do new versions of apps remain reproducible?

We analyzed the behavior of reproducibility across new versions of the same app to understand whether an app that is reproducible at a given time remains so across all its versions. Figure 4 shows the trend of reproducibility capacity compared to observed reproducibility over time, and highlights the regression gap. We can observe a general positive trend in both metrics, with the gap tending to be quite stable overall. We also address the stability of reproducibility status by cat-egorizing apps into archetypes, based on reproducibility transi-tions across new versions. The distribution of apps in the different archetypes is shown in Figure 5. The majority of apps (66%) are stable, i.e., they are either never or always reproducible, the latter being the most common archetype. We observe a positive trend in the behavior of apps, with reproducibility fixes being more common than regressions. Around 18.5% of the apps have had reproducibility issues in their version history but are currently reproducible, while only 3.5% regressed and are currently broken. The remaining 11%

[Source page 8]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

**Figure 5: Archetype distribution of reproducibility stability.**

![Figure 5](articles/a08/images/a08-006.png)

showed an unstable behavior, changing status multiple times in their lifetime.

## 6 Results: build reproducibility in time

In this section, we answer the second subset of research questions by presenting the results of our package rebuilds and verification for bitwise reproducibility. The sample we used to assess rebuildability consists of the pack-ages that were historically bitwise reproducible, as the ultimate goal of rebuilding them is to assess whether they are still bitwise reproducible today.

## 6.1 RQ2.1: Are historically-bitwise-reproducible apps rebuildable today?

To assess current rebuildability, we attempted to rebuild each pack-age version in our reproducible sample using the legacy-aware build pipeline described in Section 4.3.2. Overall, we successfully rebuilt 15 831 out of 18 904 packages, corresponding to an 83.7% rebuild success rate. Since the sample is composed of package versions that were historically reproducible, these failures indicate that reproducibility in the past does not nec-essarily imply rebuildability in the present: even when the build recipe was once sufficient to reproduce the artifact, the build may later become impossible to complete due to ecosystem and infras-tructure drift. In the following, we break down the failures by their observed causes and quantify their prevalence.

## 6.2 RQ2.2: What are the causes of build failures?

These results have been achieved through multiple cycles of re-builds, in which we identified and fixed external issues that were causing build failures. The build process of apps with binaries in metadata includes a reproducibility verification step; in this case, F-Droid server treats a verification failure as a failed build. This can occur either when the artifact is not bitwise reproducible or when the upstream binaries fail to be retrieved. We consider those cases as successful for re-buildability purposes, because the build process is able to complete and the failure is related to bitwise reproducibility, which is the focus of the next research question. We encountered build failures due to scanning errors that may have been caused by our pairing of fdroidserver source code with

**Figure 6: Quarterly distribution of build errors with percent-age of rebuild failures in each interval.**

![Figure 6](articles/a08/images/a08-007.png)

environments, because scanning policies have been updated over time, for instance narrowing the list of allowed source repositories for dependencies resolution. The number of apps affected by this issue is limited—about 300 packages, accounting for around 1.5% of the total—and we rebuilt them by relaxing the scanning policy. Other build failures were caused by environment-related issues, such as a wrong Java version or Debian distribution. There is a slight gray area around environment transitions that makes the time-based heuristic less accurate, and we tried to fix this issue by manually identifying the correct basebox for the affected packages. We retried building 34 packages by explicitly setting the Debian version to use, and we were able to successfully rebuild 20 of them, most of which were published around the transition date from Debian 11 to Debian 12 and from Debian 12 to Debian 13. The packages that still failed were mostly distributed across time with no clear correlation with the transition dates. Figure 6 shows the distribution of build failures by cause, high-lighting missing dependencies as the predominant cause, account-ing for around 76% of failed packages. The second most common cause is the impossibility of retrieving the source code at all, ac-counting for 10% of the failures. Our methodology goes beyond what a typical user would do, by using time-related heuristics to recover a build environment that is as close as possible to the original one, and by manually fixing edge cases. This allows us to rebuild apps that would otherwise fail due to F-Droid’s build tooling and policies in time. However, fetching dependencies and source code is subject to third-party availability, which is outside our control. Therefore, we consider these two dependency-related causes as true build failures and not as issues related to our methodology, because they reflect the reality of the difficulty of recovering the original build environment, a necessary condition to rebuild the app and test its reproducibility. The percentages of failed rebuilds, shown in Figure 8, suggest that rebuildability degrades with the age of the package version. Rebuild failures are generally more common for older releases; long-term rebuilds are more sensitive to the availability of external inputs than to the build process alone.

[Source page 9]

Understanding Build Reproducibility in the F-Droid Ecosystem ACM REP ’26, July 20–22, 2026, Delft, Netherlands

**Figure 7: Number of packages with successful reproducibility test compared to historically reproducible and rebuilt pack-ages.**

![Figure 7](articles/a08/images/a08-008.png)

## 6.3 RQ2.3: Are rebuilt apps yielding identical binaries compared to the historical builds?

Among the rebuilt 15 831 packages, 6348 were verified within the rebuild, while the remaining were separately tested with the verify command. The embedded verification encountered 220 failures, accounting for 3.4%. Successfully built packages that failed because of missing up-stream binaries (143 packages) were still candidates for reproducibil-ity testing, since the unavailability of binaries does not mean they are not reproducible (and F-Droid has kept a copy of the binaries). We tested them separately, obtaining a success rate of 90%. Overall, we found 94% of the successfully rebuilt package ver-sions to still be bitwise reproducible. Figure 7 presents the distribu-tion of historically reproducible, rebuilt, and currently reproducible packages, while Figure 8 shows the rebuildability and reproducibil-ity rates, computed against historically reproducible packages, with an overall positive trend as package publication dates are nearer to the rebuild date. These charts confirm that temporal decay is a real concern for rebuildability; however, the similarity of the repro-ducibility and rebuildability curves suggests that, once rebuildabil-ity is achieved, time has little effect on bitwise reproducibility. The analysis of the Diffoscope outputs revealed that categories of current reproducibility failures slightly shifted from the histor-ical ones. In particular, embedded timestamps in the bytecode, a common cause of historical failures, did not appear in any of the current logs. Figure 9 provides an illustrative example of how such timestamp-related differences appear in a Diffoscope output. Since our dataset comprises only packages that were historically bitwise reproducible, we can infer that this issue has been effectively ad-dressed by F-Droid’s verification process. Some of the remaining failures stem instead from dependency version mismatches, as in the case of net.cozic.joplin:2097780, and from embedded version strings, as in com.github.premnirmal. tickerwidget:300900835. Figure 10 shows an excerpt of Joplin’s Diffoscope report: the code addition is likely caused by a different version resolution for the library zip4j. These failures are also present in the historical logs, although less frequently.

**Figure 8: Comparison between the percentage of rebuilt pack-ages and successfully verified packages within the repro-ducible sample. The dashed line illustrates the linear regres-sion trend of the rebuildability curve (with 𝑟= 0.9).**

![Figure 8](articles/a08/images/a08-009.png)

We also found cases in which the choice of JDK version directly affected bitwise reproducibility, as observed for com.DartChecker: 23 and software.mdev.bookstracker:54. In these cases, the Dif-foscope output reveals additional synthetic methods in the bytecode, which are generated by the Java compiler and differ across compiler versions.

## 7 Discussion

Based on our experimental results, we can draw conclusions about the progress made by F-Droid in terms of bitwise reproducibility, and make recommendations on how to improve it further.

## 7.1 Bitwise reproducibility progress in F-Droid

The historical data analysis shows that the bitwise reproducibility rate in the F-Droid app ecosystem has steadily increased over time. This may be due to internal efforts by F-Droid on their reproducibil-ity infrastructure, as well as to the increasing awareness of this objective in the community. The stability archetype analysis shows that app reproducibility, once achieved, is generally well-maintained: packages tend to gain reproducibility over time rather than regressing. Given that we always consider the latest version of an app to evaluate the overall reproducibility rate of the F-Droid app ecosystem, this means that unmaintained apps contribute to a large extent to the remaining gap in reproducibility, preventing it from reaching a higher rate.

## 7.2 Rebuildability as a foundation

Our experimental findings show that bitwise reproducibility holds up in time provided we can successfully rebuild apps, but this precon-dition is difficult to maintain. Looking back five years, the number of “reproducible” apps that can still be tested is halved, primarily because rebuilding them has become harder. Android builds de-pend on mutable external registries not designed for long-term archiving, as evidenced by frequent missing dependencies. More-over, many apps cannot be rebuilt because their source code is no longer available.

[Source page 10]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

## 704 B

Offset 170, 15 lines modified Offset 170, 15 lines modified

170 ················catch·(PackageManager$NameNotFoundExceptio n·ex5)·{} 170 ················catch·(PackageManager$NameNotFoundExceptio n·ex5)·{} 171 ············} 171 ············}

172 ············catch·(PackageManager$NameNotFoundException·ex 6)·{} 172 ············catch·(PackageManager$NameNotFoundException·ex 6)·{} 173 ········} 173 ········}

174 ········catch·(PackageManager$NameNotFoundException·ex7)·{ } 174 ········catch·(PackageManager$NameNotFoundException·ex7)·{ } 175 ········final·StringBuilder·sb·=·new·StringBuilder(); 175 ········final·StringBuilder·sb·=·new·StringBuilder(); 176 ········sb.append(versionName); 176 ········sb.append(versionName); 177 ········sb.append("#6a52aa2ba·(built·02/05/21·10:49:23)"); 177 ········sb.append("#6a52aa2ba·(built·30/05/21·12:00:25)"); 178 ········return·sb.toString(); 178 ········return·sb.toString(); 179 ····} 179 ····} 180 ···· 180 ···· 181 ····public·final·int·getApplicationVersionNumber()·{ 181 ····public·final·int·getApplicationVersionNumber()·{ 182 ········int·versionCode·=·0; 182 ········int·versionCode·=·0; 183 ········try·{ 183 ········try·{

184 ············final·BibleApplication$Companion·companion·=·B ibleApplication.Companion; 184 ············final·BibleApplication$Companion·companion·=·B ibleApplication.Companion;

## smali/net/bible/service/common/CommonUtils.smali

Offset 401, 15 lines modified Offset 401, 15 lines modified 401 ····:goto_0 401 ····:goto_0 402 ····new-instance·v1,·Ljava/lang/StringBuilder; 402 ····new-instance·v1,·Ljava/lang/StringBuilder; 403 ····invoke-direct·{v1},·Ljava/lang/StringBuilder;-><init>()V 403 ····invoke-direct·{v1},·Ljava/lang/StringBuilder;-><init>()V

404 ····invoke-virtual·{v1,·v0},·Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder; 404 ····invoke-virtual·{v1,·v0},·Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder; 405 ····const-string·v0,·"#6a52aa2ba·(built·02/05/21·10:49:23)" 405 ····const-string·v0,·"#6a52aa2ba·(built·30/05/21·12:00:25)"

406 ····invoke-virtual·{v1,·v0},·Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder; 406 ····invoke-virtual·{v1,·v0},·Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

407 ····invoke-virtual·{v1},·Ljava/lang/StringBuilder;->toString()Ljava/lang/String; 407 ····invoke-virtual·{v1},·Ljava/lang/StringBuilder;->toString()Ljava/lang/String; 408 ····move-result-object·v0 408 ····move-result-object·v0

Generated by diﬀoscope 238

**Figure 9: Historical Diffoscope output for net.bible.android.activity:400 showing an embedded date in source code.**

![Figure 9](articles/a08/images/a08-010.png)

## 22.2 KB

## 22.1 KB

cute((Object)new·AddStreamToZipTask$AddStreamToZipTaskPara meters(inputStream,·zipParameters,·this.buildConfig())); 294 ············return; 295 ········}

296 ········throw·new·ZipException("input·stream·is·null,·cann ot·create·zip·file"); 297 ····} 298 ····

····public·void·createSplitZipFile(final·List·list,·final· ZipParameters·zipParameters,·final·boolean·splitArchive,·f inal·long·splitLength)·{

····public·void·createSplitZipFile(final·List·list,·final· ZipParameters·zipParameters,·final·boolean·splitArchive,·l ong·splitLength)·{ 282 ········if·(this.zipFile.exists())·{ 300 ········if·(this.zipFile.exists())·{

············throw·new·ZipException("zip·file:·"·+·this.zip File·+·"·already·exists.·To·add·files·to·existing·zip·file ·use·addFile·method"); 301

············throw·new·ZipException("zip·file:·"·+·this.zip File·+·"·already·exists.·To·add·files·to·existing·zip·file ·use·addFile·method"); 284 ········} 302 ········} 285 ········if·(list·!=·null·&&·list.size()·!=·0)·{ 303 ········if·(list·!=·null·&&·list.size()·!=·0)·{ 286 ············this.createNewZipModel(); 304 ············this.createNewZipModel(); 287 ············this.zipModel.setSplitArchive(splitArchive); 305 ············this.zipModel.setSplitArchive(splitArchive); 306 ············final·ZipModel·zipModel·=·this.zipModel; 307 ············if·(!splitArchive)·{ 308 ················splitLength·=·-1; 309 ············} 288 ············this.zipModel.setSplitLength(splitLength); 310 ············zipModel.setSplitLength(splitLength);

289

············new·AddFilesToZipTask(this.zipModel,·this.pass word,·this.headerWriter,·this.buildAsyncParameters()).exec ute((Object)new·AddFilesToZipTask$AddFilesToZipTaskParamet ers(list,·zipParameters,·this.buildConfig()));

311

············new·AddFilesToZipTask(this.zipModel,·this.pass word,·this.headerWriter,·this.buildAsyncParameters()).exec ute((Object)new·AddFilesToZipTask$AddFilesToZipTaskParamet ers(list,·zipParameters,·this.buildConfig())); 290 ············return; 312 ············return; 291 ········} 313 ········}

292 ········throw·new·ZipException("input·file·List·is·null,·c annot·create·zip·file"); 314 ········throw·new·ZipException("input·file·List·is·null,·c annot·create·zip·file"); 293 ····} 315 ····} 294 ···· 316 ····

295

····public·void·createSplitZipFileFromFolder(final·File·fi le,·final·ZipParameters·zipParameters,·final·boolean·split Archive,·final·long·splitLength)·{

317

····public·void·createSplitZipFileFromFolder(final·File·fi le,·final·ZipParameters·zipParameters,·final·boolean·split Archive,·final·long·splitLength)·{

## net/lingala/zip4j/exception/ZipException$Type.class

## javap -verbose -constants -s -l -private {}

Offset 1, 15 lines modified Offset 1, 15 lines modified

1 ··SHA-256·checksum·108a5d7ef276bdcdec0fc7ac1254e41b24de9dc 7c9662e367d5e7448d9b9299c 1 ··SHA-256·checksum·f76b1c48fcafec81eff786e769d7ffc802684ae 99b4a6dc27f2887ac59243052

2 public·final·class·net.lingala.zip4j.exception.ZipExceptio n$Type·extends·java.lang.Enum 2 public·final·class·net.lingala.zip4j.exception.ZipExceptio n$Type·extends·java.lang.Enum 3 ··minor·version:·0 3 ··minor·version:·0 4 ··major·version:·49 4 ··major·version:·49

6 ··this_class:·#2··························//·net/lingala/ zip4j/exception/ZipException$Type 6 ··this_class:·#2··························//·net/lingala/ zip4j/exception/ZipException$Type

7 ··super_class:·#4·························//·java/lang/ Enum 7 ··super_class:·#4·························//·java/lang/ Enum 8 ··interfaces:·0,·fields:·8,·methods:·4,·attributes:·0 8 ··interfaces:·0,·fields:·8,·methods:·5,·attributes:·0 9 Constant·pool: 9 Constant·pool:

10 ···#1·=·Utf8···············net/lingala/zip4j/exception/ ZipException$Type 10 ···#1·=·Utf8···············net/lingala/zip4j/exception/ ZipException$Type

11 ···#2·=·Class··············#1·············//·net/lingala/ zip4j/exception/ZipException$Type 11 ···#2·=·Class··············#1·············//·net/lingala/ zip4j/exception/ZipException$Type 12 ···#3·=·Utf8···············java/lang/Enum 12 ···#3·=·Utf8···············java/lang/Enum

13 ···#4·=·Class··············#3·············//·java/lang/ Enum 13 ···#4·=·Class··············#3·············//·java/lang/ Enum 14 ···#5·=·Utf8···············$VALUES 14 ···#5·=·Utf8···············$VALUES

15 ···#6·=·Utf8···············[Lnet/lingala/zip4j/exception/ ZipException$Type; 15 ···#6·=·Utf8···············[Lnet/lingala/zip4j/exception/ ZipException$Type; Offset 17, 63 lines modified Offset 17, 66 lines modified

17 ···#8·=·Utf8···············Lnet/lingala/zip4j/exception/ ZipException$Type; 17 ···#8·=·Utf8···············Lnet/lingala/zip4j/exception/ ZipException$Type; 18 ···#9·=·Utf8···············FILE_NOT_FOUND 18 ···#9·=·Utf8···············FILE_NOT_FOUND 19 ··#10·=·Utf8···············TASK_CANCELLED_EXCEPTION 19 ··#10·=·Utf8···············TASK_CANCELLED_EXCEPTION 20 ··#11·=·Utf8···············UNKNOWN 20 ··#11·=·Utf8···············UNKNOWN 21 ··#12·=·Utf8···············UNKNOWN_COMPRESSION_METHOD 21 ··#12·=·Utf8···············UNKNOWN_COMPRESSION_METHOD 22 ··#13·=·Utf8···············UNSUPPORTED_ENCRYPTION 22 ··#13·=·Utf8···············UNSUPPORTED_ENCRYPTION 23 ··#14·=·Utf8···············WRONG_PASSWORD 23 ··#14·=·Utf8···············WRONG_PASSWORD

24 ··#15·=·String·············#14············// ·WRONG_PASSWORD

27 ··#18·=·NameAndType········#16:#17········//·"<init>": (Ljava/lang/String;I)V

28

··#19·=·Methodref··········#2.#18·········//·net/lingala/ zip4j/exception/ZipException$Type."<init>":(Ljava/lang/ String;I)V

29

··#20·=·NameAndType········#14:#8·········// ·WRONG_PASSWORD:Lnet/lingala/zip4j/exception/ ZipException$Type; 24

··#15·=·NameAndType········#14:#8·········// ·WRONG_PASSWORD:Lnet/lingala/zip4j/exception/ ZipException$Type;

30

··#21·=·Fieldref···········#2.#20·········//·net/lingala/ zip4j/exception/ZipException$Type.WRONG_PASSWORD:Lnet/ lingala/zip4j/exception/ZipException$Type;

25

··#16·=·Fieldref···········#2.#15·········//·net/lingala/ zip4j/exception/ZipException$Type.WRONG_PASSWORD:Lnet/ lingala/zip4j/exception/ZipException$Type;

31 ··#22·=·String·············#10············// ·TASK_CANCELLED_EXCEPTION

**Figure 10: Generated Diffoscope report for net.cozic.joplin:2097780 showing code differences.**

![Figure 10](articles/a08/images/a08-002.png)

Unlike Nix, whose dependency model achieves rebuildability rates above 99% even for packages several years old [12], the F-Droid infrastructure inherits the weaknesses of the Android ecosystem.

Source code availability. F-Droid recently began updating the source-code references for a subset of apps to point to archived versions in Software Heritage [5, 22]. While this practice has not yet been applied to build metadata, it signals growing awareness of the issue. A concrete step toward preserving rebuildability is to archive build dependencies alongside the source code and use these archives as fallbacks when the originals are no longer available from their hosts. Recommendation 1: Developers should ensure that all source code required at build time—including that of the application being built and all its transitive dependencies—is (i) archived in a long-term repository such as Software Heritage and (ii) automatically retrieved from that archive if it becomes unavailable at the original hosting site.

The cost of under-specified environments. Environmental drift is a major cause of non-rebuildability. Packages built against specific component versions may fail once those components are updated, as with JDKs across Debian releases. Replicating legacy environments and using time-based heuristics (like we did in our experiments) are pragmatic workarounds, but the root cause is that F-Droid does not systematically record the build environment at the time of pub-lication. Explicitly pinning the server version and the environment configuration in the build metadata or logs would improve long-term rebuildability and eliminate the gray areas we encountered during Debian transition periods. Preserving all past build images would enable even higher re-buildability rates, since environmental drift can still cause failures even with a fixed Debian version. If such an endeavor is infeasible for size or cost reasons, an alternative is to use VMs that can be rebuilt reproducibly, for instance by using a NixOS-based image, and by testing the bitwise reproducibility of the VM generation process. Recommendation 2: document and “pin” the exact dependen-cies used and needed by all builds, for both apps and virtual ma-chines. Implementing recommendations (1) and (2) together will go a long way to address rebuildability issues, which we have identified

## as a major cause of non-bitwise reproducibility in the F-Droid app ecosystem.

## 7.3 Security of the verification methods

Reproducible builds in F-Droid already provide a positive security impact when verified during the build process. In this mode, F-Droid checks the bitwise reproducibility of binaries produced and signed by upstream developers; agreement between these two independent entities on the resulting artifacts offers a strong guarantee to end users. Post-publication verification, i.e., using F-Droid’s verification server to check the bitwise reproducibility of binaries produced by F-Droid itself, would provide strong additional guarantees only if the verification server were operated by an entity other than the one that builds the app. This is an official goal of F-Droid’s work on the verification server [6], but independent entities have not yet deployed it. Our experiments show that build reproduction is highly sensitive to environmental drift, which may undermine the effectiveness of third-party verification servers. Providing a means to preserve the build environment in time would be a crucial step toward making it feasible for third parties to deploy their own verification servers and verify independent reproducibility, thereby providing stronger guarantees to end users.

## 8 Threats to validity

## We adopt the terminology of Runeson et al. [20] in this section.

Construct validity. We reconstructed the original build environ-ments with a best-effort policy, using time-based heuristics to infer which JDK version was used for each historical build. Better heuris-tics might yield higher rebuildability and reproducibility rates, but this does not undermine the insight that we infer from our results: that F-Droid’s build environment specification is insufficiently pre-cise to prevent temporal degradation of rebuildability and repro-ducibility. Build failure causes were classified using regular expressions designed incrementally from manual log inspection. We did not formally validate their accuracy (e.g., through inter-rater agreement or a systematic audit of a random sample), so some failures may be misclassified.

## External validity. Our study focuses on a single software distribu-tion, F-Droid, and we do not claim that the specific reproducibility

[Source page 11]

Understanding Build Reproducibility in the F-Droid Ecosystem ACM REP ’26, July 20–22, 2026, Delft, Netherlands

figures generalize beyond this ecosystem. In particular, tooling such as functional package managers has demonstrably better properties for preserving build environments in time. However, we have no reason to believe that our core insight—that build environment degradation is a major driver of reproducibility decay—would not hold in other ecosystems subject to similar environmental drift.

Reliability. We provide all the necessary code and data to re-produce our experiments. However, since a main takeaway of this paper is that build environment degradation impacts both rebuild-ability and, consequently, reproducibility, performing the same experiments later in the future would likely yield worse results.

## 9 Conclusions

Achieving bitwise reproducibility at publication time is a crucial step for software supply chain security, but our study of the F-Droid ecosystem reveals that it is not sufficient for long-term preservation. Although historical data show a positive trend in F-Droid’s overall reproducibility rate, our effort to rebuild 18 904 historically repro-ducible packages revealed significant temporal decay in rebuild-ability. The fact that 94% of successfully rebuilt packages retained their bitwise reproducibility shows that the primary bottleneck is not non-determinism in the build process itself, but rather envi-ronmental drift and the disappearance of source code and external dependencies. Missing dependencies alone caused 76% of the build failures in our study. To mitigate this decay, software distribution infrastructures must evolve to archive all external dependencies alongside the source code and enforce rigorous pinning of historical build environments.

## Data availability

A complete reproducibility package for the work described in this paper is publicly archived and available from Zenodo [14].

## Acknowledgments

We thank the F-Droid project for openly maintaining the data and the infrastructure that made this research possible, and the main-tainers who answered our questions.

[Source page 12]

ACM REP ’26, July 20–22, 2026, Delft, Netherlands Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo

## References

[1] 2023. Reproducible Builds — a set of software development practices that create an independently-verifiable path from source to binary code. https://web.archive. org/web/20231113151826/https://reproducible-builds.org/ [2] Rahaf Alkhadra, Joud Abuzaid, Mariam AlShammari, and Nazeeruddin Moham-mad. 2021. Solar Winds Hack: In-Depth Analysis and Countermeasures. In 2021 12th International Conference on Computing Communication and Networking Technologies (ICCCNT). 1–7. doi:10.1109/ICCCNT51525.2021.9579611 [3] Rahul Bajaj, Eduardo Fernandes, Bram Adams, and Ahmed E. Hassan. 2023. Un-reproducible builds: time to fix, causes, and correlation with external ecosystem factors. Empirical Software Engineering 29, 1 (Nov. 2023), 11. doi:10.1007/s10664-023-10399-4 [4] Giacomo Benedetti, Oreofe Solarin, Courtney Miller, Greg Tystahl, William Enck, Christian Kästner, Alexandros Kapravelos, Alessio Merlo, and Luca Verderame. 2025. An Empirical Study on Reproducible Packaging in Open-Source Ecosys-tems. [5] Roberto Di Cosmo and Stefano Zacchiroli. 2017. Software Heritage: Why and How to Preserve Software Source Code. In iPRES 2017 - 14th International Conference on Digital Preservation. Kyoto, Japan, 1–10. https://hal.science/hal-01590958 [6] F-Droid [n. d.]. F-Droid - Verification Server. Retrieved March 24, 2026 from https://f-droid.org/docs/Verification_Server/ [7] Behnaz Hassanshahi, Trong Nhan Mai, Benjamin Selwyn Smith, and Nicholas Allen. 2025. Unlocking Reproducibility: Automating re-Build Process for Open-Source Software. In 2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE). 3392–3402. doi:10.1109/ASE63991.2025.00280 [8] Mehdi Keshani, Tudor-Gabriel Velican, Gideon Bot, and Sebastian Proksch. 2024. AROMA: Automatic Reproduction of Maven Artifacts. Proc. ACM Softw. Eng. 1, FSE, Article 38 (July 2024), 23 pages. doi:10.1145/3643764 [9] Chris Lamb and Stefano Zacchiroli. 2022. Reproducible Builds: Increasing the Integrity of Software Supply Chains. IEEE Software 39, 2 (March 2022), 62–70. doi:10.1109/MS.2021.3073045 [10] Pei Liu, Li Li, Kui Liu, Shane McIntosh, and John Grundy. 2024. Understanding the quality and evolution of Android app build systems. J. Softw. Evol. Process 36, 5 (April 2024), 20 pages. doi:10.1002/smr.2602 [11] Julien Malka, Stefano Zacchiroli, and Théo Zimmermann. 2024. Reproducibility of Build Environments through Space and Time. In Proceedings of the 2024 ACM/IEEE 44th International Conference on Software Engineering: New Ideas and Emerging Results (ICSE-NIER’24). Association for Computing Machinery, New York, NY, USA, 97–101. doi:10.1145/3639476.3639767 [12] Julien Malka, Stefano Zacchiroli, and Théo Zimmermann. 2025. Does Functional Package Management Enable Reproducible Builds at Scale? Yes. In 22nd Inter-national Conference on Mining Software Repositories. Ottawa, Canada. https: //hal.science/hal-04913007 [13] Maven [n. d.]. Reproducible Central. Retrieved March 13, 2026 from https: //github.com/jvm-repo-rebuild/reproducible-central [14] Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, and Gabriele D’Angelo. 2026. Replication package for: Understanding Build Reproducibility in the F-Droid Ecosystem. https://doi.org/10.5281/zenodo.19217540. Last Accessed: March 22, 2026. [15] Andrew Nesbitt. 2026. Dependency Resolution Methods. Retrieved March 20, 2026 from https://nesbitt.io/2026/02/06/dependency-resolution-methods.html [16] Navin Kumar Parthiban. 2025. Top 10 Best Programming Languages for Android App Development in 2025. Retrieved February 18, 2026 from https://itechindia. co/blog/programming-languages-for-android-app-development/ [17] Manuel Pöll and Michael Roland. 2022. Automating the Quantitative Analysis of Reproducibility for Build Artifacts derived from the Android Open Source Project. In Proceedings of the 15th ACM Conference on Security and Privacy in Wireless and Mobile Networks (San Antonio, TX, USA) (WiSec ’22). Association for Computing Machinery, New York, NY, USA, 6–19. doi:10.1145/3507657.3528537 [18] Georges Aaron Randrianaina, Djamel Eddine Khelladi, Olivier Zendra, and Math-ieu Acher. 2024. Options Matter: Documenting and Fixing Non-Reproducible Builds in Highly-Configurable Systems. In 2024 IEEE/ACM 21st International Conference on Mining Software Repositories (MSR). IEEE, 654–664. https: //ieeexplore.ieee.org/abstract/document/10555868/ [19] Reproducible Builds Project [n. d.]. Reproducible Builds Project. Retrieved March 13, 2026 from https://reproducible-builds.org/ [20] Per Runeson and Martin Höst. 2009. Guidelines for conducting and reporting case study research in software engineering. Empirical Software Engineering 14, 2 (April 2009), 131–164. doi:10.1007/s10664-008-9102-8 Publisher: Springer Science and Business Media LLC. [21] Aman Sharma, Benoit Baudry, and Martin Monperrus. 2026. Causes and Canon-icalization of Unreproducible Builds in Java. IEEE Transactions on Software Engineering 52, 1 (2026), 54–69. doi:10.1109/TSE.2025.3627891 [22] Software Heritage Inclusion commit [n. d.]. Software Heritage Inclusion in F-Droid data. Retrieved March 24, 2026 from https://gitlab.com/fdroid/fdroiddata/-/commit/b2082aee2232794be4aafcc85db314857e4f8cb0

[23] XZ backdoor [n. d.]. CVE-2024-3094. Retrieved March 24, 2026 from https: //nvd.nist.gov/vuln/detail/CVE-2024-3094?ref=thestack.technology [24] Xian Zhan, Tianming Liu, Lingling Fan, Li Li, Sen Chen, Xiapu Luo, and Yang Liu. 2022. Research on Third-Party Libraries in Android Apps: A Taxonomy and Systematic Literature Review. IEEE Transactions on Software Engineering 48, 10 (2022), 4181–4213. doi:10.1109/TSE.2021.3114381
