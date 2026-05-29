# 02 - LLM 基础设施与 Settings 集成

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：medium
- 原因：涉及配置契约、LLM 工厂抽象与 graph 接线，需中等推理保证接口设计合理。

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

`settings` 模块已从其他项目迁移并可加载 `.env`，但 `src/agent/graph.py` 仍为模板占位。需要统一 LLM 创建入口，并让 graph 通过 settings 读取模型与 API 配置。

## 目标

- 提供可复用的 LLM 工厂（基于 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`OPENAI_MODEL_NAME`）。
- 将 `src/agent/graph.py` 改为调用真实 LLM（最小单轮回复即可）。
- 补充单元测试（mock LLM，不依赖外网）。

## 范围

| Area | Change |
|------|--------|
| `src/agent/llm/` | 新建 `factory.py`（或等价模块）封装 ChatOpenAI / OpenAI 兼容客户端 |
| `src/agent/graph.py` | 使用 settings + LLM 工厂替换固定字符串响应 |
| `pyproject.toml` | 添加 `langchain-openai`（或项目选用的兼容包） |
| `tests/unit_tests/` | 新增 settings/LLM 相关测试 |
| `README.md` | 更新 Contracts 中 LLM 与配置说明 |
| `docs/maps/README.md` | 补充 `src/agent/llm/` 导航 |

## 实施步骤

1. 阅读 `src/settings/config.py` 与 `.env.example`，确认 LLM 相关字段。
2. 实现 `get_chat_model()`（或类似）工厂，支持按 model name 覆盖默认模型。
3. 修改 `graph.py`：`call_model` 节点调用 LLM，输入 `state.changeme`，输出 LLM 文本到 state。
4. 编写 mock 测试，验证工厂读取 settings 且 graph 节点可调用。
5. 更新 README 与 maps。

## 验证方案

```bash
uv sync
uv run pytest tests/unit_tests -q
uv run ruff check src tests
```

若需手动冒烟（需有效 `.env` 与网络）：

```bash
uv run langgraph dev
```

外网不可用时仅跑 pytest mock 测试即可。

## 非范围

- 工具调用 / ReAct 循环（任务 03）。
- RAG、记忆、Postgres、Qdrant 实现。
- 扩展 `settings` 新增字段（除非发现阻塞性缺失）。

## 完成标准

- [ ] LLM 工厂可从 settings 创建客户端。
- [ ] `graph.py` 通过 LLM 生成回复（非硬编码字符串）。
- [ ] 单元测试通过且不依赖真实 API。
- [ ] README / maps / progress 已更新。
- [ ] Git commit 已创建。

## 进度更新

`docs/progress.md` **02** -> 实施完成后改为 `✅`，并将推荐下一任务改为 03。
