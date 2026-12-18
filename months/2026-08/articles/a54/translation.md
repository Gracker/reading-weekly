# GPT 5.6 Sol 是 OpenAI 迄今发布的最强「视觉」模型

*Piotr Skalski · 发布于 2026 年 7 月 16 日 · 阅读时长 6 分钟*

![GPT 5.6 Sol is the best "vision" model OpenAI ever released](articles/a54/images/a54-001.jpg)

上周，OpenAI 公布了 GPT-5.6 系列，推出 Sol、Terra 和 Luna 三款模型。在[发布会直播](https://www.youtube.com/watch?v=Wq45rvPGNHs&ref=blog.roboflow.com)上，团队重点讲了[计算机使用](https://blog.roboflow.com/use-a-vlm-to-control-pc/)，展示了能浏览并操作桌面应用的模型。OpenAI 着重介绍了 UI agent 和精细的 3D 可视化，但这两者都依赖于更强的视觉理解。

为了衡量它们的视觉能力，我们让这些模型跑了一遍我们即将发布的 VLM 基准（计划在接下来几周内公开）。基准覆盖常见视觉任务，包括检测、计数、OCR 与数据抽取。本文逐一看看 GPT-5.6 在各项上的表现。

![药片检测示例：Sol 输出的检测框](articles/a54/images/a54-002.png)

Sol 显然是 OpenAI 迄今为止发布的最强视觉模型。提升在目标检测和计数上尤其明显——在这两项上 GPT-5.5 远远落后于最强的 VLM。Terra 和 Luna 没有 Sol 那么强，但相比 GPT-5.5 都有实质进步。

*注：原文此处有 Roboflow Playground 的引导区块（"Get started"），已裁去。*

## 目标检测

检测是 GPT-5.6 进步最明显的地方。在我们的基准里，GPT-5.5 的 [mAP@50](https://blog.roboflow.com/mean-average-precision) 是 13.8，Sol 达到 46.2。Terra 和 Luna 紧随其后，为 44.7 和 43.3，把目标检测从一大短板变成了可用的能力。

![各模型 mAP@50 对比](articles/a54/images/a54-003.png)

文档版面检测是 GPT-5.6 最明显的强项之一。Sol 能很好地处理标题、段落、表格、图片和签名。许多文档工作流的第一步就是定位页面上相关的部分，然后才开始 OCR 或数据抽取。

![文档版面检测：标题、段落、表格、图片与签名](articles/a54/images/a54-004.png)

GPT-5.6 在密集场景上也表现不错。药片和鸡蛋这两个例子里塞满了彼此紧挨的相似物体，这是基于 VLM 的检测常见的弱点。与传统检测器不同，VLM 把每个类别标签和一组坐标都当作文本生成。物体数量一多，响应就变长，漏检、重复或坐标出错的风险随之上升。尽管如此，Sol 在两个场景里检出了大部分物体。

![密集场景：鸡蛋检测](articles/a54/images/a54-005.png)

要获得最好的检测结果，应提示 GPT-5.6 模型返回以图像像素为单位的绝对 XYXY 坐标。这与 Gemini 3.5 Flash 不同，后者在归一化到 0–1000 范围的 YXYX 坐标下表现最好。在我们的基准里，用错坐标格式会让 GPT-5.6 的检测性能下降约 15 个 mAP 点。

![计数器场景中位置随机的检测框](articles/a54/images/a54-006.png)

![棋子检测中位置随机的检测框](articles/a54/images/a54-007.png)

有少数情况，GPT-5.6 Sol 返回的框落在图像上看似随机的位置。许多框与真值没有或几乎没有重叠。这些框并不匹配可见物体，反而常常排成不自然的布局，比如整齐的一行或等距的一组。

我们把这些例子反馈给了 OpenAI。其团队确认，Sol 在约 2000×2000 像素及以上的图像上会变得不稳定，在较低推理强度下尤其如此。提高推理强度能改善稳定性，但也会增加 token 用量、延迟和成本。最实用的绕行办法是在把大图发给 OpenAI API 之前先缩放或裁剪。

## 目标计数

整个 GPT-5.6 系列的计数能力都有提升。Sol 在我们的基准里得分 73.0%，GPT-5.5 为 64.9%，Terra 和 Luna 分别为 67.6% 和 66.2%。Luna 是系列里最便宜的模型，也仍胜过 OpenAI 之前的基线。

![计数准确率对比](articles/a54/images/a54-008.png)

作为基准的一部分，我们测试了一些不只是找物体、报总数的情形。Sol 数了高度重叠的金属支架——这对传统目标检测器和 VLM 都是难题。Sol 还只数了指定计分区内的弹孔，表明它既理解该数哪些物体，也理解规则适用于哪里。

![重叠金属支架计数](articles/a54/images/a54-009.png)

![仅统计指定计分区内弹孔](articles/a54/images/a54-010.png)

铝塑药板要难得多。我们分别提示 Sol 去数空槽和仍封在包装里的药片。重复的版式、反光，以及满槽与空槽之间的细微视觉差异，让这两项任务都很困难。

![药板空格计数](articles/a54/images/a54-011.png)

![药板内未拆封药片计数](articles/a54/images/a54-012.png)

异常糖果这个例子暴露了另一种失败。Sol 给出的计数是错的，但看不清是模型数错了糖果，还是误解了目标类别。

![异常糖果示例](articles/a54/images/a54-013.png)

## OCR 与数据抽取

OCR 表现与 GPT-5.5 接近。Sol 的平均相似度得分为 90.7%，仅比 GPT-5.5 的 91.2% 低 0.5 个点；Terra 和 Luna 为 88.8% 和 88.4%。差距在文本抽取上更大：Sol 得 82.5%，GPT-5.5 为 87.6%。Luna 和 Terra 分别为 81.4% 和 79.4%。

![OCR 相似度对比](articles/a54/images/a54-014.png)

![文本抽取准确率对比](articles/a54/images/a54-015.png)

作为基准的一部分，我们把全文转写与定向抽取分开：OCR 要求模型转写所有可见文字，文本抽取则要求给出某一条特定信息。Sol 在两种设定下对手写笔记都表现不错：一处给出完整转写，另一处抽取出被要求的日期。

![手写笔记全文转写](articles/a54/images/a54-016.png)

![手写笔记中抽取指定日期](articles/a54/images/a54-017.png)

Sol 在处理嵌入复杂视觉场景中的文字时表现良好。它读出过印在一条脏旧轮胎曲面上的轮胎规格序列。另一个例子里，它从冰球转播画面中抽取出实时比分，并按要求格式作答，同时考验了视觉阅读与指令遵循。

![脏污轮胎侧壁上的轮胎规格文字](articles/a54/images/a54-018.png)

![冰球转播画面中抽取实时比分](articles/a54/images/a54-019.png)

有些看起来简单的抽取任务仍然失败。Sol 读不出印在药板上的有效期。文字很小、竖排、对比度低，还受反光影响，这或许能解释失误。

![药板上难以辨认的有效期](articles/a54/images/a54-020.png)

## 权衡

视觉上的收益伴随着整个 GPT-5.6 系列更高的 token 用量。在小规模测试里这个差别不太要紧，但到规模化时就变得更重要，因为 token 量直接推高处理成本。

![各模型 token 用量对比](articles/a54/images/a54-021.png)

在我们的基准里，Sol 平均每张图接近 10 秒。Terra 把它降到约 6 秒，Luna 则略高于 5 秒。Luna 在系列里提供了最好的延迟-质量平衡，速度接近 Gemini 3.5 Flash，同时在检测和计数上仍胜过 GPT-5.5。

![各模型耗时对比](articles/a54/images/a54-022.png)

在我们的基准里，Sol 每张图约 2.5 美分，是仅次于 [Claude Fable 5](https://blog.roboflow.com/claude-fable-5-for-vision/) 的第二贵模型。Terra 把平均成本降到约每张图 1 美分，Luna 不到 0.5 美分。

![各模型单图成本对比](articles/a54/images/a54-023.png)

Gemini 3.5 Flash 每张图 0.8 美分，比 Sol 便宜得多，同时仍在我们的检测和计数基准上领先。这让它成为数据密集型工作流的强力选项——成本会随大批量图片线性增长。[Roboflow Playground](https://blog.roboflow.com/roboflow-playground) 让你在同样的任务上把 Sol、Terra、Luna 与 Claude Fable 5、Gemini 3.5 Flash 及其他 VLM 一起试。

## 要点

有了 GPT-5.6，OpenAI 比过去更接近领先的 VLM。检测从弱点变成了可用的能力，计数在整个模型家族上都有提升。

限制仍然明显。在我们的基准里，Gemini 3.5 Flash 仍是高吞吐量检测和计数的更好实用选择，尤其考虑到它的价格。

GPT-5.6 表明 OpenAI 现在认真对待视觉了。Sol 仍有缺陷，尤其在成本、延迟和某些不稳定的检测场景上，但进步难以忽视。对于 agent、屏幕理解、文档工作流和视觉推理，这次发布让 OpenAI 成为比之前强得多的选项。
