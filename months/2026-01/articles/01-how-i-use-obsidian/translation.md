# 我如何使用 Obsidian

> Steph Ango 介绍自己的 Obsidian 工作流：少用文件夹，以链接、属性和模板组织笔记，再通过分层回顾与随机重访整理想法。

作者：Steph Ango

来源：https://stephango.com/vault

原文无配图。

---

我用 [Obsidian](https://stephango.com/obsidian) 思考、记笔记、写文章，也用它发布这个网站。下面是我自下而上记录笔记、整理兴趣内容的方法。我容许混乱，也允许自己偷懒，让结构逐渐形成。

在 Obsidian 里，「库」（vault）就是一个存放文件的文件夹。这一点很重要，因为它符合我的[文件优先于应用](https://stephango.com/file-over-app)理念。要创造经得起时间考验的数字作品，就得把它们保存成自己能掌控的文件，并采用便于检索和阅读的格式。Obsidian 给了你这种自由。

以下做法都不是什么教条，只是使用 Obsidian 的一种例子。挑你喜欢的部分用就好。

## 库模板

1. [下载我的库](https://github.com/kepano/kepano-obsidian/archive/refs/heads/main.zip)，或者从 [GitHub 仓库](https://github.com/kepano/kepano-obsidian)克隆。
2. 将 `.zip` 文件解压到你选好的文件夹。
3. 在 Obsidian 中，把这个文件夹作为库打开。

## 主题与相关工具

* 我的 [Minimal](https://stephango.com/minimal) 主题，搭配 [Flexoki](https://stephango.com/flexoki) 配色。
* 用 [Obsidian Web Clipper](https://stephango.com/obsidian-web-clipper) 保存网上的文章和网页。我为常用网站准备了相应的[剪藏模板](https://github.com/kepano/clipper-templates)。
* 用 [Obsidian Sync](https://obsidian.md/sync) 在电脑、手机和平板之间同步笔记。
* 用 [Obsidian Bases](https://help.obsidian.md/bases) 按类别查看笔记。
* 部分模板中的地图使用 [Obsidian Maps](https://help.obsidian.md/bases/views/map)。

## 个人规则

我在个人库中遵循这些规则：

* 尽量不把内容分散到多个库。
* 尽量不用文件夹组织内容。
* 尽量不用非标准 Markdown。
* 类别和标签一律用复数。
* 大量使用内部链接。
* 所有日期都用 `YYYY-MM-DD` 格式。
* 评分采用 7 分制。
* 每周只保留[一份待办清单](https://stephango.com/todos)。

[统一的风格](https://stephango.com/style)能把未来数百次选择合并成一次，让我更专注。例如，标签始终用复数，我就再也不用纠结新标签该怎么命名。选一些自己觉得舒服的规则，写下来，形成自己的风格指南。以后随时可以改。

## 文件夹与组织方式

我很少用文件夹。许多记录同时属于不止一个思考领域，所以我尽量不用文件夹分类。我的系统追求快速，也容许偷懒。我不想为了决定一个东西该放在哪里而多费心思。

我不用嵌套子文件夹，也很少通过文件列表导航。我主要使用快速切换、反向链接或笔记里的链接来找内容。

笔记主要靠 `categories` 属性组织。各个类别利用 Obsidian 的 [Bases](https://help.obsidian.md/bases) 功能，展示相关笔记的概览。

**我的大部分笔记都放在库的根目录**，不放进文件夹。这里记录我的个人世界：日记、文章、[常青笔记](https://stephango.com/evergreen-notes)和其他个人笔记。一篇笔记只要在根目录，我就知道它是我写的，或与我直接相关。

我使用两个参考资料文件夹：

* **References**：记录个人世界以外的事物，如书、电影、地点、人物、播客等。始终用作品或事物的名称命名，例如 `Book title.md` 或 `Movie title.md`。
* **Clippings**：保存其他人写的内容，主要是随笔和文章。

另外有三个管理用文件夹，用来让其中的内容不出现在文件导航中：

* **Attachments**：存放图片、音频、视频、PDF 等附件。
* **Daily**：存放日记页，统一命名为 `YYYY-MM-DD.md`。我不在这些页面里写东西；它们仅用于让其他记录链接过来。
* **Templates**：存放模板。

为了让结构更清楚，可下载的库中还有两个文件夹。在我的个人库里，这些笔记实际放在根目录。

* **Categories**：存放各类别的顶层概览，例如 Books、Movies、Podcasts 等。
* **Notes**：存放示例笔记。

## 链接

我在笔记里大量使用内部链接。某件事物第一次出现时，我总会尽量给它加上链接。我的日记常常是一连串意识流，记下最近发生的事，也寻找事物之间的联系。链接经常处于「未解析」状态，也就是对应的笔记还没有创建。这些未解析链接很重要，它们为未来建立联系留下了线索。

库**根目录**中的一篇日记可能像这样：

    I went to see the movie [[Perfect Days]] with [[Aisha]] at [[Vidiots]] and had Filipino food at [[Little Ongpin]]. I loved this quote from Perfect Days: [[Next time is next time, now is now]]. It reminds me of the essay ...

例句中文释义：我和 [[Aisha]] 去 [[Vidiots]] 看了电影 [[Perfect Days]]，又到 [[Little Ongpin]] 吃了菲律宾菜。我很喜欢《Perfect Days》里的这句话：[[Next time is next time, now is now]]，也就是「下次是下次，现在是现在」。它让我想起了一篇文章……

电影、电影院和餐厅分别链接到 **References** 文件夹中的记录。在这些参考笔记里，我记录属性、自己的评分和想法。我会用 [Web Clipper](https://stephango.com/obsidian-web-clipper) 从 IMDB 等数据库填入属性。那句台词对我很有意义，所以它成了根目录中的一篇[常青笔记](https://stephango.com/evergreen-notes)。提到的那篇文章放在 **Clippings** 文件夹，因为它出自别人之手。

随着时间推移，这种密集链接的方式会越来越有用。我可以追溯一个想法是怎样产生的，以及它又分出了哪些新的思路。

## 分形日记与随机回访

知识库可能长成一片荒野。我用分形日记和随机访问来梳理它。

白天随时有想法时，我会用 Obsidian 的「唯一笔记」快捷键单独记下来。快捷键会自动创建一篇以前缀 `YYYY-MM-DD HHmm` 命名的笔记，我也可以在后面补上描述这个想法的标题。

每隔几天，我会回看这些日记片段，整理出重要的想法。每月再回顾这些阶段性回顾，每年又回顾各月回顾，年度回顾使用[这个模板](https://stephango.com/40-questions)。这样就形成了一张关于我生活的分形网络：我可以放大或缩小，查看不同层次的细节，也可以追溯单个想法从哪里来，以及它们如何汇成更大的主题。

每隔几个月，我会专门留出时间做一次「随机回访」。我用「随机笔记」快捷键，在库里随机跳转；也常常打开深度较浅的局部关系图，查看相关笔记。这能帮我重访旧想法、补上缺失链接，也能从过去的思考中获得灵感。它还是一次维护机会，例如按照个人风格指南里的新规则修正格式。

有人问过我能否用语言模型自动完成这些事，但我没有这个打算。我喜欢这个过程。亲手做这些维护，有助于我理解自己的思维和行为模式。[不要把理解委托出去](https://stephango.com/understand)。

## 属性与模板

我创建的几乎每一篇笔记都从[模板](https://github.com/kepano/kepano-obsidian/tree/main/Templates)开始。我大量使用模板，因为这样就能省力地补上有助于日后找到笔记的信息。我为每个类别准备了模板，在顶部设置[属性](https://help.obsidian.md/properties)，记录以下数据：

* **日期**：创建、开始、结束、发布。
* **人物**：作者、导演、艺术家、演员、主持人、嘉宾。
* **主题**：按题材、类型、话题、相关笔记分组。
* **地点**：街区、城市、坐标。
* **评分**：下文详述。

我为属性定了几条规则：

* 属性名和值应尽量能在不同类别之间复用。这样就能跨类别查找事物。例如，所有媒体类型共用 `genre` 属性，我就可以在一个地方看到所有科幻书籍、电影和剧集。
* 模板应当能够组合。例如，*Person* 和 *Author* 是两个不同的模板，可以同时添加到同一篇笔记。
* 属性名短一点，输入更快。例如用 `start`，不用 `start‑date`。
* 只要一个属性将来有可能包含不止一个链接或值，就默认用 `list` 类型，不用 `text`。

[.obsidian/types.json](https://github.com/kepano/kepano-obsidian/blob/main/.obsidian/types.json) 文件列出了各个属性对应的类型，如 `date`、`number`、`text` 等。

## 评分系统

凡是带有 `rating` 的条目，都使用 1 到 7 的整数：

* 7：**完美**，必须尝试，能改变人生，值得专程寻求。
* 6：**优秀**，值得再体验。
* 5：**不错**，不必特意去，但体验愉快。
* 4：**尚可**，迫不得已时能凑合。
* 3：**糟糕**，能不碰就不碰。
* 2：**极差**，主动避开，令人反感。
* 1：**邪恶**，会以糟糕的方式改变人生。

为什么这样评分？相比 4 分制或 5 分制，我更喜欢 7 分制，因为我希望在代表好体验的高分段区分得更细；10 分制又分得太细了。

## 发布到网上

这个网站直接在 Obsidian 里写作、编辑和发布。为此，我打破了前面的一条规则：为网站单独建了一个库。我用名叫 [Jekyll](https://jekyllrb.com/) 的静态网站生成器，自动把笔记编译成网站，将 Markdown 转成 HTML。

我的发布流程用起来很简单，但搭建需要一些技术。这是因为我希望完全掌控网站布局的每一个细节。如果你不需要这么细的控制，可以考虑更容易上手的 [Obsidian Publish](https://obsidian.md/publish)。我的 [Minimal 文档网站](https://minimal.guide/publish/download)就是用它发布的。

对当前这个网站，我用 [Obsidian Git](https://obsidian.md/plugins?id=obsidian-git) 插件，将 Obsidian 中的笔记推送到 GitHub 仓库。随后，我的网站托管服务 [Netlify](https://www.netlify.com/) 会使用 [Jekyll](https://jekyllrb.com/) 自动编译笔记。我还会用自己的 [Permalink Opener](https://stephango.com/permalink-opener) 插件，在浏览器里快速打开笔记，对照草稿和线上版本。

网站采用我为它设计的 [Flexoki](https://stephango.com/flexoki) 配色。我的 Jekyll 模板没有公开，但你可以用 Maxime Vaillancourt 的[这个模板](https://github.com/maximevaillancourt/digital-garden-jekyll-template)做出类似效果。除了 Jekyll，还有很多可用于编译网站的工具，例如 [Quartz](https://quartz.jzhao.xyz/)、[Astro](https://astro.build/)、[Eleventy](https://www.11ty.dev/) 和 [Hugo](https://gohugo.io/)。

## 相关阅读

* [文件优先于应用](https://stephango.com/file-over-app)
* [简洁的解释能加快进展](https://stephango.com/concise)
* [常青笔记把想法变成可以操作的对象](https://stephango.com/evergreen-notes)
* [每年问自己的 40 个问题](https://stephango.com/40-questions)
* [每十年问自己的 40 个问题](https://stephango.com/40-questions-decade)
* [我如何管理待办事项](https://stephango.com/todos)
