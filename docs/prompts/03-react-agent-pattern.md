# 03 - ReAct 工具调用 Agent 模式

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：high
- 原因：需设计工具循环、状态结构与 LangGraph 节点边，属于架构型功能切片。

## 新窗口执行规则

1. 先读根目录 `AGENTS.md`（如存在）、`README.md`、`docs/progress.md` 和本任务卡。
2. 核对 `docs/progress.md` 中本任务依赖是否完成；未完成则停止。
3. 对比当前模型和 reasoning 与本节建议；如果不一致或未知，先告诉用户建议配置并等待确认，除非用户明确要求继续。
4. 只实现本任务范围，不顺手做相邻任务。
5. 按本任务测试计划验证。
6. 测试通过后更新 `docs/progress.md`。
7. 自动创建 git commit；不要自动 push，除非用户明确要求。

## 依赖

02

## 背景

ReAct（Reasoning + Acting）是最基础的 Agent 模式：模型在思考与工具调用之间循环，直到得出最终答案。本任务在任务 02 的 LLM 基础设施上交付第一个完整设计模式。

## 目标

- 实现 ReAct 模式 graph：至少 1 个示例工具（如 `get_current_time` 或 `calculator`）。
- 支持多轮 tool call 循环与终止条件。
- 在 `langgraph.json` 注册独立 graph 入口（如 `react_agent`）。

## 范围

| Area | Change |
|------|--------|
| `src/agent/patterns/react/` | ReAct graph、state、tools |
| `langgraph.json` | 新增 `react_agent` graph 映射 |
| `tests/` | 工具节点与路由逻辑的单元/集成测试 |
| `README.md` | Architecture 中增加 ReAct 模式说明 |
| `docs/maps/patterns.md` | 新建，描述模式入口与数据流 |

## 实施步骤

1. 定义 ReAct `State`（messages 或等价结构）。
2. 实现 `agent` 节点（绑定 tools 的 LLM）与 `tools` 节点。
3. 添加条件边：有 tool_calls 则执行工具，否则结束。
4. 提供至少一个纯函数工具，便于离线测试。
5. 注册 graph 并补充测试与文档。

## 验证方案

```bash
uv run pytest tests -q
uv run ruff check src tests
```

Mock 测试必须覆盖：无工具调用直接结束、有工具调用执行后回到 agent。

可选冒烟：

```bash
uv run langgraph dev
# 在 Studio 中选择 react_agent graph 测试
```

## 非范围

- Supervisor 多 Agent 路由（任务 04）。
- 真实外部 API 工具（天气、搜索等）；仅用本地可测工具。
- 持久化 checkpointer / 长期记忆。

## 完成标准

- [ ] ReAct graph 可编译并在 `langgraph dev` 中加载。
- [ ] 示例工具调用路径有自动化测试覆盖。
- [ ] README 与 `docs/maps/patterns.md` 已更新。
- [ ] `docs/progress.md` 已更新。
- [ ] Git commit 已创建。

## 进度更新

`docs/progress.md` **03** -> 实施完成后改为 `✅`，并将推荐下一任务改为 04。
