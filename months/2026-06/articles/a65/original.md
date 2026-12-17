# LRU lock contention的两个优化patch
> 公众号: 独树居士
> 发布时间: 2026年6月9日 18:36
> 原文链接: https://mp.weixin.qq.com/s/6yaa40S1Z_hgzCLYz12_sA

---

内核已经卷了这么多年，还能卷出东西吗？似乎很难，但是最近的2个lru lock contention的patches，真地非常精彩，让我觉得还是有很多东西可以卷的。

Linux内核为了减小LRU上面的锁竞争，针对每个cpu有个lru cache，在lru cache fill满的时候（或者一些其他情况），会把cache上的folio drain到真正的LRU list里面去。

![图片](articles/a65/images/a65-001.png)

所以为了减小lru锁竞争，要么减小lru的folio操作规模数量；要么减小不必要的drain操作。

下面两个patch思路非常好，分别对应了上述两个途径。

第一个来自Meta的JP Kobryn (Meta) <jp.kobryn@linux.dev>童鞋，mm/lruvec: preemptively free dead folios during lru\_add drain。通过refcount判决folio是不是已经死了，避免把已经准备free的死了的folio继续往lru上面折腾：

![图片](articles/a65/images/a65-002.png)

减小lru的规模，从而每分钟减小2.6M次lru锁获取:

![图片](articles/a65/images/a65-003.png)

patch链接：

https://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm.git/commit/?h=mm-unstable&id=9669b87065a6fe96198f3df2c3d125c5f5c1f210

第二个还是来自meta的Usama Arif <usama.arif@linux.dev>童鞋的

mm/swap\_state: remove unnecessary lru\_add\_drain() from readahead

删除了readahead路径上，冗余的drain:

![图片](articles/a65/images/a65-004.png)

因为在do\_swap\_page()、wp\_can\_reuse\_anon\_folio()等真正关心refcount准备reuse一个folio的时候，它们自己是会drain的。

比如do\_swap\_page()中的：

![图片](articles/a65/images/a65-005.png)

Usama童鞋回复笔者说readahead是lru lock contention的最大source：

![图片](articles/a65/images/a65-006.png)

为Meta两位童鞋的精彩工作点赞！
