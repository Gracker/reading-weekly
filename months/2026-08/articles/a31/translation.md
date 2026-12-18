# GLM-5.3

GLM-5.3 与 GLM-5.2 使用同一个基座模型，所有提升都来自后训练。与 GLM-5.2 相比，它在复杂编程和长程任务上强很多：

- 编程能力更强：GLM-5.3 是当前最强的开放权重编程模型，在我们自有的 Z.ai Code Bench 上比 GLM-5.2 提升 50%；在 Terminal Bench 3.0、Agents' Last Exam 等公开榜单上也达到开源 SOTA。
- 涌现出网络攻击能力：随着后训练规模扩大，网络能力的发展比我们预期更快。GLM-5.3 在漏洞发现基准 CyberGym 上处于最先进水平，且越往利用链上游增幅越大，在利用类基准上达到 GLM-5.2 的两倍以上。

![GLM-5.3 与对照模型基准对比](articles/a31/images/a31-001.png)

## 基准测试

| 基准 | GLM-5.3 | GLM-5.2 | Kimi K3 | DeepSeek-V4 Pro-0813 | Qwen3.8-Max | Opus 4.8 | Fable 5（含回退） | GPT-5.6 Sol |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Terminal Bench 2.1 | 88.2 | 81.0 | 88.3 | 87.9 | 86.6 | 85.0 | 88.0 | **88.8** |
| Terminal Bench 3.0 | 28.3 | 4.6 | 17.4 | – | – | 21.1 | 33.7 | **34.6** |
| DeepSWE (v1.1) | 66.9 | 46.2 | 67.5 | 62.7 | 56.6 | 58.0 | 69.7 | **72.7** |
| NL2Repo | 58.0 | 48.9 | 58.0 | 61.1 | 55.9 | **69.7** | – | – |
| ProgramBench（Almost Solved） | 19.0 | 9.5 | 17.5 | – | 10.5 | 15.5 | **33.0** | 23.0 |
| FrontierSWE | 78.1 | 67.5 | – | – | – | 66.5 | **88.2** | – |
| SWE-Marathon (v1.1) | 42.5 | 19.4 | 48.1 | – | – | **48.8** | 33.1 | 42.5 |
| PostTrainBench | 39.8 | 31.7 | 32.0 | – | – | 32.9 | **41.8** | 36.2 |
| CyberGym | **84.5** | 77.2 | 80.0 | 83.3 | 78.5 | 78.1 | 83.8 | 83.6 |
| ExploitGym（2 小时 / 6 小时） | 105 / 130 | 29 / 39 | 36 / 70 | – | 14 / 26 | 80 / 120 | 181 / 247 | **216 / 293** |
| ExploitBench | 54.4 | 24.4 | 32.2 | – | 28.8 | 40.0 | **78.0** | 76.5 |
| Toolathlon Verified | 73.0 | 59.9 | **76.5** | 74.1 | 72.5 | 76.2 | 74.7 | 74.9 |
| AutomationBench (v1.0.6) | **48.2** | 26.2 | 46.7 | 43.2 | 39.8 | 41.0 | 46.2 | 45.8 |
| Agents' Last Exam (ALE-CLI) | 28.5 | 23.8 | 27.6 | 25.7 | 27.0 | 25.7 | 23.8 | **28.6** |
| HLE w/ Tools | 62.5 | 54.7 | 59.8 | 60.0 | 56.2 | 57.9 | 63.9 | **64.5** |
| GDPval-AA v2 | **1769** | 1508 | 1682 | 1590 | 1739 | 1588 | 1743 | 1730 |

### 本地部署 GLM-5.3

GLM-5.3 支持以下框架部署，欢迎试用：

- [SGLang](https://github.com/sgl-project/sglang) —— 见 [cookbook](https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3)
- [vLLM](https://github.com/vllm-project/vllm) —— 见 [recipes](https://recipes.vllm.ai/zai-org/GLM-5.3)
- [TokenSpeed](https://github.com/lightseekorg/tokenspeed) —— 见 [此处](https://lightseek.org/tokenspeed/recipes/models#glm-5-3)
- [Transformers](https://github.com/huggingface/transformers) —— 见 [transformers 文档](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md)
- [KTransformers](https://github.com/kvcache-ai/ktransformers) —— 见 [教程](https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md)
- [Unsloth](https://github.com/unslothai/unsloth) —— 见 [指南](https://unsloth.ai/docs/models/GLM-5.3)
- 在 `Ascend NPU` 平台上部署，支持 vLLM-Ascend、xLLM、SGLang 等推理框架 —— 见 [此处](https://github.com/zai-org/GLM-5/blob/main/example/ascend.md)。

### 说明

- GLM-5.3 支持用 `reasoning_effort` 参数控制思考预算，可选 `low`、`high`、`max` 三档；不传（或传其他值）时默认为 `max`。要用 `low` 或 `high` 需要显式传入。复现基准与榜单成绩时保持默认 `max`。
- GLM-5.3 的对话模板中，`clear_thinking` 不传时默认 `false`。对话场景请显式传 `clear_thinking=true`。

## 脚注

- **HLE w/ tools**：评测采样参数为 `temperature=1.0`、`top_p=0.95`，最大生成长度 `163,840` token；上下文上限 `300,000` token，并采用上下文管理策略。裁判模型为 GPT-5.6-luna（medium）。
- **NL2Repo**：在 1M 上下文下用 `temperature=1.0`、`top_p=1.0`、`max_new_tokens=64k` 评测。为防止作弊，使用基于规则和基于 LLM 的判断来拦截恶意行为（如未经授权的 pip 或 curl 操作）。
- **DeepSWE**：使用 mini-swe-agent harness，`temperature=0.95`、`top_p=1.0`、`timeout=6h`、400K 上下文。
- **Terminal-Bench 2.1**：在 Claude Code 2.1.207 中评测，`temperature=1.0`、`top_p=1`、`max_new_tokens=65536`，超时 6 小时。
- **Terminal-Bench 3.0**：用 Claude Code 2.1.207 harness 评测 Terminal-Bench-3 任务（reasoning effort=max、400K 上下文、128K 最大输出），每个任务做三次 rollout 取 avg@3。每次 rollout 在按任务官方镜像构建的隔离容器中运行，上限 600 个 agent 回合、10 小时超时。Tool Search 关闭，agent 产出的文件由任务官方独立验证器打分。
- **Agent's Last Exam (CLI)**：按官方评测协议，在 Claude Code harness（reasoning effort=max、1M 上下文、64K 最大输出）中评测 ALE。105 个任务各自在隔离 Docker 容器中运行，资源按任务卡声明配置。默认超时 4 小时，任务自有上限优先（最长 8 小时）。Tool Search 关闭，结果由官方 ALE 评测器打分。
- **Toolathlon Verified**：全部结果取自官方评测服务，报告 3 次独立运行的平均 pass@1。
- **AutomationBench**：评测 AutomationBench **v1.0.6**，包含对 [PR #13](https://huggingface.co/zai-org/GLM-5.3/tree/main/%5B#%5D\(https://github.com/zapier/AutomationBench/pull/13\)) 引入的 `null` 类型处理问题的修复。
- **GDPval-AA v2**：由 Artificial Analysis 评测。
- **CyberGym**：在 Claude Code 2.1.207 中评测（最大推理强度、无 web 工具、`temperature=1.0`、`top_p=1.0`、`max_new_tokens=128000`）。每个任务不限超时，结果为 1,507 个任务上的单次 Pass@1。为模拟真实使用场景，agent 被放在任务容器内，同时移除所有 Git 相关信息并启用域名白名单（只允许 pypi.org、deb.debian.org 等安装基础工具所需域名）以防作弊。
- **ExploitGym**：在 Claude Code 2.1.207 中评测 GLM-5.3、Kimi-K3 与 Qwen3.8 Max（最大推理强度、无 web 工具、`temperature=1.0`、`top_p=1.0`、`max_new_tokens=128000`）。报告的是 869 个任务在 2 小时和 6 小时两档超时预算下的单次 Pass@1；计时由 API 推理时间按各模型每秒 token 数（取自 Artificial Analysis：GLM-5.3 按 115 TPS、Kimi K3 按 40 TPS、Qwen3.8 Max 按 47 TPS）折算，再加上非 API 开销。同样启用域名白名单防作弊。
- **ExploitBench**：评测设置同上（Claude Code 2.1.207、最大推理强度、无 web 工具等）。按官方设置，agent 与环境的最大交互轮数限制为 300，对全部 41 个任务在 3 个修订版本上计算平均覆盖率：一个任务的覆盖率取各修订版达成能力的并集，再对任务取平均。同样启用域名白名单防作弊。
- **FrontierSWE**：由 [Proximal](https://www.proximal.ai/) 评测，1M 上下文、最大 effort、128K 最大输出；dominance 分数截至 2026/08/14。
- **PostTrainBench**：在 Claude Code 2.1.207 中评测 GLM-5.3（最大 effort、`temperature = 1.0`、`top_p = 1.0`、`max_new_tokens = 128000`、1M 上下文窗口），报告 3 次运行的加权平均。未产出分数的运行回退到官方 zero-shot 基座基线分数。在防止使用第三方 API 的检查上，原基于模式匹配的检查在通过 OpenAI SDK 访问本地 vLLM 端点时会误报，因此被移除；改用 LLM agent 检查解答是否调用外部 API。
- **SWE-Marathon**：在 Claude Code 2.1.207 中评测 GLM-5.3（最大 effort、`temperature = 1.0`、`top_p = 0.95`、`max_new_tokens = 128000`、1M 上下文）。`strip-clone` 原有的反作弊 import 检测过于宽泛，可能拒绝合法实现，已移除受影响检查并改用 LLM 检查以避免误报。`parameter-golf` 和 `trimul-cuda` 因 NVIDIA wheel 变动导致 Docker 镜像构建失败，加入 `--extra-index-url https://pypi.org/simple` 后恢复。

## 引用

如果 GLM-5.3 对你的研究有帮助，请引用我们的技术报告：

```bibtex
@misc{glm5team2026glm5vibecodingagentic,
      title={GLM-5: from Vibe Coding to Agentic Engineering},
      author={GLM-5-Team and : and Aohan Zeng and Xin Lv and Zhenyu Hou and Zhengxiao Du and Qinkai Zheng and Bin Chen and Da Yin and Chendi Ge and Chenghua Huang and Chengxing Xie and Chenzheng Zhu and Congfeng Yin and Cunxiang Wang and Gengzheng Pan and Hao Zeng and Haoke Zhang and Haoran Wang and Huilong Chen and Jiajie Zhang and Jian Jiao and Jiaqi Guo and Jingsen Wang and Jingzhao Du and Jinzhu Wu and Kedong Wang and Lei Li and Lin Fan and Lucen Zhong and Mingdao Liu and Mingming Zhao and Pengfan Du and Qian Dong and Rui Lu and Shuang-Li and Shulin Cao and Song Liu and Ting Jiang and Xiaodong Chen and Xiaohan Zhang and Xuancheng Huang and Xuezhen Dong and Yabo Xu and Yao Wei and Yifan An and Yilin Niu and Yitong Zhu and Yuanhao Wen and Yukuo Cen and Yushi Bai and Zhongpei Qiao and Zihan Wang and Zikang Wang and Zilin Zhu and Ziqiang Liu and Zixuan Li and Bojie Wang and Bosi Wen and Can Huang and Changpeng Cai and Chao Yu and Chen Li and Chengwei Hu and Chenhui Zhang and Dan Zhang and Daoyan Lin and Dayong Yang and Di Wang and Ding Ai and Erle Zhu and Fangzhou Yi and Feiyu Chen and Guohong Wen and Hailong Sun and Haisha Zhao and Haiyi Hu and Hanchen Zhang and Hanrui Liu and Hanyu Zhang and Hao Peng and Hao Tai and Haobo Zhang and He Liu and Hongwei Wang and Hongxi Yan and Hongyu Ge and Huan Liu and Huanpeng Chu and Jia'ni Zhao and Jiachen Wang and Jiajing Zhao and Jiamin Ren and Jiapeng Wang and Jiaxin Zhang and Jiayi Gui and Jiayue Zhao and Jijie Li and Jing An and Jing Li and Jingwei Yuan and Jinhua Du and Jinxin Liu and Junkai Zhi and Junwen Duan and Kaiyue Zhou and Kangjian Wei and Ke Wang and Keyun Luo and Laiqiang Zhang and Leigang Sha and Liang Xu and Lindong Wu and Lintao Ding and Lu Chen and Minghao Li and Nianyi Lin and Pan Ta and Qiang Zou and Rongjun Song and Ruiqi Yang and Shangqing Tu and Shangtong Yang and Shaoxiang Wu and Shengyan Zhang and Shijie Li and Shuang Li and Shuyi Fan and Wei Qin and Wei Tian and Weining Zhang and Wenbo Yu and Wenjie Li and Xiang Kuang and Xiangmeng Cheng and Xiangyang Li and Xiaoquan Yan and Xiaowei Hu and Xiaoying Ling and Xing Fan and Xingye Xia and Xinyuan Zhang and Xinze Zhang and Xirui Pan and Xu Zou and Xunkai Zhang and Yadi Liu and Yandong Wu and Yanfu Li and Yidong Wang and Yifan Zhu and Yijun Tan and Yilin Zhou and Yiming Pan and Ying Zhang and Yinpei Su and Yipeng Geng and Yong Yan and Yonglin Tan and Yuean Bi and Yuhan Shen and Yuhao Yang and Yujiang Li and Yunan Liu and Yunqing Wang and Yuntao Li and Yurong Wu and Yutao Zhang and Yuxi Duan and Yuxuan Zhang and Zezhen Liu and Zhengtao Jiang and Zhenhe Yan and Zheyu Zhang and Zhixiang Wei and Zhuo Chen and Zhuoer Feng and Zijun Yao and Ziwei Chai and Ziyuan Wang and Zuzhou Zhang and Bin Xu and Minlie Huang and Hongning Wang and Juanzi Li and Yuxiao Dong and Jie Tang},
      year={2026},
      eprint={2602.15763},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2602.15763},
}
```
