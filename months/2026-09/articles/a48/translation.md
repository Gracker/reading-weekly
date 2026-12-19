# 调试演练：无效指令上的访问冲突（第 3 集）

一位客户报告说，他们的员工会随机遇到“内存写入错误”。

这是他们对[这条错误消息](https://devblogs.microsoft.com/oldnewthing/20151106-00/?p=92012 "Why does the access violation error message put the operation in quotation marks, redux")的解读：

> 位于“XX”的指令引用了位于“YY”的内存。该内存无法被“写入”。

好吧，所以我们遇到的是一个访问冲突。

奇怪的是，这个访问冲突发生在多个不相关的程序里，而不是集中在某一个程序或某一类程序里。所以这里存在某种更广泛的问题，而不只是一个有 bug 的程序。

打开其中一个崩溃转储，会看到：

```
eax=0013d354 ebx=0049a000 ecx=009e9a9f edx=03111160 esi=009e9aa0 edi=009e9aa0
eip=009e9aa7 esp=003cfda4 ebp=003cfdb0 iopl=0         nv up ei pl nz ac pe cy
cs=0023  ss=002b  ds=002b  es=002b  fs=0053  gs=002b             efl=00010217
WerFault!wmainCRTStartup+0x7:
009e9aa7 0000            add     byte ptr [eax],al          ds:002b:0013d354=??
0:000>
```

那条 `add byte ptr [eax], al` 应该立刻告诉你：我们执行的并不是有效代码：[当你尝试执行零字节时，得到的就是这条指令](https://devblogs.microsoft.com/oldnewthing/20150313-00/?p=44473 "Debugging walkthrough: Access violation on nonsense instruction, episode 2")。你可以看到第二列里的那些零。

所有崩溃转储看起来都是这样，只是进程名不同。

我们从函数开头反汇编，看看是怎么走到这里的。

```
0:000> u .-7
WerFault!wmainCRTStartup:
009e9aa0 90              nop
009e9aa1 49              dec     ecx
009e9aa2 ba6011f102      mov     edx,2F11160h
009e9aa7 0000            add     byte ptr [eax],al ← died here
009e9aa9 0000            add     byte ptr [eax],al
009e9aab 41              inc     ecx
009e9aac ffe2            jmp     edx
009e9aae cc              int     3
```

这看起来不像一个函数正常的开头。

我的意思是，一个线索是它以一个单字节 `nop` 开头，而不是[像 x86-32 代码惯常那样使用 `mov edi, edi`](https://devblogs.microsoft.com/oldnewthing/20110921-00/?p=9583 "Why do Windows functions all begin with a pointless MOV EDI, EDI instruction?")。¹

当然，还有指令流中间那四个 `00` 字节。

我觉得有意思的是，如果把那四个 `00` 字节拿掉，那么 `dec ecx` 和 `inc ecx` 就互相抵消了，剩下的部分看起来像一个 detour：把一个绝对地址加载到 `edx`，然后跳过去。

在我看来，这像是一次失败的函数 detour 尝试。下一步是弄清楚它们想干什么。

嗯，看起来它试图 detour 到位于 `0x02f11160` 的函数，那就看看调试器能告诉我们这个地址的什么信息。

```
0:000> !address 0x2f11160

Usage:              <unknown>
Base address:       02f11000
End address:        02f12000
Region Size:        00001000 (4.000 kB)
State:              00001000 MEM_COMMIT
Protect:            00000020 PAGE_EXECUTE_READ
Type:               00020000 MEM_PRIVATE
Allocation Base:    02f10000
Allocation Protect: 00000004 PAGE_READWRITE
```

所以这是一块神秘的 4KB 可执行内存分配。

也许这块内存里有一些有趣的字符串。

```
0:000> !strings 02f11000 02f12000
02f11080 --------
02f11148 ----------------
02f11472 C:\Program Files\Common Files\Contoso\injcore.dll
02f11545 IIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII
```

好吧，那条指向 DLL 的路径基本算是抓了现行。我敢打赌“inj”代表“injection”。但它们想干什么？

我想，“嗯，那四个多余的零字节正好紧跟在它们试图加载的常量后面，所以如果我把 `mov edx` 改成 `mov rdx`，它就会变成 64 位常量的高半部分，然后看起来就又正常了。”

不过，这是一个 32 位进程（从 32 位指令指针可以看出），所以不存在 `mov rdx` 指令。那条指令需要 64 位进程。

但是等等，如果它们搞混了，_以为_它是 64 位进程呢？

让我们把这些字节当作它们被注入到 64 位进程中那样来反汇编。

我的做法是加载一个可以随意折腾的 64 位调试会话，然后把我想要研究的字节补丁进去。为了带点诗意的讽刺，我会把 64 位的 WerFault.exe 当作转储文件加载进调试器。

```
C:\> windbgx -z C:\Windows\System32\WerFault.exe

Executable search path is:
ModLoad: 00000001`40000000 00000001`400a1000   C:\Windows\System32\WerFault.exe
WerFault!wmainCRTStartup:
00000001`40002480 sub     rsp,28h
0:000> eb . 90 49 ba 60 11 f1 02 00 00 00 00 41 ff e2 cc
0:000> u .
WerFault!wmainCRTStartup
00000001`40002480 nop
00000001`40002481 mov     r10,2F11160h
00000001`4000248b jmp     r10
00000001`4000248e int     3
```

好吧，现在合理多了。这是一个 64 位 detour：把绝对跳转目标加载进一个 64 位寄存器（`r10`），然后跳过去。

它们把 64 位代码注入到了一个 32 位进程里！

这也解释了为什么崩溃是偶发的：客户的员工大多数时候运行的是 64 位进程，但偶尔会有东西运行 32 位进程，那些就是会崩溃的进程。

在与客户进一步讨论后，我们了解到 Contoso 是他们使用的一款反恶意软件程序。[我们建议他们暂时禁用它](https://devblogs.microsoft.com/oldnewthing/20241203-00/?p=110601 "Tricks from product support: We're not smart enough to debug the problem, can you help us?")以确认它就是问题来源，但他们不想禁用反恶意软件。

好吧，于是我们建议他们向供应商确认是否有更新可用。他们不愿意在未经内部验证的情况下更换反恶意软件。他们认为这是 Windows 的问题，并要求 Windows 给出解决方案。

我们仍在努力说服客户，需要重新评估他们的反恶意软件。²

¹ 即使这是一个 64 位进程，[Windows 组件也不会以单字节 `nop` 或任何其他单字节指令开始函数](https://devblogs.microsoft.com/oldnewthing/20221109-00/?p=107373 "Why don't Windows functions begin with a pointless MOV EDI,EDI instruction on x86-64?")。如果要用 nop，它会使用双字节 `nop`。

² 这是通过客户联络人与客户沟通的一个缺点：我的同事解释说，通过一位技术不够深入、不熟悉调试的客户联络人来转达这种级别的细节，对我们不利，因为联络人顶不住客户的压力。在这种情况下，我们可能不得不让工程师直接与客户沟通。
