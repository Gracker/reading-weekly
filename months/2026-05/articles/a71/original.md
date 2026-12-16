
[Source page 1]

## Layer-wise LoRA fine-tuning: a similarity metric approach

## Keith Ando Ogawa 1 Bruno Lopes Yamamoto 1 Lucas Lauton de Alcantara 1 Lucas Pellicer 2

## Rosimeire Pereira Costa 2 Edson Bollis 2 Anna Helena Reali Costa 1 Artur Jordao 1

## Abstract

Pre-training Large Language Models (LLMs) on web-scale datasets becomes fundamental for ad-vancing general-purpose AI. In contrast, enhanc-ing their predictive performance on downstream tasks typically involves adapting their knowl-edge through fine-tuning. Parameter-efficient fine-tuning techniques, such as Low-Rank Adaptation (LoRA), aim to reduce the computational cost of this process by freezing the pre-trained model and updating a smaller number of parameters. In com-parison to full fine-tuning, these methods achieve over 99% reduction in trainable parameter count, depending on the configuration. Unfortunately, such a reduction may prove insufficient as LLMs continue to grow in scale. In this work, we ad-dress the previous problem by systematically se-lecting only a few layers to fine-tune using LoRA or its variants. We argue that not all layers con-tribute equally to the model adaptation. Lever-aging this, we identify the most relevant layers to fine-tune by measuring their contribution to changes in internal representations. Our method is orthogonal to and readily compatible with existing low-rank adaptation techniques. We reduce the trainable parameters in LoRA-based techniques by up to 50%, while maintaining the predictive performance across different models and tasks. Specifically, on encoder-only architectures, this reduction in trainable parameters leads to a negli-gible predictive performance drop on the GLUE benchmark. On decoder-only architectures, we achieve a small drop or even improvements in the predictive performance on mathematical problem-solving capabilities and coding tasks. Finally, this effectiveness extends to multimodal models, for which we also observe competitive results relative to fine-tuning with LoRA modules in all layers. Code is available at GitHub

1Escola Polit´ecnica, Universidade de S˜ao Paulo, S˜ao Paulo, Brazil 2Instituto de Ciˆencia e Tecnologia Ita´u (ICTi), S˜ao Paulo, Brazil.

## 1. Introduction

Pre-trained Large Language Models (LLMs) exhibit remark-able performance on natural language processing and now shape a new wave of progress in solving complex reasoning tasks (Bengio & et al., 2025; Maslej, 2025). However, this effectiveness comes with a substantial computational cost during the training and fine-tuning phases of LLMs. For example, a regular 16-bit fine-tuning of LLaMA with 65B parameters requires over 780GB of GPU memory (Dettmers et al., 2023). Such computational and infrastructural de-mands drive the industry to lead the most significant ad-vances in frontier AI research, as academia and small re-search centers lack resources to develop large and high-capacity models (Maslej, 2025; Morrison et al., 2025).

To address the previous issues, parameter-efficient fine-tuning (PEFT) methods emerge as alternatives to enable fine-tuning in low-resource environments (Ding et al., 2023). These techniques reduce the number of trainable parameters by freezing the majority of them and keeping, or introduc-ing, a small amount to optimize (Ding et al., 2023). In particular, Low-Rank Adaptation (LoRA) gains prominence due to its simplicity and effectiveness when fine-tuning and no additional inference latency (Hu et al., 2022). Build-ing upon the hypothesis that the change in weights during model adaptation has low intrinsic rank, LoRA operates by freezing the original weights of the model and adapting low-rank decomposition matrices, which leads to a substan-tial reduction of the adjustable parameters (Hu et al., 2022). Formally, instead of optimizing the entire pre-trained weight matrix W0 ∈Rd×k as in full fine-tuning, LoRA adapts two matrices B ∈Rd×r and A ∈Rr×k, with r ≪min(d, k). Their product is the update ∆W ∈Rd×k, further scaled by α

r and added to W0 to generate the fine-tuned matrix W ∈Rd×k as follows:

W = W0 + ∆W = W0 + α

r BA. (1)

Despite significantly reducing the number of adjustable pa-rameters, the remaining ones can still pose a prohibitive computational burden. Regardless of the existing challenges, LoRA and most of its variants approach the problem at the matrix level, focusing on aspects such as initialization strate-

1

## arXiv:2602.05988v1 [cs.LG] 5 Feb 2026

[Source page 2]

## Layer-wise LoRA fine-tuning: a similarity metric approach

Ideal Point

LoRA + Ours LoRA

LoRA + Ours LoRA

Full FT Full FT

75

80 LLaMA 2-7B Mistral-7B Gemma-7B

**Figure 1. Trade-offs between LoRA with and without our method. We fine-tune LLaMA 2-7B, Mistral-7B and Gemma-7B on Meta-MathQA and evaluate on GSM8K. Notably, our method reduces the number of trainable parameters while preserving predictive performance (in this case, increasing accuracy) compared to fine-tuning all layers with LoRA modules (standard practice). We observe the same behavior across different architectures, including multimodal models.**

![Figure 1](articles/a71/images/a71-001.png)

gies (Meng et al., 2025) and decomposition formats (Zhang et al., 2023), while more recent methods explore high-rank updates (Huang et al., 2025). Higher-level choices are typ-ically not part of these methods, despite their potential to further reduce the computational cost. In particular, deter-mining a selection of transformer layers to fine-tune is a promising approach that is orthogonal to these methods. Unless otherwise stated, in this work, fine-tune refers to LoRA fine-tune. In this direction, recent literature indicates that layers contribute unequally to changes in internal rep-resentations. More concretely, Skean et al. 2025 refute the common assumption that final-layer representations are the most useful for downstream tasks, implying that some low and mid-depth layers play crucial roles in various tasks. Jin et al. 2025 suggest that LLMs process tasks of different complexities in different layers, from which it follows that the contribution of a layer is task-specific. This context gives rise to a natural question: Is it possible to systemat-ically choose the most important layers for a specific task adaptation?

To answer this question, we propose a simple but effective method that explores the similarities between internal repre-sentations to identify the most important transformer layers of a model for a specific task. By measuring the importance of an entire transformer layer, our technique becomes or-thogonal to LoRA-like methods, enabling easy integration to push the computational efficiency even further. Figure 1 depicts this efficiency gain: we achieve results comparable to fine-tuning with all LoRA modules (standard practice) while using half of them.

Research statement and contributions. In general, our work has the following research statement. Given a LLM

and a task, we can effectively choose a subset of trans-former layers to fine-tune by measuring their participation in changes on internal representations. We quantify this relevance to the task by assessing the similarity between the input and output representations of a layer. The greater the contribution of a layer to the representation, the lower the similarity between its inputs and outputs. This subset comprises a configuration that, when fine-tuned, leads to an effective predictive ability while notably reducing the number of trainable parameters.

Among our contributions, we highlight the following. We introduce a novel systematic method for choosing trans-former layers to fine-tune that relies on layer contribution to changes in internal representations. From a practical perspective, we contribute to the progress of computational efficiency involving the fine-tuning of large language and multimodal models. Featuring a layer-level granularity, our technique enables a further reduction in the number of train-able parameters in constrained scenarios. From a theoretical perspective, our results suggest not only that certain layers are more influential on the fine-tuning process for a spe-cific task, but also that similarity metrics are adequate tools to find them, overperforming naive strategies and existing methods.

Extensive experiments confirm our statement and contribu-tions. Specifically, for encoder-only models, we achieve a 50% reduction in backbone trainable parameters com-pared to fine-tuning all layers with LoRA, with a maximum drop in predictive performance of 2.5 percentage points in the average score of the GLUE benchmark. Moreover, on decoder-only models, we obtain the same reduction, but with improvements in predictive performance on most tasks

2

[Source page 3]

## Layer-wise LoRA fine-tuning: a similarity metric approach

for LLaMA 2-7B and Mistral-7B-v0.1, and minor drops for Gemma-7B. Figure 1 illustrates these results and high-lights the competitive predictive performance even with half the parameter count. Finally, for this computational bud-get, we observe similar results with the multimodal model LLaVA-1.5-7B.

## 2. Related Work

LoRA and its variants. As LLMs continue to grow in scale, PEFT techniques arise as promising solutions to en-hance performance-to-parameter ratio in the fine-tuning pro-cess (Ding et al., 2023). Recent efforts in this research area concentrate on LoRA-based methods, as LoRA leverages a simple but effective approach: introducing low-rank ma-trix decompositions to adapt large models with significantly fewer trainable parameters. (Hu et al., 2022). Extending LoRA, AdaLoRA employs an SVD-like decomposition and dynamically distributes the parameter budget among the matrices according to their importance score (Zhang et al., 2023). From a different perspective, PiSSA preserves the low-rank decomposition structure of LoRA, but initializes it with the principal singular values and vectors of the pre-trained matrix (W0) (Meng et al., 2025).

Typically, LoRA and most of its variants limit the rank of the adjustment matrix to the r hyperparameter, constraining its representation expressiveness. On the other hand, HiRA guarantees high-rank updates by using the Hadamard prod-uct to build its adjustments (Huang et al., 2025). In contrast to these and other LoRA-based methods, our approach oper-ates in an orthogonal direction, offering an additional option to further reduce the computational cost by selecting a set of transformer layers to fine-tune through a computationally efficient process. Our method works before starting the fine-tuning phase and relies on inference, avoiding expensive additional training steps or any operation that interferes with fine-tuning latency. We confirm that our technique works well not only with LoRA but also with its modern variants, such as PiSSA (Meng et al., 2025).

Internal Representations and Similarity Metrics. The analysis of internal representations is a popular paradigm to better understand deep learning models (Jin et al., 2025; Skean et al., 2025). Specifically, representation similarity metrics become powerful tools to explore complex phenom-ena (Klabunde et al., 2025; Kornblith et al., 2019). As a concrete example, Jiang et al. 2025 use similarity metrics to improve inference latency by exploring the phenomenon of saturation of events, where model predictions are fully con-structed at a specific layer and remain unchanged through the subsequent transformations. In the context of model compression, Pons et al. 2024 employ similarity metrics as an estimation of layer importance in a layer pruning proce-dure. Rather than promoting architecture changes, in our

work, we adopt a similarity metric as an importance mea-sure for selecting layers to fine-tune. Our method quantifies the relevance of a transformer layer to changes in internal representations by assessing the dissimilarity between input and output representations. We select layers with high dis-similarity to fine-tune, as we associate this with impact on internal representations, see Figure 2.

Layer Selection. In the vision domain, Lee et al. 2023 introduce the term surgical fine-tuning: the practice of fine-tuning only a small contiguous subset of layers. Addition-ally, they propose a gradient-based metric to assign an im-portance value to a block of layers. Applying this idea to natural language processing, Lodha et al. 2023 establish Fisher Information Matrix (FIM) score as a measure of pa-rameter importance and assess its efficacy on encoder-only models. Our work also addresses the selection of layers to fine-tune, however, we approach the problem through the lens of internal representations. Although our technique shares properties with previous methods, in the sense of being task-specific, we contribute to the domain by propos-ing a novel perspective, focusing on interactions with other PEFT methods and investigating its effectiveness on modern architectures. Furthermore, our method not only exhibits better predictive performance in comparison to the FIM approach, but also leverages a computationally cheaper pro-cess as it relies on inferences instead of expensive training steps.

## 3. Preliminaries and Proposed Method

Problem statement. Recent literature suggests that while some transformer layers play crucial roles in the construc-tion of representations, others may be less important for specific models and data (Jiang et al., 2025; Jin et al., 2025; Skean et al., 2025). This evidence indicates that fine-tuning only the most important layers for a specific task could further improve the parameter efficiency of existing PEFT methods. Building upon this idea, we pose the following question: how to select a subset of transformer layers to finetune that matches the predictive performance of fine-tuning all layers? Here, the term layer refers to the en-tire transformer block, composed of normalizations, skip connections, attention modules, and multi-layer perceptron modules.

Definitions. Let F be a pre-trained large language model composed of M transformer layers, written as L1, L2, . . . , LM, where the embedding output is sequen-tially transformed from L1 to LM. Define D = {(xj, yj)}t j=1 as a downstream dataset of t samples for which we want to fine-tune F. For each layer Li, we define an internal representation Ri as the set of token representa-tions at a specific position in the output of Li across inputs xj. Similarly, we define R0 as the embedding layer output

3

[Source page 4]

## Layer-wise LoRA fine-tuning: a similarity metric approach

representation.

Given F and D, our layer importance metric assigns a value to each Li using R0, . . . , RM. From this importance, we can select the N most important ones, where N is a parameter, enabling us to control the computational cost. In our work, we explore the Centered Kernel Alignment (CKA) similarity metric to measure layer importance. According to Kornblith et al. 2019, CKA is a normalized version of the Hilbert-Schmidt Independence Criterion (HSIC) (Gretton et al., 2005), which ensures desired properties for similarity metrics. For notational simplicity, assume w and z as two representations Ri and Rj. Specifically, comparing w and z, let Kij = k(zi, zj) and Qij = q(wi, wj) where k and q are two kernels, p is the number of samples of the internal representation and H is the centering matrix Hp = Ip − 1 p11T. The empirical estimator of HSIC is:

HSIC(K, Q) = 1 (p −1)2 tr(KHQH). (2)

From Equation 2, Kornblith et al. 2019 estimates CKA in terms of:

CKA(K, Q) = HSIC(K, Q) p

HSIC(K, K)HSIC(Q, Q) . (3)

Proposed Method. Building upon the previous definitions, our technique proceeds as follows. Initially, we extract the internal representations from the output of each transformer layer and from the embedding layer output. In accordance with Klabunde et al. 2025, the most representative token representations in the output of a LLM layer are the <CLS> token on encoder-only architectures and the last token on autoregressive architectures (decoder-only). As the final classifiers of encoder-only models use the <CLS> token and the decoder-only models use the last token to define the prediction of the inference, the authors argue that these to-kens should contain all the relevant information. Therefore, we use their representations as the layer output representa-tion.

Subsequently, we use these representations to assign an importance value ILi ∈[0, 1] to each layer Li. We define our layer importance metric as one minus the similarity (dissimilarity), measured with CKA, of Ri−1 and Ri:

ILi = 1 −CKA(Ri−1, Ri). (4)

Importantly, given that Li is the only structure between Ri−1 and Ri, it is intuitive to attribute the changes in Ri, quantified by their dissimilarity, to Li. We hypothesize that the layer with the highest dissimilarity between its input and output representations has the most impact on the changes in internal representations. For this reason, it is a promising candidate to fine-tune. Building upon the previous idea,

**Figure 2. Overview of our method. We only fine-tune the subset of layers with the lowest similarity between their input and output representation (red parts).**

![Figure 2](articles/a71/images/a71-002.png)

we choose N layers to fine-tune by selecting the top N layers with the highest dissimilarities. Using this subset, we reduce the computational cost of any LoRA-like method, such as PiSSA (Meng et al., 2025), with minimal predictive ability degradation. Extensive experiments support our idea, indicating that this importance metric built with CKA is suitable to choose good subsets of transformer layers to fine-tune.

## 4. Experiments

Experimental Setup. We conduct experiments on encoder-only transformer architectures with RoBERTabase (Liu et al., 2019) and DeBERTa-v3base (He et al., 2021). On decoder-only transformer architectures, we use LLaMA 2-7B (Tou-vron et al., 2023), Mistral-7B-v0.1 (Jiang et al., 2023), and Gemma-7B (Team et al., 2024). On a multimodal con-text, we evaluate our method on LLaVA-1.5-7B (Liu et al., 2024a). Our evaluation tasks for LLMs encompass both nat-ural language understanding (NLU) and generation (NLG). To ensure a fair comparison with previous work, we fol-low the setup by Hu et al. 2022 and Zhang et al. 2023 for RoBERTabase and DeBERTa-v3base, respectively, on NLU. Therefore, we set the LoRA rank to 8 and the alpha to 16 for both models. On NLG, we adopt the setup by Meng et al. 2025 for LLaMA 2-7B, Mistral-7B-v0.1, and Gemma-7B. Thus, we set the LoRA rank and alpha to 128 for these models. For the multimodal model LLaVA-1.5-7B, we em-ploy an authorial setup to fine-tune for science question answering. We also set the LoRA rank and alpha to 128 for the multimodal model.

Evaluating on NLU. For NLU, we assess our method with RoBERTabase and DeBERTa-v3base on the GLUE bench-mark (Wang et al., 2019). For both models, we select six layers (half of the layers composing the architecture) to

4

[Source page 5]

## Layer-wise LoRA fine-tuning: a similarity metric approach

fine-tune with LoRA. In particular, we avoid considering the first layer for encoder-only models, see Appendix for more details. Table 1 summarizes the results.

We observe that applying our method and fine-tuning the subset of layers with LoRA results in a marginal predictive performance drop and a 50% reduction in the backbone trainable parameters. As our method exhibits a comparable average predictive performance with a significant decrease in the number of trainable parameters, these results translate into a more effective use of computational resources. To the best of our knowledge, the work by Lodha et al. 2023 is the only existing approach to tackle the problem of se-lecting layers to fine-tune in transformer architectures. In contrast to our method, their technique involves a higher computational cost, as it requires calculating the FIM score over training steps, and also exhibits a lower predictive per-formance. Specifically, in comparison to the regular LoRA, we achieve the parameter reduction of 50% with only an average drop in predictive performance of 0.27 percentage points with DeBERTa-v3base. In contrast, the method by Lodha et al. 2023 suffers from an average drop of 7.68 with the same configuration. With RoBERTabase, although our method also presents a greater average predictive perfor-mance compared to the FIM score approach (Lodha et al., 2023), the gap is tight. We believe that this difference in results between models is due to the large amount of param-eters outside of the layers in RoBERTabase, as it possibly reduces the impact of layer selection for fine-tuning. The previous results support our research statement. In partic-ular, we identify subsets of layers to fine-tune that exhibit competitive predictive performance while still significantly reducing the number of trainable parameters. Moreover, our method outperforms the existing approach, reinforcing its effectiveness.

Evaluating on NLG. For NLG, we evaluate our method with LLaMA 2-7B, Mistral-7B-v0.1, and Gemma-7B on mathematical problem-solving capabilities and cod-ing proficiency. On mathematical problem-solving capa-

**Table 1. Results of RoBERTabase and DeBERTa-v3base fine-tuned on the GLUE benchmark. We report Matthew’s correlation for CoLA, overall (matched and mismatched) accuracy for MNLI, Pearson correlation for STSB, and accuracy for other tasks. DeBERTa-v3base results for full fine-tuning and LoRA (Hu et al., 2022) are from PiSSA (Meng et al., 2025) work. RoBERTabase results for full fine-tuning and LoRA are from LoRA (Hu et al., 2022) work. The remaining results are from our experiments. We report the average of three runs.**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

DeBERTa-v3base (Full FT) 184M 89.90 95.63 89.46 69.19 94.03 92.40 83.75 91.60 88.25 DeBERTa-v3base (LoRA) 1.33M 90.65 94.95 89.95 69.82 93.87 91.99 85.20 91.60 88.50 DeBERTa-v3base (FIM + LoRA) 0.66M 86.85 91.44 78.43 61.11 92.32 90.69 58.24 85.46 80.82 DeBERTa-v3base (Ours + LoRA) 0.66M 89.93 94.84 89.38 67.16 93.80 91.93 87.84 90.90 88.23

RoBERTabase (Full FT) 125M 87.60 94.80 90.20 63.60 92.80 91.90 78.70 91.20 86.40 RoBERTabase (LoRA) 0.3M 87.50 95.10 89.70 63.40 93.30 90.80 86.60 91.50 87.2 RoBERTabase (FIM + LoRA) 0.15M 86.90 93.65 89.22 58.73 93.01 89.67 71.60 90.45 84.16 RoBERTabase (Ours + LoRA) 0.15M 86.70 93.60 88.60 61.30 92.80 89.70 74.50 90.20 84.70

bilities, we fine-tune the models on MetaMathQA (Yu et al., 2024) and evaluate on GSM8K (Cobbe et al., 2021) and MATH (Hendrycks et al., 2021) validation sets. On coding proficiency, we fine-tune the models on Code-Feedback (Zheng et al., 2024) and evaluate on Hu-manEval (Mark Chen, 2021) and MBPP (Austin et al., 2021). Once again, we select half of the total layers for all models. Table 2 introduces the results.

In contrast to NLU, results across models share different patterns. Specifically, from Table 2, we note that applying our method together with both LoRA and PiSSA on Gemma-7B leads to small predictive performance drops in all tasks. On the other hand, on LLaMA 2-7B and Mistral-7B-v0.1, even with a substantial reduction of trainable parameters, most tasks had an improvement in predictive performance. Figure 4 illustrates these differences per model.

According to Figure 4, even though different decoder-only architectures exhibit distinct behaviours with our method, for each model, the results are homogeneous across tasks. Therefore, we believe that selecting a subset of layers to fine-tune may be model-specific. In addition, to the extent of our knowledge, it is unknown if every model has an ideal subset to fine-tune that leads to improvements or negligible degradation in predictive performance over fine-tuning all layers. However, in the following experiment, we show that our method produces subsets to fine-tune that outperform other simple strategies, indicating that CKA dissimilarity identify adequate subsets. Regardless of the diverse patterns across models, the results support our research statement. Specifically, we successfully fine-tune only a small subset of layers while matching or even surpassing the predictive performance of fine-tuning all layers. Finally, we observe that applying our method with PiSSA also leads to effec-tive predictive performances, reinforcing that our method is agnostic to the PEFT technique.

**Table 2. Results of LLaMA 2-7B, Mistral-7B-v0.1, and Gemma-7B. We report pass@1 on base tests for HumanEval and MBPP. For GSM8K and MATH, we report accuracy, as it is the standard metric. Results for full finetuning, LoRA (Hu et al., 2022) and PiSSA are from PiSSA (Meng et al., 2025) work. The remaining results are from our experiments. We report the average of three runs with standard deviations.**

Model Params Strategy GSM8K MATH HumanEval MBPP

LLaMA 2-7B

6738M Full FT 49.13±0.21 7.29±0.22 21.20±0.30 35.59±0.25 320M LoRA 42.85±0.12 5.50±0.33 18.35±0.31 35.50±0.14 320M PiSSA 53.22±0.55 7.47±0.34 21.92±0.38 37.24±0.63 159M LoRA + Ours 47.28±0.44 6.45±0.06 21.77±0.97 37.67±0.40 159M PiSSA + Ours 54.79±0.92 8.83±0.13 25.63±2.80 40.50±1.14

Mistral-7B

7240M Full FT 69.91±0.25 18.64±0.35 45.31±0.14 51.46±0.13 335M LoRA 69.50±0.42 20.08±0.20 43.78±0.34 58.46±0.37 335M PiSSA 73.31±0.23 23.12±0.52 46.88±0.25 62.55±0.58 167M LoRA + Ours 72.76±0.88 20.85±0.75 48.20±1.20 61.80±0.66 167M PiSSA + Ours 72.66±0.46 20.77±0.28 49.40±0.60 60.90±0.17

Gemma-7B

8540M Full FT 72.09±0.32 22.71±0.34 47.02±0.27 55.67±0.50 400M LoRA 75.11±0.64 30.41±0.48 53.70±0.23 65.58±0.29 400M PiSSA 77.78±0.32 31.33±0.33 54.31±0.28 66.17±0.43 200M LoRA + Ours 74.58±0.38 28.59±0.38 51.56±2.33 62.07±1.94 200M PiSSA + Ours 74.83±1.07 27.75±0.32 52.00±0.35 62.97±1.52

5

[Source page 6]

## Layer-wise LoRA fine-tuning: a similarity metric approach

Is CKA dissimilarity a good layer importance measure? To evaluate the effectiveness of CKA dissimilarity as a layer importance measure, we first replace it with naive heuristics to choose layers to fine-tune on the GLUE bench-mark. We argue that a good layer importance measure should match or exceed the performance of simple heuris-tics, as one could use them instead of more complex criteria such as FIM (Lodha et al., 2023) or CKA. Figure 3 intro-duces an overview of these heuristics. Importantly, these heuristics remain fixed across different datasets, while our approach chooses subsets to fine-tune for each one. Over-all, our method outperforms naive strategies when selecting layers from RoBERTabase to fine-tune on the GLUE bench-mark. We achieve significant improvements in comparison to most of them, while we made slight gains in comparison to selecting the middle layers. In particular, the differences on the GLUE average score between our approach and the Last, First, Middle, Extremes, and Alternate heuristics are, in percentage points, respectively: 1.3, 2.5, 0.2, 1.5, and 0.4. We hypothesize that selecting middle layers leads to compet-itive results due to the crucial role that they play in handling complex inputs (Skean et al., 2025). Thus, aiming only at these structures is an easy way to guarantee a capacity to adapt to downstream tasks. To further investigate how our technique differentiates from this best-performing simple heuristic, we evaluate both methods on selecting layers to fine-tune LLaMA 2-7B, Mistral-7B-v0.1, and Gemma-7B on mathematical problem-solving capabilities and coding proficiency. Table 3 introduces the results.

Although the middle layers heuristic shows better predic-tive performance on Gemma-7B evaluations, our method exhibits overall better results. Specifically, while our tech-nique maintains a maximum of 2.73 percentage points of difference compared to selecting the middle layers on its losing cases, the naive strategy reaches a catastrophic 7.57 percentage points gap with respect to the predictive perfor-mance of our method on HumanEval with Mistral-7B. We argue that our method avoids these catastrophic cases as it selects a subset of layers that strongly contribute to the changes in representations. In contrast, only looking at the same layers (e.g, middle ones) makes it possible to miss

**Figure 3. Simple layer selection strategies. Red rectangles repre-sent trainable layers and blue rectangles frozen ones.**

![Figure 3](articles/a71/images/a71-003.png)

crucial layers for specific tasks. These results confirm the effectiveness of CKA dissimilarity as a layer importance measure. Our method not only matches fine-tuning all lay-ers, but also outperforms simple heuristics. Together, these observations suggest that we find effective subsets of layers to fine-tune, corroborating our research statement.

On the computational efficiency. The absence of LoRA modules in a set of layers promotes a decrease in the com-putational cost of the fine-tuning process. To quantify this effect, we measure the training time and GPU memory usage in the fine-tune of RoBERTabase on the GLUE benchmark and of LLaMA 2-7B on MetaMathQA.

Figure 5 (Left) shows that applying our method substan-tially reduces the training time with RoBERTabase. The acceleration varies according to the selected layers. For example, while configurations that choose the first layers (e.g, RTE configuration) display an average acceleration of approximately 1.1, the ones that don’t (e.g, SST2 con-figuration) exhibit higher values, reaching almost 1.4. We believe that this difference occurs because configurations with only the last layers can completely exclude the first ones from the backpropagation process. In contrast, oth-ers that include these layers need to calculate the gradient until it reaches them. Besides this additional speedup, the selection of layers to fine-tune yields significant accelera-tion. In LLaMA-2-7B fine-tune, we obtain a speedup of approximately 1.25 with a configuration that includes initial layers. This result, together with the average acceleration of 1.174 with RoBERTabase, confirms the effective speedup our method provides across different scenarios.

Regarding memory usage, Figure 5 (Right) shows that the memory consumption shares the same pattern as ac-celeration: configurations concentrating deep layers lever-age an additional reduction. Regardless of this behaviour, RoBERTabase exhibits an average reduction in memory us-age close to 20%. Once again, LLaMA-2-7B presents a

**Table 3. Results of LLaMA 2-7B, Mistral-7B-v0.1, and Gemma-7B using our method and the middle layers heuristic to select layers. We report pass@1 on base tests for HumanEval and MBPP. For GSM8K and MATH, we report accuracy, as it is the standard metric. Bold values indicate the best results with LoRA and PiSSA of each model. We report the average of three runs with standard deviations.**

Model Params Strategy GSM8K MATH HumanEval MBPP

LLaMA 2-7B 159M LoRA + Ours 47.28±0.44 6.45±0.06 21.77±0.97 37.67±0.40 159M LoRA + Middle 45.33±0.87 6.62±0.21 23.80±1.59 35.80±0.66 159M PiSSA + Ours 54.79±0.92 8.83±0.13 25.63±2.80 40.50±1.14 159M PiSSA + Middle 52.86±0.50 8.44±0.08 23.20±1.04 39.33±0.75

Mistral-7B 167M LoRA + Ours 72.76±0.88 20.85±0.75 48.20±1.20 61.80±0.66 167M LoRA + Middle 71.95±0.53 20.69±0.55 40.63±2.89 62.23±0.29 167M PiSSA + Ours 72.66±0.46 20.77±0.28 49.40±0.60 60.90±0.17 167M PiSSA + Middle 72.80±0.57 21.51±0.08 46.53±2.48 61.30±0.82

Gemma-7B 200M LoRA + Ours 74.58±0.38 28.59±0.38 51.56±2.33 62.07±1.94 200M LoRA + Middle 76.72±0.53 29.03±0.22 50.20±1.25 64.80±0.50 200M PiSSA + Ours 74.83±1.07 27.75±0.32 52.00±0.35 62.97±1.52 200M PiSSA + Middle 76.52±0.59 27.49±0.19 52.63±1.44 62.60±1.91

6

[Source page 7]

**Figure 4. Relative performance of our method with different decoder-only models across multiple tasks. Each value is the difference between the predictive performance of a fine-tune in all layers and in a subset of 50% of the layers; therefore, positive numbers indicate gains and negative numbers indicate drops.**

![Figure 4](articles/a71/images/a71-004.png)

substantial efficiency gain by reducing the memory usage by around 15% even when selecting the first layers. There-fore, we achieve a significant reduction in memory usage, even with unprivileged configurations.

On the number of selected layers. For our previous ex-periments, we chose to select half of the total layers to fine-tune, promoting a parameter reduction of 50%. Since this choice may be excessive or insufficient to fit a specific computational budget, an immediate question is: What is the behavior of our method with different numbers of selected layers?

To answer this question, we evaluate RoBERTabase fine-tuned varying the number of layers (see parameter N in Section 3) on the GLUE benchmark. Table 4 introduces the results and shows an interesting pattern: most tasks achieve their highest predictive performance or a value close to it with three or six selected layers. This result indicates that a few layers may be enough to address the majority of an adaptation to a downstream task. Regardless of this behav-ior, our technique exhibits a low predictive performance drop with different numbers of selected layers. Therefore, we confirm that our method is suitable for various com-putational budgets, having the ability to handle different resource restrictions.

On the role of LoRA rank. The rank hyperparameter (r) of LoRA both defines the maximum rank of the adjustment and the number of parameters in the modules. Huang et al. 2025

**Table 4. Results of selecting layer subsets of different sizes us-ing our method with RoBERTabase on the GLUE benchmark. We report Matthew’s correlation for CoLA, overall (matched and mis-matched) accuracy for MNLI, Pearson correlation for STSB, and accuracy for other tasks. We report the average of three runs.**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

RoBERTabase (LoRA + Ours - One Layer) 0.025M 80.49 92.85 81.54 51.55 89.18 86.70 61.61 85.77 78.71 RoBERTabase (LoRA + Ours - Three Layers) 0.075M 85.18 93.80 87.17 59.93 91.98 88.18 73.40 90.02 83.70 RoBERTabase (LoRA + Ours - Six Layers) 0.15M 86.74 93.60 88.60 61.30 92.80 89.70 74.50 90.17 84.66 RoBERTabase (LoRA + Ours - Nine Layers) 0.22M 87.03 90.34 86.93 60.82 92.80 89.54 77.61 90.52 84.96

associate an increase in rank with additional expressiveness in updates and predictive performance gains, highlighting the importance of this hyperparameter. As we reduce the number of parameters by using fewer modules, a natural question arises: Does redistributing all parameters to the most important layers, via a rank increase in their LoRA modules, improve predictive performance compared to fine-tuning all layers?

To answer this question, we use our method to select a subset of layers to fine-tune RoBERTabase with LoRA, doubling the rank of the baseline setup to 16, on the GLUE benchmark. An important observation is that this setup maintains the same number of parameters as the baseline, as the selection of layers and the rank increase compensate for each other in terms of parameter count. When increasing the rank, we ensure that the ratio between rank and alpha hyperparame-ters of LoRA remains the same, as suggested by previous work (Huang et al., 2025; Liu et al., 2024b; Meng et al., 2025). Table 5 introduces the results and shows that a re-distribution of parameters does not effectively improve task performance. We found these results counterintuitive, as recent work underscores the importance of the rank (Huang et al., 2025). However, the unique setup with rank increases in specific layers could explain this difference. Specifically, results on MRPC, CoLA, QNLI, and STSB exhibit a slight drop, while other tasks display minor gains. Overall, these changes translate into a 0.09 percentage points gain on aver-

**Table 5. Comparison between selecting a subset of layers with our method on RoBERTabase. Following the GLUE benchmark standard practices, we report Matthew’s correlation for CoLA, overall (matched and mismatched) accuracy for MNLI, Pearson correlation for STSB, and accuracy for other tasks. We report the average of three runs.**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

RoBERTabase (LoRAr=8) 0.30M 87.50 95.10 89.70 63.40 93.30 90.80 86.60 91.50 87.2 RoBERTabase (LoRA + Oursr=8) 0.15M 86.70 93.60 88.60 61.30 92.80 89.70 74.50 90.20 84.70 RoBERTabase (LoRA + Oursr=16) 0.30M 86.92 93.84 88.23 60.14 92.69 90.04 76.30 90.18 84.79

7

[Source page 8]

**Figure 5. Left: Speedup in fine-tuning of RoBERTabase in the GLUE benchmark. We calculate the speedup in comparison to the fine-tuning with LoRA modules in all layers. Right: Mean memory allocated per task in fine-tuning of RoBERTabase in the GLUE benchmark. We measure the maximum memory usage for each training step.**

![Figure 5](articles/a71/images/a71-005.png)

age in comparison with our results with rank equal to eight. We believe that the reason for this unexpected outcome is the nature of our approach. As we use the dissimilarity of representations, including multiple samples, we select layers that interact with general characteristics of the data. Our hypothesis is that low-rank adjustments are enough to address these coarse-grained patterns as they tend to be less complex in comparison to fine-grained details. Therefore, we argue that rank increase is ineffective with our method because we aim at interactions between layers and data that probably lack the necessity of additional expressiveness.

Effectiveness with multimodal models. Beyond the lan-guage domain, we assess our method with the multimodal model LLaVA-1.5-7B (Liu et al., 2024a) on the question an-swering benchmark ScienceQA (Lu et al., 2022). We select half of the total layers of the language tower to fine-tune and evaluate with the LMMS-eval framework (Zhang et al., 2024).

In this setting, our method achieves an average accuracy of 79.26%, while fine-tuning with all LoRA modules exhibits an average accuracy of 79.49%. This marginal difference of 0.23 percentage points, even with a reduction from 160M to 80M trainable parameters, suggests that our technique also chooses adequate subsets of layers for multimodal mod-els. Therefore, we confirm the efficacy of our method on a multimodal model that has a different training process and architecture in comparison to the extensively addressed before LLMs.

## 5. Conclusions

LoRA and its variants demonstrate the capacity to drastically reduce the number of trainable parameters while maintain-

ing the predictive performance of the fine-tuned model. In this work, we explore, through the lens of representation sim-ilarity, an orthogonal direction to these methods to further increase computational efficiency: the selection of layers to fine-tune with LoRA. Throughout extensive experiments, we show that our method successfully reduces the number of trainable parameters while preserving predictive perfor-mance in comparison to the regular LoRA. In particular, we observe predictive performance gains for LLaMA-2-7B and Mistral-7B with a 50% reduction in trainable parameters, and negligible drops for other popular language models. No-tably, we also achieve a competitive predictive performance with the multimodal model LLaVA-1.5-7B, demonstrating the effectiveness of our method beyond the language do-main. Finally, to the best of our knowledge, our work is the first to explore effective subsets of layers to fine-tune with LoRA across a wide set of models and tasks, including a multimodal architecture.

Open questions and room for improvement Despite the positive results, some questions remain unaddressed in this paper: 1) ILi is an importance metric that measures the individual contribution of each layer. Is there an importance metric that successfully captures not only the contribution of a layer to the changes of internal representations, but also the interactions between them? 2) Instead of selecting the important layers to fine-tune, is it possible to define an ideal LoRA rank for each layer? 3) We select layers to fine-tune through a similarity metric perspective. Are there other effective approaches? Although we do not address these questions in our study, we highlight them as promising research directions for future work.

8

[Source page 9]

## Layer-wise LoRA fine-tuning: a similarity metric approach

## 6. Acknowledgments

The authors would like to thank Instituto de Ciˆencia e Tec-nologia Ita´u (ICTi) and Programa de Bolsas Ita´u (PBI). This study was financed in part by the Coordenac¸˜ao de Aperfeic¸oamento de Pessoal de N´ıvel Superior – Brasil (CAPES) – Finance Code 001. Anna H. Reali Costa would like to thank grant #312360/2023-1 CNPq.

## References

Austin, J., Odena, A., Nye, M., Bosma, M., Michalewski, H., Dohan, D., Jiang, E., Cai, C., Terry, M., Le, Q., and Sutton, C. Program synthesis with large language models. In arXiv, 2021.

Bengio, Y. and et al. International AI safety report, 2025.

Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun, H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J., Nakano, R., Hesse, C., and Schulman, J. Training verifiers to solve math word problems, 2021.

Dettmers, T., Pagnoni, A., Holtzman, A., and Zettlemoyer, L. Qlora: Efficient finetuning of quantized llms. In Neural Information Processing Systems (NeurIPS), 2023.

Ding, N., Qin, Y., Yang, G., Wei, F., Yang, Z., Su, Y., Hu, S., Chen, Y., Chan, C.-M., Chen, W., Yi, J., Zhao, W., Wang, X., Liu, Z., Zheng, H.-T., Chen, J., Liu, Y., Tang, J., Li, J., and Sun, M. Parameter-efficient fine-tuning of large-scale pre-trained language models. Nature Machine Intelligence, 2023.

Gretton, A., Bousquet, O., Smola, A., and Scholkopf, B. Measuring statistical dependence with hilbert-schmidt norms. In International Conference on Algorithmic Learning Theory (ALT), 2005.

He, P., Liu, X., Gao, J., and Chen, W. Deberta: Decoding-enhanced bert with disentangled attention. In Interna-tional Conference on Learning Representations (ICLR), 2021.

Hendrycks, D., Burns, C., Kadavath, S., Arora, A., Basart, S., Tang, E., Song, D., and Steinhardt, J. Measuring mathematical problem solving with the MATH dataset. In Neural Information Processing Systems (NeurIPS), 2021.

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., and Chen, W. LoRA: Low-rank adaptation of large language models. In International Conference on Learning Representations (ICLR), 2022.

Huang, Q., Ko, T., Zhuang, Z., Tang, L., and Zhang, Y. HiRA: Parameter-efficient hadamard high-rank adapta-tion for large language models. In International Confer-ence on Learning Representations (ICLR), 2025.

Jiang, A. Q., Sablayrolles, A., Mensch, A., Bamford, C., Chaplot, D. S., de las Casas, D., Bressand, F., Lengyel, G., Lample, G., Saulnier, L., Lavaud, L. R., Lachaux, M.-A., Stock, P., Scao, T. L., Lavril, T., Wang, T., Lacroix, T., and Sayed, W. E. Mistral 7b, 2023.

Jiang, J., Zhou, J., and Zhu, Z. Tracing representation pro-gression: Analyzing and enhancing layer-wise similarity. In International Conference on Learning Representations (ICLR), 2025.

Jin, M., Yu, Q., Huang, J., Zeng, Q., Wang, Z., Hua, W., Zhao, H., Mei, K., Meng, Y., Ding, K., Yang, F., Du, M., and Zhang, Y. Exploring concept depth: How large lan-guage models acquire knowledge and concept at different layers? In International Conference on Computational Linguistics (COLING), 2025.

Klabunde, M., Wald, T., Schumacher, T., Maier-Hein, K., Strohmaier, M., and Lemmerich, F. Resi: A comprehen-sive benchmark for representational similarity measures. In International Conference on Learning Representations (ICLR), 2025.

Kornblith, S., Norouzi, M., Lee, H., and Hinton, G. Sim-ilarity of neural network representations revisited. In International Conference on Machine Learning (ICML), 2019.

Lee, Y., Chen, A. S., Tajwar, F., Kumar, A., Yao, H., Liang, P., and Finn, C. Surgical fine-tuning improves adaptation to distribution shifts. In International Conference on Learning Representations (ICLR), 2023.

Liu, H., Li, C., Li, Y., and Lee, Y. J. Improved baselines with visual instruction tuning. In Computer Vision and Pattern Recognition Conference (CVPR), 2024a.

Liu, S.-Y., Wang, C.-Y., Yin, H., Molchanov, P., Wang, Y.-C. F., Cheng, K.-T., and Chen, M.-H. Dora: Weight-decomposed low-rank adaptation. In International Con-ference on Machine Learning (ICML), 2024b.

Liu, Y., Ott, M., Goyal, N., Du, J., Joshi, M., Chen, D., Levy, O., Lewis, M., Zettlemoyer, L., and Stoyanov, V. Roberta: A robustly optimized bert pretraining approach. In arXiv, 2019.

Lodha, A., Belapurkar, G., Chalkapurkar, S., Tao, Y., Ghosh, R., Basu, S., Petrov, D., and Srinivasan, S. On surgi-cal fine-tuning for language encoders. In Conference on Empirical Methods in Natural Language Processing (EMNLP), 2023.

Lu, P., Mishra, S., Xia, T., Qiu, L., Chang, K.-W., Zhu, S.-C., Tafjord, O., Clark, P., and Kalyan, A. Learn to explain: Multimodal reasoning via thought chains for science question answering. In Neural Information Pro-cessing Systems (NeurIPS), 2022.

9

[Source page 10]

## Layer-wise LoRA fine-tuning: a similarity metric approach

Mark Chen, e. a. Evaluating large language models trained on code. In arXiv, 2021.

Maslej, N. Artificial intelligence index report. https://hai.stanford.edu/ai-index/ 2025-ai-index-report, 2025.

Meng, F., Wang, Z., and Zhang, M. Pissa: Principal sin-gular values and singular vectors adaptation of large lan-guage models. In Neural Information Processing Systems (NeurIPS), 2025.

Morrison, J., , and et al. Holistically evaluating the environ-mental impact of creating language models. In Interna-tional Conference on Learning Representations (ICLR), 2025.

Pons, I., Yamamoto, B., Costa, A. H. R., and Jordao, A. Effective layer pruning through similarity metric perspec-tive. In International Conference on Pattern Recognition (ICPR), 2024.

Skean, O., Arefin, M. R., Zhao, D., Patel, N., Naghiyev, J., LeCun, Y., and Shwartz-Ziv, R. Layer by layer: Un-covering hidden representations in language models. In International Conference on Machine Learning (ICML), 2025.

Team, G., Mesnard, T., Hardin, C., Dadashi, R., Bhupatiraju, S., Pathak, S., Sifre, L., Rivi`ere, M., Kale, M. S., and et al., J. L. Gemma: Open models based on gemini research and technology. In arXiv, 2024.

Touvron, H., Martin, L., Stone, K., Albert, P., Almahairi, A., Babaei, Y., Bashlykov, N., Batra, S., Bhargava, P., and et al., S. B. Llama 2: Open foundation and fine-tuned chat models. In arXiv, 2023.

Wang, A., Singh, A., Michael, J., Hill, F., Levy, O., and Bowman, S. R. Glue: A multi-task benchmark and anal-ysis platform for natural language understanding. In International Conference on Learning Representations (ICLR), 2019.

Yu, L., Jiang, W., Shi, H., YU, J., Liu, Z., Zhang, Y., Kwok, J., Li, Z., Weller, A., and Liu, W. Metamath: Bootstrap your own mathematical questions for large language mod-els. In International Conference on Learning Representa-tions (ICLR), 2024.

Zhang, K., Li, B., Zhang, P., Pu, F., Cahyono, J. A., Hu, K., Liu, S., Zhang, Y., Yang, J., Li, C., and Liu, Z. Lmms-eval: Reality check on the evaluation of large multimodal models, 2024.

Zhang, Q., Chen, M., Bukharin, A., He, P., Cheng, Y., Chen, W., and Zhao, T. Adaptive budget allocation for parameter-efficient fine-tuning. In International Confer-ence on Learning Representations (ICLR), 2023.

Zheng, T., Zhang, G., Shen, T., Liu, X., Lin, B. Y., Fu, J., Chen, W., and Yue, X. OpenCodeInterpreter: Integrat-ing code generation with execution and refinement. In Findings of the Association for Computational Linguistics (ACL), 2024.

10

[Source page 11]

## Layer-wise LoRA fine-tuning: a similarity metric approach

## A. The first layer of encoder-only models

We observe that our method assigns a counterintuitive im-portance value to the first layer of encoder-only models. Figure 6 shows that the first layer input and output represen-tations consistently display a near-zero similarity, which im-plies an IL1 close to its maximum value. This phenomenon occurs because CKA uses centered matrices in its compu-tation. In the input of the first layer, the representation is still untouched. Therefore, as we take the ¡CLS¿ token representation for every sample, the mean becomes this rep-resentation and the centered matrix zeroed, which causes the CKA to be zero in the first layer of encoder-only mod-els. Beyond this investigation, we conduct an experiment to evaluate the impact of the first layer on predictive perfor-mance. We pick a set of layers to fine-tune RoBERTabase in the GLUE benchmark with and without the first one. As we observe an average difference of less than 0.2 percent-age points between these two configurations, we conclude that the first layer does not play a crucial role for all tasks. Therefore, to ensure consistency, we exclude the first layer from the set of candidates for our selected subset of layers.

**Figure 6. CKA value per layer of RoBERTabase in different tasks of the GLUE benchmark.**

![Figure 6](articles/a71/images/a71-006.png)

11
