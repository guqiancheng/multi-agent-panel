# 协作模式对照与切换（Full vs Lite）

`multi-agent-panel` 支持两种协作档位。项目初始化时通过 `init_collab.py --mode full|lite` 选定，也可在项目变大时由主控台将 `lite` 平滑升级为 `full`。

## 模式对照表

| 维度 | 完整模式（`full`） | 轻量模式（`lite`） |
| --- | --- | --- |
| **适用场景** | 中大型项目、多模块长期迭代、多 AI 高并发开发 | 小型项目、原型验证、单人主导的 3~8 个任务快速开发 |
| **任务隔离方式** | 独立 `git worktree` + 端口/数据目录隔离 + 路径白名单 | 普通功能分支（`feat/<任务ID>`）+ 路径白名单 |
| **状态机与视图** | `docs/TASKS.csv` + `scripts/sync_tasks_xlsx.py` 本地 Excel 看板 | 仅 `docs/TASKS.csv`（可选不生成 Excel） |
| **交接模板** | 完整 5 套：模板 1（开发）、2（检验）、3A（只读方案）、3B（批准修复）、4（合入） | 精简 3 套：开发/修复、独立检验、批准合入（小修可直接下达修复指令） |
| **独立检验收件箱** | `<worktree>/docs/reviews/inbox/<任务ID>-<轮次>-<执行者>-<HHMMSS>.md` | `<repo>/docs/reviews/inbox/<任务ID>-<轮次>-<执行者>-<HHMMSS>.md`（合入时按 `<任务ID>-*` 前缀精确清理） |
| **R3 架构熔断** | 强制执行（R3 未过或连两轮同类复发即停机盘点） | 强制执行 |
| **人工 Gate** | 支持在 `TASKS.csv` 中设置 `人工闸门` 行 | 可选，一般按里程碑直接人工确认 |
| **清理收口** | `scripts/cleanup_worktree.py` 三段式预检/执行/复核 | `git branch -d <分支>` + 按任务前缀清理收件箱 |

## 从 `lite` 升级到 `full`

当轻量项目任务数增多、需要多窗口同时写代码而不想互相切分支干扰时：
1. 在主分支确认工作区 clean，按需创建独立 worktree 目录。
2. 补齐 `AGENTS.md` 中的 worktree 上限、端口/数据隔离口径与三段式清理规则（可重新运行 `init_collab.py --mode full --upgrade` 或参考 `PLAYBOOK.full.template.md` 手动更新）。
3. `docs/TASKS.csv` 结构完全兼容，无需迁移列格式；开始运行 `sync_tasks_xlsx.py` 即可生成本地 Excel 视图。
