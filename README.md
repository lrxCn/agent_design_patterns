# Agent Design Patterns

基于 [LangGraph](https://github.com/langchain-ai/langgraph) 的 Agent 设计模式学习与实现仓库。每个模式以可运行的 graph、测试和文档交付，支持通过 `docs/prompts/` 任务卡由 Agent 窗口增量开发。

## Current Status

| Item | Status |
|------|--------|
| 规划基线 | ✅ 任务 01 完成 |
| LLM 基础设施 | ✅ `chat_model.py` 已实现 |
| Starter graph | ✅ 已实现 |
| ReAct 模式 | ⬜ 任务 03 待开始 |
| Supervisor 模式 | ⬜ 任务 04 待开始 |
| Progress | [docs/progress.md](docs/progress.md) |

## Documentation Order

1. [AGENTS.md](AGENTS.md) — AI 工作规则与提交规范
2. README.md（本文件）— 架构与运行时契约
3. [docs/progress.md](docs/progress.md) — 任务状态与 changelog
4. [docs/prompts/](docs/prompts/) — 可执行任务卡
5. [docs/prd/](docs/prd/) — 设计意图与假设
6. [docs/maps/](docs/maps/) — 代码导航地图

## Architecture

```
用户 / LangGraph Studio
        │
        ▼
  langgraph.json  ──►  graph 注册（starter, react*, supervisor*）
        │
        ▼
  src/agent/
    ├── grpah.starter.py  # starter graph
    ├── chat_model.py     # 共享 LLM 工厂
    ├── config.py         # Pydantic Settings ← .env
    └── react.py …        # 后续模式（planned）
```

`*` 表示计划中、尚未实现的 graph。

### 数据流

1. LangGraph Server 加载 `langgraph.json` 中注册的 graph。
2. Graph 节点通过 `get_chat_model()` / `get_settings()` 读取模型与 API 配置。
3. 每个 graph 一个模块文件，在 `langgraph.json` 里注册不同名称。

## Contracts

### 配置

- 环境变量契约：`.env.example` + `src/agent/config.py`
- 加载方式：`get_settings()`（带 LRU 缓存，测试可用 `set_settings_override`）
- LangGraph Server 通过 `langgraph.json` 的 `"env": ".env"` 注入环境变量

### Graph 注册

| Graph ID | 模块 | 状态 |
|----------|------|------|
| `starter` | `src/agent/grpah.starter.py:graph` | 已实现 |
| `react` | `src/agent/react.py:graph` | Planned（任务 03） |
| `supervisor` | `src/agent/supervisor.py:graph` | Planned（任务 04） |

### LLM

- 公共入口：`from agent.chat_model import get_chat_model`
- OpenAI 兼容接口：`OPENAI_API_KEY`、`OPENAI_BASE_URL`、`OPENAI_MODEL_NAME`
- 默认 provider：SiliconFlow（可在 `.env` 修改）

### 预留契约（未实现）

`settings` 中含 RAG、Qdrant、Postgres、记忆、Gateway 等字段，供后续扩展使用。详见 [docs/prd/00-project-vision.md](docs/prd/00-project-vision.md)。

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

### 测试与检查

```bash
uv run pytest
uv run ruff check .
```

### 执行任务卡

1. 打开 [docs/progress.md](docs/progress.md) 确认推荐下一任务与依赖。
2. 阅读对应 [docs/prompts/](docs/prompts/) 任务卡。
3. 实现 → 测试 → 更新 progress → git commit。

新窗口可直接粘贴：

```text
请执行 docs/prompts/03-react-agent-pattern.md。先读取 AGENTS.md、README.md、docs/progress.md 和该任务卡，检查建议模型/reasoning 与依赖，确认后按任务卡实现、测试、更新 progress，并自动 git commit。
```
