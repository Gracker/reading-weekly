# 90%的人不知道：Perfetto的Plugin功能居然这么强‌

Perfetto画面美观及功能的多样性是我们选择它的主要原因，在使用Perfetto分析app的冷启动时候，我们会发现Perfetto上面居然有一个如下的Android App Startups的单独track：

## 背景

Perfetto画面美观及功能的多样性是我们选择它的主要原因，在使用Perfetto分析app的冷启动时候，会发现Perfetto上面居然有一个如下的Android App Startups的单独track：![](articles/a89/images/a89-001.png)也就是Perfetto这个工具居然会自动给我们计算好app的冷启动，而且绘制出一个单独的track，这样的额外功能大家是否有思考过这个冷启动的时间track具体是根据什么来绘制的呢？ 系统代码中埋点也只有几个Trace的begin，end，或者traceCount等接口，根本没有这种冷启动时间的埋点接口。

这就是本文要给大家深入介绍的Perfetto的插件plugin功能。

## UI 插件

UI 插件允许开发者直接向 Perfetto 界面添加新的可视化和 profile 工具。通过利用丰富的扩展点，插件可以将 Perfetto 定制为特定的用例。

本指南提供了关于如何创建和向 Perfetto 贡献 UI 插件的全面说明。

如果这是你第一次向 Perfetto 贡献，请先遵循 Perfetto getting started，然后 UI getting started。

注意:所有插件目前都是树内（in-tree）的，即它们位于开源 Perfetto 代码库中，并与位于 https://ui.perfetto.dev 的 Perfetto 公共构建一起提供。如果你想添加闭源插件，你需要 fork 并托管你自己的 Perfetto 版本。目前，没有办法 sideload 闭源插件。

以 'com.example' 开头的插件 https://github.com/google/perfetto/tree/main/ui/src/plugins提供了本文档中列出的功能的实时示例，因此如果你的特定功能有示例，请一定要查看。

你将在这篇文档中使用的公共插件 API 可以在这里浏览 这里。

## 入门

复制 skeleton 插件：

```bash
cp -r ui/src/plugins/com.example.Skeleton ui/src/plugins/<your-plugin-name>
```

现在编辑 ui/src/plugins//index.ts。在文件中搜索所有 SKELETON:的实例并遵循说明。

**命名注意事项：**

```text
插件应该使用你控制的域名的反向组件作为前缀。例如，如果 example.com 是你的域名，你的插件应该命名为 com.example.Foo。
避免在名称中包含 'plugin' 一词。
pluginId 和目录名称必须匹配。
前缀 dev.perfetto. 保留给核心 Perfetto 团队维护的插件。
```

## 启动开发服务器

ui/run-dev-server

现在导航到 localhost:10000

**启用你的插件**

```text
导航到插件页面： localhost:10000/#!/plugins。
Ctrl-F 搜索你的插件名称并启用它。
启用/禁用插件需要重启 UI，因此刷新页面以启动你的插件。
```

你可以请求你的插件默认启用。按照 默认插件 部分进行操作。

**![](articles/a89/images/a89-002.png)**

**添加样式**

要为你的插件添加自定义样式，在你的插件目录中创建一个 styles.scss 文件，位于 index.ts 文件旁边。

```text
ui/src/plugins/<your-plugin-name>/styles.scss
```

构建系统将自动检测此文件并将其包含在主样式表中。你可以在此文件中使用任何标准 SCSS 语法。

例如，要更改插件中组件的背景颜色：

```scss
.pf-my-plugin-component {
  background-color: blue;
}
```

所有类名都应该以 pf- 为前缀，以避免与其他库冲突。

建议将你的样式限定在你的插件范围内，以避免与其他插件或核心 UI 冲突。一个好的做法是用一个唯一的类名包裹你的插件 UI。

**上传你的插件进行审查**

```text
更新 ui/src/plugins/<your-plugin-name>/OWNERS 以包含你的电子邮件。
按照 Contributing 说明将你的 PR 上传到 GitHub。
上传后，添加 stevegolton@google.com 作为你的 PR 的审查者。
```

## 插件生命周期

onActivate 在应用首次启动时调用一次，传入 App 对象。此对象可用于注册核心扩展，如 pages、commands 和 sidebar links，这些将在 trace 加载之前可用。

当用户加载 trace 时，plugin 类被实例化并调用 onTraceLoad，传入 Trace 对象。此对象可用于注册特定于该 trace 生命周期的扩展，如 tracks、tabs 和 workspaces。

所有可以在 app 对象上注册的扩展也可以在 trace 对象上注册，但这些扩展只持续 trace 的生命周期。例如，在 trace 对象上注册的 command 只在该 trace 加载时可用，切换 traces 时会消失。通常，如果在 onTraceLoad() 钩子中完成此操作，则每次加载新 trace 时都会自动重新注册该扩展。

```text
注意:不要在插件文件的主体中放置任何代码，因为不能保证核心在那时已经设置好。相反，等待核心通过 onActivate 或 onTraceLoad 调用插件。
```

为了演示插件的生命周期，让我们检查一个实现了关键生命周期钩子并记录到终端的极简插件：

```ts
export default class implements PerfettoPlugin {
  static readonly id = 'com.example.MyPlugin';

  static onActivate(app: App): void {
    // 在应用启动时调用一次
    console.log('MyPlugin::onActivate()', app.pluginId);
    // 注意：插件很少需要这个钩子，因为大多数插件对 trace 细节感兴趣。因此，这个函数通常可以省略。
  }

  constructor(trace: Trace) {
    // 每次加载 trace 时调用
    console.log('MyPlugin::constructor()', trace.traceInfo.traceTitle);
  }

  async onTraceLoad(trace: Trace): Promise<void> {
    // 每次加载 trace 时调用
    console.log('MyPlugin::onTraceLoad()', trace.traceInfo.traceTitle);
    // 注意此函数返回一个 promise，因此任何异步调用都应该在此 promise 解决之前完成，因为应用使用此 promise 进行 timing 和插件同步。
  }
}
```

使用 devtools 运行此插件以在控制台中查看日志消息，这会让你感受插件的生命周期。尝试一个接一个地打开几个 traces。

更多性能优化vip干货独享知识讨论，面试题讨论，及面试定制指导上岸fw工程师服务，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。

请联系马哥微信：



[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

[重大消息：Hal+perfetto-systrace+SurfaceFlinger合集新专题发布](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484600&idx=1&sn=93e94d1d122e2064dab0e9c80a538559&scene=21#wechat_redirect)

[重大消息：ShellTransition项目实战专题aosp15版本首发优惠获取](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247488639&idx=1&sn=4087a02af36442176c621451011b67fe&scene=21#wechat_redirect)

[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)

[2026第一课：安卓14-1车机手机三分屏实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493265&idx=1&sn=ab2702442f609b7517443e144f4e9240&scene=21#wechat_redirect)
