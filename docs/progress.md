# Agent Design Patterns Progress

> 执行 `docs/prompts/` 任务卡时维护本文件。

## Overview

| Metric | Value |
|--------|-------|
| Total tasks | 4 |
| Completed | 1 |
| In progress | - |
| Blocked | 0 |

**Recommended next task**: 02 - LLM 基础设施与 Settings 集成。

## Assumptions

- 本仓库目标：用 LangGraph 逐步实现并文档化常见 Agent 设计模式（ReAct、Supervisor 等）。
- 当前基线：LangGraph 官方模板 + 从其他项目迁移的 `settings` 模块（含未来 RAG/记忆等配置项，尚未全部落地）。
- 各模式以独立 graph 或子模块交付，每步完成后仓库保持可运行。

## Task List

Status: `⬜ 待开始` · `🔄 进行中` · `✅ 完成` · `⏸ 阻塞` · `⏭ 跳过`

| ID | Task | Status | Completed At | Notes |
|----|------|--------|--------------|-------|
| 01 | [文档治理与规划基线](./prompts/01-planning-baseline.md) | ✅ 完成 | 2026-05-29 | 无依赖 |
| 02 | [LLM 基础设施与 Settings 集成](./prompts/02-llm-settings-foundation.md) | ⬜ 待开始 | - | 依赖 01 |
| 03 | [ReAct 工具调用 Agent 模式](./prompts/03-react-agent-pattern.md) | ⬜ 待开始 | - | 依赖 02 |
| 04 | [Supervisor 多 Agent 编排模式](./prompts/04-supervisor-pattern.md) | ⬜ 待开始 | - | 依赖 03 |

## Changelog

| Date | Change |
|------|--------|
| 2026-05-29 | 创建 AGENTS.md、README 架构说明、progress 与 4 张初始任务卡。 |
| 2026-05-29 | 任务 01（文档治理与规划基线）标记完成。 |
