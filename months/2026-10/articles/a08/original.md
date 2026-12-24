## @Alinsees · Fri Oct 23 04:36:00 +0000 2026

最近在 vibe coding 的时候，让 ai 写的各种面向真人的 handoff 文档写的都一股黑话，读起来非常拗口，然后我就用 grok 给我想办法，它给我推荐了一套语言规则：ASD-STE100。
它它最早是欧洲航空业为了让英语不好的维修人员也能安全看懂手册而搞出来的，现在已经成了航空航天、军工等领域的常见要求，其他行业也有人在用。
把技术英语写得像说明书一样直白、统一、不容易出错。
我就让 AI 去使用 ASD-STE100 规则并且用中文重写 handoff 文档，果然条目逻辑好了很多，大家可以试试

https://x.com/Alinsees/status/2113489592439681204

## @Barry001_ · Mon Oct 26 01:00:57 +0000 2026

@Alinsees 拿“清理环境”作例子：删哪个目录、哪些文件要保留、执行前要不要备份，三个问题写清楚才算能交接。否则换成“把环境收拾干净”，虽然是人话，下一个人还是不知道该动哪儿。短句之外，动作对象也得具体。

https://x.com/Barry001_/status/2114522638953689284

## @ethanwang_ai · Sat Oct 24 16:49:17 +0000 2026

@Alinsees @bot 记住这个名字: ASD-STE100，然后准备迭代计划

https://x.com/ethanwang_ai/status/2114036519396937816

## @tricklet_ · Sat Oct 24 07:19:13 +0000 2026

@Alinsees 这个思路好！码住！

https://x.com/tricklet_/status/2113893056801824919

## @yang_xin19 · Sat Oct 24 07:16:55 +0000 2026

@Alinsees 哈哈给人看的交接文档还得先翻译成人话

https://x.com/yang_xin19/status/2113892478902235241

## @Alinsees · Sat Oct 24 08:17:28 +0000 2026

@yang_xin19 哈哈哈哈，AI的话有时候明明每个字都认识，连起来却看不懂

https://x.com/Alinsees/status/2113907714292338869

## @yang_xin19 · Sat Oct 24 16:00:44 +0000 2026

@Alinsees 哈哈AI腔就这样，字都认识就是不像人话

https://x.com/yang_xin19/status/2114024299551928568

## @zyinghai · Sat Oct 24 05:54:58 +0000 2026

@Alinsees 我搓的agent radian， tool的描述和schema都是STE100。 LLM的效率都起来了

https://x.com/zyinghai/status/2113871854826123297

## @Alinsees · Sat Oct 24 08:17:47 +0000 2026

@zyinghai 哇，这个应用思路很有意思！我之前还只想到用它规范面向人的文档，没想到连 Tool Description 和 Schema 都能用

https://x.com/Alinsees/status/2113907796148474091

## @Rachel_hkz · Sat Oct 24 05:06:17 +0000 2026

@Alinsees 引き継ぎ文書は、気の利いた言い回しより「次に何をするか」「何が未確認か」が一読で分かる方が助かりますね。用語や一文の長さを揃えるだけでも、AIが書いた文章を人が検証しやすくなりそうです。

https://x.com/Rachel_hkz/status/2113859602790154244

## @Alinsees · Sat Oct 24 08:17:55 +0000 2026

@Rachel_hkz Exactly! I think those two things are especially important in handoff docs: what to do next, and what's still unverified. A document can look very professional and still be almost useless to the next person. Clear structure and consistent terminology make a huge difference.

https://x.com/Alinsees/status/2113907828674986456

## @huang18825 · Sat Oct 24 04:49:42 +0000 2026

@Alinsees 用STE标准管管AI黑话，确实清爽

https://x.com/huang18825/status/2113855428480180601

## @Alinsees · Sat Oct 24 05:21:51 +0000 2026

@huang18825 哈哈哈，感觉给 AI 请了个航空业的技术文档编辑，专门负责把那些不讲人话的句子打回去重写

https://x.com/Alinsees/status/2113863521117131064

## @LiuFeihong90335 · Sat Oct 24 04:09:12 +0000 2026

@Alinsees 这好像最早卡帕西提过

https://x.com/LiuFeihong90335/status/2113845236523044872

## @Alinsees · Sat Oct 24 08:15:46 +0000 2026

@LiuFeihong90335 是哒，我也是从卡帕西大神那里学到的

https://x.com/Alinsees/status/2113907287056437453

## @cattyolive5vb2 · Sat Oct 24 03:56:24 +0000 2026

@Alinsees 这段时间几个模型还好点，之前一律是不讲人话，特别是中文，已经不是什么“抓手”级别的，跟天书似的。主动让ai调整下会好些。

https://x.com/cattyolive5vb2/status/2113842013833511199

## @Alinsees · Sat Oct 24 05:22:40 +0000 2026

@cattyolive5vb2 有时候看 AI 写的技术文档，比直接看代码还费劲，真的给 AI 一套明确的语言规范比反复让它说人话有效多了

https://x.com/Alinsees/status/2113863725920793082

## @JayForParking · Sat Oct 24 03:53:48 +0000 2026

@Alinsees ASD-STE100 用在这太对了：给『人』读的文档就该短句直白——黑话是写给机器的，handoff 文档最该说人话

https://x.com/JayForParking/status/2113841359593603307

## @Alinsees · Sat Oct 24 08:18:43 +0000 2026

@JayForParking 是啊，尤其是交接文档，本来就是为了降低下一个人的理解成本

https://x.com/Alinsees/status/2113908028646809877

## @pierre_bel97027 · Sat Oct 24 03:23:39 +0000 2026

@Alinsees I never needed it since I got here https://t.co/hE1ZWRs6ll

https://x.com/pierre_bel97027/status/2113833772022153723

## @realTigerLiang · Sat Oct 24 03:06:06 +0000 2026

@Alinsees 大模型时代，生产力工具会彻底改变

https://x.com/realTigerLiang/status/2113829359127826785

## @Alinsees · Sat Oct 24 05:23:04 +0000 2026

@realTigerLiang 是啊，AI 不光改变了我们写代码的方式，连怎么写文档、怎么交接工作这些也都在慢慢改变

https://x.com/Alinsees/status/2113863824512037228

## @tiauiong · Sat Oct 24 02:57:59 +0000 2026

@Alinsees @bot 幫我研究一下並紀錄

https://x.com/tiauiong/status/2113827314601746614

## @xiangnan09 · Sat Oct 24 02:46:45 +0000 2026

@Alinsees 第一次听说文档还要按航空规范写

https://x.com/xiangnan09/status/2113824488429359200

## @Alinsees · Sat Oct 24 05:24:27 +0000 2026

@xiangnan09 毕竟航空维修手册如果写得含糊不清，是真的可能出大问题的。所以这种追求明确、统一、减少歧义的语言规范，拿来约束 AI 写技术文档还挺合适

https://x.com/Alinsees/status/2113864173259985096

## @JhonDennisxiud · Sat Oct 24 01:43:13 +0000 2026

@Alinsees 这个办法好 AI写的文档读着拗口 确实头疼 换套规则就顺了 我也想试试

https://x.com/JhonDennisxiud/status/2113808499679310007

## @Alinsees · Sat Oct 24 08:18:10 +0000 2026

@JhonDennisxiud 哈哈哈，可以试试！尤其是让 AI 把长句拆短、统一术语、明确每一步要做什么，其实这个思路也可以用到需求文档和技术说明里

https://x.com/Alinsees/status/2113907891820200246

## @Raphael898140 · Sat Oct 24 01:21:11 +0000 2026

@Alinsees 这是我今天刷了这么久推特唯一刷到的有效信息。

https://x.com/Raphael898140/status/2113802954495103186

## @tinkermight · Sat Oct 24 00:19:06 +0000 2026

@Alinsees mind sharing the prompt or rule used?

https://x.com/tinkermight/status/2113787332130398671

## @Alinsees · Sat Oct 24 08:18:57 +0000 2026

Sure! I use ASD-STE100 as a writing guideline rather than applying the full standard. Here's a simplified prompt:

"Rewrite this handoff document in Chinese, following the principles of ASD-STE100. Use short, direct sentences, consistent terminology, and one action per instruction. Avoid jargon and vague wording. Clearly separate completed work, pending tasks, unverified items, and known issues. Preserve all technical details and do not invent missing information."

It's been working pretty well for my AI-generated handoff docs!

https://x.com/Alinsees/status/2113908087325131247
