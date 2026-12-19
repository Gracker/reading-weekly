# 在 XAML 里绑定值类型的陷阱

一位同事在用 XAML 程序时遇到了麻烦。他们用 `FlipView` 控件绑定一个集合，但当用户尝试用辅助技术工具操作 `FlipView` 导航时，有些情况下导航会失败。

过了一段时间，他们带回了谜底。

团队注意到他们的数据模型只包含字符串和其他值类型，于是决定把数据模型声明为 `struct`，而不是完整的 `runtimeclass`，这样可以省掉大量样板代码。

如果定义成 `runtimeclass`：

```
// MyComponent.idl
runtimeclass MyPageContent
{
    String Title { get; };
    String Description { get; };
    String LinkUri { get; };
    Boolean IsNew{ get; };
}

// MyPageContent.h

namespace winrt::MyComponent
{
    struct MyPageContent : implements<MyPageContent>
    {
        MyPageContent(hstring const& title,
                    hstring const& description,
                    hstring const& link,
                    bool isNew) :
            m_title(title),
            m_description(description),
            m_link(link),
            m_isNew(isNew) {}

        hstring Title() const { return m_title; }
        hstring Description() const { return m_description; }
        hstring Link() const { return m_link; }
        bool IsNew() const { return m_isNew; }

    private:
        hstring m_title;
        hstring m_description;
        Windows::Foundation::Uri m_link;
        bool m_isNew;
    };
}

// Consumer.cpp

m_pages.Append(winrt::make<MyPageContent>(
                    title, description, link, isNew));
```

但如果定义成 `struct`，这些代码大部分就不需要了：

```
// MyComponent.idl
struct MyPageContent
{
    String Title;
    String Description;
    String Link;
    Boolean IsNew;
}

// ~~MyPageContent.h~~ 不需要

// Consumer.cpp

m_pages.Append(MyPageContent(title, description, link, isNew));
```

味道好，还管饱（Tastes great, less filling）。

值类型之所以是值类型，在于它们是按值复制，而不是按引用复制。这意味着当 XAML 在 `m_pages` 上调用 `GetAt(n)` 取第 *n* 项时，拿到的是 `MyPageContent` 的一份*副本*，然后绑定到这份副本上。

问题的根源就在这儿。

当代码要在辅助技术工具的请求下导航到某一项时，它把要导航到的 `MyPageContent` 传过去，但那又只是另一份副本，因为值类型总是按值传递。XAML 会说“我这里没有这个人”，然后导航失败。（XAML 并不知道自己有一个*看起来跟那个一模一样*的家伙。不过这也无所谓，因为它确实不是同一个人。）

当初那个聪明的捷径，反倒成了问题所在。

当然，实现一个 C++/WinRT 运行时类确实要写不少代码，但有一些辅助手段可以减少敲键盘的工作量。在 Windows 实现库（wil）里，`cppwinrt_authoring.h` 头文件包含若干类，可以简化事件和属性的实现。它利用了 CRTP，思路和我之前[在这里讨论过](https://devblogs.microsoft.com/oldnewthing/20230317-00/?p=107946)的一样。

```
// MyPageContent.h

namespace winrt::MyComponent
{
    struct MyPageContent : implements<MyPageContent>
    {
        MyPageContent(hstring const& title,
                    hstring const& description,
                    hstring const& link,
                    bool isNew) :
            Title(title),
            Description(description),
            Link(link),
            IsNew(isNew) {}

        wil::single_threaded_property<hstring> Title;
        wil::single_threaded_property<hstring> Description;
        wil::single_threaded_property<hstring> Link;
        wil::single_threaded_property<bool> IsNew;
    };
}
```

这里可以用 `single_threaded_property`，因为属性只在构造时写入，并发读取不会引发问题。
