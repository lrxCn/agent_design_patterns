# PRD：ReAct Agent 设计模式

> 文档版本：2026-05-29  
> 状态：已实现（P0）  
> 关联任务：任务 01–03（`docs/prompts/01-react-config.md` 起）

## 1. 摘要

在本仓库中实现第一个**可运行的 Agent 设计模式**——**ReAct**（Reasoning + Acting）。交付物是一个注册在 `langgraph.json` 的 `react` graph：模型在「推理 → 选工具 → 观察结果 → 再推理」循环中完成任务，最终向用户返回自然语言答案。

本 PRD 面向**学习与演示**，不是企业级 Agent Platform。实现应复用现有 `chat_model.py`、`config.py`、`shell_tool.py`，与 `starter` graph 保持同一模块边界与测试风格。

## 2. 目标与非目标

### 2.1 目标

| # | 目标 | 验收信号 |
|---|------|----------|
| G1 | 用 LangGraph **显式**搭建 ReAct 循环（非黑盒 prebuilt 封装） | 代码中可见 `agent` / `tools` 节点与条件边 |
| G2 | 在 LangGraph Studio / `langgraph dev` 可选 `react` graph | `langgraph.json` 注册 `react` |
| G3 | 至少接入 1 个真实工具：`run_shell` | 模型可发起 tool call 并收到 observation |
| G4 | 单元测试覆盖 tool 循环与终止条件（mock LLM，无真实 API） | `pytest` 通过 |
| G5 | README / maps 与实现对齐 | 文档中的 graph 路径、状态契约一致 |

### 2.2 非目标（本阶段不做）

- PostgreSQL checkpointer、跨 thread 持久化（`DATABASE_URL` 仅预留）
- RAG、长期记忆、意图识别、query rewrite（`config.py` 中相关字段不在本阶段使用）
- HTTP Gateway、SSE 结构化事件流
- 多工具注册框架、远程工具、客户端 interrupt 工具
- Supervisor / Plan-and-Execute 等其他模式（任务 04+）
- 引入 `langchain` 全量包或 `create_agent` 高层 API（保持依赖精简；见 §8）

### 2.3 产品边界

```
本仓库 owns：graph 拓扑、ReAct 状态、工具绑定、循环护栏、测试与文档
业务/调用方 owns：用户消息、thread 配置、具体 shell 命令风险（本地开发环境）
```

## 3. 背景与动机

### 3.1 当前基线

| 模块 | 状态 |
|------|------|
| `grpah.starter.py` | 单节点 LLM，无工具 |
| `chat_model.py` | 共享 `get_chat_model()` |
| `shell_tool.py` | `run_shell` 已实现，**未接入任何 graph** |
| `langgraph.json` | 仅注册 `starter` |

### 3.2 为何选 ReAct 作为第一个模式

ReAct 是 Agent 的**最小闭环**：短视野任务、迭代式工具调用、状态主要由 `messages` 承载。掌握后可自然演进到 Supervisor（路由多 agent）与 Plan-and-Execute（长流程）。

### 3.3 ReAct 语义（本 PRD 采用的定义）

经典论文中的 Thought / Action / Observation，在 LangChain 消息模型里映射为：

| 概念 | LangGraph / LangChain 表示 |
|------|---------------------------|
| Thought | `AIMessage` 中的文本 content（可选；部分模型把推理放在 content） |
| Action | `AIMessage.tool_calls` |
| Observation | `ToolMessage`（含 tool 执行结果） |
| 终止 | 模型返回无 `tool_calls` 的 `AIMessage` |

不要求模型输出显式 `Thought:` 标签；以 **tool call 循环** 为 ReAct 的实现契约。

## 4. 参考架构

### 4.1 Graph 拓扑

```mermaid
flowchart LR
    START([__start__]) --> agent[agent]
    agent -->|有 tool_calls| tools[tools]
    agent -->|无 tool_calls| END([__end__])
    tools --> agent
```

### 4.2 请求路径（单次 invoke）

```text
HumanMessage
  → agent 节点：bind_tools + ainvoke(messages)
      → 若 AIMessage.tool_calls 非空 → tools 节点
      → 若为空 → 结束
  → tools 节点：执行 tool_calls → 追加 ToolMessage
  → 回到 agent 节点（循环）
  → 直至无 tool_calls 或达到 max_iterations
```

### 4.3 与 starter 的关系

- `starter`：教学用最小图（纯对话）
- `react`：在 `messages` 状态上增加工具循环；**不修改** starter 行为

## 5. 状态设计

### 5.1 State schema

```python
class ReactState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
```

**v1 仅使用 `messages`**，与 starter 一致，降低学习成本。不在本阶段引入 `remaining_steps`、`structured_response` 等扩展字段。

### 5.2 输入 / 输出契约

| 方向 | 字段 | 说明 |
|------|------|------|
| 输入 | `messages` | 至少一条 `HumanMessage` |
| 输出 | `messages` | 末尾为最终 `AIMessage`（无 pending tool_calls） |

### 5.3 调用示例（LangGraph Server / SDK）

```python
await graph.ainvoke(
    {"messages": [HumanMessage(content="当前目录有哪些 Python 文件？")]},
    config={"configurable": {"thread_id": "demo-1"}},  # v1 可不持久化，但预留 thread_id
)
```

## 6. 节点规格

### 6.1 `agent` 节点

**职责**：用当前 `messages` 调用绑定了工具的 LLM。

| 项 | 规格 |
|----|------|
| LLM 来源 | `get_chat_model()` |
| 工具绑定 | `llm.bind_tools(REACT_TOOLS)` |
| System prompt | 简短说明：你是助手；需要时用工具；根据 observation 作答；不要编造工具结果 |
| 返回 | `{"messages": [response]}` |

**路由函数** `should_continue`：

```text
若最后一条 AIMessage 含 tool_calls → "tools"
否则 → END
```

### 6.2 `tools` 节点

**职责**：执行模型请求的工具，写回 `ToolMessage`。

| 实现选项 | 建议 |
|----------|------|
| A. `langgraph.prebuilt.ToolNode` | **推荐**：标准、少样板代码 |
| B. 手写 tool 执行循环 | 仅当需要自定义错误格式时 |

工具列表 v1：

```python
REACT_TOOLS = SHELL_TOOLS  # 来自 agent.shell_tool
```

### 6.3 循环护栏

防止无限 tool 循环：

| 机制 | 规格 |
|------|------|
| `REACT_MAX_ITERATIONS` | 新增配置项，默认 `10`（agent→tools 算 1 次迭代） |
| 超限行为 | 追加一条 `AIMessage`，说明已达上限并基于已有 observation 总结；**不**再调用工具 |

实现方式（二选一，任务卡中择一）：

1. **Recursion limit**：`graph.compile(recursion_limit=...)`（LangGraph 内置）
2. **显式计数器**：`ReactState` 增加 `tool_loop_count: int`（更直观，便于测试）

**PRD 推荐**：v1 使用 `recursion_limit`，避免扩展 state；若测试难以断言，再改为显式计数。

## 7. 工具设计

### 7.1 首期工具：`run_shell`

复用 `src/agent/shell_tool.py`：

| 属性 | 值 |
|------|-----|
| 名称 | `run_shell` |
| 输入 | `command: str` |
| 输出 | stdout / stderr / exit_code 文本 |
| 超时 | 30s（模块内默认） |

### 7.2 安全说明（文档级，非代码强制）

- 本仓库面向**本地开发**；`run_shell` 在宿主环境执行命令。
- PRD 要求 README / 任务卡中注明：**勿在生产或不可信环境暴露此 graph**。
- 后续可加 allowlist、沙箱；**不在 v1 范围**。

### 7.3 工具错误处理

| 场景 | 期望 observation |
|------|------------------|
| 命令超时 | `[error] command timed out after ...`（已有） |
| 空命令 | `[error] command is empty`（已有） |
| 未知 tool 名 | ToolNode 标准错误文本 |

模型应能根据错误 observation 重试或向用户解释失败原因。

## 8. 技术选型与依赖

### 8.1 推荐实现路径

**手写 `StateGraph` + `ToolNode`**，原因：

1. 本仓库主题是「设计模式」，显式图比 prebuilt 更可读、可画进 README Mermaid。
2. 当前 `pyproject.toml` 仅有 `langgraph`、`langchain-openai`，无 `langchain` 主包。
3. LangGraph v1 已将 `create_react_agent` 标记为 deprecated，迁移方向是 `langchain.agents.create_agent`；学习仓库暂不引入该迁移链。

### 8.2 文件布局

```text
src/agent/
  react.py          # ReactState、节点、路由、graph 导出
  shell_tool.py     # 已有，被 react 引用
  chat_model.py     # 已有
  config.py         # 新增 REACT_* 配置项
langgraph.json      # 追加 react 注册
tests/unit_tests/
  test_react_graph.py
docs/maps/README.md # 更新 react 模块说明
```

**命名约定**：与 README 一致，使用 `react.py`（非 `graph.react.py`）。

### 8.3 Graph 注册

```json
"react": "./src/agent/react.py:graph"
```

## 9. 配置契约

在 `config.py` / `.env.example` 新增：

| 变量 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `REACT_MAX_ITERATIONS` | int | `10` | tool 循环上限 |
| `REACT_SYSTEM_PROMPT` | str \| None | `None` | 可选覆盖默认 system prompt |
| `REACT_MODEL_NAME` | str \| None | `None` | 可选专用模型；默认 `OPENAI_MODEL_NAME` |

不新增数据库、Qdrant、Gateway 相关必填项。

## 10. 可观测性

| 项 | v1 要求 |
|----|---------|
| LangSmith | 沿用现有 `.env` 中 `LANGCHAIN_*`；`langgraph dev` 自动 trace |
| 结构化日志 | 非必须 |
| 自定义 metrics | 非必须 |

建议在 system prompt 或任务卡中说明：在 Studio 中可展开每次 `tool_call` / `ToolMessage` 观察 ReAct 轨迹。

## 11. 测试策略

### 11.1 单元测试（必须）

| 用例 | 方法 |
|------|------|
| 无 tool call 时单轮结束 | mock LLM 返回纯文本 `AIMessage` |
| 单轮 tool call 后结束 | 第一次返回 `tool_calls`，第二次返回纯文本 |
| 多轮 tool loop | 连续 2 次 tool_calls 后结束 |
| tools 节点执行 | mock `execute_shell_command` 或 patch tool |
| 超限终止 | 若使用 recursion_limit，可用极小 limit + 永远 tool_call 的 fake LLM |

测试风格对齐 `test_starter_graph.py`：`pytest.mark.anyio`、monkeypatch `get_chat_model`。

### 11.2 集成测试（可选）

- 有 API Key 时手工 `langgraph dev` 验证
- 自动化集成测试**不依赖**真实 LLM（与仓库现有策略一致）

### 11.3 静态检查

```bash
uv run pytest
uv run ruff check .
```

## 12. 文档交付

| 文档 | 更新内容 |
|------|----------|
| `README.md` | `react` 行状态改为已实现；补充 ReAct 数据流简述 |
| `docs/maps/README.md` | 增加 `react.py`、测试文件、graph 注册 |
| `docs/progress.md` | 登记任务 01–03 并在完成后勾选 |
| `docs/prompts/01-react-config.md` 等 | 由本 PRD 拆出的可执行任务卡 |

## 13. 分阶段路线图

| 阶段 | 内容 | 产出 |
|------|------|------|
| **P0（本 PRD）** | 最小 ReAct + `run_shell` + 测试 + 注册 | `react` graph 可运行 |
| P1 | 增加安全只读工具（如 `read_file`） | 降低 shell 风险 |
| P2 | Postgres checkpointer | 多轮 thread 持久化 |
| P3 | 与 RAG / 记忆子图组合 | 完整业务 agent |

**本 PRD 只批准 P0。**

## 14. 验收清单

- [x] `src/agent/react.py` 导出 `graph`，拓扑符合 §4.1
- [x] `langgraph.json` 含 `"react"` 条目
- [x] `run_shell` 经 `ToolNode`（或等价实现）可被模型调用
- [x] `get_chat_model()` 为唯一 LLM 构造入口
- [x] 配置项 `REACT_MAX_ITERATIONS` 生效
- [x] 单元测试覆盖 §11.1 至少前 3 项
- [x] `uv run pytest` 与 `uv run ruff check .` 通过
- [x] README / maps 与实现一致
- [x] 未改动 `starter` graph 行为（回归 `test_starter_graph`）

## 15. 风险与缓解

| 风险 | 影响 | 缓解 |
|------|------|------|
| 模型不支持 function calling | react graph 无法 tool call | 文档注明需 OpenAI-compatible tool 能力；测试不依赖真实模型 |
| `run_shell` 安全风险 | 本地命令执行 | 文档警告；P1 引入更安全工具 |
| 提供商 tool call 格式差异 | 解析失败 | 使用 `ChatOpenAI` + 标准 `bind_tools`；问题记入 progress |
| recursion_limit 难以单测 | 测试脆弱 | 可改为 state 计数器 |

## 16. 待确认问题

| # | 问题 | 建议默认 |
|---|------|----------|
| Q1 | 是否允许在 PR 中新增 `langgraph.prebuilt.ToolNode` 依赖（已随 langgraph 提供） | 是 |
| Q2 | system prompt 用中文还是英文 | 中文（与仓库注释风格一致） |
| Q3 | 是否在 react graph 加载时强制检查 `OPENAI_API_KEY` | 否，与 starter 一致，运行时报错即可 |
| Q4 | 任务 03 建议模型 | 需 tool call 稳定的模型；开发默认 `OPENAI_MODEL_NAME` |

---

## 附录 A：默认 System Prompt（草案）

```text
你是一个能使用工具的助手。当用户问题需要查询环境、执行命令或获取外部事实时，请调用可用工具。
根据工具返回的观察结果继续推理；不要编造未执行过的命令输出。
若工具失败，向用户说明原因并给出可行建议。回答使用简体中文。
```

## 附录 B：与 LangGraph 官方演进的关系

- LangGraph v1：`langgraph.prebuilt.create_react_agent` 已 deprecated，推荐 `langchain.agents.create_agent`。
- **本仓库立场**：作为设计模式教材，优先**手写 StateGraph** 展示循环；待 Supervisor 等模式落地后，可另开任务对比 prebuilt / create_agent 写法。

## 附录 C：README 用 Mermaid（实现后粘贴）

```mermaid
flowchart TB
    subgraph react["react graph"]
        A[agent: bind_tools + LLM] -->|tool_calls| T[tools: ToolNode]
        T --> A
        A -->|no tool_calls| F([END])
    end
    U[HumanMessage] --> A
    F --> R[Final AIMessage]
```
