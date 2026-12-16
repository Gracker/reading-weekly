复现本机两个服务间偶发的 ECONNRESET，用 tcpdump 和 strace 定位到 close() 触发 RST，并对照 gunicorn 与 nginx 的真实场景。
