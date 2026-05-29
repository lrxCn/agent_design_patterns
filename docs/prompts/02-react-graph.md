# 02 - ReAct Graph 实现

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：high
- 原因：需手写 StateGraph 拓扑、ToolNode、条件边与 system prompt 注入，架构影响面较大。

## 新窗口执行规则

1. 先读根目录 `AGENTS.md`（如存在）、`README.md`、`docs/progress.md` 和本任务卡。
2. 核对 `docs/progress.md` 中本任务依赖是否完成；未完成则停止。
3. 对比当前模型和 reasoning 与本节建议；如果不一致或未知，先告诉用户建议配置并等待确认，除非用户明确要求继续。
4. 只实现本任务范围，不顺手做相邻任务。
5. 按本任务测试计划验证。
6. 测试通过后更新 `docs/progress.md`。
7. 自动创建 git commit；不要自动 push，除非用户明确要求。

## 依赖

01

## 背景

在任务 01 配置就绪后，交付 PRD §4–§7 定义的最小 ReAct 循环：`agent` →（条件）→ `tools` → `agent`，工具复用 `shell_tool.SHELL_TOOLS`。

## 目标

- 新建 `src/agent/react.py`，导出 `graph`。
- 在 `langgraph.json` 注册 `"react": "./src/agent/react.py:graph"`。
- 使用 `StateGraph` + `ToolNode` + `tools_condition`（或等价路由），**不**使用 `create_react_agent` 黑盒。
- `compile` 时应用 `REACT_MAX_ITERATIONS`（推荐 `recursion_limit`，见 PRD §6.3）。

## 范围

| Area | Change |
|------|--------|
| `src/agent/react.py` | `ReactState`、`agent` 节点、`tools` 节点、条件边、`graph` |
| `langgraph.json` | 追加 `react` 注册 |
| `src/agent/chat_model.py` | 仅调用 `get_chat_model`；可用 `REACT_MODEL_NAME` fallback |
| `src/agent/shell_tool.py` | 引用 `SHELL_TOOLS`，不修改工具语义 |

## 实施步骤

1. 阅读 [docs/prd/01-react-pattern.md](../prd/01-react-pattern.md) §4–§8。
2. 定义 `ReactState`：`messages: Annotated[list[AnyMessage], add_messages]`。
3. `agent` 节点：`get_chat_model(model=settings.REACT_MODEL_NAME, fallback=...).bind_tools(SHELL_TOOLS)`；注入 system prompt（`REACT_SYSTEM_PROMPT` 或 PRD 附录 A 默认）。
4. `tools` 节点：`ToolNode(SHELL_TOOLS)`。
5. 条件边：`tools_condition` → `tools` / `__end__`；`tools` → `agent`。
6. `graph.compile(recursion_limit=settings.REACT_MAX_ITERATIONS)`（或 PRD 认可的等价护栏）。
7. 注册 `langgraph.json`；`langgraph dev` 可加载（冒烟可选）。

## 验证方案

```bash
uv run python -c "from agent.react import graph; print(graph)"
uv run pytest tests/unit_tests/test_starter_graph.py -q
uv run ruff check src/agent/react.py
```

任务 03 负责完整 mock 测试；本任务至少保证 graph 可 import、starter 回归通过。

## 非范围

- 完整 `test_react_graph.py` 用例（任务 03）。
- README / maps 大段更新（任务 03）。
- 修改 `grpah.starter.py`。
- Postgres checkpointer、RAG、多工具框架。

## 完成标准

- [ ] `src/agent/react.py` 拓扑符合 PRD §4.1。
- [ ] `langgraph.json` 含 `react` 条目。
- [ ] `run_shell` 经 `ToolNode` 可绑定。
- [ ] `REACT_MAX_ITERATIONS` 已接入 compile。
- [ ] `test_starter_graph` 仍通过。
- [ ] `docs/progress.md` 已更新。
- [ ] Git commit 已创建（message 含 `[02]`）。

## 进度更新

`docs/progress.md` **02** -> 完成后改为 `✅`，推荐下一任务 **03**。
