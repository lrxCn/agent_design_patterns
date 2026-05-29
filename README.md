# Agent Design Patterns

基于 [LangGraph](https://github.com/langchain-ai/langgraph) 的 Agent 设计模式学习与实现仓库。每个模式以可运行的 graph、测试和文档交付，支持通过 `docs/prompts/` 任务卡由 Agent 窗口增量开发。

## Current Status

| Item | Status |
|------|--------|
| Starter graph | ✅ 已实现（`grpah.starter.py`） |
| 共享基础设施 | ✅ `config.py`、`chat_model.py`、`shell_tool.py` |
| ReAct 模式 | ✅ 已实现（`react.py`，见 [PRD](./docs/prd/01-react-pattern.md)） |
| Progress | [docs/progress.md](docs/progress.md) |

## Documentation Order

1. [AGENTS.md](AGENTS.md) — AI 工作规则与提交规范
2. README.md（本文件）— 架构与运行时契约
3. [docs/progress.md](docs/progress.md) — 任务状态与 changelog
4. [docs/prompts/](docs/prompts/) — 可执行任务卡
5. [docs/prd/](docs/prd/) — 设计意图（如 [ReAct PRD](./docs/prd/01-react-pattern.md)）
6. [docs/maps/](docs/maps/) — 代码导航地图

## Architecture

```
用户 / LangGraph Studio
        │
        ▼
  langgraph.json  ──►  graph 注册（starter, react）
        │
        ▼
  src/agent/
    ├── grpah.starter.py  # starter：单节点 LLM 对话
    ├── react.py          # ReAct：agent ↔ tools 循环
    ├── chat_model.py     # 共享 LLM 工厂
    ├── config.py         # Settings ← .env
    └── shell_tool.py     # run_shell（由 react 绑定）
```

### ReAct 拓扑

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

### ReAct 数据流

1. 用户 `HumanMessage` 进入 `agent` 节点；注入 system prompt 后调用 `bind_tools` 的 LLM。
2. 若 `AIMessage` 含 `tool_calls` → `ToolNode` 执行 `run_shell` → 追加 `ToolMessage`。
3. 回到 `agent` 继续推理，直至无 `tool_calls` 或达到 `REACT_MAX_ITERATIONS`（`recursion_limit`）。

详见 [docs/prd/01-react-pattern.md](docs/prd/01-react-pattern.md)。

### Starter 数据流

1. LangGraph Server 加载 `langgraph.json` 中注册的 graph。
2. Graph 节点通过 `get_chat_model()` / `get_settings()` 读取配置。
3. 每个模式一个 `src/agent/<name>.py` 模块，在 `langgraph.json` 注册不同名称。

## Contracts

### 配置

- 环境变量契约：`.env.example` + `src/agent/config.py`
- 加载方式：`get_settings()`（测试可用 `set_settings_override`）
- ReAct：`REACT_MAX_ITERATIONS`、`REACT_SYSTEM_PROMPT`、`REACT_MODEL_NAME`

### Graph 注册

| Graph ID | 模块 | 状态 |
|----------|------|------|
| `starter` | `src/agent/grpah.starter.py:graph` | 已实现 |
| `react` | `src/agent/react.py:graph` | 已实现 |

### LLM

- 公共入口：`from agent.chat_model import get_chat_model`
- OpenAI 兼容：`OPENAI_API_KEY`、`OPENAI_BASE_URL`、`OPENAI_MODEL_NAME`

### 工具

- `from agent.shell_tool import run_shell, SHELL_TOOLS`
- ReAct v1 仅绑定 `run_shell`
- **安全**：`run_shell` 在宿主环境执行 shell 命令，仅用于本地开发；**勿在生产或不可信环境暴露 `react` graph**（见 PRD §7.2）

## Development Workflow

### 环境准备

```bash
uv sync
cp .env.example .env   # 填入 API Key
```

### 本地开发

```bash
uv run langgraph dev
```

在 Studio 中选择 `starter` 或 `react` graph。

### 测试与检查

```bash
uv run pytest
uv run ruff check .
```

### 执行任务卡

1. 打开 [docs/progress.md](docs/progress.md) 确认推荐下一任务。
2. 阅读对应 [docs/prompts/](docs/prompts/) 任务卡与相关 PRD。
3. 实现 → 测试 → 更新 progress → git commit。
