# 01 - 文档治理与规划基线

## 建议执行模型

- 模型：GPT-5 或同等文档能力模型
- Reasoning：low
- 原因：以文档与目录结构为主，逻辑简单，无需高 reasoning。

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

仓库从 LangGraph 模板起步，需要建立 requirement-planner 约定的文档治理与任务拆分体系，供后续 Agent 窗口增量开发。

## 目标

- 建立 `AGENTS.md`、`docs/progress.md`、`docs/prompts/`、`docs/prd/`、`docs/maps/` 规划骨架。
- 更新 `README.md` 记录目标架构与文档阅读顺序。

## 范围

| Area | Change |
|------|--------|
| `AGENTS.md` | AI 工作规则、文档顺序、提交规范 |
| `README.md` | 项目目的、架构、契约、开发流程 |
| `docs/progress.md` | 任务台账与 changelog |
| `docs/prompts/` | 初始任务卡 01–04 |
| `docs/prd/00-project-vision.md` | 项目愿景与假设 |
| `docs/maps/README.md` | 代码导航占位 |

## 实施步骤

1. 按 requirement-planner skill 创建上述文件与目录。
2. 在 `docs/progress.md` 登记任务 01–04 及依赖关系。
3. 确保 README 中的架构描述与 PRD 假设一致，且不将未实现能力标为已实现。

## 验证方案

```bash
test -f AGENTS.md
test -f docs/progress.md
test -f docs/prompts/01-planning-baseline.md
test -f docs/prd/00-project-vision.md
```

## 非范围

- 业务代码实现（LLM、graph 模式等）。
- 修改 `.env` 或 `settings` 字段定义。

## 完成标准

- [x] 规划目录与治理文件齐全。
- [x] `docs/progress.md` 含任务列表与推荐下一任务。
- [x] README 已更新架构与文档顺序。
- [ ] Git commit 已创建（由执行者完成）。

## 进度更新

`docs/progress.md` **01** -> 实施完成后改为 `✅`。
