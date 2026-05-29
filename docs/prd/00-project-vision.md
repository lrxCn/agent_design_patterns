# PRD：Agent Design Patterns 项目愿景

> 设计意图与历史决策。运行时契约以 `README.md` 为准。

## 背景

本仓库从 LangGraph 官方 starter 模板起步，并迁移了另一项目的 `settings` 配置层。目标是系统化地实现、对比和文档化常见 Agent 设计模式，而非一次性构建完整生产级 Agent 平台。

## 产品目标

1. 每个设计模式有清晰的 LangGraph 实现、最小可运行示例与测试。
2. 模式之间共享统一配置（`settings`）与 LLM 调用基础设施。
3. 通过 `docs/prompts/` 任务卡支持多窗口 Agent 增量开发。

## 首期模式范围（Planned）

| 模式 | 说明 | 优先级 |
|------|------|--------|
| ReAct | 单 Agent + 工具循环 | P0 |
| Supervisor | 路由到子 Agent | P1 |
| Plan-and-Execute | 规划与执行分离 | P2（后续任务卡） |
| Human-in-the-loop | 中断与人工确认 | P2（后续任务卡） |

## 非目标（当前阶段）

- 完整 RAG 管线（Qdrant ingest/retrieve）——`settings` 中相关字段为预留契约。
- Postgres Checkpointer / LangGraph Store 生产部署。
- Agent Gateway HTTP 服务（`AGENT_HOST`/`AGENT_PORT` 为预留）。

## 关键假设

- LLM 通过 OpenAI 兼容接口（默认 SiliconFlow）调用。
- 本地开发使用 `langgraph dev`；tracing 可选开启 LangSmith。
- 每个模式优先垂直切片交付，避免大规模重构与功能混杂。

## 验收原则

- 每个模式任务完成后：`pytest` 通过、`langgraph dev` 可加载对应 graph。
- README 与 `docs/maps/` 随实现更新，保持与代码一致。
