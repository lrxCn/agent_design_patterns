# 04 - Supervisor 多 Agent 编排模式

## 建议执行模型

- 模型：GPT-5 或同等强编码模型
- Reasoning：high
- 原因：多 Agent 路由、子 graph 组合与状态传递，架构影响面较大。

## 新窗口执行规则

1. 先读根目录 `AGENTS.md`（如存在）、`README.md`、`docs/progress.md` 和本任务卡。
2. 核对 `docs/progress.md` 中本任务依赖是否完成；未完成则停止。
3. 对比当前模型和 reasoning 与本节建议；如果不一致或未知，先告诉用户建议配置并等待确认，除非用户明确要求继续。
4. 只实现本任务范围，不顺手做相邻任务。
5. 按本任务测试计划验证。
6. 测试通过后更新 `docs/progress.md`。
7. 自动创建 git commit；不要自动 push，除非用户明确要求。

## 依赖

03

## 背景

Supervisor 模式由中央节点根据用户意图将任务分发给 specialized worker（子 Agent）。本任务在 ReAct 子 Agent 基础上实现最小 Supervisor 编排，作为第二个设计模式示例。

## 目标

- 实现 Supervisor graph：路由到至少 2 个子 worker（如 `general` 与 `math`）。
- 子 worker 可复用任务 03 的 ReAct 结构或更简化的单轮 LLM 节点。
- 注册 `supervisor_agent` graph 入口。

## 范围

| Area | Change |
|------|--------|
| `src/agent/patterns/supervisor/` | Supervisor graph、路由逻辑、worker 定义 |
| `langgraph.json` | 新增 `supervisor_agent` |
| `tests/` | 路由决策与子 graph 调用的 mock 测试 |
| `README.md` | 补充 Supervisor 架构说明 |
| `docs/maps/patterns.md` | 更新模式关系图 |
| `docs/prd/00-project-vision.md` | 可选：记录 Supervisor 设计取舍 |

## 实施步骤

1. 定义 Supervisor state（含 messages 与当前路由目标）。
2. 实现 supervisor 节点：根据用户输入选择 worker（可用结构化输出或 tool-based routing）。
3. 将 worker 实现为子 graph 或条件分支节点。
4. 汇总 worker 输出并结束或返回 supervisor 再决策（最小闭环即可）。
5. 编写 mock 测试验证路由到预期 worker。
6. 更新文档与 progress。

## 验证方案

```bash
uv run pytest tests -q
uv run ruff check src tests
```

Mock 测试用例示例：
- 数学问题路由到 math worker
- 闲聊路由到 general worker

## 非范围

- 动态增删 worker 的运行时配置 UI。
- 并行多 worker 执行（可后续迭代）。
- Plan-and-Execute、HITL 等后续模式。

## 完成标准

- [ ] Supervisor graph 可加载且能路由到不同 worker。
- [ ] 路由逻辑有自动化测试。
- [ ] README、maps、progress、PRD（如有变更）已更新。
- [ ] Git commit 已创建。

## 进度更新

`docs/progress.md` **04** -> 实施完成后改为 `✅`；在 changelog 记录首期模式里程碑，并规划下一批任务卡（Plan-and-Execute 等）。
