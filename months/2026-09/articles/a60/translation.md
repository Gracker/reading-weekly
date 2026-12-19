# 没有错误，没有警告，没有神，没有主人

“为超文本标记语言的纯洁性辩护的问题在于，HTML 就像窑子里的妓女一样纯洁。标准不仅从更好的语言那里借鉴概念；有时，HTML 还会把其他编程语言追进小巷，把它们打晕，然后翻遍口袋找新语法[0](#fn:soz "谨向 James Nicoll 致以适度的歉意"）。

英语是门相当不错的语言。就算你不 grok 所有精确的部分，你也 get 到要点，拼写和语法不太重要。

HTML 也差不多。你可以写出完全畸形、疯狂、不符合标准的 HTML，大多数浏览器只会说“行吧，随你便，哥们！”，然后把它渲染得差不多。去看看 [TodePond](https://www.todepond.com/) 的源代码——一个可爱的网站，但也是我见过滥用 HTML 最厉害的之一。

Jens Oliver Meiert 有一篇很棒的博客文章，考察主要网站是否把 HTML 有效性当作优先事项。基本上，没有。

> 又到了一年一度分析实际部署中 HTML 代码有多少无错且有效的时刻。简短版本：这个星球上访问量最高的网站中只有 1% 使用有效 HTML——99% 不用。
>
> [全球前 200 网站中只有 2 个使用有效 HTML](https://meiert.com/blog/html-conformance-2026/)

这是个问题吗？？？？

我的网站骄傲地通过 HTML 验证。拿去跑 [HTML Validator](https://validator.w3.org/nu/?doc=https%3A%2F%2Fshkspr.mobi%2Fblog%2F) 或 [Schema.org Validator](https://validator.schema.org/#url=https%3A%2F%2Fshkspr.mobi%2Fblog)，你会看到它*完美得他妈无可挑剔！* 我的 [RSS Feed](https://validator.w3.org/feed/check.cgi?url=https%3A%2F%2Fshkspr.mobi%2Fblog%2Ffeed) 和 [Atom Feed](https://validator.w3.org/feed/check.cgi?url=https%3A%2F%2Fshkspr.mobi%2Fblog%2Ffeed%2Fatom) 也一样。连一条建议信息、一句委婉警告或一条严厉措辞的建议都没有。

每一个比特都纯洁而神圣。

当然，语法上有效的 HTML 对任何目的既非必要也非充分。

完美的 HTML 不意味着网站无障碍（虽然我自豪地说我的达到或超过所有 WCAG 指南）。

完美的 HTML 不保证其中的信息准确。

完美的 HTML 至多只是*暗示*作者在意这些事。很像 [Knolling](https://knolling.org/)（整齐排列），它留下一种暗示：秩序优于混乱。

据说 HTML 成功的原因之一是它对验证很宽松。大多数编程语言，如果你敢漏掉哪怕一个分号，它就会拉裤子。编译器的哀嚎响彻大地。

相比之下，HTML 被设计成体谅人类心智的脆弱。“哦，你忘了闭合一个元素？好吧，你开了一个新的，我猜意思一样。你忘了正确语法？没关系——这是我们的小秘密。”

这就是为什么 [XHTML 失败](https://shkspr.mobi/blog/2025/12/the-web-runs-on-tolerance/)了——如果页面不符合规范，浏览器真的会拒绝渲染。谁受得了那个？！HTML 就让你继续做事。

正如我以前提过，[人类不用巴科斯–瑙尔范式写或说](https://shkspr.mobi/blog/2020/05/postels-law-also-applies-to-human-communication/)。我们的想法松散地表达在一种漂浮语法里，这种语法容易容纳悖论式的不可能和逻辑重言。然而我们大多数人仍能不太费力地解析[古怪句子](https://en.wikipedia.org/wiki/Garden-path_sentence)。

但大多数计算机语言不同。对你来说 `if (x = 42)` 显然可能是“把 x 的值与 42 比较”——但计算机看到的是“如果给 x 赋值 42”。在计算中，我们的代码需要*严格形式化*，任何语法错误都会导致灾难性 bug。

想象一下，每次人类写出 [*Romanes eunt domus*](https://en.wikipedia.org/wiki/Romani_ite_domum)，世界就直接崩溃。那会无法忍受。

HTML 更像人类语言而不是计算语言。你可以在噼啪作响的电话线上听懂带外国口音的人类言语——网页浏览器能理解带怪异语法错误的 CP-1252 编码文本。

如果写坏 HTML 是可以的，为什么我们有些人把“纯净”HTML 当成恋物癖？

我认为归根结底是一种根深蒂固的信念：减少歧义是有礼貌的。精确是好事。它减少任何阅读我们所写内容的人（或东西）的认知负担。我们通过产出未掺假、易理解的东西来履行社会契约中自己这一端。它降低不同浏览器渲染不同的可能性，但几乎在细胞层面上，我们*觉得* **事情必须被妥善完成**。

浏览器不在乎你没有遵循标准。但你应该有点他妈的自我尊重，还是照做。

---

0. 谨向 [James Nicoll](https://en.wikiquote.org/wiki/James_Nicoll) 致以适度的歉意。
1. 写此文时如此。谁知道我未来会不小心引入什么鬼 bug 🙃
2. 不过，也可能做出一个[通过自动化测试、但无障碍一塌糊涂的网站](https://www.matuzo.at/blog/building-the-most-inaccessible-site-possible-with-a-perfect-lighthouse-score/)。
3. 当然，本网站你读到的一切都 100% 准确。
4. 或者某种可怕的心理问题。土豆 / 西红柿。
5. 我承认，也有一股 [100% 完成主义](https://tvtropes.org/pmwiki/pmwiki.php/Main/HundredPercentCompletion)驱使我拿下所有基准测试的“最高分”。但那只是纯粹的虚荣。
