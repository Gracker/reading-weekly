# 性能优化提效：App冷启动优化测试干货分享（一）

千里马介绍用 logcat、am start -W 与高速摄像测量冷启动，并附批量测试脚本原例；脚本的参数与配置缺陷见篇前编注。

## 使用前须知

本篇保留三种测量方法和脚本原例。脚本存在已定位的行为缺陷：命令行 -n 会在 parse_config 中被 DEFAULT_ITERATIONS 重置，配置文件中的 ITERATIONS 还会再次覆盖它。实际只解析 ITERATIONS、WAIT_TIME；五字段配置中的启动类型及备注被并入显示名称，COLD_WAIT_TIME、FORCE_STOP、CLEAR_DATA、TEST_MODE 没有对应执行分支，每次测量均调用 force-stop。该原例不能按帮助文字视为参数完整可用的测试工具。本书不改作者源码；使用前须修复并在目标设备验证，书内未进行设备实测。

- [原文](original.md)

来源：https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247493306&idx=1&sn=46cab1550029a92ad4df67270aab7a64
