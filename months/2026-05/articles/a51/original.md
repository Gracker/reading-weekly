
[Source page 1]

Hierarchical Pre-Training of Vision Encoders with Large Language Models

Eugene Lee1, Ting-Yu Chang2, Jui-Huang Tsai2, Jiajie Diao1, Chen-Yi Lee2

The field of computer vision has experienced significant advancements through scalable vision encoders and mul-timodal pre-training frameworks. However, existing ap-proaches often treat vision encoders and large language models (LLMs) as independent modules, limiting the inte-gration of hierarchical visual features. In this work, we pro-pose HIVE (Hierarchical Pre-Training of Vision Encoders), a novel framework that enhances vision-language align-ment by introducing hierarchical cross-attention between the vision encoder and LLM. Unlike conventional meth-ods that flatten image embeddings, HIVE enables struc-tured feature fusion across multiple layers, improving gra-dient flow and representation learning. To optimize this in-teraction, we introduce a three-stage training strategy that progressively aligns the vision encoder with the LLM, en-suring stable optimization and effective multimodal fusion. Empirical evaluations demonstrate that HIVE achieves su-perior performance not only in image classification but also on various vision-language tasks, outperforming self-attention-based methods in benchmarks such as MME, GQA, OK-VQA, and ScienceQA. Our results highlight the benefits of hierarchical feature integration, paving the way for more efficient and expressive vision-language models.

1. Introduction

The field of computer vision has advanced rapidly through scalable vision encoders and multimodal pre-training. Models like AIMv2 [16] leverage autoregres-sive pre-training to achieve strong performance across di-verse benchmarks. However, a critical challenge remains: existing approaches typically feed flattened image embed-dings directly into the input layer of large language models (LLMs). This shallow integration restricts the utilization of hierarchical visual features and limits gradient flow across model layers.

Project page and code: https://eugenelet.github.io/ HIVE-Project/

**Figure 1. Overview of the proposed Hierarchical Pre-Training of Vision Encoders (HIVE) framework. The vision encoder extracts hierarchical visual features, which are projected and integrated into the large language model (LLM) through cross-attention. This enables multi-layered feature alignment, improving representation learning, semantic understanding, and gradient flow. Green text indicates correct model predictions, while red text highlights in-correct predictions.**

![Figure 1](articles/a51/images/a51-001.png)

While LLMs exhibit exceptional natural language capa-bilities [29, 45], and multimodal models like CLIP effec-tively align vision and language, they often treat vision en-coders and LLMs as largely independent modules. Rely-ing purely on the LLM’s self-attention to process visual in-puts fails to fully exploit the rich, multi-level features ex-tracted by the vision encoder, thereby reducing representa-tional power and downstream performance. Alternative strategies have sought to bridge this gap. BLIP-2 [22] introduced a Q-Former to extract a small set of visual features for a frozen LLM, reducing computa-tional overhead but restricting direct cross-modal interac-tion. Similarly, Flamingo [3] proposed gated cross-attention to incorporate visual information while maintaining frozen language capabilities. However, these methods primarily optimize the LLM’s visual processing rather than explicitly improving the vision encoder’s ability to learn hierarchical representations. Beyond CLIP, diverse strategies aim to enhance image

arXiv:2604.00086v1 [cs.CV] 31 Mar 2026

[Source page 2]

representations before LLM integration. Ramesh et al. [32] utilized CLIP latents for image generation, while Yu et al. [43] leveraged contrastive captioners. He et al. [18] demonstrated the efficacy of masked autoencoders (MAEs) for scalable vision learning, emphasizing hierarchical fea-ture extraction. Recent works have also explored autore-gressive multimodal modeling [27] and self-supervised vi-sual representation learning like SimCLR [11]. Despite these advancements, standard approaches still underutilize the vision encoder’s hierarchical structure during LLM in-teraction.

To address these limitations, we propose Hierarchical Pre-Training of Vision Encoders (HIVE). Instead of feed-ing flattened image embeddings into the LLM, HIVE es-tablishes multi-layered cross-attention between the vision encoder and the LLM. This enables dynamic interaction be-tween hierarchical visual features and language representa-tions, preserving fine-grained spatial information, enhanc-ing gradient flow, and improving downstream generaliza-tion. Figure 4 illustrates our framework.

To stabilize this hierarchical integration, we refine a three-stage training strategy inspired by prior multimodal pipelines [20, 26]. Stage 1 trains a lightweight projector to map visual representations into the LLM’s input space while keeping both base models frozen. Stage 2 jointly op-timizes the projector and LLM to adapt to multi-level visual features. Finally, Stage 3 fine-tunes all components end-to-end, allowing the vision encoder to align seamlessly with the hierarchical cross-attention mechanism. This progres-sive optimization successfully mitigates early-stage mis-alignment.

Our contributions are summarized as follows:

1. Hierarchical Cross-Attention: We propose a novel framework that integrates multi-level vision encoder fea-tures into the LLM, improving visual-text alignment and feature propagation. 2. Adapted Three-Stage Training: We refine an established training pipeline to stabilize hierarchical cross-attention, ensuring efficient, structured vision-language interac-tions. 3. Enhanced Performance and Efficiency: HIVE consis-tently outperforms self-attention baselines across clas-sification and vision-language benchmarks while signif-icantly reducing computational overhead.

Extensive experiments showcase HIVE’s robust perfor-mance gains. The remainder of this paper is structured as follows: Section 2 reviews related work. Section 3 details our cross-attention framework and training strategy. Sec-tion 4 presents experimental results, and Section 5 con-cludes the paper.

## 2. Related Work

Vision Encoders and Hierarchical Feature Integration Vision encoders such as CLIP [31] and SigLIP [44] have shown the potential of aligning visual and textual repre-sentations through contrastive pre-training, achieving state-of-the-art results across various benchmarks. AIMv2 [16], a leading vision encoder, introduced autoregressive pre-training that effectively processes image patches and text tokens, enabling robust performance on both vision and multimodal tasks. However, a key limitation of these ap-proaches lies in their reliance on flattened image embed-dings as inputs to large language models (LLMs), which ne-glects the hierarchical nature of features extracted by vision encoders. Recent efforts, such as Rezaei et al. [33], lever-aged self-supervised learning to improve attention mecha-nisms within transformer-based vision encoders, while Pan et al. [30] proposed tokenization methods to enable fine-grained feature extraction. Beyond standard pre-training approaches, models such as Alpha-CLIP [37] and LexLIP [28] have explored tar-geted enhancements to CLIP-based encoders by refining local feature extraction and lexicon-bottlenecked represen-tations, respectively. Similarly, studies such as Baldrati et al. [5] and Sain et al. [34] have investigated novel retrieval-based mechanisms that enhance compositional image-text alignment. These models illustrate the importance of struc-tured vision encoders, but they still lack explicit hierarchical feature utilization, which remains underexplored, particu-larly in pre-training frameworks where cross-modal inter-actions play a significant role in improving representational capacity. In this context, Alabdulmohsin et al. [2] proposed a scalable ViT framework that optimizes model design for computational efficiency while maintaining robust perfor-mance. Additionally, Barbu et al. [7] introduced Object-Net, a dataset that systematically evaluates object recogni-tion models by controlling for bias, providing valuable in-sights for improving generalization in vision models.

Vision-Language Models and Cross-Attention Mech-anisms Vision-language models extend the capabilities of vision encoders by introducing mechanisms for cross-modal alignment and reasoning. For instance, LLaVA-o1 [41] and Qwen2-VL [39] improved perception and rea-soning capabilities by incorporating high-resolution visual processing and step-by-step reasoning strategies. Genera-tive multimodal models such as Sun et al. [36] have demon-strated in-context learning capabilities that enhance multi-modal reasoning, while Bai et al. [4] leveraged instruction-tuning frameworks to handle complex multimodal tasks, in-cluding text reading and object localization. In addition to these developments, Qwen-VL [4] ex-

[Source page 3]

plored versatile vision-language capabilities through im-proved visual encoding for multimodal understanding. Sim-ilarly, studies like Alabdulmohsin et al. [1] have addressed the challenges of balancing data during multimodal learn-ing, while Evans et al. [14] introduced data curation meth-ods that accelerate multimodal learning via example selec-tion strategies. While these approaches have achieved notable success, they often treat vision encoders and LLMs as independent components, relying on simplistic integration strategies that fail to exploit the rich, hierarchical features generated by vi-sion encoders. Cross-attention mechanisms, which enable deep feature interaction across multiple layers of vision en-coders and LLMs, have shown promise in improving such integrations. For example, techniques such as TCP [42] and CoOp [45] have demonstrated that task-specific prompts can improve alignment between modalities. However, these methods lack the depth to incorporate multi-layer hierarchi-cal representations, highlighting the need for more robust pre-training frameworks that utilize cross-attention to en-hance gradient flow and semantic alignment. Several recent approaches have focused on leveraging frozen vision encoders while training LLMs for vision-language tasks. BLIP-2 [22] introduced a querying trans-former (Q-Former) that extracts a small number of informa-tive visual features before passing them to a frozen LLM, effectively creating a vision-language interface with mini-mal computational overhead. Similarly, Flamingo [3] intro-duced gated cross-attention layers between a frozen vision encoder and a pre-trained LLM, allowing vision-language alignment through interleaved image-text sequences. Meth-ods such as UMG-CLIP [35] focus on multi-granularity processing for open-world vision tasks, whereas models like Tong et al. [38] have critically analyzed the limitations of multimodal vision-language models in terms of their vi-sual understanding capabilities. While these methods demonstrate strong zero-shot and few-shot learning capabilities, their primary objective is LLM training, rather than vision encoder pre-training. In contrast, the proposed HIVE framework explicitly pre-trains the vision encoder, ensuring that hierarchical fea-tures are effectively captured before interacting with the LLM. This distinction allows HIVE to fully utilize multi-layered representations, improving both feature extraction and downstream classification performance.

Scalability and Challenges in Multimodal Pre-Training Scalability and computational efficiency remain critical concerns in the development of multimodal pre-training frameworks. AIMv2 [16] demonstrated the scalability of autoregressive pre-training for large datasets, while models like Qwen2-VL [39] explored efficient strategies for pro-cessing high-resolution images without compromising per-

formance. Meanwhile, prompt-based approaches such as Pro-tuning [29] and Kan et al. [19] introduced mechanisms to enhance task-specific alignment through textual prompts, improving adaptability for diverse applications. Models such as FlexiViT [9] have demonstrated compute-optimal designs for scalable vision transformers, while Dehghani et al. [13] explored flexible visual trans-former architectures that efficiently process arbitrary input resolutions. Similarly, Fan et al. [15] presented effective language rewrite mechanisms to enhance CLIP training for improved vision-language alignment. Furthermore, Beyer et al. [8] explored the limitations of ImageNet-scale datasets and proposed enhancements for scalable model designs, while PaliGemma [10] introduced a versatile vision-language model for improved multimodal transfer capabilities. Nevertheless, these methods often neglect the compu-tational complexities associated with integrating hierarchi-cal visual features across vision encoders and LLMs. Pan et al. [30] addressed part of this challenge through tok-enization strategies that preserve fine-grained features, but this approach lacks the scalability required for large-scale cross-modal training. Wang et al. [40] proposed DIVA, which refines CLIP’s visual representations using gener-ative feedback from diffusion models. However, DIVA operates purely in the vision domain without leveraging vision-language datasets or cross-attention between vision encoders and LLMs. Several generative and retrieval-based models have at-tempted to enhance cross-modal scalability, such as CLIP-Draw [17] and Text2LIVE [6], which focus on leveraging multimodal encoders for image and video manipulation. Crowson et al. [12] explored vision-language editing mech-anisms using VQGAN-CLIP, further illustrating how CLIP-derived architectures can be applied across various creative domains. In contrast, the proposed method integrates cross-attention between vision and language modalities, effec-tively capturing hierarchical features while benefiting from large-scale vision-language datasets. This approach enables richer multimodal understanding and better scalability in vision-language tasks.

## 3. Method

In this section, we introduce the proposed hierarchical cross-attention framework for pre-training vision encoders with large language models (LLMs). The core idea is to establish hierarchical interactions between the vision en-coder and LLM by integrating multi-level visual features into the LLM through cross-attention. Unlike traditional approaches that flatten image features into a single vec-tor input, our method enables the LLM to process struc-tured visual representations across multiple levels of ab-

[Source page 4]

straction. This results in improved cross-modal alignment and enhances the vision encoder’s representational capacity for downstream tasks.

## 3.1. Overview

The proposed framework employs a hierarchical cross-attention mechanism to progressively align vision encoder features with the LLM. Instead of directly feeding a single-level feature representation, multiple layers from the vision encoder are projected into the LLM, allowing it to attend to both low-level details and high-level semantic concepts. This enables fine-grained feature integration that preserves spatial and structural information. Given an input image I ∈RH×W ×C, the vision encoder extracts hierarchical features at different depths, which are subsequently mapped via a lightweight projector before be-ing attended to by the LLM. This hierarchical integration allows the LLM to process visual information at multiple levels, enhancing its capability to reason about fine-grained object structures and high-level scene semantics. The over-all architecture is shown in Figure 4.

## 3.2. Hierarchical Feature Integration

The input image I is tokenized into a sequence of visual tokens Tv = [t1, t2, . . . , tN], where N is the number of patches. The vision encoder processes these tokens through multiple layers, generating a sequence of hierarchical fea-ture representations:

Fl = fl(Fl−1), l = 1, . . . , L

where F0 = Tv and fl represents the transformation func-tion at encoder layer l. To prevent dimension mismatch and parameter explosion, we do not project every layer. Instead, we define a selection subset S ⊂{1, . . . , L} representing a 25% uniform sampling of the encoder depths. A lightweight projector function gl maps these selected hierarchical features to a dimension compatible with the LLM: TLLM,l = gl(Fl), l ∈S

The function gl is implemented as a 2-layer multi-layer per-ceptron (MLP) with a GELU activation and residual con-nections. This ensures that projected features retain their structural integrity without introducing severe training bot-tlenecks.

## 3.3. Hierarchical Cross-Attention

To enable structured feature fusion, the projected vision fea-tures interact with the LLM through a hierarchical cross-attention mechanism. Specifically, we inject cross-attention layers into the LLM at depths corresponding to our selected subset S.

For a given aligned layer l, the interaction is formulated as: Hl = CrossAttention(Ql, Kl, Vl)

where the query Ql is derived strictly from the LLM’s in-termediate hidden states at layer l. The key Kl and value Vl matrices are linearly projected from the corresponding vision encoder features TLLM,l. The attention weights are computed as:

Al = Softmax �QlKT l √

d

�

where d is the feature dimension. By physically routing in-termediate vision features to intermediate LLM layers, we force the vision encoder to preserve low-level structural data (like edges and textures) in its early layers, and abstract semantics in its deeper layers, directly supervised by the LLM’s language modeling loss.

## 3.4. Training Optimization

The model is trained using the next-token prediction cross-entropy loss: L = − �

t pt log ˆpt, (1)

where pt represents the ground truth token probability, and ˆpt is the predicted token distribution from the LLM. The three-stage training procedure progressively opti-mizes different components of the model: - Stage 1: The function gl (projector) is trained while keeping the vision encoder and LLM frozen, ensuring that vision features are mapped correctly into the LLM’s token space. - Stage 2: The function gl and the LLM are jointly trained while keep-ing the vision encoder frozen, allowing the LLM to refine its feature processing. - Stage 3: The entire model, including fl (vision encoder), is trained end-to-end to fully optimize hierarchical feature interactions. This staged approach ensures stable training dynamics and prevents early-stage misalignment between the vision encoder and LLM. The hierarchical cross-attention mecha-nism enables the LLM to process rich, structured visual rep-resentations, leading to improved cross-modal understand-ing.

## 3.5. Three-Stage Training Procedure

The training process follows a structured three-stage pro-gression to align the vision encoder fl, projector gl, and large language model (LLM) L while ensuring sta-ble optimization and effective cross-modal interactions. This staged approach has been widely adopted in vision-language training pipelines, as demonstrated in DeepSeek-VL [26] and LLaVA [20, 21]. Inspired by these works, we implement a tailored variant of this procedure for hierar-chical cross-attention-based multimodal learning. Because

[Source page 5]

the massive parameter space of hierarchical cross-attention is prone to catastrophic forgetting and gradient explosion if optimized from scratch, we do not ablate the removal of the projection warm-up stages. Extensive prior work [21, 26] has empirically established that unaligned vision-language joints fail to converge without this three-stage progressive unlocking.

Stage 1: Projector Pre-Training In the first stage, only the projector gl is trained, while both the vision encoder fl and the LLM L remain frozen. The vision encoder ex-tracts hierarchical features Fl, which are mapped by gl into the LLM’s token space as TLLM,l. This step ensures that projected representations align with the LLM’s embedding space before deeper integration. The LLM processes these features without updates, with optimization driven by the next-token prediction loss.

Stage 2: Joint Training of LLM and Projector With the vision encoder still frozen, the second stage optimizes both the projector gl and the LLM L. This step refines the LLM’s ability to utilize projected hierarchical features while allow-ing the projector to better adapt to the LLM’s internal rep-resentations. The projected representations TLLM,l serve as inputs to the LLM, which generates token-level outputs O. This stage facilitates the development of stronger cross-modal alignment, as similarly explored in prior vision-language models [21].

Stage 3: Joint Training of All Components In the fi-nal stage, all components—vision encoder fl, projector gl, and LLM L—are trained together to fully optimize hierar-chical cross-modal interactions. The vision encoder is now updated to generate features that are maximally informa-tive for LLM integration. Cross-attention is applied across multiple layers of both models, enabling structured infor-mation exchange between vision and language modalities. The entire pipeline is optimized end-to-end using the same next-token prediction loss, ensuring cohesive representation learning across modalities.

## 3.6. Fine-Tuning and Evaluation

After completing the three-stage pre-training process, the model is fine-tuned for both classification and vision-language model (VLM) tasks to ensure optimal perfor-mance. For classification tasks, a lightweight classifier head is added to the end of the frozen vision encoder. During this stage, only the classifier head is trained, while the vision encoder itself remains frozen. Since the projector and LLM are used solely during the vision encoder’s pre-training phase, they are not involved in the classification fine-tuning

process. This streamlined approach efficiently adapts the vi-sion encoder’s learned representations to downstream clas-sification tasks. For vision-language tasks, we adopt a two-stage fine-tuning strategy inspired by LLaVA [20, 21]. In the first stage, only the connector (projector) is trained while keep-ing the vision encoder and LLM frozen. In the second stage, the vision encoder remains frozen, and only the LLM is updated. This staged fine-tuning procedure enhances the LLM’s ability to leverage visual features for downstream multimodal tasks while maintaining stable and efficient op-timization.

Rationale for Downstream Architecture Shift: A nat-ural question arises as to why hierarchical cross-attention is employed during pre-training, but standard token con-catenation (LLaVA-style) or linear probing is used during downstream fine-tuning. This is a deliberate design choice optimized for inference efficiency. Our primary hypothesis is that hierarchical cross-attention acts as a rigorous pre-training regularization objective. By forcing the LLM to attend to intermediate vision layers during the pre-training phase, we explicitly supervise the vision encoder to retain dense, multi-scale semantic information. Once the vision encoder is fully trained, its final-layer representations are inherently richer and more structurally sound. Therefore, during downstream fine-tuning, this enriched encoder can simply feed its final-layer tokens into a standard architec-ture. This transfers the representational benefits of hier-archical pre-training without incurring the heavy compu-tational overhead of multi-layer cross-attention during de-ployment and inference.

## 3.7. Computational Complexity Analysis

We summarize the computational complexity of our pro-posed hierarchical cross-attention framework compared to traditional self-attention mechanisms in vision-language models (VLMs). In conventional self-attention, both the attention mech-anism and the MLP layers operate across the entire set of visual and text tokens, resulting in a complexity of:

2 + LlNd2 � (2)

where N = Nv + Nt is the total number of vision and text tokens. The quadratic term N 2 arises from the pairwise to-ken interactions in self-attention, while the MLP complex-ity term scales linearly with N. In contrast, our proposed hierarchical cross-attention mechanism selectively integrates multi-level visual features into the LLM. By bypassing the LLM’s MLP layers for visual tokens and only passing a subset of features to the

[Source page 6]

LLM, the complexity is reduced to:

O(LlLsd2 + LlNtd2) (3)

where Ls ≪Nv is the number of selected vision encoder layers. This design significantly reduces computational overhead by eliminating redundant MLP computations and limiting cross-modal interactions to a smaller feature set. By reducing both the number of visual tokens processed and the overhead introduced by MLP layers, hierarchi-cal cross-attention achieves significant efficiency improve-ments over full self-attention. These computational savings enable our framework to scale effectively while maintaining strong performance across diverse visual and multimodal tasks. For a detailed derivation and complexity comparison, please refer to the appendix.

## 4. Experiments

We evaluate our hierarchical cross-attention framework (HIVE) through comprehensive experiments. Our evalua-tion covers benchmark comparisons against self-attention baselines, gradient flow analysis to study optimization dy-namics, and attention map visualization to highlight im-proved feature alignment. We also conduct an efficiency analysis demonstrating the computational benefits of HIVE. Detailed results, including complexity analysis, are pro-vided in the Appendix.

## 4.1. Experimental Setup

Datasets. For classification tasks, we evaluate our method on CIFAR-10, CIFAR-100, ImageNet-1K, Tiny-ImageNet, Food-101, Stanford Cars, Oxford-IIIT Pets, and Caltech-256. These datasets cover a diverse range of scales and complexities, ensuring robust performance assessment. For vision-language model (VLM) evaluation, we use MME, GQA, OK-VQA, and ScienceQA, which assess visual reasoning, object understanding, and multimodal knowledge grounding.

Baselines. We compare HIVE against two baseline con-figurations: • Base: The original foundation models CLIP (clip-vit-large-patch14-336) and SigLIP (siglip-large-patch16-384) without additional LLM-supported pre-training. • SA: A self-attention-based vision encoder trained using our three-stage pre-training method. Both SA and HIVE follow identical pre-training strate-gies for the vision encoder to ensure a fair comparison. For vision-language model (VLM) evaluation, both SA and HIVE are further fine-tuned following the procedure used in LLaVA [23]. These baselines provide a strong bench-mark to assess the benefits of hierarchical cross-attention over conventional self-attention-based models.

Implementation Details. For pre-training, we use MobileLLM-350M [24] as the language model backbone for both self-attention and hierarchical cross-attention configurations. Optimization is performed using decoupled AdamW [25] with a peak learning rate of 1 × 10−3 and a cosine decay schedule. To maintain stability, we apply gradient clipping and a linear warmup phase. For VLM fine-tuning, we adopt LLaVA using the Llama-3.2-1B-Instruct model following standard VLM training practices and hyperparameters. For classification tasks, we append a classifier head to the vision encoder and fine-tune only the classifier while keeping the vision encoder frozen. All experiments are conducted on a single RTX 3090 GPU due to limited computational resources. Due to this hardware constraint (24GB VRAM), we utilize a maxi-mum batch size of 256 for the early stages and accumu-late gradients where necessary. This computational context also informs our targeted approach to ablations, prioritiz-ing theoretically sound training stages over exhaustive grid searches.

## 4.2. Comparison with Self-Attention Methods

Vision Encoder Classification. We evaluate the classi-fication performance of our proposed hierarchical cross-attention framework, HIVE, against self-attention-based methods. Our primary objective is to assess the effec-tiveness of the pre-trained vision encoder in extracting high-quality visual representations. As shown in Table 1, HIVE consistently outperforms self-attention-based base-lines across multiple datasets. Notably, the most signifi-cant improvements are observed on fine-grained classifica-tion benchmarks such as Food-101, Caltech-256, and Pets (SigLIP-based), demonstrating HIVE’s ability to capture intricate visual details. Moreover, HIVE’s strong perfor-mance on Tiny-ImageNet highlights its robust generaliza-tion across datasets of varying sizes and complexity. These results validate the effectiveness of our hierarchical cross-attention design in enhancing visual feature extraction for diverse classification tasks.

Vision-Language Model Evaluation. To further evaluate the benefits of hierarchical pre-training, we assess the per-formance of our vision encoder when integrated with a large language model (LLM) on vision-language tasks. Due to the consistent performance gains observed with SigLIP, we focus solely on SigLIP-based models for these experiments to reduce computational overhead. Both our self-attention (SA) and hierarchical cross-attention (HIVE) models follow our proposed three-stage pre-training method for vision encoder training. For the fi-nal vision-language model (VLM) training stage, we adopt the training procedure outlined in LLaVA [41], where vi-

[Source page 7]

Table 1. Classification accuracy (%) on various benchmarks comparing our proposed method, HIVE, with self-attention-based approaches. Results are reported as mean ± standard deviation (SD) over 3 runs. Base represents the original foundation models (CLIP or SigLIP) without additional LLM-supported pre-training. SA represents a self-attention-based vision encoder with LLM-supported pre-training, while HIVE represents our proposed cross-attention-based pre-training framework. The best results are in bold.

Method CIFAR-10 CIFAR-100 ImageNet-1K Tiny-ImageNet Food-101 Cars Pets Caltech-256

CLIP-based Models

Base 98.32±0.04 87.92±0.08 84.01±0.01 86.65±0.11 95.75±0.03 91.17±0.04 96.02±0.10 96.12±0.08

SA 98.37±0.01 87.93±0.06 84.14±0.02 86.51±0.04 95.77±0.03 91.04±0.13 95.98±0.05 96.27±0.10

HIVE 98.49±0.01 88.49±0.07 84.08±0.00 86.71±0.08 95.78±0.03 91.15±0.23 95.92±0.07 96.35±0.11

SigLIP-based Models

Base 98.43±0.01 90.08±0.11 85.99±0.02 82.27±0.20 96.55±0.01 94.86±0.15 96.76±0.04 97.27±0.09

SA 98.42±0.04 89.97±0.10 86.04±0.07 82.46±0.10 96.55±0.03 94.85±0.20 96.76±0.08 97.27±0.05

HIVE 98.45±0.04 90.19±0.15 86.06±0.02 82.48±0.05 96.56±0.03 95.09±0.19 96.78±0.02 97.33±0.11

sual features extracted from the pre-trained encoder are fed as token embeddings into the LLM. As shown in Table 2, pre-training the vision encoder using our hierarchical cross-attention framework leads to significant performance improvements in vision-language tasks. Note that the scores reported for the MME bench-mark represent the combined sum of the perception and reasoning sub-tasks. HIVE consistently outperforms both the SigLIP baseline and the SA model across all evaluated benchmarks. The most substantial improvements are ob-served in Visual Question Answering tasks (GQA and OK-VQA) and ScienceQA, which require strong multimodal reasoning capabilities. These results demonstrate that hi-erarchical feature integration not only enhances standalone vision tasks but also improves the LLM’s ability to process and reason over visual information.

Table 2. LLM-based evaluation results on vision-language tasks using SigLIP. Both SA and HIVE follow our three-stage pre-training method for the vision encoder. The final VLM training stage follows the procedure used in LLaVA. The best results are in bold.

Encoder MME GQA OK-VQA ScienceQA

Base 1296 57.74 48.78 62.34 SA 1263 57.69 46.19 59.56 HIVE 1298 58.05 51.01 63.12

## 4.3. Gradient Map Visualization

To understand how hierarchical cross-attention influences optimization, we analyze the gradient flow across vision en-coder layers. This assessment is conducted through qualita-tive visualization. We visualize the gradient distributions to examine how different regions of the model respond to backpropagation.

**Figure 2 presents the gradient maps from the first to the final vision encoder layer. The first image shows the original input image, captioned “a horse rider in full riding gear is riding on a horse - stock photo.” The subsequent images illustrate the gradient distribution across the encoder layers. Our results indicate that gradients in the earlier layers ex-hibit more granular patterns, which can be attributed to the improved feature refinement enabled by our cross-attention pre-training strategy. This granularity allows the model to better capture low-level features, enhancing the overall stability and effectiveness of hierarchical cross-attention. Qualitatively, we observe that these distinct, localized pat-terns in earlier layers contrast with the baseline. While not a definitive quantitative proof of stability, this visual evi-dence suggests that the cross-attention objective success-fully forces gradients to flow back into early visual layers, a challenge often encountered in standard late-fusion models.**

## 4.4. Attention Map Visualization

We analyze the attention maps of our model’s cross-attention layers to examine how hierarchical interactions in-fluence visual feature selection. HIVE effectively leverages multi-level features, enhancing the LLM’s ability to align visual features with generated tokens. Our model demonstrates flexible attention behavior, dy-namically adapting to both fine-grained details and broader semantic concepts. As shown in Figure 3, lower layers fo-cus on specific regions, capturing textures, edges, and fine visual cues. In contrast, higher layers show more scattered attention patterns, reflecting abstract and global semantic concepts. This behavior arises from gradient flow aggre-gation, where lower layers accumulate refined visual cues through successive feature integration. In Figure 3, we visualize five sampled tokens from the prompt: “a” (broad focus), “words,” “today,” “cross,” and “logo” (more specific targets). Early layers show localized, high-intensity activations, reflecting precise feature extrac-

[Source page 8]

**Figure 2. Gradient map visualization from the first to the final layer. The first image is the original image with the caption: “a horse rider in full riding gear is riding on a horse - stock photo.” The remaining images demonstrate more granular gradients in ear-lier layers due to cross-attention pre-training.**

![Figure 2](articles/a51/images/a51-007.png)

tion. As depth increases, attention maps become more dis-persed, aligning with broader visual contexts. This progres-sive refinement demonstrates HIVE’s advantage in com-bining detailed and abstract information, improving visual grounding and interpretability in vision-language tasks.

## 4.5. Hierarchical Connection Strategy

We evaluate the effect of our hierarchical cross-attention strategy through a brief study, without extensive ablations. All experiments use a 25% connection density, selected from preliminary observations to balance performance and efficiency. In CLIP, connections are uniformly distributed to leverage its class token for semantic aggregation. In SigLIP, they are applied to later layers, which better capture dis-persed features due to the absence of a class token. This strategy yields strong performance across both CLIP and SigLIP. While denser connections may offer slight gains, the 25% setup effectively balances feature rich-ness and computational cost.

## 4.6. Runtime and Efficiency Analysis

We compare the training efficiency of our hierarchical cross-attention framework against a full self-attention base-line, using the MobileLLM-350M model. While theoretical complexity is covered in Section 3.7, we provide empirical results on training time and memory use. Hierarchical cross-attention offers notable efficiency gains, achieving a 3× speedup in per-epoch wall-clock training time and reducing peak GPU memory consump-

**Figure 3. Attention map visualization illustrating hierarchical cross-attention behavior. The x-axis corresponds to sampled to-kens, while the y-axis represents encoder layers from lower (top) to higher (bottom) layers. HIVE efficiently integrates multi-level features, with lower layers attending to specific details and higher layers producing broader, more abstract activations.**

![Figure 3](articles/a51/images/a51-008.png)

tion by 55%, thereby improving scalability for large-scale training. These results show that hierarchical cross-attention im-proves training efficiency without compromising vision-language performance. See Appendix 8.2 for detailed met-rics.

## 5. Conclusion

We introduced HIVE, a hierarchical cross-attention frame-work that improves vision encoder pre-training for classifi-cation and vision-language tasks. By integrating multi-level features directly into the large language model, HIVE by-passes the limitations of standard late-fusion architectures, boosting performance while significantly lowering compu-tational costs. Our empirical results demonstrate that HIVE consistently outperforms self-attention baselines, particu-larly in fine-grained visual recognition and complex multi-modal reasoning. The substantial reduction in training time and memory overhead, achieved without sacrificing repre-sentational power, highlights HIVE’s potential as a highly efficient and scalable pre-training solution. Future work will explore extending this hierarchical integration to tem-poral modalities, such as video-language models, and inves-tigating dynamic layer selection to further optimize cross-modal efficiency.

[Source page 9]

## Acknowledgements

## This work was supported by the National Science and Tech-nology Council of Taiwan (NSTC 114-2221-E-A49-157).

## References

[1] Ibrahim Alabdulmohsin, Xiao Wang, Andreas Steiner, Priya Goyal, Alexander D’Amour, and Xiaohua Zhai. Clip the bias: how useful is balancing data in multimodal learning? arXiv preprint arXiv:2403.04547, 2024. 3 [2] Ibrahim M Alabdulmohsin, Xiaohua Zhai, Alexander Kolesnikov, and Lucas Beyer. Getting vit in shape: Scaling laws for compute-optimal model design. Advances in Neural Information Processing Systems, 36:16406–16425, 2023. 2 [3] Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miech, Iain Barr, Yana Hasson, Karel Lenc, Arthur Men-sch, Katherine Millican, Malcolm Reynolds, et al. Flamingo: a visual language model for few-shot learning. Advances in neural information processing systems, 35:23716–23736, 2022. 1, 3 [4] Jinze Bai, Shuai Bai, Shusheng Yang, Shijie Wang, Sinan Tan, Peng Wang, Junyang Lin, Chang Zhou, and Jingren Zhou. Qwen-vl: A versatile vision-language model for un-derstanding, localization. Text Reading, and Beyond, 2, 2023. 2 [5] Alberto Baldrati, Marco Bertini, Tiberio Uricchio, and Al-berto Del Bimbo. Effective conditioned and composed im-age retrieval combining clip-based features. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 21466–21474, 2022. 2 [6] Omer Bar-Tal, Dolev Ofri-Amar, Rafail Fridman, Yoni Kas-ten, and Tali Dekel. Text2live: Text-driven layered image and video editing. In European conference on computer vi-sion, pages 707–723. Springer, 2022. 3 [7] Andrei Barbu, David Mayo, Julian Alverio, William Luo, Christopher Wang, Dan Gutfreund, Josh Tenenbaum, and Boris Katz. Objectnet: A large-scale bias-controlled dataset for pushing the limits of object recognition models. Ad-vances in neural information processing systems, 32, 2019. 2 [8] Lucas Beyer, Olivier J H´enaff, Alexander Kolesnikov, Xi-aohua Zhai, and A¨aron van den Oord. Are we done with imagenet? arXiv preprint arXiv:2006.07159, 2020. 3 [9] Lucas Beyer, Pavel Izmailov, Alexander Kolesnikov, Mathilde Caron, Simon Kornblith, Xiaohua Zhai, Matthias Minderer, Michael Tschannen, Ibrahim Alabdulmohsin, and Filip Pavetic. Flexivit: One model for all patch sizes. In Pro-ceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 14496–14506, 2023. 3 [10] Lucas Beyer, Andreas Steiner, Andr´e Susano Pinto, Alexan-der Kolesnikov, Xiao Wang, Daniel Salz, Maxim Neumann, Ibrahim Alabdulmohsin, Michael Tschannen, Emanuele Bugliarello, et al. Paligemma: A versatile 3b vlm for trans-fer. arXiv preprint arXiv:2407.07726, 2024. 3 [11] Ting Chen, Simon Kornblith, Mohammad Norouzi, and Ge-offrey Hinton. A simple framework for contrastive learning

of visual representations. In International conference on ma-chine learning, pages 1597–1607. PMLR, 2020. 2 [12] Katherine Crowson, Stella Biderman, Daniel Kornis, Dashiell Stander, Eric Hallahan, Louis Castricato, and Ed-ward Raff. Vqgan-clip: Open domain image generation and editing with natural language guidance. In European Con-ference on Computer Vision, pages 88–105. Springer, 2022. 3 [13] Mostafa Dehghani, Basil Mustafa, Josip Djolonga, Jonathan Heek, Matthias Minderer, Mathilde Caron, Andreas Steiner, Joan Puigcerver, Robert Geirhos, Ibrahim M Alabdul-mohsin, et al. Patch n’pack: Navit, a vision transformer for any aspect ratio and resolution. Advances in Neural Infor-mation Processing Systems, 36:2252–2274, 2023. 3 [14] Talfan Evans, Nikhil Parthasarathy, Hamza Merzic, and Olivier Henaff. Data curation via joint example selection further accelerates multimodal learning. Advances in Neural Information Processing Systems, 37:141240–141260, 2024. 3 [15] Lijie Fan, Dilip Krishnan, Phillip Isola, Dina Katabi, and Yonglong Tian. Improving clip training with language rewrites. Advances in Neural Information Processing Sys-tems, 36:35544–35575, 2023. 3 [16] Enrico Fini, Mustafa Shukor, Xiujun Li, Philipp Dufter, Michal Klein, David Haldimann, Sai Aitharaju, Victor Guil-herme Turrisi da Costa, Louis B´ethune, Zhe Gan, et al. Mul-timodal autoregressive pre-training of large vision encoders. arXiv preprint arXiv:2411.14402, 2024. 1, 2, 3 [17] Kevin Frans, Lisa Soros, and Olaf Witkowski. Clipdraw: Exploring text-to-drawing synthesis through language-image encoders. Advances in Neural Information Processing Sys-tems, 35:5207–5218, 2022. 3 [18] Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Doll´ar, and Ross Girshick. Masked autoencoders are scalable vision learners. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 16000– 16009, 2022. 2 [19] Baoshuo Kan, Teng Wang, Wenpeng Lu, Xiantong Zhen, Weili Guan, and Feng Zheng. Knowledge-aware prompt tun-ing for generalizable vision-language models. In Proceed-ings of the IEEE/CVF International Conference on Com-puter Vision, pages 15670–15680, 2023. 3 [20] Bo Li, Yuanhan Zhang, Dong Guo, Renrui Zhang, Feng Li, Hao Zhang, Kaichen Zhang, Peiyuan Zhang, Yanwei Li, Zi-wei Liu, et al. Llava-onevision: Easy visual task transfer. arXiv preprint arXiv:2408.03326, 2024. 2, 4, 5 [21] Feng Li, Renrui Zhang, Hao Zhang, Yuanhan Zhang, Bo Li, Wei Li, Zejun Ma, and Chunyuan Li. Llava-next-interleave: Tackling multi-image, video, and 3d in large multimodal models. arXiv preprint arXiv:2407.07895, 2024. 4, 5 [22] Junnan Li, Dongxu Li, Silvio Savarese, and Steven Hoi. Blip-2: Bootstrapping language-image pre-training with frozen image encoders and large language models. In In-ternational conference on machine learning, pages 19730– 19742. PMLR, 2023. 1, 3 [23] Haotian Liu, Chunyuan Li, Qingyang Wu, and Yong Jae Lee. Visual instruction tuning. Advances in neural information processing systems, 36, 2024. 6

[Source page 10]

[24] Zechun Liu, Changsheng Zhao, Forrest Iandola, Chen Lai, Yuandong Tian, Igor Fedorov, Yunyang Xiong, Ernie Chang, Yangyang Shi, Raghuraman Krishnamoorthi, et al. Mo-bilellm: Optimizing sub-billion parameter language models for on-device use cases. In Forty-first International Confer-ence on Machine Learning, 2024. 6 [25] I Loshchilov. Decoupled weight decay regularization. arXiv preprint arXiv:1711.05101, 2017. 6, 2, 3 [26] Haoyu Lu, Wen Liu, Bo Zhang, Bingxuan Wang, Kai Dong, Bo Liu, Jingxiang Sun, Tongzheng Ren, Zhuoshu Li, Hao Yang, et al. Deepseek-vl: towards real-world vision-language understanding. arXiv preprint arXiv:2403.05525, 2024. 2, 4, 5 [27] Jiasen Lu, Christopher Clark, Sangho Lee, Zichen Zhang, Savya Khosla, Ryan Marten, Derek Hoiem, and Aniruddha Kembhavi. Unified-io 2: Scaling autoregressive multimodal models with vision language audio and action. In Proceed-ings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 26439–26455, 2024. 2 [28] Ziyang Luo, Pu Zhao, Can Xu, Xiubo Geng, Tao Shen, Chongyang Tao, Jing Ma, Qingwei Lin, and Daxin Jiang. Lexlip: Lexicon-bottlenecked language-image pre-training for large-scale image-text sparse retrieval. In Proceedings of the IEEE/CVF international conference on computer vision, pages 11206–11217, 2023. 2 [29] Xing Nie, Bolin Ni, Jianlong Chang, Gaofeng Meng, Chun-lei Huo, Shiming Xiang, and Qi Tian. Pro-tuning: Unified prompt tuning for vision tasks. IEEE Transactions on Cir-cuits and Systems for Video Technology, 2023. 1, 3 [30] Ting Pan, Lulu Tang, Xinlong Wang, and Shiguang Shan. Tokenize anything via prompting. In European Conference on Computer Vision, pages 330–348. Springer, 2025. 2, 3 [31] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, et al. Learning transferable visual models from natural language supervi-sion. In International conference on machine learning, pages 8748–8763. PMLR, 2021. 2 [32] Aditya Ramesh, Prafulla Dhariwal, Alex Nichol, Casey Chu, and Mark Chen. Hierarchical text-conditional image gener-ation with clip latents. arXiv preprint arXiv:2204.06125, 1 (2):3, 2022. 2 [33] Razieh Rezaei, Masoud Jalili Sabet, Jindong Gu, Daniel Rueckert, Philip Torr, and Ashkan Khakzar. Learning vi-sual prompts for guiding the attention of vision transformers. arXiv preprint arXiv:2406.03303, 2024. 2 [34] Aneeshan Sain, Ayan Kumar Bhunia, Pinaki Nath Chowd-hury, Subhadeep Koley, Tao Xiang, and Yi-Zhe Song. Clip for all things zero-shot sketch-based image retrieval, fine-grained or not. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 2765– 2775, 2023. 2 [35] Bowen Shi, Peisen Zhao, Zichen Wang, Yuhang Zhang, Yaoming Wang, Jin Li, Wenrui Dai, Junni Zou, Hongkai Xiong, Qi Tian, et al. Umg-clip: a unified multi-granularity vision generalist for open-world understanding. In European Conference on Computer Vision, pages 259–277. Springer, 2024. 3

[36] Quan Sun, Yufeng Cui, Xiaosong Zhang, Fan Zhang, Qiy-ing Yu, Yueze Wang, Yongming Rao, Jingjing Liu, Tiejun Huang, and Xinlong Wang. Generative multimodal mod-els are in-context learners. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 14398–14409, 2024. 2 [37] Zeyi Sun, Ye Fang, Tong Wu, Pan Zhang, Yuhang Zang, Shu Kong, Yuanjun Xiong, Dahua Lin, and Jiaqi Wang. Alpha-clip: A clip model focusing on wherever you want. In Pro-ceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 13019–13029, 2024. 2 [38] Shengbang Tong, Zhuang Liu, Yuexiang Zhai, Yi Ma, Yann LeCun, and Saining Xie. Eyes wide shut? exploring the visual shortcomings of multimodal llms. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 9568–9578, 2024. 3 [39] Peng Wang, Shuai Bai, Sinan Tan, Shijie Wang, Zhihao Fan, Jinze Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin Ge, et al. Qwen2-vl: Enhancing vision-language model’s perception of the world at any resolution. arXiv preprint arXiv:2409.12191, 2024. 2, 3 [40] Wenxuan Wang, Quan Sun, Fan Zhang, Yepeng Tang, Jing Liu, and Xinlong Wang. Diffusion feedback helps clip see better. CoRR, 2024. 3 [41] Guowei Xu, Peng Jin, Li Hao, Yibing Song, Lichao Sun, and Li Yuan. Llava-o1: Let vision language models reason step-by-step. arXiv preprint arXiv:2411.10440, 2024. 2, 6, 1 [42] Hantao Yao, Rui Zhang, and Changsheng Xu. Tcp: Textual-based class-aware prompt tuning for visual-language model. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 23438–23448, 2024. 3 [43] Jiahui Yu, Zirui Wang, Vijay Vasudevan, Legg Yeung, Mo-jtaba Seyedhosseini, and Yonghui Wu. Coca: Contrastive captioners are image-text foundation models. arXiv preprint arXiv:2205.01917, 2022. 2 [44] Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov, and Lucas Beyer. Sigmoid loss for language image pre-training. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pages 11975–11986, 2023. 2, 1 [45] Kaiyang Zhou, Jingkang Yang, Chen Change Loy, and Ziwei Liu. Learning to prompt for vision-language models. In-ternational Journal of Computer Vision, 130(9):2337–2348, 2022. 1, 3

[Source page 11]

## Hierarchical Pre-Training of Vision Encoders with Large Language Models

## Supplementary Material

## 6. Hierarchical vs. Cascaded Pre-Training

In this section, we compare hierarchical and cascaded pre-training approaches for vision encoders, highlighting their impact on gradient propagation and feature integration.

Hierarchical Pre-Training Hierarchical pre-training es-tablishes direct cross-attention between multiple layers of the vision encoder and the LLM. By enabling gradient flow across different levels of abstraction, this approach pre-serves fine-grained information while allowing deeper lay-ers to refine high-level representations. As a result, hier-archical pre-training fosters better feature propagation and improves overall model convergence.

Cascaded Pre-Training In contrast, cascaded pre-training follows a sequential learning process where only the final layer of the vision encoder interacts with the LLM. This approach reduces computational complexity but leads to attenuated gradient signals in earlier layers. Conse-quently, lower-layer features are less effectively incorpo-rated into the model, potentially limiting performance in tasks requiring detailed visual understanding.

Key Observations As illustrated in Figure 4, hierarchical pre-training offers superior gradient flow, leading to better optimization and improved feature learning. The cascaded approach, while computationally more efficient, may hinder the ability to leverage low- and mid-level vision features effectively. Our experimental results (detailed in Section 4) demon-strate that hierarchical pre-training significantly enhances classification accuracy, particularly for vision-language tasks requiring fine-grained feature alignment. These find-ings suggest that hierarchical cross-attention is a more ef-fective strategy for integrating vision encoders with LLMs.

## 7. Hyperparameters

Pre-Training We outline the optimization hyperparame-ters and data augmentations used during HIVE pre-training in Table 3. For tokenization, we adopt the tokenizer used by SigLIP [44] and truncate any text longer than 77 tokens.

Classifier Fine-Tuning The optimization hyperparame-ters used during classifier fine-tuning are detailed in Ta-ble 4. For all experiments, we train a lightweight classifier on top of the frozen pre-trained vision encoder to evaluate

the learned visual representations. This ensures a fair com-parison across different pre-training approaches.

VLM Fine-Tuning for Vision-Language Tasks For vision-language model evaluation, we adopt a two-stage fine-tuning process based on the LLaVA [41] framework: • Stage 1: Connector Training. We train the connector module to align the vision encoder’s output with the LLM token space while keeping both the vision encoder and LLM frozen. • Stage 2: LLM Fine-Tuning. We freeze the vision en-coder and train the LLM on downstream vision-language datasets to refine the model’s reasoning capabilities. The hyperparameters used in both stages are detailed in Table 5.

## 8. Computational Efficiency

We evaluate the computational efficiency of hierarchical cross-attention compared to self-attention methods. Table 6 presents the measured training cost and memory overhead during model pretraining. Our method achieves improved efficiency by applying cross-attention to only 25% of the vision encoder layers, significantly reducing the number of attended tokens. De-spite the reduced computational cost, our model consis-tently outperforms self-attention-based models across both classification and vision-language tasks (see Section 4.2). These results highlight the efficiency advantages of our method, which achieves improved performance despite lower computational cost during training.

## 8.1. Computational Complexity Analysis

In this section, we analyze the computational complexity of hierarchical cross-attention in comparison to full self-attention, particularly in the context of vision-language models (VLMs). Self-attention mechanisms are widely used in vision-language pretraining, but they introduce significant computational overhead when processing high-dimensional visual inputs. The proposed hierarchical cross-attention mechanism offers a more efficient alternative by selectively integrating multi-level vision features into the large language model (LLM), reducing redundant compu-tations.

Self-Attention Complexity In standard vision-language models, self-attention is applied across the full set of vi-sion and text tokens. Given an input image I ∈RH×W ×C, the vision encoder tokenizes it into Nv visual tokens, where

[Source page 12]

## Hierarchical Pre-Training of Visual Encoder Cascaded Pre-Training of Visual Encoder

**Figure 4. Comparison of hierarchical and cascaded pre-training approaches for vision encoders. Hierarchical pre-training (left) establishes direct cross-attention across multiple layers, allowing for stronger gradient propagation and better feature integration. Cascaded pre-training (right) restricts interactions to the final layer, leading to attenuated gradient signals and weaker hierarchical feature learning.**

![Figure 4](articles/a51/images/a51-009.png)

Table 3. Pre-training hyperparameters for the three-stage pre-training procedure used in HIVE.

Stage Stage 1 (Projector) Stage 2 (Projector + LLM) Stage 3 (Full Model)

Optimizer Fully decoupled AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 β1 = 0.9, β2 = 0.95 β1 = 0.9, β2 = 0.95 Peak learning rate 1 × 10−3 2 × 10−5 2 × 10−6

Minimum learning rate 1 × 10−4 2 × 10−6 0 Weight decay 0 0 0 Batch size 256 256 1024 Epoch 1 2 1 Gradient clipping 1.0 10.0 10.0 Warmup iterations 70 140 18 Total iterations 2326 4652 581 Learning rate schedule Cosine decay [25]

## Nv = HW/P 2 and P is the patch size. The total number of tokens is given by:

## N = Nv + Nt

## where Nt is the number of text tokens. The complexity of full self-attention in the LLM is then:

2 + LlNd2 � (4)

## where: - Ll is the number of transformer layers in the LLM, - N 2/2 arises from the causal masking in self-

attention, which prevents future tokens from being at-tended to, - d is the hidden dimension, - The second term, O(LlNd2), corresponds to the MLP complexity for pro-cessing all tokens in the transformer layers. For high-resolution images, this quadratic term N 2

## and extensive MLP computation become significant bot-tlenecks, making full self-attention costly for large-scale vision-language pretraining.

## Hierarchical Cross-Attention Complexity The pro-posed hierarchical cross-attention mechanism reduces com-

[Source page 13]

Table 4. Classifier fine-tuning hyperparameters for HIVE and baselines.

Config Setting

Optimizer AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 Peak learning rate grid 2 × 10−4

Minimum learning rate 0 Weight decay 0.01 Batch size 512 Gradient clipping 3.0 Warmup epochs 1.5 Learning rate schedule Cosine decay

Augmentations

RandomResizedCrop Scale [0.4, 1.0] Ratio [0.75, 1.33] Interpolation Bicubic RandomHorizontalFlip p = 0.5 ColorJitter Brightness 0.2 Contrast 0.2 Saturation 0.2 Hue 0

Table 5. Hyperparameters for VLM fine-tuning on vision-language tasks.

Config Stage 1 (Connector Training) Stage 2 (LLM Fine-Tuning)

Optimizer AdamW [25] AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 β1 = 0.9, β2 = 0.999 Peak learning rate 1 × 10−3 2 × 10−5

Minimum learning rate 0 0 Weight decay 0 0 Batch size 256 64 Gradient clipping 1.0 1.0 Warmup iterations 66 347 Total iterations 2180 11540 Learning rate schedule Cosine decay Cosine decay

Table 6. Computational efficiency comparison between self-attention and HIVE. Values are reported relative to the self-attention baseline.

## Method Relative Efficiency

Training Cost (TFLOPs) Self-Attention 1.0× HIVE (Ours) 0.14×

Memory Overhead Self-Attention 1.0× HIVE (Ours) 0.8×

## putational cost by restricting interactions to a subset of vi-

sion encoder layers and selectively integrating multi-level features into the LLM. Instead of processing all Nv visual tokens at every layer, hierarchical cross-attention operates on a subset S of informative layers from the vision encoder, each containing reduced feature representations. Since visual tokens are not processed by the LLM’s MLP layers, this design introduces substantial savings. The complexity of hierarchical cross-attention is:

O � LlLsd2 + LlNtd2� (5)

where: - Ls is the number of selected vision encoder layers contributing to cross-attention, - Nt is the number of text tokens that still pass through the LLM’s MLP layers. Since Ls ≪Nv, hierarchical cross-attention avoids

[Source page 14]

the quadratic explosion of visual tokens seen in full self-attention and eliminates redundant MLP computations.

Comparison and Trade-offs Hierarchical cross-attention significantly reduces computational overhead compared to full self-attention while maintaining strong performance across downstream visual tasks. The com-plexity comparison is summarized in Table 7.

Table 7. Computational complexity comparison between full self-attention and hierarchical cross-attention in vision-language mod-els.

## Method Complexity

Self-Attention (Causal) O � Ll N2d

2 + LlNd2�

Cross-Attention (Causal) O(LlLsd2 + LlNtd2)

Full self-attention provides maximum feature interac-tions but becomes impractical for high-resolution vision-language tasks due to its quadratic scaling with the num-ber of visual tokens and extensive MLP computations. This results in high computational costs and memory overhead, limiting scalability. In contrast, hierarchical cross-attention selectively inte-grates multi-level visual features into the LLM, reducing redundant computations and significantly lowering compu-tational requirements. By bypassing the LLM’s MLP lay-ers for visual tokens, hierarchical cross-attention achieves substantial savings while maintaining strong performance in both visual and multimodal tasks. Experimental re-sults demonstrate that cross-attention achieves superior per-formance across fine-grained and large-scale classification benchmarks, reinforcing its effectiveness in downstream vi-sual tasks.

## 8.2. Runtime and Efficiency Analysis

We empirically evaluate the computational efficiency of our hierarchical cross-attention framework compared to a full self-attention baseline pretrained using the LLaVA 1B model. While theoretical complexity is discussed in Sec-tion 8.1, here we measure actual runtime and memory usage to demonstrate practical scalability.

Experimental Setup We measure the following metrics averaged over five runs: • Wall-clock training time: Duration per training epoch. • Memory consumption: Peak GPU memory usage during training. All evaluations use identical training parameters and batch sizes, ensuring fair comparisons.

Training Time Comparison Table 8 summarizes the av-erage training epoch duration. Hierarchical cross-attention significantly reduces training time by limiting interactions to selected encoder layers.

Table 8. Average wall-clock training time per epoch. Hierarchical cross-attention provides notable speedups over self-attention.

Model Training Time (min/epoch) Speedup

Self-Attention 240 -Cross-Attention 70 3.43×

Memory Consumption Peak GPU memory consumption during training is presented in Table 9. Our method consid-erably reduces memory requirements by decreasing token-level computations.

Table 9. Peak GPU memory usage during training. Hierarchical cross-attention reduces memory overhead substantially.

Model Peak Memory (GB) Reduction

Self-Attention 54.2 -Cross-Attention 22.03 59.3%

## 9. Gradient and Attention Map Visualizations

In this section, we present qualitative visualizations of gra-dient flow and attention maps to illustrate the impact of hier-archical cross-attention on feature extraction and alignment.

## 9.1. Gradient Flow Analysis

Figures 5 to 11 present gradient map visualizations for var-ious sample images. Each figure shows the original in-put (leftmost image), followed by gradient maps visualized across successive layers from the first to the final layer of the vision encoder.

Observations. HIVE produces sharper and more struc-tured gradient distributions compared to self-attention mod-els. In earlier layers, gradients are highly granular, effec-tively capturing fine visual details such as textures, edges, and object boundaries. As the network deepens, the gra-dients become progressively broader, focusing on higher-level semantic regions. This behavior reflects the hierar-chical nature of HIVE’s cross-attention mechanism, where low-level features are preserved while higher-level layers capture more abstract concepts. The improved gradient flow is particularly evident in complex scenes, where key visual elements such as ob-jects, text, and motion cues are effectively emphasized. This

[Source page 15]

structured gradient propagation contributes to HIVE’s en-hanced stability during training and improved visual repre-sentation learning.

Conclusion. These visualizations highlight HIVE’s abil-ity to promote stable gradient flow by efficiently distribut-ing gradients across encoder layers. The observed improve-ments in feature refinement and gradient stability align with HIVE’s enhanced performance across vision-language and classification benchmarks.

**Figure 5. Gradient map visualization for Sample 1: ”Investigators and journalists gather around the car of person after an attack on Wednesday.” Gradients emphasize individuals and vehicles with sharp, localized activations in early layers.**

![Figure 5](articles/a51/images/a51-010.png)

## 9.2. Attention Map Analysis

Figures 12, 13, and 14 present visualizations of attention maps produced by HIVE’s cross-attention layers. Com-pared to self-attention methods, HIVE’s cross-attention achieves sharper and more meaningful activations, improv-ing token-to-region alignment. In Figure 12, corresponding to the caption ”Investiga-tors and journalists gather around the car of person after an attack on Wednesday,” HIVE effectively highlights key el-ements such as the car and surrounding individuals. The focused attention on these subjects illustrates HIVE’s abil-ity to capture crucial semantic details in complex environ-ments. Figure 13, corresponding to the caption ”Colorful plas-tic and aluminum chairs leaning against tables at a cafe out-door dining area,” shows HIVE’s ability to isolate distinct objects, particularly the chairs and tables. The focused ac-

**Figure 6. Gradient map visualization for Sample 2: ”Colorful plastic and aluminum chairs leaning against tables at a cafe out-door dining area.” Early layers highlight fine-grained details such as chair edges, while deeper layers emphasize broader scene struc-ture.**

![Figure 6](articles/a51/images/a51-011.png)

**Figure 7. Gradient map visualization for Sample 3: ”Person makes a move on defenders during the spring game.” HIVE captures dy-namic motion cues, focusing on the athlete and defenders.**

![Figure 7](articles/a51/images/a51-012.png)

tivations align with the scene’s core visual features, empha-sizing HIVE’s improved object localization. In Figure 14, corresponding to the caption ”Person makes a move on defenders during the spring game,” HIVE effectively emphasizes the athlete’s movement and sur-rounding players. This behavior highlights HIVE’s strength

[Source page 16]

**Figure 8. Gradient map visualization for Sample 4. HIVE main-tains granular focus on key visual features, improving gradient flow.**

![Figure 8](articles/a51/images/a51-013.png)

**Figure 9. Gradient map visualization for Sample 5. Enhanced gra-dient stability enables sharper feature refinement in early layers.**

![Figure 9](articles/a51/images/a51-014.png)

## in capturing dynamic visual cues and distinguishing key el-ements in action-driven scenarios.

Conclusion. These visualizations illustrate that HIVE’s cross-attention mechanism effectively integrates both low-level and high-level visual features. By dynamically attend-ing to task-relevant regions, HIVE enhances visual ground-ing, improving performance across complex visual scenes

**Figure 10. Gradient map visualization for Sample 6. HIVE con-sistently emphasizes meaningful visual elements across encoder layers.**

![Figure 10](articles/a51/images/a51-002.png)

**Figure 11. Gradient map visualization for Sample 7. Stable gra-dient propagation ensures effective visual feature learning across hierarchical layers.**

![Figure 11](articles/a51/images/a51-003.png)

## in both static and dynamic environments.

[Source page 17]

**Figure 12. Attention map visualization for Sample 1: ”Investigators and journalists gather around the car of person after an attack on Wednesday.” HIVE emphasizes key elements such as the car and surrounding individuals, demonstrating improved semantic localization.**

![Figure 12](articles/a51/images/a51-004.png)

**Figure 13. Attention map visualization for Sample 2: ”Colorful plastic and aluminum chairs leaning against tables at a cafe outdoor dining area.” HIVE highlights chairs and tables with sharper focus, enhancing object-level localization.**

![Figure 13](articles/a51/images/a51-005.png)

**Figure 14. Attention map visualization for Sample 3: ”Person makes a move on defenders during the spring game.” HIVE effectively highlights the athlete’s movement and surrounding players, improving focus on dynamic elements.**

![Figure 14](articles/a51/images/a51-006.png)
