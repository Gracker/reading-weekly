
[Source page 1]

## BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction

## Ruifeng Tan∗

## Weixiang Hong∗

Jiayue Tang Xibin Lu The Hong Kong University of Science and Technology (Guangzhou) Guangzhou, Guangdong, China The Hong Kong University of Science and Technology Hong Kong SAR, China rtan474@connect.hkust-gz.edu.cn whong719@connect.hkust-gz.edu.cn jtang638@connect.hkust-gz.edu.cn xlubc@connect.hkust-gz.edu.cn

Ruijun Ma Xiang Zheng CALB Group Co., Ltd. Changzhou, China ruijun.ma@calb-tech.com xiang.zheng@calb-tech.com

## Jia Li†

## Jiaqiang Huang†

## Tong-Yi Zhang†

The Hong Kong University of Science and Technology (Guangzhou) Guangzhou, Guangdong, China The Hong Kong University of Science and Technology Hong Kong SAR, China jialee@ust.hk seejhuang@hkust-gz.edu.cn mezhangt@hkust-gz.edu.cn

## Abstract

Battery Life Prediction (BLP), which relies on time series data pro-duced by battery degradation tests, is crucial for battery utilization, optimization, and production. Despite impressive advancements, this research area faces three key challenges. Firstly, the limited size of existing datasets impedes insights into modern battery life data. Secondly, most datasets are restricted to small-capacity lithium-ion batteries tested under a narrow range of diversity in labs, raising concerns about the generalizability of findings. Thirdly, inconsistent and limited benchmarks across studies obscure the effectiveness of baselines and leave it unclear if models popular in other time series fields are effective for BLP. To address these challenges, we propose BatteryLife, a comprehensive dataset and benchmark for BLP. BatteryLife integrates 16 datasets, offering a 2.5 times sample size compared to the previous largest dataset, and provides the most diverse battery life resource with batteries from 8 formats, 59 chem-ical systems, 9 operating temperatures, and 421 charge/discharge protocols, including both laboratory and industrial tests. Notably, BatteryLife is the first to release battery life datasets of zinc-ion batteries, sodium-ion batteries, and industry-tested large-capacity lithium-ion batteries. With the comprehensive dataset, we revisit the effectiveness of baselines popular in this and other time se-ries fields. Furthermore, we propose CyclePatch, a plug-in tech-nique that can be employed in various neural networks. Extensive

∗Authors contributed equally to this research. †Corresponding authors

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. KDD ’25, August 03–07, 2025, Toronto, ON, Canada © 2025 Copyright held by the owner/author(s). Publication rights licensed to ACM. ACM ISBN 978-1-4503-XXXX-X/18/06 https://doi.org/XXXXXXX.XXXXXXX

benchmarking of 18 methods reveals that models popular in other time series fields can be unsuitable for BLP, and CyclePatch consis-tently improves model performance establishing state-of-the-art benchmarks. Moreover, BatteryLife evaluates model performance across aging conditions and domains. BatteryLife is available at https://github.com/Ruifeng-Tan/BatteryLife.

## CCS Concepts

• Information systems →Data mining.

## Keywords

time series; battery; AI for chemistry; materials informatics

ACM Reference Format: Ruifeng Tan, Weixiang Hong, Jiayue Tang, Xibin Lu, Ruijun Ma, Xiang Zheng, Jia Li, Jiaqiang Huang, and Tong-Yi Zhang. 2025. BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction. In Proceedings of Make sure to enter the correct conference title from your rights confirmation emai (KDD ’25). ACM, New York, NY, USA, 13 pages. https: //doi.org/XXXXXXX.XXXXXXX

## 1 INTRODUCTION

Rechargeable batteries are ubiquitous in modern industry, includ-ing electric vehicles, power grids, and portable devices [13, 26, 37]. Nevertheless, batteries inevitably degrade with cyclic operation due to intrinsic electrochemical mechanisms [4, 7, 35]. The degradation causes shorter usable time and may lead to safety issues in the appli-cations [50, 52]. Typically, batteries are deemed at end-of-life when their capacity falls to 80% of the initial, and end-of-life batteries are unsuitable for high-demanding applications like electric vehicles [2, 27, 33]. To ensure more sustainable and safer battery operation, battery engineers/scientists need to conduct degradation tests to measure the battery life during battery optimization and quality control [2, 21, 34]. However, degradation tests are time-consuming since non-linear capacity loss occurs over months to years before

## arXiv:2502.18807v7 [cs.LG] 12 Nov 2025

[Source page 2]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

the end of life. Accurate early prediction of the battery life is thus vital for battery utilization, optimization, and production. Machine learning models have been developed as promising approaches for Battery Life Prediction (BLP) [8, 11, 12, 15, 27, 31, 33, 38, 44, 51, 54, 55]. In early works, battery experts generally made arduous efforts to extract features from the voltage as well as current time series of degradation tests [15, 33] and data of additional tests such as temperature test [53] and acoustic test [20] based on domain knowledge. The extracted features are then fed into classic machine learning models such as Gaussian process regressor to predict the battery life. Recently, with the advent of larger datasets, neural networks have shown advantages over classic machine learning models without requiring deep domain expertise [8, 27, 36, 38, 48, 51]. Despite the success these methods have achieved, they also reveal three issues that impede advances in this field:

• Limited dataset size. As shown in Table 1, the previous largest dataset is BatteryML [50] that offers 381 end-of-life batteries by integrating 7 public datasets [2, 6, 16, 17, 22, 27, 30, 33]. However, this undertaking overlooks several datasets [28, 44, 56] and lacks datasets [5, 21, 40] that are released recently. In this vein, Bat-teryML, whose size is smaller than half of the sum of existing datasets, fails to provide comprehensive insights into modern battery life data. • Limited data diversity. According to Table 1, most existing battery life datasets offer only lithium-ion (Li-ion) batteries with one format, one chemical system, one operation temperature, and several charge/discharge protocols. The BatteryML [50] and ISU_ILCC [21] offer great diversity in charge/discharge protocols, but their diversity in other aspects is still limited. Researchers [27] have observed that models validated on various charge protocols may be ineffective in learning varying discharge protocols. This raises concerns about the generalizability of findings derived from datasets with limited diversity. Furthermore, the limited diversity results in a lack of data needed to inform broader battery research directions. • Inconsistent and limited benchmarks. Existing works [8, 11, 12, 15, 27, 33, 44, 51, 54, 55] generally evaluate models using different datasets and varied experimental setups (e.g. different baselines and data preprocessing). Additionally, these studies utilize data spanning different numbers of cycles to predict bat-tery life, ranging from a single cycle [11] to one hundred cycles [33, 51], leading to inconsistent task settings. Moreover, current benchmarks often adopt a limited set of classic baselines (e.g. vanilla recurrent neural networks). This lack of a consistent and comprehensive benchmark complicates the evaluation of base-lines in this field and leaves it uncertain whether models that are popular in other time series fields (e.g. weather, traffic, and electricity) are effective for BLP.

To address these issues, we propose BatteryLife, a comprehen-sive dataset and benchmark for BLP. From a dataset perspective, BatteryLife stands out as the largest and most diverse battery life dataset by integrating 16 datasets. Specifically, BatteryLife is 2.5 times the size of BatteryML [50] in terms of battery number, cover-ing 90,000 samples. Remarkably, BatteryLife furnishes unparalleled diversity, delivering 4 times format, 11.8 times chemical system, 1.8

**Figure 1: Partial cycling data (voltage and current time series) from three batteries with the same specifications tested under a protocol.**

![Figure 1](articles/a72/images/a72-001.png)

times operation temperature, and 2.2 times charge/discharge pro-tocol compared to BatteryML [50]. Notably, BatteryLife pioneers as the first work that releases zinc-ion (Zn-ion) and sodium-ion (Na-ion) battery life datasets, and additionally offers large-capacity Li-ion batteries that are tested by the battery manufacturer (i.e., CALB Group Co., Ltd.). The formidable diversity challenges the model’s capability to learn essential mappings from early data to life and allows inspiration for the data mining community and a broader battery community. With respect to benchmark, BatteryLife provides a unified ex-perimental setup and supports BLP across cycles ranging from one to one hundred, covering a wide range of application scenarios. Moreover, BatteryLife serves as a comprehensive benchmark for BLP. It encompasses methods popular in this and other time series fields. Additionally, motivated by the patching technique [29] and the inherent characteristics of degradation tests, we propose Cy-clePatch, a plug-in technique for modeling degradation test data. As illustrated in Figure 1, for batteries with the same specifications, voltage and current time series exhibit similar patterns across cycles within a protocol. This observation motivates us to treat each cycle as a token in CyclePatch, explicitly capturing recurring patterns in degradation tests. Furthermore, Figure 1 demonstrates that cycling data from batteries with different life labels show discriminative characteristics, both in terms of cycles of the same number and variance across cycles. Thus, CyclePatch employs an intra-cycle encoder to model the complex interactions among variables within each cycle. In this framework, CyclePatch generates informed repre-sentations for each cycle, on which an inter-cycle encoder is applied to learn effective patterns across cycle tokens. Through extensive experiments of 18 methods, we reveal that some techniques widely adopted in other time series fields are inappropriate for BLP. Addi-tionally, models consistently achieve improved performance when CyclePatch is integrated. Moreover, the intricacies of achieving

[Source page 3]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

**Table 1: Data statistics of battery life datasets. In this paper, a chemical system is a combination of cathode, anode, and electrolyte, and a protocol indicates one set of charge and discharge configurations adopted during cycling.**

Dataset Battery Number Format Chemical System Operation Temperature Protocol Data Source Battery Type Year CALCE [10, 47] 13 1 1 1 2 Lab test Li-ion 2013 HNEI [6] 14 1 1 1 2 Lab test Li-ion 2018 MATR [2, 33] 169 1 1 1 81 Lab test Li-ion 2019,2020 UL_PUR [16, 17] 10 1 1 1 1 Lab test Li-ion 2020 SNL [30] 50 1 3 3 23 Lab test Li-ion 2020 MICH_EXP [28] 18 1 1 3 6 Lab test Li-ion 2021 MICH [44] 40 1 1 2 2 Lab test Li-ion 2021 RWTH [22] 48 1 1 1 1 Lab test Li-ion 2021 HUST [27] 77 1 1 1 77 Lab test Li-ion 2022 Tongji [56] 108 1 3 3 6 Lab test Li-ion 2022 BatteryArchive [1] 139 3 8 6 36 Lab test Li-ion 2024 Stanford [5] 41 1 1 1 1 Lab test Li-ion 2024 XJTU [40] 23 1 1 1 2 Lab test Li-ion 2024 ISU_ILCC [21] 240 1 1 1 202 Lab test Li-ion 2024 BatteryML [50] 381 2 5 5 186 Lab test Li-ion 2024 BatteryLife 990 8 59 9 421 Lab test; Industrial test Li-ion; Zn-ion; Na-ion 2025

effective BLP are further disclosed via evaluations across aging conditions and domains. Our main contributions are summarized as follows:

• The largest battery life dataset: BatteryLife offers 90,000 sam-ples from 990 batteries, which is 2.5 times the size of the previous largest one. The unprecedented dataset size allows researchers to generate practical insights into battery life data by making advances on BatteryLife. • The most diverse battery life dataset: BatteryLife contributes the most diverse dataset with considerable increases in all diver-sity aspects as mentioned above. BatteryLife also presents the first dataset that contains lab-tested Li-ion, Na-ion, and Zn-ion batteries as well as industry-tested large-capacity Li-ion batteries. The unparalleled diversity of BatteryLife requires models that are capable of learning fundamental patterns for BLP. Moreover, the diversity allows advances in BatteryLife to inform the data mining community and a broader battery community. • A comprehensive benchmark for BLP: BatteryLife is a com-prehensive benchmark that provides fair comparisons of a se-ries of popular baselines. In addition, BatteryLife introduces Cy-clePatch that is a plug-in technique for BLP. By benchmarking 18 models, we offer valuable insights into their effectiveness, shedding light on the intricacies of achieving accurate early BLP.

2 PRELIMINARIES 2.1 Degradation Test

Traditionally, battery life is measured via degradation tests con-sisting of repeated cycles, where one cycle is composed of a charg-ing and discharging period. The degradation tests are performed following pre-set charge and discharge protocols in temperature-controlled environmental chambers, whereas the protocols and operation temperature are set according to specific interests. In Figure 2, we show partial cycling data of four batteries. It can be observed that cycling data are time series, in which fundamental signals are voltage (𝑉) and current (𝐼). It should be noted that, for any time step, either V or I is controlled by preset protocols, while the uncontrolled one (I or V) can respond to the battery internal

state. The capacity is computed as

𝑄𝑖= ∫𝑡2

𝑡1 |𝐼| 𝑑𝑡. (1)

By using this equation, we can compute the charge or discharge capacity within a time region for a cycle. When 𝑡1 and 𝑡2 are the start and end time of a charging or discharging period, the 𝑄𝑖is the charge or discharge capacity for the 𝑖𝑡ℎcycle, respectively. The state of health (SOH) of a battery at 𝑖𝑡ℎcycle is calculated by:

𝑆𝑂𝐻= 𝑄𝑖

where 𝑄𝑖is the capacity of 𝑖𝑡ℎcycle, and 𝑄0 is the initial capacity. The literature [25, 27, 32, 33, 40, 50] typically takes discharge capac-ity as 𝑄𝑖. Regarding 𝑄0, some works [27, 33, 40, 50] utilize nominal capacity as 𝑄0 while some [25, 32] set 𝑄1 as 𝑄0. Non-linear SOH degradation can occur hundreds of cycles before batteries reach the end of life (80% SOH) as shown in Figure 3. It should be noted that the cycling data pattern is affected by aging conditions [51]. In this work, battery format, anode, cath-ode, electrolyte, charge protocols, discharge protocols, operation temperature, nominal capacity, and manufacturer are considered aging factors, and a difference in any aging factor generates a dif-ferent aging condition. To illustrate, vivid examples of the impact of charge protocols and discharge protocols as well as chemical systems are shown in Figure 2. Figure 2a plots a Li-ion example. The Li-ion example has two-stage constant-current charging (CCC), where different currents are employed in different stages, followed by a constant-voltage charging (CVC) during the charging period. Then the battery undergoes a constant-current discharge (CCD) and constant-voltage discharge (CVD). However, other examples comply with one-stage CCC, and some have no CVC or CVD pe-riods. From Figure 2d, it is also observed that the industrial test applies a current that is times larger than the current of laboratory tests (Figure 2a-c). Moreover, the battery data pattern is influenced by underlying chemical systems as witnessed in the different shapes of voltage curves in Figure 2a-c.

[Source page 4]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

**Figure 2: Partial cycling data in degradation tests from (a) a lab-tested Li-ion battery, (b) a lab-tested Zn-ion battery, (c) a lab-tested Na-ion battery, and (d) an industry-tested Li-ion battery. The positive and negative values in current represent charging and discharging, respectively. The gray dotted lines are separators of different cycles. The charging and discharg-ing periods are labeled in the first cycle as illustrations.**

![Figure 2](articles/a72/images/a72-002.png)

## 2.2 Task Definition

Let X𝑖:𝑁= [X𝑖, X𝑖+1, · · · , X𝑁] ∈R3×𝑇represent the voltage, cur-rent and capacity variables across 𝑇time steps starting from the 𝑖𝑡ℎcycle to the 𝑁𝑡ℎcycle, where X𝑖∈R3×𝑇𝑖is the cycling data of the 𝑖𝑡ℎcycle with 𝑇𝑖time steps. We consider the problem: Given the input X1:𝑆with ∀𝑆≤100, where 𝑆is a positive integer, a model needs to predict the battery life denoted by 𝑦∈R1. Unless oth-erwise specified, we use nominal capacity as 𝑄0 to compute SOH according to Equation 2, and consider the cycle number at which the SOH becomes no larger than 80% as the battery life following the seminal work of Severson et al. [33].

3 BATTERYLIFE 3.1 Dataset Overview

BatteryLife dataset is constructed via integration of 3 our datasets and 13 previously available datasets [2, 5, 6, 17, 21, 22, 27, 28, 30, 33, 40, 44, 47, 56]. The data statistics of BatteryLife and previous datasets are concluded in Table 1. According to Table 1, the previous

**Figure 3: SOH degradation trajectories in BatteryLife.**

![Figure 3](articles/a72/images/a72-003.png)

public datasets contain only Li-ion batteries collected from labo-ratory tests. We supply Zn-ion and Na-ion batteries by releasing batteries tested in our lab and provide industry-tested large-capacity Li-ion batteries accessed from CALB Group Co., Ltd.. On this note, BatteryLife features as the largest and most diverse battery life dataset. Note that statistics for all datasets are conducted after data preprocessing. We refer readers to Appendix A for the details of data preprocessing, simple introductions to each dataset, and degradation test details of 3 our datasets. For convenient usage, we standardize all datasets in a pickle file format with unified naming rules following BatteryML [50], whereas the original data come from various naming rules and file formats. We split BatteryLife into four parts: Li-ion (combination of 13 public datasets), Zn-ion, Na-ion, and CALB, and summarize the data statistics of each part in Table 2. Such a division is employed for two reasons. On the one hand, different battery type exhibits different cycling patterns due to intrinsic electrochemical mechanisms, and thus Li-ion, Zn-ion, and Na-ion batteries are categorized as different parts. Likewise, CALB batteries are separated from others because they are large-capacity batteries actively used in electric vehicles and are subject to industrial tests. Therefore, this division sepa-rates battery data according to domains and can examine model performance on different domains. On the other hand, the four parts generally intrigue different end users (battery practitioners), and hence allow model advances to inform various users from the battery community. Collectively, BatteryLife offers standardized data with unprece-dented public dataset size and diversity for BLP. This enables re-searchers to explore lots of neural network design and generate actionable insights by making advances on BatteryLife.

## 3.2 Popular Benchmark Methods

We set up a series of benchmark methods in BatteryLife. First, we select methods that are widely adopted for BLP [8, 11, 24, 27, 31, 51], including Transformer encoder [39], Long short-term memory (LSTM), bidirectional long short-term memory (BiLSTM), gate re-current unit (GRU), bidirectional gate recurrent unit (BiGRU), con-volutional neural network (CNN), and multilayer perceptron (MLP). Among these models, Transformer encoder, LSTM, BiLSTM, GRU, and BiGRU are directly applied to process input that has a variable length, and then a linear projection is used to produce the predic-tion. For CNN, we pad the input to the same length using zeros and then reshape the input into an image-like matrix using voltage, current, and capacity as three channels. Specifically, the reshaped

[Source page 5]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

**Figure 4: Overview of the CyclePatch framework.**

![Figure 4](articles/a72/images/a72-004.png)

input has a dimension of (3, 100, 300), where 100 is the largest input cycle number, and 300 is the number of resampled points within a cycle. With the reshaped input, 2-dimension CNN can be used to model cycling data and a linear projection is employed to produce predictions based on the flattened output of the CNN. As for MLP, we utilize it to model the flattened zero-padded cycling data with a dimension of (3 ×𝑇) and set its last layer as the output layer. Additionally, considering cycling data are multivariate time se-ries, we also study the effectiveness of models [23, 29, 41, 46, 49], which are originally developed for other multivariate time series, for BLP. Specifically, we further include five baselines: DLinear [49], PatchTST [29], Autoformer [46], iTransformer [23] and MICN [41]. The implementation details for the popular benchmark methods are described in Appendix B.2. A dummy model that uses the mean of training labels as the prediction is also included as a baseline.

## 3.3 CyclePatch

In addition to the popular baselines presented in Section 3.2, we propose CyclePatch, a simple yet effective plug-in technique, as shown in Figure 4. CyclePatch treats each cycle as a token:

[X1, X2, X3, · · · , X𝑆] = Segment(X1:𝑆), (3)

ˆX𝑖= Wflatten(X𝑖) + b, (4)

where W ∈R𝐷1×900, b ∈R𝐷1, and flatten(X𝑖) ∈R900. In this framework, CyclePatch segments the cycling time series into basic units that have recurring patterns throughout degradation tests. As information of cycle tokens might differentiate due to changes in battery internal state and varied aging conditions, we leveraged an intra-cycle encoder to model information within each cycle. Specifically, we stack 𝐿layers of feed-forward neural networks to deeply mine effective patterns within each cycle token. The

**Table 2: The data statistics of each part in BatteryLife**

Li-ion Zn-ion Na-ion CALB Battery Number 837 95 31 27 Package Structure 5 3 1 1 Chemical System 13 45 1 1 Operation Temperature 8 3 1 4 Protocol 406 1 12 2 Data Source Lab test Lab test Lab test Industrial test Battery Type Li-ion Zn-ion Na-ion Li-ion

computation at the 𝑙𝑡ℎlayer of the intra-cycle encoder is given by:

ˆz𝑙 𝑖= W𝑙 2𝜎(W𝑙 1z𝑙−1 𝑖 + b𝑙 1) + b𝑙 2, (5)

z𝑙 𝑖= 𝐿𝑁  ˆz𝑙 𝑖+ z𝑙−1 𝑖  , (6)

where W𝑙 1 ∈R𝐷2×𝐷1, W𝑙 2 ∈R𝐷1×𝐷2, b𝑙 1 ∈R𝐷2, b𝑙 2 ∈R𝐷1, and 𝐿𝑁 denotes layer normalization [3]. z𝑙−1 𝑖 is the input to the 𝑙𝑡ℎlayer, and z0 𝑖is initialized with ˆX𝑖. After process of all layers, the output z𝐿 𝑖from each cycle are concatenated:

H = Concat(z𝐿 1, z𝐿 2, · · · , z𝐿 𝑆) ∈R𝑆×𝐷1. (7)

An inter-cycle encoder is then applied to extract key patterns across cycle token embeddings:

## v = 𝑓(H), (8)

ˆ𝑦= Projection(v), (9)

where 𝑓(·) represents the inter-cycle encoder. In this work, we ex-plore the effectiveness of CyclePatch using various neural networks as the inter-cycle encoder, including MLP, Transformer encoder, LSTM, BiLSTM, GRU, and BiGRU. The vector v captures both intra-cycle and inter-cycle information, and a linear projection produces the final prediction ˆ𝑦.

## 4 EXPERIMENTS

In this section, we report extensive experimental results wishing to answer the following research questions: RQ1: How do the bench-mark methods perform on different domains? RQ2: How do the main components of CyclePatch framework affect the performance? RQ3: How adaptable are benchmark methods when applied across aging conditions in each domain? RQ4: How transferrable is the model pretrained on the Li-ion domain for other domains?

## 4.1 Experimental Setup

The raw cycling data vary in the number of time steps across cycles and batteries. To ensure consistency, for each cycle, we use linear interpolation to resample both charging and discharging data to 150 points, each containing current, voltage, and capacity records. In this vein, each cycle comprises 300 data points. This results in up to 30,000 data points in samples when the first 100 cycles are used. Prior to model input, the resampled cycling data are normalized as detailed in Appendix B.2. For most batteries in BatteryLife, we use the measured end-of-life as the life label. However, a few batteries remain above 80% SOH at the end of cycling. While some prior works [27, 50] use the last recorded cycle number as the life label, this can introduce large label noise. To mitigate this issue, we exclude batteries with a final

[Source page 6]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

**Table 3: Overall model performances. The top-three results are shown in shadow. The best results are shown in bold and the second results are underlined. The "-" represents out of memory. NA means the vanilla RNNs are not applicable for BLP because their speed for processing ultra-long time series is very slow and hence the model cannot converge even after training of twenty-four hours with eight GTX 4090 GPUs.**

**Figure 5: The performance of the top-three models with an increasing number of usable cycles.**

![Figure 5](articles/a72/images/a72-005.png)

SOH greater than 𝜆+ 2.5%. For those with a SOH in (𝜆, 𝜆+ 2.5%], we apply linear extrapolation to estimate the life label at 𝜆SOH. In this work, 𝜆= 80% for all datasets except CALB, where 𝜆= 90% is used, as most of the collected CALB batteries do not reach 80% SOH. Additionally, for CALB batteries, we use 𝑄1 as 𝑄0 in Equation 2 to calculate SOH in accordance with CALB regulations.

We randomly split BatteryLife into training, validation, and test-ing sets with a 6:2:2 ratio. All models are trained to minimize mean squared error using the Adam optimizer [19]. Note that models utilizing CyclePatch are prefixed with "CP" in their names. For instance, CPTransformer employs CyclePatch and uses a Trans-former encoder as the inter-cycle encoder. Transformer refers to the Transformer encoder in this work. We conduct more than 3,000

[Source page 7]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

**Table 4: Results of ablation studies. The "-" represents out of memory.**

Models Ablations Li-ion Zn-ion Na-ion CALB MAPE 15%-ACC MAPE 15%-ACC MAPE 15%-ACC MAPE 15%-ACC

CPMLP

Full 0.179±0.003 0.620±0.004 0.558±0.034 0.297±0.084 0.274±0.026 0.337±0.038 0.140±0.009 0.704±0.053 w/o Intra 0.202±0.005 0.544±0.007 0.585±0.147 0.277±0.102 0.345±0.091 0.208±0.154 0.157±0.015 0.683±0.027 w/o Inter 0.199±0.016 0.560±0.015 0.761±0.062 0.187±0.012 0.357±0.091 0.194±0.156 0.203±0.098 0.565±0.170 MLP 0.233±0.010 0.503±0.013 0.805±0.103 0.079±0.055 0.281±0.067 0.364±0.098 0.149±0.014 0.641±0.115

CPTransformer

Full 0.184±0.003 0.573±0.016 0.515±0.067 0.202±0.084 0.255±0.036 0.406±0.084 0.149±0.005 0.672±0.107 w/o Intra 0.197±0.005 0.542±0.018 0.530±0.030 0.152±0.109 0.337±0.084 0.249±0.181 0.214±0.036 0.483±0.182 w/o Inter 0.188±0.003 0.568±0.011 0.655±0.028 0.114±0.014 0.287±0.070 0.279±0.181 0.205±0.028 0.563±0.022 Transformer --------

hyperparameter searches in total (details in Appendix B.1), and se-lect the best-performing hyperparameters based on the validation set. To reduce the impact of experimental fluctuations, we run each experiment three times and report the mean±standard deviation on testing sets for all evaluations.

## 4.2 Evaluation Metrics

We employ two metrics to evaluate model performance: mean abso-lute percentage error (MAPE) and 𝛼-accuracy [32]. MAPE is widely adopted as the main evaluation metric for BLP [8, 27, 33, 36, 50], and computed as:

MAPE = 1

𝑁

𝑁 ∑︁

𝑖

|𝑦𝑖−ˆ𝑦𝑖|

where 𝑦𝑖and ˆ𝑦𝑖are the ground truth and predicted battery life of the 𝑖𝑡ℎsample, respectively. 𝑁is the number of samples in the testing set. As for 𝛼-accuracy, it has been employed to assess model performance from an engineering point of view in the battery filed [32, 35], and is written by:

𝛼−accuracy = 1

𝑁

𝑁 ∑︁

𝑖=1 1|𝑦𝑖−ˆ𝑦𝑖|≤𝛼𝑦𝑖( ˆ𝑦𝑖), (11)

where 1|𝑦𝑖−ˆ𝑦𝑖|≤𝛼𝑦𝑖( ˆ𝑦𝑖) is an indicator function that produces 1 if |𝑦𝑖−ˆ𝑦𝑖| ≤𝛼𝑦𝑖holds. In this work, we consider predictions usable when the relative error is no larger than 15%, and thus use 𝛼= 15% to reflect the percentage of usable prediction in the testing data. The 15%−accuracy is abbreviated as 15%−Acc in this paper.

## 4.3 Model Performance on Different Domains (RQ1)

In this subsection, we compare the performance of benchmark methods on different domains. The benchmark methods are catego-rized into four categories (MLPs, Transformers, CNNs, and RNNs) and their overall model performance is reported in Table 3. It is observed that MLPs and Transformers generally outperform other categories. This phenomenon matches the modern landscape in other time series tasks [14, 23, 29, 46, 49]. Remarkably, CyclePatch methods achieve the best performance across all domains, under-scoring the effectiveness of the proposed plug-in technique. We also observe that vanilla Transformer and RNNs are not suitable for BLP due to memory limitations or slow training speeds when handling sequences with 30,000 points. In contrast, CyclePatch enables these

models to become viable for this task, improving memory efficiency and training speed. Additionally, the best MAPE are 0.179, 0.515, 0.255, and 0.141 for the Li-ion, Zn-ion, Na-ion and CALB datasets, respectively. The poor performance on the Zn-ion dataset can be attributed to the challenge of learning diverse chemical systems with limited data available for each system. With respect to approaches popular for other time series data [23, 29, 41, 46, 49], they generally underperform for BLP. The possi-ble reasons are two-fold. On the one hand, the explicit architectural designs used for decomposing trends and seasonal patterns are not suitable for BLP. This is mainly supported by the evidence that mod-els with trend and seasonal decomposition (DLinear, Autoformer, and MICN) perform poorly on most datasets. This is further corrob-orated by the results that MLP generally outperforms DLinear with clear gaps, whereas MLP removes the decomposition design from DLinear. The failure of trend and seasonal decomposition is rea-sonable, as the life-related information underlies the fine-grained interactions among variables (voltage, current, and capacity) rather than trend and seasons, as illustrated in Figure 1. Moreover, since cycling data have regular seasons (cycles), learning these seasons becomes redundant. On the other hand, certain techniques are suboptimal for battery cycling data. Particularly, as shown in Table 3 and Table 4, it is clear that CPTransformer without the intra-cycle encoder still consis-tently outperforms PatchTST while CPTransformer without the intra-cycle encoder is a special case for PatchTST without RevIN [18]. This indicates that RevIN, which is commonly adopted in time series models [29, 42, 43, 45], destroys the inherent interaction among variables. As for iTransformer [23], it embeds the time series of a variate into a variate token and then models the interaction among variate tokens, resulting in loss of fine-grained interac-tions at different temporal regions. Additionally, while patching is commonly used in time series tasks, existing approaches typi-cally employ a simple linear layer to generate token embeddings. In contrast, CyclePatch operates on cycle tokens and applies an intra-cycle encoder to capture intra-cycle interactions before applying inter-cycle encoders, preserving the intrinsic characteristics of the cycling data. These findings indicate that techniques successful in other time series fields cannot be naively applied to BLP. We also investigate the performance of the top-three models as the number of usable cycles increases across different domains, with the results shown in Figure 5. The model performance im-proves with the increase in the number of usable cycles initially,

[Source page 8]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

**Table 5: Results of model performance on seen and unseen aging conditions. The best results on seen and unseen aging conditions are highlighted.**

Datasets Models Metrics Seen Unseen

Li-ion

CPGRU MAPE 0.175±0.011 0.203±0.005 15%-Acc 0.626±0.019 0.541±0.010

CPTransformer MAPE 0.157±0.003 0.211±0.003 15%-Acc 0.608±0.034 0.535±0.013

CPMLP MAPE 0.158±0.003 0.203±0.004 15%-Acc 0.635±0.013 0.603±0.008

Zn-ion

MICN MAPE 0.721±0.069 0.901±0.330 15%-Acc 0.148±0.060 0.111±0.023

CPMLP MAPE 0.591±0.120 0.600±0.074 15%-Acc 0.327±0.064 0.388±0.151

CPTransformer MAPE 0.545±0.150 0.485±0.168 15%-Acc 0.199±0.136 0.191±0.030

Na-ion

CPMLP MAPE 0.192±0.042 0.397±0.025 15%-Acc 0.561±0.064 0.000±0.000

CPLSTM MAPE 0.210±0.069 0.432±0.004 15%-Acc 0.664±0.002 0.000±0.000

CPTransformer MAPE 0.186±0.049 0.359±0.020 15%-Acc 0.540±0.177 0.205±0.199

CALB

CPTransformer MAPE 0.138±0.044 0.141±0.075 15%-Acc 0.696±0.095 0.660±0.226

CPGRU MAPE 0.160±0.009 0.127±0.047 15%-Acc 0.595±0.181 0.692±0.219

CPMLP MAPE 0.112±0.026 0.178±0.059 15%-Acc 0.796±0.048 0.602±0.254

then plateaus. This indicates that while more cycles provide addi-tional information, the information gain diminishes as the number of cycles exceeds a certain threshold. Moreover, we note that the best benchmark methods for Zn-ion and CALB datasets may not maintain the best performance with certain cycle numbers. These findings suggest that developing models capable of effectively han-dling cycling data with various cycle numbers could be a promising avenue for future research.

## 4.4 Ablation Studies (RQ2)

We conduct ablation studies of the proposed CyclePatch to study the effectiveness of its key components, and present the results in Table 4. Specifically, we study CPMLP and CPTransformer consid-ering their leading performance across datasets. "w/o Intra" refers to the removal of the intra-cycle encoder; "w/o Inter" indicates the absence of the inter-cycle encoder; MLP and Transformer severs as naive baselines without patching. From Table 4, it is evident that all components in CyclePatch significantly contribute to its per-formance. Concretely, the incorporation of the intra-cycle encoder enhances the model’s ability to model interactions among variables within cycles, leading to performance gains across all datasets. Re-moving the inter-cycle encoder reduces performance, highlighting the importance of modeling inter-cycle interactions. Moreover, it is observed that CPMLP without either intra-encoder or inter-encoder performs worse than MLP on Na-ion and CALB datasets, whereas MLP naively models the intra-cycle and inter-cycle information.

**Table 6: Results of cross-domain transferability.**

Methods Metrics Baseline Frozen FT DA

Zn-ion MAPE 0.515±0.067 3.153±0.187 0.562±0.125 0.752±0.102 15%-ACC 0.297±0.084 0.046±0.028 0.301±0.093 0.070±0.033

Na-ion MAPE 0.255±0.036 4.115±0.138 0.286±0.034 0.641±0.121 15%-ACC 0.406±0.084 0.000±0.000 0.341±0.072 0.263±0.081

CALB MAPE 0.140±0.009 1.536±0.147 0.146±0.051 0.256±0.070 15%-ACC 0.704±0.053 0.219±0.109 0.767±0.088 0.404±0.052

This indicates that modeling intra-cycle and inter-cycle information are both critical. These results collectively validate the effectiveness of the CyclePatch design.

## 4.5 Model Performance on Seen and Unseen Aging Conditions (RQ3)

We further investigate the generalizability of the top-three models by evaluating their performance on aging conditions that are seen and unseen in the training set, and present results in Table 5. This is crucial because a broad range of BLP applications demands models that remain effective across aging conditions. The results indicate that models generally perform worse on unseen aging conditions compared to those seen ones. This discrepancy arises from domain shifts, which result from different data distributions across aging conditions, as discussed in Section 2.1. Additionally, we note that models that excel in either seen or unseen aging conditions may not be the best models concerning overall performance. This indicates that batteryLife requires models capable of handling independent identical distribution and out of distribution simultaneously.

## 4.6 Cross-domain Transferability (RQ4)

In real-world situations, batteries of new types are often fewer than batteries of old types so that it is important to develop a model that has cross-domain transferability against the domain shifts caused by battery types. In this work, we evaluate the cross-domain trans-ferability of models by investigating if a model pretrained on Li-ion dataset can be transferred to other domains, and report the re-sults in Table 6. Specifically, we study the transferability of CPMLP which is the best model in Li-ion domain. Three transferability evaluations are considered: (1) Frozen: Directly applying the pre-trained CPMLP on target domains. (2) Fine-tuning (FT): Fine-tune all parameters of the pretrained CPMLP. (3) Domain adaptation (DA): we implement a domain adaptation technique by minimizing maximum mean discrepancy [9] between the target-domain and source-domain embeddings produced by the last hidden layer. By expectation, with transfer learning techniques, an effective trans-ferrable model should outperform the best baseline that is trained using only target-domain training data. Table 6 shows that frozen pretrained models perform poorly on target domains due to significant domain shifts. While fine-tuning and domain adaptation improve performance over frozen models, they underperform the baseline in most cases. This sug-gests that extracting relevant information from diverse lab-test data (with hundreds of aging conditions) to other battery types remains challenging. The cross-domain evaluation results indicate

[Source page 9]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

that BatteryLife still has substantial room for improvements in cross-domain transferability.

## 5 CONCLUSION AND FUTURE WORK

In this paper, we propose BatteryLife, which offers the largest and most diverse battery life dataset created by integrating 16 datasets. The unprecedented dataset size and diversity enable advances in BatteryLife to produce actionable insights for the broad battery and data mining communities. Moreover, BatteryLife provides a comprehensive benchmark, including baselines popular in this and other time series fields. Extensive experiments demonstrate that BatteryLife contains research opportunities for developing tailored time series models for BLP. In future studies, we also focus on the research areas discovered in this work and plan to incorporate more datasets into BatteryLife.

## 6 ACKNOWLEDGMENTS

The authors acknowledge the financial support of the National Key R&D Program of China (No. 2023YFB2503600). This work is also supported by research grants from the National Natural Sci-ence Foundation of China (No. 52207230, No. 92372109 and No. 62206067), the Guangzhou-HKUST(GZ) Joint Funding Program (No. 2023A03J0003, No. 2023A03J0103 and No. 2023A03J0673), and the Guangzhou Municipal Science and Technology Project (No. 2024A04J4216).

## References

[1] 2024. BatteryArchive.org. https://batteryarchive.org/index.html [2] Peter M Attia, Aditya Grover, Norman Jin, Kristen A Severson, Todor M Markov, Yang-Hung Liao, Michael H Chen, Bryan Cheong, Nicholas Perkins, Zi Yang, et al. 2020. Closed-loop optimization of fast-charging protocols for batteries with machine learning. Nature 578, 7795 (2020), 397–402. [3] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. 2016. Layer Normaliza-tion. arXiv:1607.06450 [stat.ML] https://arxiv.org/abs/1607.06450 [4] Christoph R. Birkl, Matthew R. Roberts, Euan McTurk, Peter G. Bruce, and David A. Howey. 2017. Degradation diagnostics for lithium ion cells. Journal of Power Sources 341 (2017), 373–386. https://doi.org/10.1016/j.jpowsour.2016.12. 011 [5] Xiao Cui, Stephen Dongmin Kang, Sunny Wang, Justin A. Rose, Huada Lian, Alexis Geslin, Steven B. Torrisi, Martin Z. Bazant, Shijing Sun, and William C. Chueh. 2024. Data-driven analysis of battery formation reveals the role of electrode utilization in extending cycle life. Joule 8, 11 (2024), 3072 – 3087. http://dx.doi.org/10.1016/j.joule.2024.07.024 [6] Arnaud Devie, George Baure, and Matthieu Dubarry. 2018. Intrinsic Variability in the Degradation of a Batch of Commercial 18650 Lithium-Ion Cells. Energies 11, 5 (2018). https://doi.org/10.3390/en11051031 [7] L.E. Downie, S.R. Hyatt, A.T.B. Wright, and J.R. Dahn. 2014. Determination of the time dependent parasitic heat flow in lithium ion cells using isothermal microcalorimetry. Journal of Physical Chemistry C 118, 51 (2014), 29533 – 29541. http://dx.doi.org/10.1021/jp508912z [8] Zicheng Fei, Zijun Zhang, Fangfang Yang, and Kwok-Leung Tsui. 2023. A deep attention-assisted and memory-augmented temporal convolutional net-work based model for rapid lithium-ion battery remaining useful life pre-dictions with limited data. Journal of Energy Storage 62 (2023), 106903. https://doi.org/10.1016/j.est.2023.106903 [9] Te Han, Zhe Wang, and Huixing Meng. 2022. End-to-end capacity estimation of Lithium-ion batteries with an enhanced long short-term memory network considering domain adaptation. Journal of Power Sources 520 (2022), 230823. https://doi.org/10.1016/j.jpowsour.2021.230823 [10] Wei He, Nicholas Williard, Michael Osterman, and Michael Pecht. 2011. Prognos-tics of lithium-ion batteries based on Dempster–Shafer theory and the Bayesian Monte Carlo method. Journal of Power Sources 196, 23 (2011), 10314–10321. https://doi.org/10.1016/j.jpowsour.2011.08.040 [11] Chia-Wei Hsu, Rui Xiong, Nan-Yow Chen, Ju Li, and Nien-Ti Tsou. 2022. Deep neural network battery life and voltage prediction by using data of one cycle only. Applied Energy 306 (2022), 118134. https://doi.org/10.1016/j.apenergy .2021.118134

[12] Xiaosong Hu, Le Xu, Xianke Lin, and Michael Pecht. 2020. Battery Lifetime Prognostics. Joule 4, 2 (2020), 310–346. https://doi.org/10.1016/j.joule.2019.11.018 [13] Jiaqiang Huang, Steven T. Boles, and Jean-Marie Tarascon. 2022. Sensing as the key to battery lifetime and sustainability. Nature Sustainability 5, 3 (2022), 194 – 204. http://dx.doi.org/10.1038/s41893-022-00859-y [14] Qihe Huang, Lei Shen, Ruixin Zhang, Jiahuan Cheng, Shouhong Ding, Zhengyang Zhou, and Yang Wang. 2024. HDMixer: Hierarchical Dependency with Ex-tendable Patch for Multivariate Time Series Forecasting. Proceedings of the AAAI Conference on Artificial Intelligence 38, 11 (Mar. 2024), 12608–12616. https://doi.org/10.1609/aaai.v38i11.29155 [15] Benben Jiang, William E. Gent, Fabian Mohr, Supratim Das, Marc D. Berliner, Michael Forsuelo, Hongbo Zhao, Peter M. Attia, Aditya Grover, Patrick K. Herring, Martin Z. Bazant, Stephen J. Harris, Stefano Ermon, William C. Chueh, and Richard D. Braatz. 2021. Bayesian learning for rapid prediction of lithium-ion battery-cycling protocols. Joule 5, 12 (2021), 3187–3203. https://doi.org/10.1016/ j.joule.2021.10.010 [16] Daniel Juarez-Robles, Saad Azam, Judith A. Jeevarajan, and Partha P. Mukherjee. 2021. Degradation-Safety Analytics in Lithium-Ion Cells and Modules: Part III. Aging and Safety of Pouch Format Cells. Journal of The Electrochemical Society 168, 11 (nov 2021), 110501. https://doi.org/10.1149/1945-7111/ac30af [17] Daniel Juarez-Robles, Judith A Jeevarajan, and Partha P Mukherjee. 2020. Degradation-safety analytics in lithium-ion cells: Part I. Aging under charge/discharge cycling. Journal of The Electrochemical Society 167, 16 (2020), 160510. [18] Taesung Kim, Jinhee Kim, Yunwon Tae, Cheonbok Park, Jang-Ho Choi, and Jaegul Choo. 2022. REVERSIBLE INSTANCE NORMALIZATION FOR ACCURATE TIME-SERIES FORECASTING AGAINST DISTRIBUTION SHIFT. ICLR 2022 -10th International Conference on Learning Representations, 1–25. [19] Diederik P. Kingma and Jimmy Ba. 2017. Adam: A Method for Stochastic Opti-mization. arXiv:1412.6980 [cs.LG] https://arxiv.org/abs/1412.6980 [20] Kevin W. Knehr, Thomas Hodson, Clement Bommier, Greg Davies, Andrew Kim, and Daniel A. Steingart. 2018. Understanding Full-Cell Evolution and Non-chemical Electrode Crosstalk of Li-Ion Batteries. Joule 2, 6 (2018), 1146 – 1159. http://dx.doi.org/10.1016/j.joule.2018.03.016 [21] Tingkai Li, Zihao Zhou, Adam Thelen, David A. Howey, and Chao Hu. 2024. Predicting battery lifetime under varying usage conditions from early aging data. Cell Reports Physical Science 5, 4 (2024), 101891. https://doi.org/10.1016/j.xcrp .2024.101891 [22] Weihan Li, Neil Sengupta, Philipp Dechent, David Howey, Anuradha Annaswamy, and Dirk Uwe Sauer. 2021. One-shot battery degradation trajectory prediction with deep learning. Journal of Power Sources 506 (2021), 230024. https://doi.org/ 10.1016/j.jpowsour.2021.230024 [23] Yong Liu, Tengge Hu, Haoran Zhang, Haixu Wu, Shiyu Wang, Lintao Ma, and Mingsheng Long. 2024. iTransformer: Inverted Transformers Are Effective for Time Series Forecasting. In The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024. OpenReview.net, Vienna, Austria, 1–25. https://openreview.net/forum?id=JePfAI8fah [24] Zhi Liu, Ardashir Mohammadzadeh, Hamza Turabieh, Majdi Mafarja, Shahab S. Band, and Amir Mosavi. 2021. A New Online Learned Interval Type-3 Fuzzy Control System for Solar Energy Management Systems. IEEE ACCESS 9 (2021), 10498–10508. https://doi.org/10.1109/ACCESS.2021.3049301 [25] Jiahuan Lu, Rui Xiong, Jinpeng Tian, Chenxu Wang, and Fengchun Sun. 2023. Deep learning to estimate lithium-ion battery state of health without additional degradation experiments. Nature Communications 14, 1 (2023), 2760. [26] Xibin Lu, Jean-Marie Tarascon, and Jiaqiang Huang. 2022. Perspective on com-mercializing smart sensing for batteries. eTransportation 14 (2022), 100207. https://doi.org/10.1016/j.etran.2022.100207 [27] Guijun Ma, Songpei Xu, Benben Jiang, Cheng Cheng, Xin Yang, Yue Shen, Tao Yang, Yunhui Huang, Han Ding, and Ye Yuan. 2022. Real-time personalized health status prediction of lithium-ion batteries using deep transfer learning. Energy and Environmental Science 15, 10 (2022), 4083 – 4094. http://dx.doi.org/10.1039/ d2ee01676a [28] Peyman Mohtat, Suhak Lee, Jason B Siegel, and Anna G Stefanopoulou. 2021. Reversible and irreversible expansion of lithium-ion batteries under a wide range of stress factors. Journal of The Electrochemical Society 168, 10 (2021), 100520. [29] Yuqi Nie, Nam H. Nguyen, Phanwadee Sinthong, and Jayant Kalagnanam. 2023. A Time Series is Worth 64 Words: Long-term Forecasting with Transformers. In The Eleventh International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net, Kigali, Rwanda, 1–24. https: //openreview.net/forum?id=Jbdc0vTOcol [30] Yuliya Preger, Heather M. Barkholtz, Armando Fresquez, Daniel L. Campbell, Benjamin W. Juba, Jessica Romàn-Kustas, Summer R. Ferreira, and Babu Cha-lamala. 2020. Degradation of Commercial Lithium-Ion Cells as a Function of Chemistry and Cycling Conditions. Journal of The Electrochemical Society 167, 12 (sep 2020), 120532. https://doi.org/10.1149/1945-7111/abae37 [31] Lei Ren, Jiabao Dong, Xiaokang Wang, Zihao Meng, Li Zhao, and M. Jamal Deen. 2021. A Data-Driven Auto-CNN-LSTM Prediction Model for Lithium-Ion Battery Remaining Useful Life. IEEE Transactions on Industrial Informatics 17, 5 (2021),

[Source page 10]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

3478–3487. https://doi.org/10.1109/TII.2020.3008223 [32] Darius Roman, Saurabh Saxena, Valentin Robu, Michael Pecht, and David Flynn. 2021. Machine learning pipeline for battery state-of-health estimation. Nature Machine Intelligence 3, 5 (2021), 447 – 456. http://dx.doi.org/10.1038/s42256-021-00312-3 [33] Kristen A. Severson, Peter M. Attia, Norman Jin, Nicholas Perkins, Benben Jiang, Zi Yang, Michael H. Chen, Muratahan Aykol, Patrick K. Herring, Dimitrios Fraggedakis, Martin Z. Bazant, Stephen J. Harris, William C. Chueh, and Richard D. Braatz. 2019. Data-driven prediction of battery cycle life before capacity degra-dation. Nature Energy 4, 5 (2019), 383 – 391. [34] Sandro Stock, Sebastian Pohlmann, Florian J. Günter, Lucas Hille, Jan Hagemeister, and Gunther Reinhart. 2022. Early Quality Classification and Prediction of Battery Cycle Life in Production Using Machine Learning. Journal of Energy Storage 50 (2022), 104144. https://doi.org/10.1016/j.est.2022.104144 [35] Ruifeng Tan, Xibin Lu, Minhao Cheng, Jia Li, Jiaqiang Huang, and Tong-Yi Zhang. 2024. Forecasting battery degradation trajectory under domain shift with domain generalization. Energy Storage Materials 72 (2024), 103725. https: //doi.org/10.1016/j.ensm.2024.103725 [36] Yugui Tang, Kuo Yang, Haoran Zheng, Shujing Zhang, and Zhen Zhang. 2022. Early prediction of lithium-ion battery lifetime via a hybrid deep learning model. Measurement 199 (2022), 111530. https://doi.org/10.1016/j.measurement.2022. 111530 [37] Shengyu Tao, Haizhou Liu, Chongbo Sun, Haocheng Ji, Guanjun Ji, Zhiyuan Han, Runhua Gao, Jun Ma, Ruifei Ma, Yuou Chen, et al. 2023. Collaborative and privacy-preserving retired battery sorting for profitable direct recycling via federated machine learning. Nature Communications 14, 1 (2023), 8032. [38] Shengyu Tao, Chongbo Sun, Shiyi Fu, Yu Wang, Ruifei Ma, Zhiyuan Han, Yaojie Sun, Yang Li, Guodan Wei, Xuan Zhang, et al. 2023. Battery cross-operation-condition lifetime prediction via interpretable feature engineering assisted adap-tive machine learning. ACS Energy Letters 8, 8 (2023), 3269–3279. [39] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017. Attention is all you need, In Advances in Neural Information Processing Systems. Advances in Neural Information Processing Systems 2017-December, 5999 – 6009. [40] Fujin Wang, Zhi Zhai, Zhibin Zhao, Yi Di, and Xuefeng Chen. 2024. Physics-informed neural network for lithium-ion battery degradation stable modeling and prognosis. Nature Communications 15, 1 (2024), 4332. https://doi.org/10. 1038/s41467-024-48779-z [41] Huiqiang Wang, Jian Peng, Feihu Huang, Jince Wang, Junhui Chen, and Yifei Xiao. 2023. MICN: Multi-scale Local and Global Context Modeling for Long-term Series Forecasting. In The Eleventh International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net, Kigali, Rwanda, 1–22. https://openreview.net/forum?id=zt53IDUR1U [42] Shiyu Wang, Haixu Wu, Xiaoming Shi, Tengge Hu, Huakun Luo, Lintao Ma, James Y. Zhang, and Jun Zhou. 2024. TIMEMIXER: DECOMPOSABLE MULTI-SCALE MIXING FOR TIME SERIES FORECASTING. (2024). http://dx.doi.org /10.48550/arXiv.2405.14616 [43] Yuxuan Wang, Haixu Wu, Jiaxiang Dong, Guo Qin, Haoran Zhang, Yong Liu, Yunzhong Qiu, Jianmin Wang, and Mingsheng Long. 2024. TimeXer: Empowering Transformers for Time Series Forecasting with Exogenous Variables. In Advances in Neural Information Processing Systems 38: Annual Conference on Neural Informa-tion Processing Systems 2024, NeurIPS 2024, Vancouver, BC, Canada, December 10 -15, 2024, Amir Globersons, Lester Mackey, Danielle Belgrave, Angela Fan, Ulrich Paquet, Jakub M. Tomczak, and Cheng Zhang (Eds.), Vol. 37. Curran Associates, Inc., Vancouver, BC, Canada, 469–498. http://papers.nips.cc/paper_files/paper /2024/hash/0113ef4642264adc2e6924a3cbbdf532-Abstract-Conference.html [44] Andrew Weng, Peyman Mohtat, Peter M. Attia, Valentin Sulzer, Suhak Lee, Greg Less, and Anna Stefanopoulou. 2021. Predicting the impact of formation protocols on battery lifetime immediately after manufacturing. Joule 5, 11 (2021), 2971 – 2992. http://dx.doi.org/10.1016/j.joule.2021.09.015 [45] Haixu Wu, Tengge Hu, Yong Liu, Hang Zhou, Jianmin Wang, and Mingsheng Long. 2023. TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis. In The Eleventh International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net, Kigali, Rwanda, 1–23. https://openreview.net/forum?id=ju_Uqw384Oq [46] Haixu Wu, Jiehui Xu, Jianmin Wang, and Mingsheng Long. 2021. Autoformer: De-composition Transformers with Auto-Correlation for Long-Term Series Forecast-ing. In Advances in Neural Information Processing Systems, M. Ranzato, A. Beygelz-imer, Y. Dauphin, P.S. Liang, and J. Wortman Vaughan (Eds.), Vol. 34. Curran Associates, Inc., Virtual, 22419–22430. https://proceedings.neurips.cc/paper_fil es/paper/2021/file/bcc0d400288793e8bdcd7c19a8ac0c2b-Paper.pdf [47] Yinjiao Xing, Eden W.M. Ma, Kwok-Leung Tsui, and Michael Pecht. 2013. An ensemble model for predicting the remaining useful performance of lithium-ion batteries. Microelectronics Reliability 53, 6 (2013), 811 – 820. http://dx.doi.org /10.1016/j.microrel.2012.12.003 [48] Fan Xu, Fangfang Yang, Zicheng Fei, Zhelin Huang, and Kwok-Leung Tsui. 2021. Life prediction of lithium-ion batteries based on stacked denoising autoencoders. Reliability Engineering & System Safety 208 (2021), 107396. https://doi.org/10.

1016/j.ress.2020.107396 [49] Ailing Zeng, Muxi Chen, Lei Zhang, and Qiang Xu. 2023. Are Transformers Effective for Time Series Forecasting?. In Thirty-Seventh AAAI Conference on Artificial Intelligence, AAAI 2023, Thirty-Fifth Conference on Innovative Applica-tions of Artificial Intelligence, IAAI 2023, Thirteenth Symposium on Educational Advances in Artificial Intelligence, EAAI 2023, Washington, DC, USA, February 7-14, 2023, Brian Williams, Yiling Chen, and Jennifer Neville (Eds.). AAAI Press, Washington, DC, USA, 11121–11128. https://doi.org/10.1609/AAAI.V37I9.26317 [50] Han Zhang, Xiaofan Gui, Shun Zheng, Ziheng Lu, Yuqi Li, and Jiang Bian. 2023. BATTERYML: AN OPEN-SOURCE PLATFORM FOR MACHINE LEARNING ON BATTERY DEGRADATION. (2023). http://dx.doi.org/10.48550/arXiv.2310.14714 [51] Han Zhang, Yuqi Li, Shun Zheng, Ziheng Lu, Xiaofan Gui, Wei Xu, and Jiang Bian. 2025. Battery lifetime prediction across diverse ageing conditions with inter-cell deep learning. NATURE MACHINE INTELLIGENCE 7, 2 (FEB 2025), 270–277. https://doi.org/10.1038/s42256-024-00972-x [52] Jingzhao Zhang, Yanan Wang, Benben Jiang, Haowei He, Shaobo Huang, Chen Wang, Yang Zhang, Xuebing Han, Dongxu Guo, Guannan He, et al. 2023. Re-alistic fault detection of li-ion battery via dynamical deep learning. Nature Communications 14, 1 (2023), 5940. [53] Taolue Zhang, Ruifeng Tan, Pinxi Zhu, Tong-Yi Zhang, and Jiaqiang Huang. 2025. Unlocking Ultrafast Diagnosis of Retired Batteries via Interpretable Machine Learning and Optical Fiber Sensors. ACS Energy Letters 10 (2025), 862–871. [54] Yongzhi Zhang, Rui Xiong, Hongwen He, and Michael G. Pecht. 2018. Long Short-Term Memory Recurrent Neural Network for Remaining Useful Life Prediction of Lithium-Ion Batteries. IEEE Transactions on Vehicular Technology 67, 7 (2018), 5695–5705. [55] Kaile Zhou and Zhiyue Zhang. 2024. Remaining useful life prediction of lithium-ion batteries based on data denoising and improved transformer. Journal of Energy Storage 100 (2024), 113749. https://doi.org/10.1016/j.est.2024.113749 [56] Jiangong Zhu, Yixiu Wang, Yuan Huang, R Bhushan Gopaluni, Yankai Cao, Michael Heere, Martin J Mühlbauer, Liuda Mereacre, Haifeng Dai, Xinhua Liu, et al. 2022. Data-driven capacity estimation of commercial lithium-ion batteries from voltage relaxation. Nature communications 13, 1 (2022), 2261.

A FURTHER DETAILS ABOUT THE DATASETS A.1 Data Preprocessing

In this section, we introduce the preprocessing details for all datasets. We obtained HNEI, MICH, MICH_EXP, SNL, and UL_PUR datasets from BatteryArchive. Other datasets were sourced from the links shared in the original papers. For all datasets, the present study filtered out the batteries whose SOH is not degraded to 𝜆+ 2.5% (𝜆= 90% for the CALB dataset and 𝜆= 80% for other datasets), and then conducted the data statistics. Note that (1) BatteryArchive is an active website, and the data statistics were conducted on the available data until September 2024 in this paper. (2) Stanford [5] were released multiple times and the data used in this work is from the first release. As for BatteryLife, we further excluded the batter-ies whose life labels are no larger than 100. Additionally, we found that some batteries in the UL_PUR dataset contain sudden signifi-cant SOH drops without recovery. We conjecture that these drops are caused by equipment faults and thus removed these batteries. The data statistics were conducted on the remaining batteries. The statistics of BatteryLife were conducted on the remaining batteries. Furthermore, some outliers might exist in the cycling data. For the 7 datasets standardized by BatteryML [50], we detected ab-normal cycles by running a median filtering method on discharge capacity degradation trajectory following BatteryML [50] and re-moved the detected outliers. As for other datasets, we first removed the rest performance tests (RPT) and formation cycles. The RPT cycles are removed because they comply with charge/discharge protocols that are different from the cycling protocols, and the RPT cycles are also generally detected as outliers by BatteryML [50]. Likewise, formation cycles are removed. Moreover, some cy-cles of sudden rise or drop in discharge capacities are manually

[Source page 11]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

removed. After data cleaning, each battery was stored in a data format consistent with BatteryML [50].

## A.2 Degradation Test Details

The data for the zinc-ion batteries were collected using custom-made coin batteries fabricated in the laboratory. The coin batteries utilized stainless steel CR2032, CR2025 and CR2016 battery cases sourced from Guangdong Canrd New Energy Technology Co., Ltd., paired with stainless steel spring washers with a height of 0.6 mm and stainless steel gaskets of 0.5 mm thickness, all sealed under a pressure of 75 kg/cm2. The cathode material of the zinc battery was commercial manganese dioxide cathodes purchased from Guang-dong Canrd New Energy Technology Co., Ltd. The anode material consisted of 99.99% pure zinc foil produced by a local manufacturer. The separator used was Glass Fiber-D. The electrolyte employed was an aqueous solution of 2 mol/L zinc sulfate and 0.1 mol/L manganese sulfate, with various additives of different types and concentrations. The battery tests were conducted at a current den-sity of 400 mA/m2 and evaluated at temperatures of 25°C, 30°C, and 40°C. The high-rate sodium-ion 18650 cylindrical batteries utilized in this study were sourced from Zhuhai Punashidai New Energy Co., Ltd., and were employed without any additional processing. The specific composition of the electrode materials and electrolyte remains proprietary information of the manufacturer. The nominal capacity of these batteries was determined through charge and discharge cycles at a 1C rate. All cycling tests were conducted within a voltage range of 2.0 V to 4.0 V for both charging and discharging processes. To assess the long-term performance, cycling tests were carried out at 12 distinct current rates, ranging from 2C to 6C, under one operation temperature: 25°C. The data for the lithium-ion batteries in the CALB dataset were provided by CALB Group Co., Ltd.. Prior to testing, all batteries were placed until thermal equilibrium. Two different protocols were then applied. a) For any cycle of batteries tested at 0°C, the batteries were discharged at a constant current of 1C until the voltage of batteries reached 2.2 V. The batteries were then rested for 10 minutes. After that, the batteries were charged at a constant current of 1 C to 4.35 V and then charged at a constant voltage of 4.35 V until the current was lower than 0.05C. The batteries were then rested for another 10 minutes. It should be noted that this constitutes an accelerated degradation test, which exceeds the design specifications of these batteries. b) For any cycle of batteries tested at 25°C, 35°C and 45°C, the batteries undergone 9 different charging stages. In the first stage, the batteries were charged at a constant current of 1.2C to 3.83 V and rested for 10 minutes after the first charging stage. In the second stage, the batteries were charged at a constant current of 1C to 3.89 V. In the third stage, the batteries were charged at a constant current of 0.85C to 3.95 V. In the fourth stage, the batteries were charged at a constant current of 0.75C to 4.08 V. In the fifth stage, the batteries were charged at a constant current of 0.6C to 4.11 V. In the sixth stage, the batteries were charged at a constant current of 0.5C to 4.19 V. In the seventh stage, the batteries were charged at a constant current of 0.33C to 4.24 V. In the eighth stage, the batteries were charged at a constant current of 0.15C to 4.35 V. In the ninth stage, the batteries were charged at a constant voltage

of 4.35 V until the current was lower than 0.05C. The batteries were then discharged at a constant current of 1C until reaching 2.75 V. Then, the batteries were rested for another 10 minutes.

## A.3 Overview of The Integrated Datasets

We briefly introduce the integrated datasets below:

• CALCE [10, 47]: This dataset consists of 13 prismatic lithium-ion batteries, with LiCoO2 as the positive electrode and graphite as the negative electrode, while the electrolyte is unknown. The nominal capacity is 1.1 Ah or 1.35 Ah. The working temperature of all batteries is 25 degree Celsius. 2 different protocols are included totally in this dataset. • HNEI [6]: In this dataset, there are 14 18650-format lithium-ion batteries (LG Chem, ICR18650 C2) whose cathode is a mixture of LiCoO2 and LiNi0.4Co0.4Mn0.2O2, and the anode is graphite. The electrolyte composition is not disclosed, and the nominal capacity is 2.8 Ah for all batteries. There are 2 different protocols with a working temperature of 25 degree Celsius. • MATR [2, 33]: This dataset consists of 169 commercial Li-ion batteries in a format of 18650 cylindrical batteries whose posi-tive electrode is lithium iron phosphate (LiFePO4), the negative electrode is graphite, and the electrolyte is unknown. The nomi-nal capacity of all batteries is 1.1 Ah. All batteries were cycled under a working temperature of 30 degree Celsius with varied fast-charging protocols and identical discharge protocols. Totally, 81 different fast-charging protocols are included in this dataset. • UL_PUR [17]: This dataset covers 10 batteries in a format of 18650 cylindrical batteries. The cathode is LiNi0.8Co0.15Al0.05O2. The anode is graphite. The electrolyte formula is unknown. The nominal capacity is 3.4 Ah. The working temperature is 23 degree Celsius. All batteries underwent the same cycling protocol. • SNL [30]: This dataset consists of 50 batteries in the format of 18650 cylindrical batteries. The positive electrode covers LiFePO4, LiNi0.81Co0.14Al0.05O2, and LiNi0.84Mn0.06Co0.1O2, while the neg-ative electrode is graphite. The electrolyte formula is unknown. There are 3 nominal capacities consisting of 1.1 Ah, 3.2 Ah, and 3.0 Ah. There are 23 different protocols in this dataset with 3 different working temperatures (15°C, 25°C and 35°C). • RWTH [22]: This dataset has 48 lithium-ion batteries in the format of 18650 cylindrical batteries. The positive electrode is lithium nickel manganese cobalt oxide (NMC), and the negative electrode is carbon. The electrolyte is unknown. The nominal capacity is 3 Ah. All batteries are cycled with the same protocols with a working temperature of 25 degree Celsius. • MICH_EXP [28]: This dataset consists of 18 lithium-ion batter-ies in the format of pouch batteries. The positive electrode is LiNi1/3Co1/3Mn1/3O2 (NCM111), and the negative electrode is graphite. The electrolyte consists of 1M LiPF6 salt in solvents of ethylene carbonate (EC) and ethyl methyl carbonate (EMC) with a ratio of 3:7. The nominal capacity is 5.0 Ah. There are 6 different protocols with 3 different working temperatures in total (-5°C, 25°C, and 45°C). • MICH [44]: This dataset consists of 40 lithium-ion batteries in the format of pouch batteries. The positive electrode is NCM111 and the negative electrode is graphite. The electrolyte consists of 1.0 M LiPF6 salt in solvents of EC and EMC with a ratio of 3:7

[Source page 12]

KDD ’25, August 03–07, 2025, Toronto, ON, Canada Ruifeng Tan et al.

together with 2 wt% additive of vinylene carbonate. The nominal capacity is 2.36 Ah. There are 2 different protocols with 2 different working temperatures (25°C and 45°C). • HUST [27]: This dataset consists of 77 lithium-ion batteries in the format of 18650 cylindrical batteries. The positive electrode is lithium-iron-phosphate, and the negative electrode is graphite. The electrolyte for this dataset is unknown. The nominal capacity is 1.1 Ah. There are 77 different multi-stage discharge protocols but an identical fast-charging protocol with 30 degree Celsius as the working temperature. • Tongji [56]: This dataset contains 108 commercial Li-ion batteries in a format of 18650 cylindrical batteries, covering 3 chemical systems consisting of 3 different positive electrodes, 2 different negative electrodes, and an identical electrolyte. This dataset includes 2 nominal capacities (3.5 Ah and 2.5 Ah), 3 operating temperatures, and 6 charge/discharge protocols. • Stanford [5]: This dataset covers 41 batteries in the format of pouch batteries whose positive electrode is LiNi0.5Mn0.3Co0.2O2, negative electrode is artificial graphite. The electrolyte is a mix-ture of LiPF6, ethylene carbonate, ethyl methyl carbonate, dimethyl carbonate, and vinylene carbonate. The nominal capacity of these batteries is 0.24 Ah. All batteries underwent different formation protocols but were cycled with an identical charge/discharge protocol under a working temperature of 30 degree Celsius. • XJTU [40]: There are 23 batteries in this dataset in the format of 18650 cylindrical batteries. For all batteries, the positive electrode is LiNi0.5Co0.2Mn0.3O2 and the negative electrode is graphite. The electrolyte is unknown. The nominal capacity is 2 Ah. This dataset includes 2 different operation conditions with a working temperature of 20 degree Celsius. • ISU_ILCC [21]: This dataset comprises 240 502030-size Li-polymer batteries. The positive electrode is lithium nickel manganese cobalt oxide, and the negative electrode is graphite. The elec-trolyte remains unknown. And the nominal capacity is 0.25 Ah. There are 202 different charge/discharge protocols in this dataset, with 30 degree Celsius as the working temperature. • Zn-ion: This dataset consists of 100 zinc-ion batteries in the for-mat of coin batteries. The positive electrode is MnO2 while the negative electrode is zinc metal. The electrolyte is unknown. The discharge capacity of the 10𝑡ℎcycle was taken as the nomi-nal capacity for each battery. All batteries underwent the same charge/discharge protocol at 3 different working temperatures. • Na-ion: This dataset consists of 31 sodium-ion batteries in the format of 18650 cylindrical batteries. The positive electrode and the negative electrode are not disclosed. The electrolyte remains unknown. And the nominal capacity is 1.0 Ah. There are 12 different charge/discharge protocols in this dataset at 25 degree Celsius. • CALB: This dataset consists of 27 lithium-ion batteries in the format of prismatic batteries. The positive electrode is NMC, and the negative electrode is graphite. The electrolyte is not disclosed. The nominal capacity is 58 Ah for all batteries. There are 2 different protocols with 4 different working temperatures (0°C, 25°C, 35°C and 45°C).

B FURTHER EXPERIMENTAL DETAILS B.1 Further Details on Hyperparameters

For each model, we tried more than 20 different sets of hyperparam-eters and selected the hyperparameters that led to the lowest MAPE on the validation sets. The search ranges of hyperparameters are described as follows: batch size was chosen from [16, 32, 64, 128], learning rate was selected from [5×10−4, 5×10−3, 1×10−3, dropout rate was chosen from [0, 0.05, 0.1], and embedding dimension was selected from [32, 64, 128, 256]. Additionally, for CyclePatch models, both the number of intra-cycle encoder layers and the number of inter-cycle encoder layers were tuned from 0 to 12. The number of CNN layers is tuned from 1 to 8.

## B.2 Implementation Details of Baselines

In this subsection, we introduce how we implemented the baselines in detail. First, the cycling data are resampled into X ∈R3×30000

according to the process introduced in Section 4.1. After that, the three variables in each cycle are normalized as follows:

## p𝑖= p𝑖/𝑄𝑛𝑜𝑚𝑖𝑛𝑎𝑙 (12)

## v𝑖= v𝑖/𝑚𝑎𝑥(v𝑖) (13)

## s𝑖= s𝑖/𝑄𝑛𝑜𝑚𝑖𝑛𝑎𝑙 (14)

where p𝑖∈R300, v𝑖∈R300, s𝑖∈R300 represent the capacity, volt-age, and current records in the 𝑖𝑡ℎcycle. The 𝑄𝑛𝑜𝑚𝑖𝑛𝑎𝑙denotes the nominal capacity. Let X𝑖represent the normalized cycling data of the 𝑖𝑡ℎcycle. Then, Transformer encoder, LSTM, BiLSTM, GRU, BiGRU can directly model X𝑖and produce prediction as follows:

## H = 𝑓(X1:100) (15)

ˆ𝑦= Projection(H) (16)

where 𝑓denotes the processes described in the original papers, and X1:100 uses zeros as the placeholder when some cycles are not usable. The Projection(H) flattens H and then produces the prediction using a linear layer. For the MLP, we first use a linear layer to embed the X1:100:

## H = X1:100W + b (17)

where W ∈R30000×𝐷and b ∈R𝐷are learnable parameters. After that, stacked fully connected neural networks are employed to model H. In the 𝑙𝑡ℎstack, the process is:

ˆz𝑙= W𝑙 2𝜎(W𝑙 1z𝑙−1 + b𝑙 1) + b𝑙 2 (18)

z𝑙= 𝐿𝑁  ˆz𝑙+ z𝑙−1 (19)

where z𝑙−1 ∈R𝐷is the input to the 𝑙𝑡ℎstack, and z0 = H. Let 𝐿 denote the number of stacks, MLP finally produces the prediction as follows:

ˆ𝑦= W𝑜z𝐿+ b𝑜 (20)

where W𝑜∈R1×𝐷and b𝑜∈R1 are learnable parameters. Regarding the CNN, we first reshape X1:100 into the shape of S ∈R3,100,300, where 3 indicates the three variables (voltage, current and capacity), 100 is the number of maximum input cycles, 300 denotes the resampled length. Then, a CNN is utilized to model the S. In each layer, a Conv2d is first used, followed by ReLU activa-tion. After the activation, average pooling is used to extract useful

[Source page 13]

BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction KDD ’25, August 03–07, 2025, Toronto, ON, Canada

information. After a preset number of layers, a linear projection is used to produce the prediction. As for the DLinear, PatchTST, Autoformer, iTransformer, and MICN, we use the implementation in https://github.com/thuml/T

ime-Series-Library. Specifically, we slightly revise the classification implementations to make models usable for BLP.
