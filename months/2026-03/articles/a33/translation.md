> © 2024 Association for Computational Linguistics。原作见[原文](https://aclanthology.org/2024.privatenlp-1.10.pdf)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。本书编者借助 AI 翻译、校订并重排图文。

# PocketLLM：在设备上微调个性化大语言模型

- Dan Peng，OPPO 研究院，中国深圳，lepangdan@outlook.com
- Zhihui Fu，OPPO 研究院，中国深圳，hzzhzzf@gmail.com
- Jun Wang，OPPO 研究院，中国深圳，junwang.lu@gmail.com

《第五届自然语言处理隐私研讨会论文集》，第 91–96 页，2024 年 8 月 15 日。© 2024 计算语言学协会。

## 摘要

大语言模型（LLM）近期的进展确实展现了令人瞩目的能力。移动设备每天产生大量有价值的非公开数据，用这些数据在本地微调个性化大语言模型很有前景，同时还能通过端侧处理保护隐私。然而，移动设备资源有限，直接在设备上微调大语言模型面临挑战。主要原因是基于导数的优化需要保存梯度和优化器状态，内存开销很大。

为此，我们提出采用无导数优化技术，让内存有限的移动设备也能在本地微调大语言模型。实验表明，使用无导数优化技术，可以在 OPPO Reno 6 手机上分别用约 4 GB 和 6.5 GB 内存，在本地微调 RoBERTa-large 和 OPT-1.3B。这表明在移动设备上微调大语言模型是可行的，为资源受限设备在保护数据隐私的同时实现个性化大语言模型铺平了道路。

## 1 引言

以 OpenAI 的 ChatGPT 等先进模型为代表，大语言模型领域的快速发展标志着人工智能取得重大突破（Cao 等，2023）。这些进展给移动设备带来的影响和收益广泛而深远。已有研究（Almeida 等，2021）（Xu 等，2019）报告，单台设备集成的深度模型数量正迅速增长，移动设备因而成为 AI 的主要载体。

移动设备持续产生外界无法访问的私人数据，其分布往往偏离大语言模型在公开数据上预训练时所见的分布。因此，需要在部署后进行端侧微调，在保护数据隐私的同时定制个性化模型（Li 等，2024）。使用个人数据在设备本地微调，是一种既能用个人数据微调模型又能确保用户数据隐私的有效方案。所有数据存储和计算都只在设备上进行，没有任何数据离开设备。

在资源有限的移动设备上微调现有大语言模型相当困难，模型规模大，对算力和内存要求都很高。尽管有些工作声称用多种节省计算和内存的技术实现了端侧微调，但演示这些方案的通常是树莓派之类的边缘设备（Zhu 等，2023），而非智能手机和平板电脑等移动设备。与其他边缘设备相比，移动设备尤其是智能手机使用频繁，每天会产生大量高度私密且有价值的个人数据。利用这些数据大有可能改善应用。然而，据我们所知，迄今尚未有人在移动设备上成功实现端侧微调。

为弥补这一空缺，我们的目标是在资源受限的移动设备，特别是智能手机上实现并优化大语言模型微调。能否在这类设备上本地微调，内存至关重要。算力和通信带宽主要影响效率，尤其是延迟。因此，这项工作着重降低内存占用，先不考虑效率，让移动设备上的微调切实可行。我们期望后续工作进一步提高效率。

大语言模型微调的高内存开销，源于传统基于导数的方法需要计算和存储梯度及优化器状态。为应对移动设备上的这一挑战，我们提出用无导数优化进行微调，避开传统方法消耗大量内存的环节，降低微调期间的内存占用。实验表明，在目前市售的 OPPO Reno 6 智能手机上，我们可以分别用约 4 GB 和 6.5 GB 内存微调 RoBERTa-large 和 OPT-1.3B。

本文第 2 节先介绍相关工作，第 3 节介绍我们的方法，第 4 节给出实验结果，第 5 节总结发现。第 6 节还讨论了局限性。

## 2 相关工作

许多研究关注如何节省微调资源，成果也能用于端侧微调。这些研究可分为轻量级基础模型设计、微调过程优化和外部资源利用三类。Wang 等（2024）还全面综述了如何将大语言模型与物联网设备结合。

### 2.1 设计轻量级基础模型

采用轻量级基础模型进行微调可以减少计算量和内存需求。研究者常通过模型剪枝（Ma 等，2023）和量化（Dettmers 等，2022）等技术减轻基础模型的负担。但这些压缩技术往往会损害基础模型的性能，进而可能影响微调效果。

### 2.2 优化微调过程

一类研究致力于优化微调过程，提高资源利用效率。Ding 等（2023）选择性地调整少量关键模型参数，尽可能降低微调的计算成本。Hu 等（2021）则把更新矩阵重新表示为低秩矩阵的乘积，达到相同目的。这些方法虽然减少了计算量，运行时依然占用大量内存，难以用于内存受限的移动设备（Zhang 等，2023）。

另有许多工作力求减少微调的运行时内存用量。具体做法包括降低激活值的内存占用（Liao 等，2023）（Zhang 等，2023），使用零阶梯度估计器（Malladi 等，2024），或把梯度计算与参数更新合并（Lv 等，2023）。这些方法虽然节省内存，运行时间却往往更长，性能也可能下降。我们的工作与这一研究方向密切相关。值得指出的是，这些方法都还没有在移动设备上实现，我们的研究填补了这一空缺。

### 2.3 借助外部资源

另一类工作把模型的部分或全部计算卸载到附近资源充足的边缘设备或云端（Zhou 等，2019）。这些方法借助外部资源克服资源受限场景的困难。然而，卸载往往涉及大量通信，移动设备的带宽又有限。此外，哪怕只是间歇地把数据传给不属于用户的外部设备，也可能带来隐私风险（He 等，2020）。

## 3 我们提出的方法

### 3.1 通过端侧微调保护隐私

本文采用端侧微调，在保护用户数据隐私的同时实现大语言模型的个性化微调。传统做法是在服务提供商托管的高性能 GPU 上使用公开数据微调大语言模型。然而，隐私法规禁止把用户个人数据传到这些服务商的服务器上用于微调个性化大语言模型（Voigt 和 Von dem Bussche，2017）。即便采用边云协作模式（Yao 等，2022），先在用户设备上处理原始数据以增强隐私保护，仍存在风险，因为传到不可信云端的中间数据可能泄露原始数据（He 等，2020）。我们的方法通过端侧微调提供保护隐私的解决方案，确保微调所需的计算和存储都严格限定在用户设备上。

### 3.2 关键资源限制

一般来说，移动设备微调的关键资源约束可分为算力、内存容量和通信带宽三类。算力影响处理效率，算力较弱会延长微调时间，却未必妨碍在移动设备上实现微调。通信带宽在卸载场景中是主要瓶颈，但我们的端侧大语言模型微调无需通信，因此不受这一限制。

能否实现端侧微调，内存容量是关键。内存不足会导致程序崩溃或出现内存耗尽错误。因此，作为迈向端侧大语言模型微调的第一步，我们要尽可能降低内存占用，让移动设备能够微调大语言模型。

### 3.3 无导数微调

我们提出在移动设备本地用无导数优化微调大语言模型，缓解传统基于导数的优化对内存的高需求。在使用 SGD、Adam（Kingma 和 Ba，2014）等基于导数的方法微调时，模型状态占了内存消耗的大头，其中包括参数、梯度和优化器状态（Ren 等，2021）。

不过，微调并不一定要计算梯度和优化器状态。首要目标是找到最优参数，使损失函数最小。进化算法、零阶梯度估计器（Spall，1992）等无导数技术通过反复在不同点上评估目标函数来探索参数空间。这样就绕开了基于导数的方法所需的梯度和优化器状态的计算与存储，减少了内存用量。

为此，我们选用节省内存的零阶优化方法 MeZo（Malladi 等，2024）来实现无导数优化。MeZo 在 NVIDIA GPU 上的效率有目共睹，但这种节省内存的方法在移动设备上的表现尚未得到探索。虽然我们用 MeZo 实现，其他无导数优化方法同样符合我们的思路。

## 4 实验

我们在配备 12 GB 内存的 OPPO Reno6 智能手机上用 MeZo 做了实验。结果显示，MeZo 分别用约 4 GB 和 6.5 GB 内存，就能微调 RoBERTa-large 和 OPT-1.3B。相比之下，尝试用 Adam 微调时，程序因内存耗尽而崩溃。这表明无导数方法能高效利用内存，适合在智能手机等资源受限的设备上微调大语言模型。

### 4.1 实验设置

我们参照 MeZo 代码库¹，在 SST-2 数据集上微调 RoBERTa-large，在 SuperGLUE 任务上微调 OPT-1.3B。全部实验都在市售的 OPPO Reno6 智能手机上进行，使用 MeZo 和 Adam 两种微调方法。为公平比较，每种方法各运行 10 步。

为在 Android 智能手机上运行 MeZo 和 Adam 微调，我们使用了 Android 上的 Linux 模拟环境 Termux²。这样就能在通常运行 Linux 系统且配有 GPU 的智能手机上实现这些方法。

> ² https://github.com/termux

### 4.2 性能分析

图 1 显示了在 OPPO Reno 6 上分别用 MeZo 和 Adam 微调 RoBERTa-large 时的训练损失。我们观察到，使用 MeZo 时，损失小幅而稳定地下降，但降速不及 Adam。这种差距可能源于 MeZo 的梯度估计只是近似值，未必准确反映真实梯度，因而也未必能准确反映最速下降方向。虽然 MeZo 等无导数微调方法比基于导数的方法需要更多步才能收敛，损失的下降仍表明它们能在移动设备上改善模型表现。

![图 1　训练损失随步数变化](images/a33-001.png)

**图 1**　用 MeZo 和 Adam 微调 RoBERTa-large 时的训练损失。

> **本书编者译释图中标记**　横轴为第 1 至第 9 步，纵轴为损失，刻度从 0.3 至 0.5，间隔 0.02。蓝色菱形 mezo_bs8、橙色方块 mezo_bs64 分别表示批大小为 8 和 64 的 MeZo，绿色三角形 finetune_bs8 表示批大小为 8 的 Adam 微调。绿色曲线从图框上缘进入，第 1 步的值不可读。

### 4.3 内存用量分析

表 1 比较了在 OPPO Reno 6 上分别用 MeZo 和 Adam 微调 RoBERTa-large 时的内存消耗。批大小为 8 时，两者都能在 OPPO Reno 6 上运行，Adam 占用的内存更多。批大小增至 64 后，MeZo 不需要额外内存，Adam 却需要，超过了手机可用内存，导致程序因内存耗尽而崩溃。我们还用 MeZo 微调了更大的 OPT-1.3B 模型，内存消耗约为 6.5 GB。这些结果都说明，就内存用量而言，MeZo 适合在移动设备上进行微调。

我们观察到，随着批大小增加，MeZo 的内存用量没有明显上升，Adam 的用量却大幅增加。原因在于 Adam 之类基于导数的方法要保存激活值以便计算梯度，而激活值所占空间随批大小线性增加。无导数方法在优化时无需计算梯度，也无需保存激活值，这是此类方法固有的优势。

![表 1 原版](images/a33-002.png)

**表 1**　用 MeZo 和 Adam 微调 RoBERTa-large 时的内存用量比较（GB）。

| 批大小 | MeZo | Adam 微调 |
|---|---:|---:|
| 8 | 4.8 | 6.5 |
| 8 | 4.6 | 6.7 |
| 64 | 4.0 | OOM |
| 64 | 4.5 | OOM |

### 4.4 实际耗时分析

如表 2 所示，在 OPPO Reno 6 上用 MeZo 和 Adam 微调 RoBERTa-large 时，每步训练时间没有显著差异。这与 MeZo 论文的说法相悖。该论文称，与传统微调相比，MeZo 最多可以将 GPU 小时数减至一半（Malladi 等，2024）。这种差异来自 MeZo 可并行估计梯度的潜力，而反向传播依赖按顺序计算导数。不过，Reno 6 的并行处理能力有限，MeZo 无法充分发挥并行潜力，因而两者每步的训练时间相近，见表 2。我们还注意到，并行化是无导数这一类方法的固有优势，并非 MeZo 独有。此外，我们观察到批大小增加时，MeZo 的每步训练时间也会延长。这很合理，因为批越大，MeZo 前向传播的计算量也越大。

我们还在 OPPO Reno 6 上微调了大模型 OPT-1.3B，每步训练约需 1800 秒，是微调 RoBERTa-large 的 10 倍以上。考虑到 OPT-1.3B 的参数量是 RoBERTa-large 的 5 倍以上，耗时更长符合预期。另据我们的实验，在单张 NVIDIA GeForce RTX 3090 GPU 上微调 OPT-1.3B，每步约需 1.99 秒，速度接近 OPPO Reno 6 的 1000 倍。这凸显出移动设备与通常用于微调大模型的 GPU 之间巨大的算力差距。

![表 2 原版](images/a33-003.png)

**表 2**　用 MeZo 和 Adam 微调 RoBERTa-large 时的实际耗时比较（每步训练用时，秒）。

| 批大小 | MeZo | Adam 微调 |
|---|---:|---:|
| 8 | 97 | 74 |
| 8 | 83 | 85 |
| 64 | 123 | OOM |
| 64 | 121 | OOM |

## 5 结论

我们证明，无导数优化让移动设备能在本地微调大语言模型，缓解了传统基于导数的方法所面临的内存限制。实验表明，在 OPPO Reno 6 上分别用 4 GB 和 6.5 GB 内存就能微调 RoBERTa-large 和 OPT-1.3B。这突出了无导数优化在资源受限的移动设备上微调大语言模型的优势。

进一步的实验揭示了智能手机与 GPU 的效率差距，说明需要更充分地利用硬件能力。尽管仍有这些挑战，在移动设备上成功实现大语言模型微调，仍是我们在保护用户数据隐私的同时迈向个性化模型的重要一步。

## 6 局限性

### 6.1 内存占用

虽然 RoBERTa-large 和 OPT-1.3B 已能分别用约 4 GB 和 6.5 GB 内存成功微调，但对通常要把内存消耗控制在 1 GB 以内的移动应用来说，这样的需求仍然太高。后续实现仍须尽可能减少内存占用。

### 6.2 无导数方法的效率

无导数优化方法在确定优化方向时往往效率较低，这恰恰是基于导数的方法的长处。因此，未来需要更有效的无导数方法，与现有基于导数的方法相比，以更少的微调步数达到收敛，从而缩短训练时间。

### 6.3 适应硬件能力

许多旗舰移动设备配有 GPU 甚至 NPU，具备强大的计算和并行能力，但目前的微调流程，包括我们在设备上实现的 MeZo，都没有充分利用这些硬件能力。无导数方法天生具有并行潜力，目前却未得到充分利用。调整这类方法，让其充分利用现有移动设备强大的计算和并行能力，至关重要。

### 6.4 执行环境

我们目前使用 Termux 模拟 Linux 系统运行程序，没有直接在移动设备的原生环境中运行。这样做有利于初期测试，却只是临时方案，不能准确反映真实移动环境中的性能。具体来说，在 Termux 中执行程序可能无法充分利用设备的硬件能力，因而得不到最佳性能。一些库也可能与 Termux 不兼容，影响某些算法的执行。还需注意，真实用户直接与应用交互，这种做法不符合他们通常的使用场景。

一种切实可行的方法是利用 TensorFlow Lite³ 等移动 AI 框架开发原生应用，让开发者可以把大语言模型直接集成到移动应用中。今后的工作应努力在 Android 应用内部署端侧微调算法，便于在真实移动设备上准确测量算法的性能，包括效率和准确性。

> ³ https://www.tensorflow.org/lite

## 参考文献

Mario Almeida, Stefanos Laskaridis, Abhinav Mehrotra, Lukasz Dudziak, Ilias Leontiadis, and Nicholas D Lane. 2021. Smart at what cost? characterising mobile deep neural networks in the wild. In Proceedings of the 21st ACM Internet Measurement Conference, pages 658–672.

Yihan Cao, Siyu Li, Yixin Liu, Zhiling Yan, Yutong Dai, Philip S Yu, and Lichao Sun. 2023. A comprehensive survey of ai-generated content (aigc): A history of generative ai from gan to chatgpt. arXiv preprint arXiv:2303.04226.

Tim Dettmers, Mike Lewis, Younes Belkada, and Luke Zettlemoyer. 2022. Gpt3. int8 (): 8-bit matrix multiplication for transformers at scale. Advances in Neural Information Processing Systems, 35:30318–30332.

Ning Ding, Yujia Qin, Guang Yang, Fuchao Wei, Zonghan Yang, Yusheng Su, Shengding Hu, Yulin Chen, Chi-Min Chan, Weize Chen, et al. 2023. Parameter-efficient fine-tuning of large-scale pretrained language models. Nature Machine Intelligence, 5(3):220–235.

Zecheng He, Tianwei Zhang, and Ruby B Lee. 2020. Attacking and protecting data privacy in edge–cloud collaborative inference systems. IEEE Internet of Things Journal, 8(12):9706–9716.

Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen. 2021. Lora: Low-rank adaptation of large language models. arXiv preprint arXiv:2106.09685.

Diederik P Kingma and Jimmy Ba. 2014. Adam: A method for stochastic optimization. arXiv preprint arXiv:1412.6980.

Yuanchun Li, Hao Wen, Weijun Wang, Xiangyu Li, Yizhen Yuan, Guohong Liu, Jiacheng Liu, Wenxing Xu, Xiang Wang, Yi Sun, Rui Kong, Yile Wang, Hanfei Geng, Jian Luan, Xuefeng Jin, Zilong Ye, Guanjing Xiong, Fan Zhang, Xiang Li, Mengwei Xu, Zhijun Li, Peng Li, Yang Liu, Ya-Qin Zhang, and Yunxin Liu. 2024. Personal llm agents: Insights and survey about the capability, efficiency and security. Preprint, arXiv:2401.05459.

Baohao Liao, Shaomu Tan, and Christof Monz. 2023. Make your pre-trained model reversible: From parameter to memory efficient fine-tuning. arXiv preprint arXiv:2306.00477. 

Kai Lv, Yuqing Yang, Tengxiao Liu, Qinghui Gao, Qipeng Guo, and Xipeng Qiu. 2023. Full parameter fine-tuning for large language models with limited resources. arXiv preprint arXiv:2306.09782. 

Xinyin Ma, Gongfan Fang, and Xinchao Wang. 2023. Llm-pruner: On the structural pruning of large language models. Advances in neural information processing systems, 36:21702–21720.

Sadhika Malladi, Tianyu Gao, Eshaan Nichani, Alex Damian, Jason D Lee, Danqi Chen, and Sanjeev Arora. 2024. Fine-tuning language models with just forward passes. Advances in Neural Information Processing Systems, 36.

Jie Ren, Samyam Rajbhandari, Reza Yazdani Aminabadi, Olatunji Ruwase, Shuangyan Yang, Minjia Zhang, Dong Li, and Yuxiong He. 2021. {Zero-offload}: Democratizing {billion-scale} model training. In 2021 USENIX Annual Technical Conference (USENIX ATC 21), pages 551–564.

James C Spall. 1992. Multivariate stochastic approximation using a simultaneous perturbation gradient approximation. IEEE transactions on automatic control, 37(3):332–341.

Paul Voigt and Axel Von dem Bussche. 2017. The eu general data protection regulation (gdpr). A Practical Guide, 1st Ed., Cham: Springer International Publishing, 10(3152676):10–5555.

Xin Wang, Zhongwei Wan, Arvin Hekmati, Mingyu Zong, Samiul Alam, Mi Zhang, and Bhaskar Krishnamachari. 2024. Iot in the era of generative ai: Vision and challenges. arXiv preprint arXiv:2401.01923.

Mengwei Xu, Jiawei Liu, Yuanqiang Liu, Felix Xiaozhu Lin, Yunxin Liu, and Xuanzhe Liu. 2019. A first look at deep learning apps on smartphones. In The World Wide Web Conference, pages 2125–2136.

Jiangchao Yao, Shengyu Zhang, Yang Yao, Feng Wang, Jianxin Ma, Jianwei Zhang, Yunfei Chu, Luo Ji, Kunyang Jia, Tao Shen, et al. 2022. Edge-cloud polarization and collaboration: A comprehensive survey for ai. IEEE Transactions on Knowledge and Data Engineering, 35(7):6866–6886.

Longteng Zhang, Lin Zhang, Shaohuai Shi, Xiaowen Chu, and Bo Li. 2023. Lora-fa: Memory-efficient low-rank adaptation for large language models fine-tuning. arXiv preprint arXiv:2308.03303.

Zhi Zhou, Xu Chen, En Li, Liekang Zeng, Ke Luo, and Junshan Zhang. 2019. Edge intelligence: Paving the last mile of artificial intelligence with edge computing. Proceedings of the IEEE, 107(8):1738–1762. 

Ligeng Zhu, Lanxiang Hu, Ji Lin, Wei-Ming Chen, Wei-Chen Wang, Chuang Gan, and Song Han. 2023. Pockengine: Sparse and efficient fine-tuning in a pocket. In Proceedings of the 56th Annual IEEE/ACM International Symposium on Microarchitecture, pages 1381–1394.
