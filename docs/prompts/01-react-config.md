# 01 - ReAct 配置契约

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：low
- 原因：配置字段增补与 `.env.example` 同步，范围窄、机械性强。

## 新窗口执行规则

1. 先读根目录 `AGENTS.md`（如存在）、`README.md`、`docs/progress.md` 和本任务卡。
2. 核对 `docs/progress.md` 中本任务依赖是否完成；未完成则停止。
3. 对比当前模型和 reasoning 与本节建议；如果不一致或未知，先告诉用户建议配置并等待确认，除非用户明确要求继续。
4. 只实现本任务范围，不顺手做相邻任务。
5. 按本任务测试计划验证。
6. 测试通过后更新 `docs/progress.md`。
7. 自动创建 git commit；不要自动 push，除非用户明确要求。

## 依赖

无。

## 背景

[docs/prd/01-react-pattern.md](../prd/01-react-pattern.md) §9 要求为 ReAct graph 增加专用配置项，供后续 `react.py` 读取循环上限、system prompt 与可选模型名。

## 目标

- 在 `config.py` 与 `.env.example` 增加 `REACT_MAX_ITERATIONS`、`REACT_SYSTEM_PROMPT`、`REACT_MODEL_NAME`。
- 保持与现有 Settings 风格一致（含空字符串转 `None` 等约定）。

## 范围

| Area | Change |
|------|--------|
| `src/agent/config.py` | 新增 ReAct 相关字段与默认值 |
| `.env.example` | 同步示例与注释 |
| `tests/unit_tests/` | 可选：补充配置加载断言（若已有 chat_model 测试模式可扩展） |

## 实施步骤

1. 阅读 PRD §9 与附录 A 默认 system prompt 草案。
2. 在 `Settings` 中增加三个字段；`REACT_SYSTEM_PROMPT` / `REACT_MODEL_NAME` 允许为空。
3. 更新 `.env.example`。
4. 确认 `get_settings()` 可加载新字段且不破坏现有测试。

## 验证方案

```bash
uv run pytest tests/unit_tests/test_chat_model.py -q
uv run python -c "from agent.config import get_settings; s=get_settings(); print(s.REACT_MAX_ITERATIONS)"
uv run ruff check src/agent/config.py
```

## 非范围

- 实现 `react.py` graph（任务 02）。
- 修改 `starter` graph 行为。
- 新增数据库 / RAG / Gateway 配置。

## 完成标准

- [ ] 三个 `REACT_*` 配置项可在 `get_settings()` 中读取。
- [ ] `.env.example` 已更新。
- [ ] 现有单元测试通过。
- [ ] `docs/progress.md` 已更新。
- [ ] Git commit 已创建（message 含 `[01]`）。

## 进度更新

`docs/progress.md` **01** -> 完成后改为 `✅`，推荐下一任务 **02**。
