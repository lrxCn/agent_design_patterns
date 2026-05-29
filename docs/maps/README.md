# 代码导航地图

本目录存放由当前代码结构推导的导航文档，帮助新窗口快速定位模块。

## 当前结构（2026-05-29）

| 路径 | 职责 |
|------|------|
| `src/agent/grpah.starter.py` | Starter graph：单节点 LLM 对话，导出 `graph` |
| `src/agent/react.py` | ReAct graph：`agent` ↔ `tools` 循环，导出 `graph` |
| `src/agent/chat_model.py` | 共享 LLM 入口（`get_chat_model`、`resolve_model_name`） |
| `src/agent/config.py` | 环境配置（`Settings`、`get_settings`），含 `REACT_*` |
| `src/agent/shell_tool.py` | Shell 工具（`run_shell`、`SHELL_TOOLS`）；由 `react` 绑定 |
| `langgraph.json` | Graph 注册表：`starter`、`react` |
| `tests/unit_tests/test_react_graph.py` | ReAct mock LLM / tool 循环测试 |
| `tests/unit_tests/` | 其他单元测试（chat_model、shell_tool、starter graph 等） |
| `tests/integration_tests/` | 集成测试（starter graph 冒烟） |
| `tests/conftest.py` | 公共 fixture（含 `grpah.starter` 模块加载） |
| `docs/progress.md` | 任务进度台账 |

## 数据流（starter）

```
LangGraph Studio / 调用方
    → langgraph.json (starter)
    → grpah.starter.graph
    → get_chat_model() ← config.py / .env
    → LLM 回复写入 state.messages
```

## 数据流（react）

```
LangGraph Studio / 调用方
    → langgraph.json (react)
    → react.graph
    → agent: get_chat_model().bind_tools(SHELL_TOOLS)
        → 有 tool_calls → ToolNode(run_shell)
        → 无 tool_calls → END
    → tools → agent（循环，受 REACT_MAX_ITERATIONS / recursion_limit 约束）
```

## Graph 注册

`langgraph.json` 当前内容：

```json
"starter": "./src/agent/grpah.starter.py:graph",
"react": "./src/agent/react.py:graph"
```

新增 graph 时：在 `src/agent/` 增加模块文件，并在 `graphs` 里追加一行。

## 导入约定

```python
from agent.config import get_settings
from agent.chat_model import get_chat_model
from agent.shell_tool import run_shell, SHELL_TOOLS
```

Starter graph 通过 `tests/conftest.load_starter_graph_module()` 加载（文件名含 `.`，不宜常规 `import`）。`react.py` 可直接 `import agent.react`。

## 文档目录

| 路径 | 状态 |
|------|------|
| `docs/progress.md` | 已存在 |
| `docs/maps/` | 本文件 |
| `docs/prd/01-react-pattern.md` | ReAct 模式 PRD（P0 已实现） |
| `docs/prompts/` | 任务 01–03（ReAct 实现） |

## 扩展占位

后续可按「一个模式一个 `src/agent/<name>.py` 文件」扩展，并在本文件中补充模块说明与 graph 注册关系。
