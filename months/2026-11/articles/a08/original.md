# Claude Code verification 证据环与 iOS 模拟器 · 深度调研

- 主判断：并行 agent 的上限是「谁能交上可核对证据」，不是「谁能多开几个会话」
- 一手：verification 博文、iOS 模拟器文档、skills 验证环文、REVIEW.md 定制页；社区反证：独立验证产品线 + 文内限制
- 源码 lane：闭源降级为文档路径/命令/配置键

# 论证摘要

## 1. 问题怎么换的

10 月审阅文把稀缺资源写成「人的注意力」；11-16 verification 文把可扩并行的工程件写成「verification loops」。两篇同族：产量上去后，瓶颈在证明工作，不在打字速度。数字 ~90%、dozens/hundreds 均为 Anthropic 自述。

## 2. 三类测试各自防什么

- E2E：防「单测与实现共享误解」；需要 hands/eyes（CDP、模拟器、API harness）
- Property：防示例测试的共同盲区；round-trip/不变量/幂等/等价
- Differential：防大迁移静默行为漂移；旧系统当 oracle + 允许差异清单

## 3. 考卷不能自改

REVIEW.md / 门禁规则必须在变更够不着的分支或路径。社区复读同一句：changes can't modify their own checks。本地可对应 deny 编辑测试目录，但那是实践引申，不是博文逐步教程。

## 4. 产品面：模拟器 pane

把「verification = 真跑」落到 iOS：会话旁看模拟器，不抢 macOS 辅助功能那套 CU 权限。门禁硬：本机、非 cloud/SSH、HIPAA 配置与 3P provider 排除、Duo 要 Xcode 27.1+、不能控真机。

## 5. 与 Xcode 插件

CLI 侧一键 `/plugin install xcode@claude-plugins-official`；二手称 link 到本机 `xcrun agent plugin path`。是封装既有 Xcode agent 能力，不宜写成 11 月才首次能 build。

## 6. 未决与降级

见 `02-coverage.md` / `03-contradictions.md`。
