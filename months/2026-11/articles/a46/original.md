# 2026-11-03 调研 · OpenAI Pando

## 发生了什么

2026-11-02 OpenAI 工程博客 *Scaling Git at OpenAI*（Friel / Blau / Nyman）介绍 **Pando**：面向 monorepo 的新 Git **服务端**。工程师和 Codex 仍用 `git push` / `git fetch`，协议与客户端兼容；改的是后端。官方称 2026 年 4 月起服务生产；kick-off 到生产约 10 周；Rust；一名工程师定核心，Codex agent 团队实现。

## 可核对数字（vendor self-report）

| 项 | 值 |
|----|-----|
| median push latency | 约降 80%（nearly 5x） |
| 日吞吐 | nearly 1 PB Git data/day |
| 峰值 | >57 TB packs/hour，>99% 本地 disk cache |
| master commit | Q3 2026 vs Q1 2024 +1,378%；Q4 估计 +2,442% |
| 2025 末旧栈 | 可靠性有时 <90% |
| median pack | <20 KiB；p99（重复侧分支）<3 MiB |

## 机制三句

1. **写**：不再全仓串行 ref 更新；按分支因果一致，同 ref 才冲突。
2. **读**：存不可变 pack，经 packfile-uri 发下载链；Express 区域缓存命中 >99%。
3. **代价**：读多个分支时没有「全仓同一时刻」快照。

## 路线对照（二手表）

Pando / GitHub Spokes 保 Git 客户端；Anthropic Scion 换客户端。Pando 与 Scion 都未对外产品化后端。

## 社区补充

@forzAlex：本队 30 天 2377 commits 到 develop；瓶颈在阅读与语义错误（过 CI 的 migration/死代码/决策回退），不在 Git 冲突。并行规则：worktree + 文件 allowlist + 禁止自审。
