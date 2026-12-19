Raymond Chen 讲 XAML 绑定值类型的一个坑：把数据模型从 runtimeclass 改成 struct 后，FlipView 绑定到的是副本，辅助技术导航因此失败。
