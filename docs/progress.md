# Agent Design Patterns Progress

> 执行 `docs/prompts/` 任务卡时维护本文件。

## Overview

| Metric | Value |
|--------|-------|
| Total tasks | 3 |
| Completed | 2 |
| In progress | - |
| Blocked | 0 |

**Recommended next task**: 03 - ReAct 测试与文档验收。

## Assumptions

- 设计依据：[docs/prd/01-react-pattern.md](./prd/01-react-pattern.md)（P0：最小 ReAct + `run_shell`）。
- 基线模块：`chat_model.py`、`config.py`、`shell_tool.py`、`grpah.starter.py` 已实现且行为不变。
- 任务 01→03 为垂直切片；完成后 `react` graph 可在 `langgraph dev` 中选择。

## Task List

Status: `⬜ 待开始` · `🔄 进行中` · `✅ 完成` · `⏸ 阻塞` · `⏭ 跳过`

| ID | Task | Status | Completed At | Notes |
|----|------|--------|--------------|-------|
| 01 | [ReAct 配置契约](./prompts/01-react-config.md) | ✅ 完成 | 2026-05-29 | `REACT_*` 配置项 |
| 02 | [ReAct Graph 实现](./prompts/02-react-graph.md) | ✅ 完成 | 2026-05-29 | `react.py` + langgraph 注册 |
| 03 | [ReAct 测试与文档验收](./prompts/03-react-tests-docs.md) | ⬜ 待开始 | - | 依赖 02 |

## Changelog

| Date | Change |
|------|--------|
| 2026-05-29 | 任务 02 完成：`src/agent/react.py`，`langgraph.json` 注册 `react`。 |
| 2026-05-29 | 任务 01 完成：`REACT_MAX_ITERATIONS`、`REACT_SYSTEM_PROMPT`、`REACT_MODEL_NAME`。 |
| 2026-05-29 | 基于 PRD `01-react-pattern` 创建任务 01–03 与任务卡。 |
