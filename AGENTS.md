# Agent 工作规则

本仓库采用文档驱动的 Agent 开发流程。新窗口执行任务前，必须按下列顺序阅读文档。

## 文档阅读顺序

1. `AGENTS.md`（本文件）：AI 工作规则与提交规范。
2. `README.md`：当前架构、运行时契约与模块边界。
3. `docs/progress.md`：任务状态、依赖与变更记录。
4. `docs/prompts/*.md`：单次可执行的任务卡。
5. `docs/prd/*.md`：设计意图与历史决策（不覆盖 README 中的运行时契约）。
6. `docs/maps/*.md`：由代码推导的导航地图。

## 执行规则

1. 一次只执行一张任务卡；不顺手做相邻任务。
2. 开始前核对 `docs/progress.md` 中的依赖是否已完成。
3. 对比任务卡「建议执行模型」与当前模型/reasoning；不一致时先告知用户并等待确认，除非用户明确要求继续。
4. 实现范围以任务卡「范围」「非范围」为准；契约变更须在 README 或任务卡中显式标注。
5. 测试通过后更新 `docs/progress.md`。
6. 自动创建 git commit；commit message 要短，且必须带任务序号（见「Git 提交规范」）；不自动 push 或开 PR，除非用户明确要求。

## Git 提交规范

- 仅在实现、验证、进度更新均成功后提交。
- 不提交 `.env`、密钥、`.venv/`、缓存或与本任务无关的改动。
- 只 stage 本任务相关文件。
- **commit message 要短**：一行说清改动，不写长段落或多句解释。
- **任务卡提交必须带序号**：格式 `[NN] type: 简述`，`NN` 为 `docs/progress.md` 中的任务 ID（如 `01`、`02`）。
  - 示例：`[02] feat: wire llm factory to graph`
  - 示例：`[03] test: cover react tool loop`
  - 示例：`[01] docs: add planning baseline`
- 非任务卡改动（如单独修 docs/gitignore）可省略序号，但仍保持简短。
- 不执行 `git push --force` 到 main/master。

## 验证约定

- 默认：`uv run pytest`、`uv run ruff check .`
- LangGraph 本地服务：`uv run langgraph dev`（需 `.env` 配置）
- 外部服务（Postgres、Qdrant 等）不可用时，优先跑 mock/单元测试；在任务卡或 progress 中记录跳过原因。

## 配置与安全

- 环境变量契约见 `.env.example` 与 `src/agent/config.py`。
- 禁止将真实 API Key 写入代码或提交到 Git。
- `langgraph.json` 的 `env` 指向项目根 `.env`。
