# 调研 · Mika Android Phone Agent

## 执行摘要

- 题目：Mika（wangzan101/Mika）是什么、怎么装、边界在哪
- 一手：GH API stars **8003** / forks **1831**（2026-11-10）；正式版 **v0.1.39**（同日 04:20 UTC）；README + setup-guide + modes + disclaimer
- 判断：手机上跑的 Phone Agent，靠虚拟后台屏点 App；不是电脑 ADB 遥控；模型自备；默认询问模式只在花钱前拦
- 未做：真机 APK / 无线调试 / 端到端任务

## 唯一问题

装在安卓手机上的开源 agent，用后台虚拟屏操作任意 App 时，系统版本、配对、模型与协议边界分别是什么？

## 核对表（仅调研用）

| 项 | 事实 | 来源 |
|----|------|------|
| 仓库 | wangzan101/Mika，Kotlin，Apache-2.0 | GH API |
| 星标瞬时 | 8003★ / 1831 forks / 117 open issues | GH API 2026-11-10 |
| 创建 | 2026-10-29T14:34:07Z | GH API |
| 最新正式版 | v0.1.39，2026-11-10T04:20:43Z | Releases |
| APK | arm64 ≈83.6MB（1188 DL）；universal ≈96.2MB（222 DL） | Releases assets |
| 操作路径 | 后台 Virtual Display + 无线调试 helper | README / setup-guide |
| 系统 | 11+ 可装；12+ 操作 App；14+ 推荐；沙箱 arm64 | features |
| 模型 | 自备 Key 或 ChatGPT/xAI/OpenRouter 登录；需 tool calling | models / README |
| 默认模式 | 询问：仅下单/付款先问；发消息等直接做 | modes |
| 隐私 | 无 Mika 服务器；内容去用户配置的模型商 | disclaimer |
| 协议风险 | 自动化可能违反第三方 ToS，用户自担 | disclaimer |
| 本跑 | 未真机安装 | — |

## 分界一句

电脑侧 Open-AutoGLM 类：agent 在电脑、ADB 驱动手机。Mika：agent 在手机 APK，配对一次无线调试后自己点后台屏。
