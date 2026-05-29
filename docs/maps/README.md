# 代码导航地图

本目录存放由当前代码结构推导的导航文档，帮助新窗口快速定位模块。

## 当前结构

| 路径 | 职责 |
|------|------|
| `src/agent/grpah.starter.py` | Starter graph 实现，导出 `graph` |
| `src/agent/chat_model.py` | 共享 LLM 工厂（`get_chat_model`） |
| `src/agent/shell_tool.py` | Shell 执行工具（`run_shell`） |
| `src/agent/config.py` | Pydantic Settings，从 `.env` 加载配置 |
| `langgraph.json` | 注册 graph 名称 → 模块路径 |
| `tests/` | 单元与集成测试 |
| `docs/prompts/` | 可执行任务卡 |
| `docs/progress.md` | 任务进度台账 |

## Graph 注册约定

每个 graph 一个模块文件，在 `langgraph.json` 的 `graphs` 里起不同名字：

```json
"starter": "./src/agent/grpah.starter.py:graph"
```

后续新增模式时，例如 `src/agent/react.py`，再加一行：

```json
"react": "./src/agent/react.py:graph"
```

## 待补充

- `src/agent/react.py` — ReAct 模式（任务 03）
- `src/agent/supervisor.py` — Supervisor 模式（任务 04）
- `docs/maps/patterns.md` — 模式间依赖与调用关系图
