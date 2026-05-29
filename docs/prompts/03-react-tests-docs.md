# 03 - ReAct 测试与文档验收

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：medium
- 原因：测试与文档对齐为主，需理解 graph 行为但无大规模架构变更。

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

PRD §11–§14 要求 mock LLM 覆盖 ReAct 循环与终止，并同步 README / maps。本任务完成 P0 验收闭环。

## 目标

- 新增 `tests/unit_tests/test_react_graph.py`，覆盖 PRD §11.1 至少前 3 项。
- 更新 `README.md`、`docs/maps/README.md` 与 PRD 验收清单引用。
- 在文档中注明 `run_shell` 本地安全风险（PRD §7.2）。

## 范围

| Area | Change |
|------|--------|
| `tests/unit_tests/test_react_graph.py` | mock `get_chat_model` 的循环/终止用例 |
| `README.md` | `react` 状态、数据流、Graph 注册表 |
| `docs/maps/README.md` | `react.py`、测试、注册信息 |
| `docs/prd/01-react-pattern.md` | 可选：状态改为「已实现」、勾选 §14 验收项 |

## 实施步骤

1. 阅读 PRD §11 测试用例表。
2. 实现测试（风格对齐 `test_starter_graph.py`）：
   - 无 tool call 单轮结束
   - 单次 tool call 后结束
   - 多轮 tool loop（2 次 tool_calls）
3. mock `execute_shell_command` 或 patch tool，避免真实 shell 副作用。
4. 更新 README / maps；补充 ReAct Mermaid（可用 PRD 附录 C）。
5. 全量 `pytest` + `ruff`；更新 progress changelog。

## 验证方案

```bash
uv run pytest tests/unit_tests/test_react_graph.py tests/unit_tests/test_starter_graph.py -q
uv run pytest -q
uv run ruff check .
```

## 非范围

- Supervisor / 其他模式。
- 新增 `read_file` 等 P1 工具。
- Postgres checkpointer。

## 完成标准

- [ ] §11.1 前 3 项测试通过。
- [ ] 全量 `pytest` 与 `ruff` 通过。
- [ ] README / maps 与 `react.py`、`langgraph.json` 一致。
- [ ] `docs/progress.md` 中 01–03 均 `✅`。
- [ ] Git commit 已创建（message 含 `[03]`）。

## 进度更新

`docs/progress.md` **03** -> 完成后改为 `✅`；changelog 记录 ReAct P0 里程碑。
