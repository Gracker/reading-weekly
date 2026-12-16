# 偶尔出现的 `ECONNRESET`（上）

2026-05-05

同一台机器上跑着两个服务。其中一个打开一个监听 localhost 的 TCP 套接字，另一个去连它，两边交换数据。*每隔一阵子*，发起连接的那个服务在从套接字读数据时会收到 `ECONNRESET`——可日志里没有别的错误，没有崩溃，什么都没有。这是怎么回事？

（下文接下篇（原文为站内绝对链接，EPUB 中转纯文本）。）

---

目录：

- 在"实验室"里复现
- tcpdump 看到了什么
- `strace ./server` 看到了什么
- `strace ./client --spam` 看到了什么
- 第一个假设
- 真实场景
- 后续工作
- 未完待续……

---

## 在"实验室"里复现

先从"服务器"讲起，也就是打开监听套接字的那个服务。

下面这个程序做的就是这件事：新建一个 TCP 套接字，等待连接，为每个请求 fork 出一个新进程。不过它其实没什么"请求"：连上来之后，服务器直接把 600'000 个 `x` 字节倒给客户端。

600'000 这个数字有点讲究：它得大到足以触发我想演示的行为。比如 600 字节大概就不行。

[server.c](https://movq.de/blog/postings/2026-05-05/1/server.c)

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

int
serve_client(int s)
{
    char *buf;
    size_t buflen = 600000;

    if ((buf = malloc(buflen)) == NULL)
    {
        perror("malloc(buf)");
        return 1;
    }
    memset(buf, 'x', buflen);

    if (send(s, buf, buflen, 0) == -1)
    {
        perror("send");
        return 1;
    }

    if (close(s) == -1)
    {
        perror("close");
        return 1;
    }

    return 0;
}

int
main()
{
    int s, s_connected;
    struct sockaddr_in address = {0};
    int opt = 1;

    signal(SIGCHLD, SIG_IGN);

    if ((s = socket(AF_INET, SOCK_STREAM, 0)) == -1)
    {
        perror("socket");
        return 1;
    }

    if (setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof opt) == -1)
    {
        perror("setsockopt");
        return 1;
    }

    address.sin_family = AF_INET;
    address.sin_addr.s_addr = INADDR_ANY;
    address.sin_port = htons(8125);

    if (bind(s, (struct sockaddr *)&address, sizeof address) == -1)
    {
        perror("bind");
        return 1;
    }

    if (listen(s, 1024) == -1)
    {
        perror("listen");
        return 1;
    }

    for (;;)
    {
        if ((s_connected = accept(s, NULL, NULL)) == -1)
        {
            perror("accept");
            return 1;
        }

        switch (fork())
        {
            case -1:
                perror("fork");
                return 1;
            case 0:
                exit(serve_client(s_connected));
            default:
                close(s_connected);
        }
    }

    return 0;
}
```

再看客户端：它连到 localhost 的 8125 端口，那里有我们的服务器在等它，然后一直调 `recv()` 直到 EOF 或出错。`--spam` 这个开关我们马上会说。

[client.c](https://movq.de/blog/postings/2026-05-05/1/client.c)

```c
#include <arpa/inet.h>
#include <errno.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

int
main(int argc, char **argv)
{
    int s;
    struct sockaddr_in address = {0};
    char *buf, *spam;
    size_t buflen = 4096, spamlen = 100;
    ssize_t recvd, recvd_total = 0;

    if ((buf = malloc(buflen)) == NULL)
    {
        perror("malloc(buf)");
        return 1;
    }

    if ((s = socket(AF_INET, SOCK_STREAM, 0)) == -1)
    {
        perror("socket");
        return 1;
    }

    address.sin_family = AF_INET;
    address.sin_addr.s_addr = inet_addr("127.0.0.1");
    address.sin_port = htons(8125);

    if (connect(s, (struct sockaddr *)&address, sizeof address) == -1)
    {
        perror("connect");
        return 1;
    }

    /* This is where the magic happens. */
    if (argc >= 2 && strcmp(argv[1], "--spam") == 0)
    {
        if ((spam = malloc(spamlen)) == NULL)
        {
            perror("malloc(spam)");
            return 1;
        }
        memset(spam, 'y', spamlen);

        if (send(s, spam, spamlen, 0) == -1)
        {
            perror("send spam");
            return 1;
        }
    }

    while ((recvd = recv(s, buf, buflen, 0)) > 0)
        recvd_total += recvd;

    printf(
        "Read %zd bytes, final return value was %zd, errno was %d\n",
        recvd_total,
        recvd,
        errno
    );
    if (recvd < 0)
        perror(NULL);

    if (close(s) == -1)
    {
        perror("close");
        return 1;
    }

    return 0;
}
```

还有：

[Makefile](https://movq.de/blog/postings/2026-05-05/1/Makefile)

```make
.PHONY: all clean

CFLAGS += -Wall -Wextra -std=c99

all: client server

clean:
	rm -f client server
```

把两个程序跑起来：

```
[terminal1]$ ./server

[terminal2]$ ./client
Read 600000 bytes, final return value was 0, errno was 0
```

平平无奇。

现在加上 `--spam`：

```
$ ./client --spam
Read 600000 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 256000 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 351232 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 351232 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 351232 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 256000 bytes, final return value was -1, errno was 104
Connection reset by peer

$ ./client --spam
Read 600000 bytes, final return value was -1, errno was 104
Connection reset by peer
```

`--spam` 让客户端在开始收数据之前先往服务器发一点数据。看样子正是这一点让连接在某个时刻断掉了：客户端的 `recv()` 返回 `-1`，`errno` 被置为 `104 = Connection reset by peer`。

## tcpdump 看到了什么

先看看"线上"到底是什么。

![dump1.png](articles/a10/images/a10-001.jpg)

好。所以确实*存在*一个 TCP RST。本来也可能是我的程序写错了或者我理解错了。

## `strace ./server` 看到了什么

RST 来自服务器那边，那我们挂上 strace 看看：

```
19:59:03.420432 accept(3, NULL, NULL)   = 4
19:59:05.652715 clone(child_stack=NULL, flags=CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|SIGCHLD, child_tidptr=0x7fe43484fa10) = 239546
[pid 239546] 19:59:05.652831 ...
[pid 239546] 19:59:05.652959 mmap(NULL, 602112, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0 <unfinished ...>
[pid 239546] 19:59:05.652980 <... mmap resumed>) = 0x7fe43456d000
[pid 239546] 19:59:05.653235 sendto(4, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"..., 600000, 0, NULL, 0) = 600000
[pid 239546] 19:59:05.653474 close(4)   = 0
[pid 239546] 19:59:05.653553 exit_group(0) = ?
[pid 239546] 19:59:05.653667 +++ exited with 0 +++
```

没有崩溃。它 fork 之后用 `sendto()` 把数据全部倒给客户端，然后退出。

还要注意 `sendto()` 返回了完整的 `600000`，所以从这个程序的角度看，"数据都发出去了"（当然这里有个脚注，manpage 上讲得很清楚："sendto() 调用成功并不保证消息已送达。返回 -1 只表示本地检测到了错误。"）。

事实上，客户端用不用 `--spam`，这里都没有区别。

## `strace ./client --spam` 看到了什么

```
19:59:05.652518 connect(3, {sa_family=AF_INET, sin_port=htons(8125), sin_addr=inet_addr("127.0.0.1")}, 16) = 0
19:59:05.652649 sendto(3, "\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0"..., 100, 0, NULL, 0) = 100
19:59:05.652805 recvfrom(3, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"..., 4096, 0, NULL, NULL) = 4096
19:59:05.653382 recvfrom(3, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"..., 4096, 0, NULL, NULL) = 4096
...
19:59:05.654440 recvfrom(3, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"..., 4096, 0, NULL, NULL) = 4096
19:59:05.654473 recvfrom(3, "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"..., 4096, 0, NULL, NULL) = 1024
19:59:05.654506 recvfrom(3, 0x55d23c5b5010, 4096, 0, NULL, NULL) = -1 ECONNRESET (Connection reset by peer)
19:59:05.654575 write(1, "Read 128000 bytes, final return "... 60) = 60
19:59:05.654694 write(4, "Connection reset by peer\n", 25) = 25
19:59:05.654725 close(4)                = 0
19:59:05.654750 close(3)                = 0
19:59:05.654783 exit_group(0)           = ?
19:59:05.654864 +++ exited with 0 +++
```

这里也没什么异常。我们一直调 `recvfrom()`，直到某一次返回 `-1` / `ECONNRESET`。

## 第一个假设

我们来测一下 `ECONNRESET` 是*什么时候*发生的。因为往上翻就能看到，有几次调用把 600'000 字节全读完了，有几次返回的是别的值。所以这里大概有个时序问题。

那就做那件事后看来最显然的事：把服务器里的 `close()` 推迟。因为如果有哪个合法操作会产生 RST，大概就是它。

在 `serve_client()` 里，在调用 `close()` 之前加一个 `sleep(1)`：

```
sleep(1);
if (close(s) == -1)
{
    perror("close");
    return 1;
}
```

这样一来，就能清楚地看到一秒钟的延迟了。用 tcpdump 看最清楚：

![dump2.png](articles/a10/images/a10-002.jpg)

所以，还没往下深挖，先给个推测：

- 服务器在它的套接字上看到了进来的数据，但没有去读。
- 我们在服务器里调 `close()` 时，套接字是"脏"的（因为有未读数据），于是发出一个 RST，用来（希望能）告诉客户端还有数据没被读走。

我目前觉得这是说得通的，虽然还没找到确切来源来证实这个行为。

（一开始有个假设是某个缓冲区满了，所以 `spamlen` 设成 100，最早是 100'000——但这无关紧要，一个字节就够。）

## 真实场景

[gunicorn](https://gunicorn.org/) 跑着一个 [flask](https://flask.palletsprojects.com/en/stable/) 应用，前面是 [nginx](https://nginx.org/en/) 做反向代理。*有时候* nginx 会从 gunicorn 那里收到这种 `ECONNRESET`。中间还牵扯到云主机、防火墙、一大堆路由器和并发请求之类的东西，再加上 ioctl 和非阻塞套接字把事搅乱了，所以把这堆东西缩减成最小复现花了不少时间。

本质上，nginx 做的是把 HTTP 请求转给 gunicorn，但它是用两次系统调用完成的：

```
09:11:31.254489 writev(29, [{iov_base="POST /reveal/d48z/iha4A9MOMuLW40"... iov_len=392}], 1) = 392
09:11:31.255435 writev(29, [{iov_base="compat=lynx+needs+this", iov_len=22}], 1) = 22
```

392 字节的 HTTP 头，22 字节的 HTTP 体，一共 414 字节。

然后 gunicorn 从套接字读这些数据：

```
09:11:31.593968 recvfrom(6, "POST /reveal/gEJh/bIoAUdWrSV47mI"... 8192, 0, NULL, NULL) = 414
```

*然而*，时不时地，它只拿到*第一次* `writev()` 调用写的那部分数据：

```
09:11:31.251229 recvfrom(6, "POST /reveal/d48z/iha4A9MOMuLW40"... 8192, 0, NULL, NULL) = 392
```

gunicorn（和/或跑在它里面的应用）拿到头就满足了，并不关心 body。我猜这一层软件是"懒"的：应用里没人访问 body 时，它连 `recv()` 都懒得调。

问题在于，gunicorn 是这样结束这些事务的：

```
09:11:31.583979 sendto(6, "HTTP/1.1 200 OK\r\nServer: gunicor"... 212, 0, NULL, 0) = 212
09:11:31.584225 sendto(6, "\312\205]"..., 614400, 0, NULL, 0) = 614400
09:11:31.590869 close(6)                = 0
```

把数据发出去，然后关掉套接字。*如果此时还有数据等待被读，我理解这就会触发 RST*。

绕过办法是让 Python 应用对 HTTP body 做一点无意义的操作，确保它被完整地从套接字读走。*到目前为止*，没再见过 `ECONNRESET`。（不过取决于你的应用，这会带来 DoS 的可能：如果别人往你的服务器 POST 10 GB 数据而你只有 1 GB 内存，那可能就麻烦了。nginx 的 `client_max_body_size` 大概能防住。）

## 后续工作

- 验证 `close()` 调用确实是 TCP RST 的原因，并找到一个可靠的出处。

  - 可能出自 [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122#page-88)：

    > 主机可以实现"半双工"的 TCP 关闭序列，使得已调用 CLOSE 的应用无法继续从该连接读取数据。如果这样的主机在 TCP 中仍有已接收但未读的数据时发出 CLOSE 调用，或者在 CLOSE 被调用之后又收到新数据，其 TCP 应当发送一个 RST 以表示数据丢失。

- 查清 Python 这边该"怪"谁：gunicorn、flask，还是实际那个 flask 应用。报给上游。

  - 可能是 gunicorn，那边[已经有人报过](https://github.com/benoitc/gunicorn/pull/3546)。

## 未完待续……

接下篇（原文为站内绝对链接，EPUB 中转纯文本）。
