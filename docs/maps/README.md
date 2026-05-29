# 代码导航地图

本目录存放由当前代码结构推导的导航文档，帮助新窗口快速定位模块。

## 当前结构（2026-05-29）

| 路径 | 职责 |
|------|------|
| `src/agent/grpah.starter.py` | Starter graph：单节点 LLM 对话，导出 `graph` |
| `src/agent/chat_model.py` | 共享 LLM 入口（`get_chat_model`、`resolve_model_name`） |
| `src/agent/config.py` | 环境配置（`Settings`、`get_settings`），读取 `.env` |
| `src/agent/shell_tool.py` | Shell 工具（`run_shell`、`execute_shell_command`）；**尚未接入 starter graph** |
| `langgraph.json` | Graph 注册表，当前仅 `starter` |
| `tests/unit_tests/` | 单元测试（chat_model、shell_tool、starter graph 等） |
| `tests/integration_tests/` | 集成测试（starter graph 冒烟） |
| `tests/conftest.py` | 公共 fixture（含 `grpah.starter` 模块加载） |
| `docs/progress.md` | 任务进度台账（当前无登记任务） |

## 数据流（starter）

```
LangGraph Studio / 调用方
    → langgraph.json (starter)
    → grpah.starter.graph
    → get_chat_model() ← config.py / .env
    → LLM 回复写入 state.messages
```

## Graph 注册

`langgraph.json` 当前内容：

```json
"starter": "./src/agent/grpah.starter.py:graph"
```

新增 graph 时：在 `src/agent/` 增加模块文件，并在 `graphs` 里追加一行，例如：

```json
"react": "./src/agent/graph.react.py:graph"
```

## 导入约定

```python
from agent.config import get_settings
from agent.chat_model import get_chat_model
from agent.shell_tool import run_shell, SHELL_TOOLS
```

Starter graph 通过 `tests/conftest.load_starter_graph_module()` 加载（文件名含 `.`，不宜常规 `import`）。

## 文档目录

| 路径 | 状态 |
|------|------|
| `docs/progress.md` | 已存在 |
| `docs/maps/` | 本文件 |
| `docs/prompts/` | 暂无 |
| `docs/prd/` | 暂无 |

## 扩展占位

后续可按「一个模式一个 `src/agent/graph.<name>.py` 文件」扩展，并在本文件中补充模块说明与 graph 注册关系。
