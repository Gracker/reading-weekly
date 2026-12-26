# ThinkingCap: Qwen4-35B-A3B — up to 47% and on average 29% fewer output tokens, at comparable benchmark accuracy

BottleCap AI · 2026-12-09 · https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/

---

![ThinkingCap Qwen4-35B-A3B](images/press-thinkingcap-qwen4-35b-a3b.jpg)

## TL;DR

This is the sixth model in the ThinkingCap series. We reduced how much Qwen's [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) thinks, without compromising the quality of its answers.

*   **Up to 47.4% fewer output tokens, on average 28.9%** measured across seven benchmarks, for **1.25pp of accuracy**
*   Four of the seven benchmarks are agentic, and across those four the output drops by 25.9% for 1.27pp of accuracy
*   The **average cost per task** drops by 25%, from **$36.21 to $28.14 per 1,000 tasks**

**ThinkingCap PRO:** want even better efficiency? The PRO version of this model uses up to 81.3% fewer output tokens, 66% on average. Faster answers and lower inference costs at scale. Contact us at **[enterprise@bottlecapai.com](mailto:enterprise@bottlecapai.com)**.

[Video 4](images/thinkingcap-vs-base.mp4)
_Video comparison of the original model and the ThinkingCap version, given the same prompt.  
Both models run on the same hardware and use the same inference settings._

## Our sixth ThinkingCap

We have published five token-efficient models so far: [ThinkingCap-Qwen3.6-27B](https://bottlecapai.com/post/thinkingcap-qwen3-6-27b/), [ThinkingCap-Qwen3.8-27B](https://bottlecapai.com/post/thinkingcap-qwen3-8-27b/), [ThinkingCap-NVIDIA-Nemotron-3.5-Lightning-30B-A3B](https://bottlecapai.com/post/thinkingcap-nemotron-3-5-lightning/), [ThinkingCap: Qwen3.8-Flash-Next](https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/) and [ThinkingCap: Gemma-4-26B-A4B](https://bottlecapai.com/post/thinkingcap-gemma-4-26b/).

Qwen4-35B-A3B is Qwen's sparse mixture-of-experts model. It has 35B parameters and uses about 3B of them per token. We wanted to answer one question: does shorter thinking still work when the task is not a single question and answer?

This is also the first ThinkingCap we measured on a mostly agentic suite. Four of the seven benchmarks are agentic: τ²-bench, Terminal-Bench 2.1, SWE-bench Pro and DeepSWE. In those the model works over many turns, so we count the output tokens across the whole episode instead of a single response. The model also reads its own trace to pick the next tool call. A shorter trace has to keep working there too.

[Video 5](images/throughput-demo.mp4)

_Video comparison of the original model and the ThinkingCap version, given the same prompt.  
Both models run on the same hardware and use the same inference settings._

## The training objective

We start with [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B). We train it to spend fewer tokens on the way to the answer. Everything else should stay as it was: what the model knows, how well it reasons, how good its answers are, how closely it follows instructions and how it behaves on safety.

## Results

The seven benchmarks fall into three families. The two multimodal benchmarks lose 0.44pp and the four agentic ones lose 1.27pp. The third family is GPQA-Diamond on its own, and it loses 2.78pp. Over all seven benchmarks the model loses **1.25pp**.

Every family writes less. GPQA-Diamond drops the most, by 47.4%. The agentic benchmarks drop by 25.9% and the multimodal ones by 25.6%. Over all seven benchmarks the model writes **28.9%** fewer output tokens.

| Benchmark | Accuracy (base) | Accuracy (ours) | Δ accuracy | Mean output tokens | **Δ mean output** |
| --- | --- | --- | --- | --- | --- |
| **Knowledge & reasoning** |
| `gpqa_diamond` | 86.99% ±1.10 | 84.22% ±1.59 | -2.78pp | 7617 → 4009 | -47.4% |
| **Multimodal** |
| `realworldqa` | 82.88% ±0.63 | 82.14% ±0.53 | -0.74pp | 826 → 625 | -24.3% |
| `erqa` | 67.19% ±0.84 | 67.05% ±0.78 | -0.14pp | 3798 → 2780 | -26.8% |
| **Agentic** |
| `tau2` | 82.30% ±1.23 | 82.40% ±0.94 | +0.11pp | 3663 → 2977 | -18.7% |
| `tbench2.1` | 84.83% ±3.10 | 84.55% ±1.71 | -0.28pp | 125855 → 77966 | -38.1% |
| `swebench_pro` | 82.35% ±9.74 | 84.31% ±14.61 | +1.96pp | 66499 → 50393 | -24.2% |
| `deepswe` | 59.07% ±5.31 | 52.21% ±3.64 | -6.86pp | 138568 → 107377 | -22.5% |
| Average (7 benchmarks) | 77.94% | 76.70% | -1.25pp | 49547 → 35161 | -28.9% |

Every row compares the stock model with the ThinkingCap model. Both ran on the same harness, with the same settings, on the same questions, at `reasoning_effort=xhigh`. Accuracy is the mean over seeds. The last row averages the seven benchmarks, each counting once. So **Δ mean output** in that row is the mean of the seven reductions. It is not the ratio of the two token figures beside it, which would be 29.0%. On the four agentic benchmarks the output tokens are counted per trial, summed over every turn of the episode, not per response. Terminal-Bench 2.1's stock-model row at `xhigh` is a stand-in: the stock model's own run at that setting is suspected faulty, so we use a checkpoint whose weights differ from the stock model's by 0.03% and whose output is statistically indistinguishable from it on the other six benchmarks. The columns are defined in [Evaluation methodology](https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/#evaluation-methodology).

All seven benchmarks get shorter. The biggest cuts are GPQA-Diamond at 47.4% and Terminal-Bench 2.1 at 38.1%. The smallest is τ²-bench at 18.7%, where most of what the model writes is the reply to the customer rather than its reasoning. The benchmarks also differ enormously in size: the stock model writes 826 output tokens on RealWorldQA and 138,568 on DeepSWE.

Accuracy moves much less. Two benchmarks score _higher_ than the stock model: SWE-bench Pro gains 1.96pp and τ²-bench gains 0.11pp. Five score lower. ERQA, Terminal-Bench 2.1 and RealWorldQA barely move, at 0.14pp, 0.28pp and 0.74pp. The two bigger costs in the suite are GPQA-Diamond at 2.78pp and DeepSWE at 6.86pp.

## Reasoning efforts

Qwen4-35B-A3B has a reasoning effort setting. Turning it down makes the model think less on its own, with no training involved. That is the obvious alternative to ThinkingCap, so it is what we measure against. We ran both models at every effort setting and compared them, which answers the question that matters: does ThinkingCap give you more than simply turning the stock model's effort down?

![Accuracy against output tokens saved, at xhigh, high and low effort, both models](images/accuracy-vs-effort.svg)

_Accuracy against output tokens saved, at xhigh, high and low effort, for both models. Each point is one effort setting. Saving is measured against the stock model at xhigh. Accuracy is the mean over the seven benchmarks._

Read the plot vertically. At any given saving, the higher curve is the better model. ThinkingCap's curve is above the stock model's everywhere both have settings. The clearest pair is at the lower efforts. The stock model at low effort saves 51% and scores 73.8%. ThinkingCap at high effort saves more, 57%, and still scores 74.1%. It saves more and scores higher at the same time.

The table below gives every benchmark at every setting, with the average as the last group. `base` is the stock model and `ours` is ThinkingCap. Inside each group, both the saving and the accuracy delta are measured against that benchmark's own `base · xhigh` row.

| Setting | Accuracy | Δ accuracy | Mean thinking tokens | Thinking saved |
| --- | --- | --- | --- | --- |
| **GPQA-Diamond** |
| `base · xhigh` | 86.99% ±1.10 | reference | 7617 | reference |
| `base · high` | 87.18% ±0.81 | +0.19pp | 7670 | +0.7% |
| `base · low` | 84.53% ±1.01 | -2.46pp | 5616 | -26.3% |
| `base · off` | 57.95% ±1.89 | -29.04pp | 407 | -94.7% |
| `ours · xhigh` | 84.22% ±1.59 | -2.78pp | 4009 | -47.4% |
| `ours · high` | 83.14% ±1.86 | -3.85pp | 4187 | -45.0% |
| `ours · low` | 78.35% ±1.52 | -8.65pp | 2195 | -71.2% |
| `ours · off` | 57.70% ±1.74 | -29.29pp | 314 | -95.9% |
| **RealWorldQA** |
| `base · xhigh` | 82.88% ±0.63 | reference | 826 | reference |
| `base · high` | 82.61% ±0.63 | -0.26pp | 222 | -73.1% |
| `base · low` | 81.52% ±0.63 | -1.36pp | 156 | -81.1% |
| `base · off` | 70.25% ±0.73 | -12.63pp | 2 | -99.7% |
| `ours · xhigh` | 82.14% ±0.53 | -0.74pp | 625 | -24.3% |
| `ours · high` | 81.37% ±0.55 | -1.50pp | 180 | -78.3% |
| `ours · low` | 81.67% ±0.40 | -1.21pp | 127 | -84.6% |
| `ours · off` | 69.97% ±0.57 | -12.91pp | 2 | -99.7% |
| **ERQA** |
| `base · xhigh` | 67.19% ±0.84 | reference | 3798 | reference |
| `base · high` | 63.69% ±0.71 | -3.50pp | 1081 | -71.5% |
| `base · low` | 62.70% ±0.65 | -4.48pp | 865 | -77.2% |
| `base · off` | 47.33% ±0.78 | -19.86pp | 3 | -99.9% |
| `ours · xhigh` | 67.05% ±0.78 | -0.14pp | 2780 | -26.8% |
| `ours · high` | 62.55% ±0.65 | -4.64pp | 814 | -78.6% |
| `ours · low` | 61.91% ±0.63 | -5.28pp | 612 | -83.9% |
| `ours · off` | 48.31% ±0.70 | -18.88pp | 3 | -99.9% |
| **τ²-bench** |
| `base · xhigh` | 82.30% ±1.23 | reference | 3663 | reference |
| `base · high` | 81.55% ±1.12 | -0.75pp | 2378 | -35.1% |
| `base · low` | 79.51% ±1.22 | -2.79pp | 1905 | -48.0% |
| `base · off` | 70.45% ±1.21 | -11.85pp | 1661 | -54.7% |
| `ours · xhigh` | 82.40% ±0.94 | +0.11pp | 2977 | -18.7% |
| `ours · high` | 83.04% ±0.78 | +0.74pp | 1993 | -45.6% |
| `ours · low` | 79.84% ±1.15 | -2.45pp | 1594 | -56.5% |
| `ours · off` | 70.48% ±1.68 | -11.82pp | 1598 | -56.4% |
| **Terminal-Bench 2.1** |
| `base · xhigh` | 84.83% ±3.10 | reference | 125855 | reference |
| `base · high` | 82.87% ±2.68 | -1.97pp | 111147 | -11.7% |
| `base · low` | 84.27% ±7.00 | -0.56pp | 72560 | -42.3% |
| `base · off` | 54.78% ±3.05 | -30.06pp | 28703 | -77.2% |
| `ours · xhigh` | 84.55% ±1.71 | -0.28pp | 77966 | -38.1% |
| `ours · high` | 80.34% ±5.93 | -4.49pp | 67437 | -46.4% |
| `ours · low` | 71.63% ±3.05 | -13.20pp | 44932 | -64.3% |
| `ours · off` | 54.49% ±2.31 | -30.34pp | 26060 | -79.3% |
| **SWE-bench Pro** |
| `base · xhigh` | 82.35% ±9.74 | reference | 66499 | reference |
| `base · high` | 71.24% ±12.26 | -11.11pp | 30734 | -53.8% |
| `base · low` | 69.28% ±5.62 | -13.07pp | 25769 | -61.2% |
| `base · off` | 43.14% ±4.87 | -39.22pp | 22644 | -65.9% |
| `ours · xhigh` | 84.31% ±14.61 | +1.96pp | 50393 | -24.2% |
| `ours · high` | 71.24% ±2.81 | -11.11pp | 24927 | -62.5% |
| `ours · low` | 63.40% ±14.88 | -18.95pp | 19218 | -71.1% |
| `ours · off` | 47.06% ±12.89 | -35.29pp | 24393 | -63.3% |
| **DeepSWE** |
| `base · xhigh` | 59.07% ±5.31 | reference | 138568 | reference |
| `base · high` | 57.74% ±3.33 | -1.33pp | 119382 | -13.8% |
| `base · low` | 54.42% ±2.44 | -4.65pp | 105709 | -23.7% |
| `base · off` | 11.95% ±4.06 | -47.12pp | 172215 | +24.3% |
| `ours · xhigh` | 52.21% ±3.64 | -6.86pp | 107377 | -22.5% |
| `ours · high` | 56.86% ±4.36 | -2.21pp | 83127 | -40.0% |
| `ours · low` | 53.10% ±3.45 | -5.97pp | 67445 | -51.3% |
| `ours · off` | — | — | — | — |
| **Average (7 benchmarks)** |  |  |  |  |
| `base · xhigh` | 77.94% | reference | 49547 | reference |
| `base · high` | 75.27% | -2.67pp | 38945 | -36.9% |
| `base · low` | 73.75% | -4.20pp | 30369 | -51.4% |
| `base · off` (six) | 57.32% | -23.77pp | 8903 | -82.0% |
| `ours · xhigh` | 76.70% | -1.25pp | 35161 | -28.9% |
| `ours · high` | 74.08% | -3.87pp | 26095 | -56.6% |
| `ours · low` | 69.98% | -7.96pp | 19446 | -69.0% |
| `ours · off` (six) | 58.00% | -23.09pp | 8728 | -82.4% |

Accuracy is the mean over the benchmark's seeds, with a 95% interval. The average group is the equal-weight mean over the seven benchmarks. Its **output saved** is the mean of the seven per-benchmark reductions, not the ratio of the two token columns, because the long benchmarks would dominate that ratio. The two rows marked **(six)** are the exception. ThinkingCap has no DeepSWE run at thinking off, so both thinking-off rows of the average leave DeepSWE out and are measured against the same six benchmarks' `base · xhigh`, which scores 81.09%. That keeps the two of them comparable with each other, which is the comparison that matters at that setting, but it means they are not comparable with the rows above them.

**More effort does not always score higher.** The stock model scores higher at `high` than at `xhigh` on GPQA-Diamond. Ours does the same on τ²-bench and DeepSWE. In all three cases the intervals overlap, so the difference is not real.

**The stock model's effort setting mostly shortens the short benchmarks.** Moving it from `xhigh` to `high` cuts output by 73% on RealWorldQA and 72% on ERQA. Those responses are only hundreds of tokens to begin with. The same move does much less on the long benchmarks. It saves 12% on Terminal-Bench 2.1 and 14% on DeepSWE. On GPQA-Diamond it saves nothing, and output grows by 0.7%. Ours saves 46%, 40% and 45% on those same three.

**Thinking off hurts both models the same.** Both models ran six benchmarks with thinking off. Their scores are almost identical. The stock model gets 57.3% and ThinkingCap gets 58.0%. Both save about 82% of the output. The per-benchmark numbers match too. On GPQA-Diamond both lose 29 points. On τ²-bench both lose 12. Only SWE-bench Pro differs, 39.2 points against 35.3, and its intervals are wide enough to cover that gap. So training the model to think less did not change what it can do without thinking. That is what we wanted. The shorter traces are still doing the work.

## Cost per task

Fewer output tokens means a smaller bill. At `xhigh` ThinkingCap costs **25% less per task** than the stock model, averaged over the seven benchmarks. That is close to the 28.9% of output it saves, a little lower because the input is billed too and we do not shorten it.

In money, the average task falls from **$36.21 to $28.14 per 1,000**. The absolute saving is almost all in the agentic work, because that is where the tasks are big: **$22.69** per 1,000 DeepSWE trials, **$20.13** on Terminal-Bench 2.1 and **$11.67** on SWE-bench Pro. On the single-question benchmarks the same percentages are cents, $1.30 per 1,000 GPQA-Diamond questions and $0.07 on RealWorldQA.

The saving holds at the other effort settings. It is 23% at `high` and 27% at `low`. With thinking off it disappears, at 0.8% over the six benchmarks both models ran there, which is what you would expect when there is no thinking to remove.

![Accuracy against cost per task, at xhigh, high and low effort, both models](images/cost-vs-accuracy.svg)

_Accuracy against cost per task, at xhigh, high and low effort, for both models. Each point is one effort setting. Both axes are averages over the seven benchmarks._

| Benchmark | $ per 1,000 tasks (base) | $ per 1,000 tasks (ours) | Saved | Δ |
| --- | --- | --- | --- | --- |
| **Knowledge & reasoning** |
| `gpqa_diamond` | $2.76 ±0.18 | $1.46 ±0.11 | $1.30 | -47% |
| **Multimodal** |
| `realworldqa` | $0.38 ±0.01 | $0.31 ±0.01 | $0.07 | -19% |
| `erqa` | $1.42 ±0.03 | $1.06 ±0.01 | $0.36 | -26% |
| **Agentic** |
| `tau2` | $1.92 ±0.02 | $1.65 ±0.01 | $0.27 | -14% |
| `tbench2.1` | $67.04 ±4.53 | $46.91 ±7.81 | $20.13 | -30% |
| `swebench_pro` | $52.53 ±0.64 | $40.86 ±1.02 | $11.67 | -22% |
| `deepswe` | $127.45 ±6.47 | $104.76 ±9.37 | $22.69 | -18% |
| Average (7 benchmarks) | $36.21 | $28.14 | $8.07 | **-25%** |

We used OpenRouter's prices for `qwen/qwen4-35b-a3b`, read on 2026-12-09: **$0.06 per million input tokens**, **$0.003 per million cached input tokens** and **$0.36 per million output tokens**. Thinking is billed as output. An agent sends the whole conversation again every turn, so most of its input is text the server has already seen, and we bill that at the cached rate. That covers 95% to 99% of the input on the agentic rows. Our own servers cache that well; a commercial provider may cache less and charge more. A task is one question on GPQA-Diamond, RealWorldQA and ERQA, one conversation on τ²-bench, and one agent trial on the other three. Each figure is the mean over that benchmark's seeds, give or take the 95% interval next to it, and the two columns do not overlap on any row. In the average row the dollars are averaged over the seven benchmarks, so the agentic rows dominate them, while the **-25%** averages the seven benchmarks' own percentages, where every benchmark counts once. The two therefore do not agree, and the percentage is the one to read. Terminal-Bench 2.1's stock-model column uses the same stand-in run as the accuracy table. These are prices, not speed: nothing here measures latency.

The same costs at the other effort settings.

| Setting | $ per 1,000 tasks (base) | $ per 1,000 tasks (ours) | Saved | Δ |
| --- | --- | --- | --- | --- |
| **GPQA-Diamond** |
| `xhigh` | $2.76 ±0.18 | $1.46 ±0.11 | $1.30 | -47% |
| `high` | $2.77 ±0.36 | $1.52 ±0.08 | $1.25 | -45% |
| `low` | $2.04 ±0.31 | $0.80 ±0.06 | $1.24 | -61% |
| `off` | $0.16 ±0.02 | $0.13 ±0.01 | $0.03 | -21% |
| **RealWorldQA** |
| `xhigh` | $0.38 ±0.01 | $0.31 ±0.01 | $0.07 | -19% |
| `high` | $0.16 ±0.00 | $0.15 ±0.00 | $0.01 | -10% |
| `low` | $0.14 ±0.00 | $0.13 ±0.00 | $0.01 | -8% |
| `off` | $0.08 ±0.00 | $0.08 ±0.00 | $0.00 | -0.0% |
| **ERQA** |
| `xhigh` | $1.42 ±0.03 | $1.06 ±0.01 | $0.36 | -26% |
| `high` | $0.44 ±0.01 | $0.35 ±0.00 | $0.09 | -22% |
| `low` | $0.37 ±0.01 | $0.28 ±0.01 | $0.09 | -25% |
| `off` | $0.06 ±0.00 | $0.06 ±0.00 | $0.00 | -0.2% |
| **τ²-bench** |
| `xhigh` | $1.92 ±0.02 | $1.65 ±0.01 | $0.27 | -14% |
| `high` | $1.40 ±0.01 | $1.25 ±0.01 | $0.15 | -11% |
| `low` | $1.21 ±0.01 | $1.08 ±0.01 | $0.13 | -10% |
| `off` | $1.19 ±0.01 | $1.17 ±0.01 | $0.02 | -1.8% |
| **Terminal-Bench 2.1** |
| `xhigh` | $67.04 ±4.53 | $46.91 ±7.81 | $20.13 | -30% |
| `high` | $58.43 ±3.62 | $38.11 ±3.16 | $20.32 | -35% |
| `low` | $41.43 ±6.25 | $28.26 ±6.25 | $13.17 | -32% |
| `off` | $22.71 ±5.37 | $22.85 ±9.94 | -$0.14 | +0.6% |
| **SWE-bench Pro** |
| `xhigh` | $52.53 ±0.64 | $40.86 ±1.02 | $11.67 | -22% |
| `high` | $21.60 ±1.00 | $18.40 ±2.83 | $3.20 | -15% |
| `low` | $18.78 ±4.12 | $14.50 ±1.38 | $4.28 | -23% |
| `off` | $28.58 ±1.73 | $33.53 ±3.04 | -$4.95 | +17% |
| **DeepSWE** |
| `xhigh` | $127.45 ±6.47 | $104.76 ±9.37 | $22.69 | -18% |
| `high` | $113.19 ±1.66 | $82.81 ±1.36 | $30.38 | -27% |
| `low` | $100.80 ±4.78 | $67.01 ±3.16 | $33.79 | -34% |
| `off` | $379.58 ±49.96 | — | — | — |
| **Average** |  |  |  |  |
| `xhigh` | $36.21 | $28.14 | $8.07 | **-25%** |
| `high` | $28.29 | $20.37 | $7.92 | **-23%** |
| `low` | $23.54 | $16.01 | $7.53 | **-27%** |
| `off` (6 benchmarks) | $8.80 | $9.64 | -$0.84 | **-0.8%** |

Prices, seeds and intervals are as above. Our model is cheaper at every setting on every benchmark, except with thinking off, where the saving goes away: on SWE-bench Pro it then costs 17% more, and that one row is enough to push the average row's dollars the wrong way while its percentage still reads -0.8%. DeepSWE with thinking off was never run on our model, so that row has no second column and the thinking-off average covers the other six benchmarks. The stock model's own thinking-off run on DeepSWE costs three times its `xhigh` run, because without thinking it takes far more turns to finish a trial.

## Evaluation methodology

Reasoning models are noisy to evaluate. At the recommended temperature of 1.0 both the content and the length of a response move run to run, so a single seed tells you very little. Everything below is multiple seeds per benchmark. Accuracy is the mean across those seeds, and the tables give a 95% interval with it.

**Both sides are the same run.** The original model and ours were evaluated by the same harness, with identical sampling and serving settings. The original model was measured by us, not quoted from published figures. The configuration:

*   **Harness** — our internal evaluation suite. Every row of both models ran on the official vLLM Qwen4 image, pinned by digest (vLLM `0.1.dev26393+gf247de72b`), with BF16 weights and KV cache, a 262,144-token served window and MTP speculative decoding at k=3.
*   **Sampling** — thinking on at `reasoning_effort=xhigh`; temperature 1.0, top_p 0.95, top_k 20. Ours inherits Qwen's recommended preset unchanged, so no part of the comparison is a decoding change.
*   **Accuracy** — the mean across seeds. The intervals in the tables are 95% t-intervals over the seeds, which say how far the answer moves when only the sampling seed changes.
*   **Seeds and question sets** — GPQA-Diamond (198 questions, 8 seeds), RealWorldQA (765, 8), ERQA (400, 16), τ²-bench (278 tasks across airline, retail and telecom, 16), Terminal-Bench 2.1 (89 tasks × 4 attempts), SWE-bench Pro HARD-51 (51 × 3) and DeepSWE v1.1 (113 × 4).
*   **Context** — the served window is 262,144 tokens on every row. The generation caps differ by benchmark: 253,952 tokens per response on GPQA-Diamond and RealWorldQA, 131,072 on ERQA, 80,000 per turn on Terminal-Bench 2.1, 65,536 per turn on τ²-bench and 32,000 per request on DeepSWE. SWE-bench Pro caps no single call. Scale's protocol bounds its agent phase by time instead, allowing no new model call after 2,940 seconds.
*   **Hardware** — the rows did not all run on the same machines, and the two sides do not match on every row either: the stock model's single-turn rows ran on H200s, ours on B300s, and the agentic rows ran on H200s on both sides, under Slurm on our own box and on Nebius. The weights, window, sampling and speculative decoding are identical throughout, so this does not change what either model generates. It does mean none of the numbers here is a latency or throughput measurement.
*   **DeepSWE** — ran on Nebius with Claude Code as the agent under a three-hour wall-clock budget per trial. Its numbers are comparable between our two models and not with the other rows.
*   **Scoring** — exact match on the extracted answer on GPQA-Diamond, RealWorldQA and ERQA. τ²-bench runs against a Gemini-simulated user and is the unweighted mean over its three domains. Terminal-Bench, SWE-bench Pro and DeepSWE score a task by whether the agent's work passes the task's own tests.

### What the columns mean

*   **Accuracy (base)** / **Accuracy (ours)** — as above; **Δ accuracy** is the difference between them, in percentage points.
*   **Mean output tokens** are everything the model generates, its reasoning and its answer together, averaged over every question and seed of the benchmark, written `base → ours`. On the agentic rows they are summed across the episode's turns.
*   **Δ mean output** — the headline: the change in output tokens, totalled across the benchmark and divided by its question count, so a long question weighs more than a short one.

## Get the model

**[bottlecapai/ThinkingCap-Qwen4-35B-A3B](https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B)** on HuggingFace. The model card there has the sampling settings, the vLLM command and the speculative-decoding config.

## Quantized builds

| Build | Size on disk | Accuracy vs BF16 | Throughput vs BF16 |
| --- | --- | --- | --- |
| **vLLM, safetensors** |
| BF16 | 113.7 GB | reference | reference |
| [`FP8`](https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8) | 60.2 GB | +0.1 pp | - |
| [`NVFP4`](https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4) | 45.7 GB | +0.2 pp | - |
| **[llama.cpp, GGUF](https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF)** |
| `BF16` | 112.8 GB | - | reference |
| `Q8_0` | 60.0 GB | - | 1.25× |
| `Q6_K` | 51.3 GB | - | 1.27× |
| `Q4_K_M` | 35.2 GB | - | 1.22× |
| `IQ4_XS` | 32.0 GB | - | 1.26× |

The two halves are different serving stacks, each compared with its own BF16 build, so the columns do not line up across them. Accuracy is the mean change over GPQA-Diamond, RealWorldQA and ERQA, every question paired against this model's BF16 checkpoint at `reasoning_effort=low` on two B300s under vLLM; all six per-benchmark intervals include zero, so neither build measurably changes accuracy, and neither thinks longer. Throughput is median decode tokens per second on llama.cpp `b13005`, one H200 NVL with one slot, over the first 32 GPQA-Diamond questions at `reasoning_effort=low`, against the BF16 GGUF; it is a single run, which is why `Q6_K` comes out ahead of the smaller `Q4_K_M`, and the model's MTP head drafts 3 tokens ahead for a further 1.09× to 1.21× on top. The GGUF files have no accuracy evaluation yet, FP8 and NVFP4 no speed measurement, and the GGUF sizes leave out the vision projector, a separate 0.9 GB file that pairs with any of them.

Have any questions, or a workload you want this run against?  
Send us a mail at **[hey@bottlecapai.com](mailto:hey@bottlecapai.com)**

**ThinkingCap PRO:** want even better efficiency? The PRO version of this model uses up to 81.3% fewer output tokens, 66% on average. Faster answers and lower inference costs at scale. Contact us at **[enterprise@bottlecapai.com](mailto:enterprise@bottlecapai.com)**.
