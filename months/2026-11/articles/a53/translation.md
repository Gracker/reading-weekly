# 例子才是最好的文档

我找文档的时候，95% 的情况一个例子就够了。可 95% 的情况，任何官方材料里都找不到。

看起来，正式技术文档默认是写给已经深泡在这套生态里的人。可很多开发者每天要在脑子里同时转好几个「世界」。在项目、语言、框架之间跳的时候，把上下文找回来、弄懂正在发生什么，就要花不少心力。

看 Python 3 文档里这个 [例子](https://docs.python.org/3/library/functions.html#max)：

> `max(iterable, /, *, key=None)` 返回可迭代对象里最大的一项，或两个及以上参数里最大的那个。……*[后面还有 5 小段]*。

要读懂，你得先知道不少 Python：

- 函数定义里的 `*` 是什么意思。
- 函数定义里的 `/` 是什么意思。
- 什么是「仅限位置参数分隔符」。
- 什么是可迭代对象。
- 什么是仅关键字参数。
- `key` 通常指什么。

然后还得读一段文字，才知道能传什么值、函数到底怎么调用。

这些细节重要，不能为了简短就省掉。但我猜，不少开发者点开那页，只是想快点知道怎么传入自定义排序函数。下面这个例子本来能很快帮上他们：

```python
max(4, 6) # → 6

max([1, 2, 3]) # → 3

max(['x', 'y', 'abc'],  key=len) # → 'abc'

max([]) # ValueError: max() arg is an empty sequence

max([], default=5) # → 5
```

简单吧？

Clojure 社区有个很受欢迎的项目 [clojuredocs.org](https://clojuredocs.org/)，大家给内置函数贡献例子。它很棒；以我的经验，日常写代码离不开它。比如看 [into](https://clojuredocs.org/clojure.core/into)、[spit](https://clojuredocs.org/clojure.core/spit)、[map](https://clojuredocs.org/clojure.core/map) 这几页。注意，例子里常常还有相关函数，不只有正在查的这一个。这样更接近真实用法，也更实用。

即便大型软件项目也很少提供 [四种不同的文档](https://www.divio.com/blog/documentation/)，所以我点「Documentation」时常常会犹豫。多半是又短又难读、自动生成的 API 参考。我常常转去找教程，不是因为需要一步步带着走，而是因为我需要例子。
