# 调研 · AI Studio Android 全栈 Firestore 与上架边界

## 执行摘要

- 主结论：AI Studio Android 11-17 起可自动开 Firestore/Auth/AI Logic+App Check；安装分模拟器、USB WebUSB、Play internal testing（docs：$25、≤100 人）
- 矛盾：官博 personal library / 标准账号 vs docs 开发者账号+内测轨

## 核对表（研究用）

| 主张 | 级别 | 来源 |
|------|------|------|
| 11-17 官博上线全栈 Android | 事实 | developers.googleblog |
| Carbon/Hydrogen 驱动 Build | 厂商叙述 | 官博 |
| Firestore + Auth + AI Logic/App Check | 事实 | 官博 + firebase blog + docs |
| 模拟器无 Play services / Sign-In 需真机 | 事实 | docs limitations |
| Play 发布 = internal testing + $25 | 事实 | docs |
| personal library 免开发者账号 | 冲突 | 官博 vs docs → 以 docs 为对外钉法，UI 待实测 |
| select markets / 先 US | 报道 | 二次源，官博未钉 |

## 未决

- Console 里 personal library 与 internal track 是否同一入口
- 自动 firestore.rules 默认规则全文
- 本机 Build 全流程未跑
