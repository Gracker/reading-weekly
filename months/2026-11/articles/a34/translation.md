# 我最不喜欢的软件工程例子

作者：Hillel Wayne｜《阅读精选》编者借助 AI 翻译。

11 月 30 日我要在 [Brooklyn Web Workers](https://pools.events/event/zi6aTBiA/brooklyn-web-workers-november-2026/?i=BLZSWFoo) 做一场闪电演讲！就在附近的话，过来看看。不在附近（比如全世界 99.90% 的人），读这封 newsletter 就行。

你们大概知道，我对例子着了迷。[真的](https://www.hillelwayne.com/post/persuasive-examples/)，[真的](https://buttondown.com/hillelwayne/archive/canonical-examples/)，[真的](https://buttondown.com/hillelwayne/archive/the-halting-problem-is-a-terrible-example-of-np/)着了迷。最好的例子至少应该：

1. 简单到能懂
2. 清楚展示正在讨论的主题
3. 真正对应这个主题在现实世界里的表现方式
4. 大致提示一下怎么找到同类的其他例子

基本上，例子既要帮学生理解这个主题，也要帮他们理解这个主题为什么要紧。就算对他们自己不要紧，至少对他们认识的某个人要紧。

好例子的一个好例子，是用 option 类型演示类型安全：它保证你在程序里总会处理 null。直观、清楚、简单，还能看出它在实践中为什么有用、怎么用。

但我这次不是来讲好例子的。

## 我要讲的是坏例子

具体说，是我*最不喜欢*的那个例子。**属性测试（Property-Based Testing，PBT）** 是一种测试方法：给程序生成随机输入，检查输出是否全都满足某条性质。网上差不多一半的 PBT 入门文章都用同一个例子：

```
test reverse-reverse:
    l = random_list()
    reverse(reverse(l)) == l
```

我讨厌这个例子，因为 1) 它满世界都是，2) 它在「这个主题为什么要紧」这条标准上*栽得很惨*。它能让你对属性测试是什么有点概念，却没给你任何办法把它和真实世界的测试联系起来。说白了，谁上班写列表反转算法？[^1]

当然，普通测试里常见的例子，比如 `add(1, 2) == 3`，同样没用，但是 1) 普通测试很平常，你大概能由此想出更有用的测试；2) 多数人都能给出比这更好的例子！PBT 则不一样，它对多数人来说相当陌生，他们需要很多引导，才能从「学习性质和生成器的概念」走到「测试真实软件」。它急需真正好的例子，可你能拿到的就只有双反转和同类货。

## 这事我怪 John Hughes

我们当初为什么会用这个例子？我提两个原因。

1. 这个例子特别好记、好分享；更有用、更有趣的例子往往会增加复杂度。它还与语言无关，这一条其实该单列，但逻辑上跟「容易」差不多是一回事。
2. 第一个讲 PBT 的人用了它，大家都跟着他的例子走。

我说的这个人是 John Hughes。他在 [QuickCheck](https://users.cs.northwestern.edu/~robby/courses/395-495-2009-fall/quick.pdf) 论文开头就用了列表反转两次的例子，后面的事大家都知道了。

（他还有别的例子，但很快就陷进了例子生成和领域特定性质的细节里。双反转为什么流行，见原因一。）

## 这事我不该怪 John Hughes

这是闪电演讲里有用的部分。不过如果还有时间，我想再讲一件事：John Hughes 虽然是把 PBT 引进来的人，却不是第一个用双反转例子的人！Zohar Manna 在 [Inductive Methods for Proving Properties of Programs](https://dl.acm.org/doi/epdf/10.1145/355609.362336) 里用过这个例子；Boyer 和 Moore（没错，就是*那对*[Boyer 和 Moore](https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_string-search_algorithm)）在 [Proving Theorems about LISP Functions](https://dl.acm.org/doiTrey/epdf/10.1145/321864.321875) 里用过。Richard Bird 和 Philip Wadler 在他们的书 [Introduction to Functional Programming](https://usi-pl.github.io/doc/Bird_Wadler.%20Introduction%20to%20Functional%20Programming.1ed.pdf) 里也用过（第 68 页）。所以这大概早已是个标准例子，Hughes 只是拿来用。

我想指出，Manna/Boyer/Moore/Bird/Wadler 把双反转当作「*如何证明*」的例子，而 Hughes 把它当作「*要测试的性质*」。同一个例子，在一个语境里是好例子，在另一个语境里却可能是坏例子。

我还要说明，Hughes 在[列表的高效函数式表示](https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/lists.pdf)上做了很多工作，所以验证双反转对*他*的语境来说是个有用的应用。PBT 圈里其他人全都跟着用了它，这不是他的错。

而且要说得绝对清楚：他没有任何一种「挑个更好例子」的伦理责任。它*确实*演示了 PBT 是什么。它只是*算不上*有用的例子，而我在教学例子里真的很看重有用这一点。老实说，大概比多数人更看重。

总之，我要讲的大致就是这些。读到这里，你大概已经看过了演讲的大部分内容。现场讲的时候，我会更爱吐槽一点。祝过感恩节的读者感恩节快乐！

### 募捐

现在还能以立减 20 美元的价格买到 [*Logic for Programmers*](https://leanpub.com/logic/c/feedchicago2026)！全部收益捐给 [Greater Chicago Food Depository](https://www.chicagosfoodbank.org/)

---

## 2026-11-19 更新

收到了几封邮件，问*好*的 PBT 例子长什么样。演讲里我大概会用这个：「对 web 应用的任何交互都不应导致 500 Internal Server Error」。上个月的 Antithesis 网络研讨会里，我演示了[跨 API 调用保持数据模型不变量](https://www.youtube.com/watch?v=GbwFM7GSxjg)，反响似乎不错。我认为总体上基于状态的性质比纯函数性质更直观、更有用，不过真拿去做 PBT 时要更琐碎一些。

如果你想坚持用纯函数性质，我觉得往返（roundtrip，`to_json(from_json(x)) == x`）和对照实现（oracle，`f(x) == crazy_optimized_f(x)`）都不错。它们正好也是无状态 PBT 最常见的用途里的两类。

---

[^1]: 可以说，双反转可以推广成往返性质，但没人这样讲
