---
name: multi-agent-panel
description: Cross-platform multi-AI and multi-agent collaboration protocol with master-console orchestration, milestone planning (plan), isolated task branches/worktrees, zero-commit parallel review inbox, CSV/Excel task state machine, and project bootstrapper. Use for multi-agent orchestration, master-console commands (plan, status, scan, merge, dispatch, takeover), initializing collaboration in a new project, or generating handoff templates.
---

# Multi-Agent Panel

跨平台、多模型（Antigravity / Claude Code / Codex / OpenCode / Trae / Cursor / 网页端 AI）通用工程协作协议与主控台工作流。

## 核心架构（双层结构）

1. **Skill 层（本仓库）**：一次安装，全项目复用；提供完整方法论、主控台流程、模板库与跨平台 Python 工具链。
2. **项目层（目标仓库）**：通过 `scripts/init_collab.py` 生成到目标项目根目录的 `AGENTS.md`、`docs/PLAYBOOK.md`、`docs/TASKS.csv`、`docs/MASTER_CONSOLE_STATE.md` 与 `docs/reviews/inbox/`（忽略不入库）。未安装本 Skill 的平台或网页端 AI 只需读取目标项目文件即可 100% 遵守同一套规则。

## 模式选择

- **完整模式（`full`）**：适合中大型/长周期项目。启用独立 `git worktree` 隔离、CSV+Excel 双视图状态机、5 套标准交接模板、人工 Gate 与三段式安全清理。
- **轻量模式（`lite`）**：适合小型/快节奏项目。启用普通功能分支隔离、精简 `TASKS.csv`、3 套精简交接模板，保留零提交并行评审收件箱与人类批准合入。
- 详见 [references/modes.md](references/modes.md)。

## 7 条协作铁律

1. **任务隔离**：每项开发任务使用独立分支或 worktree，严格限定允许修改的文件路径与端口/数据目录；共享契约文件须专项授权；功能分支严禁修改 `TASKS.csv` / `TASKS.xlsx`。
2. **独立检验（零提交收件箱）**：同一开发提交可并行发给多名核验者；核验者**严禁修改受跟踪文件或执行 git commit**，仅将报告写入 `docs/reviews/inbox/<任务ID>-<轮次>-<执行者简名>-<HHMMSS>.md` 并在回复正文完整输出，文末直接附下一阶段模板。
3. **修复审批与 R3 架构熔断**：`NEEDS_FIX` 先提只读方案（完整模式），负责人批准后再执行 `Rn` 修复。同一任务到 R3 仍未 `PASS` 或连续两轮同类机制反复失效时，触发 R3 熔断，暂停局部修补并由负责人裁决重构或收口。
4. **批准合入**：仅负责人明确批准的任务可合入主分支；主控台核对基准、完整差异、授权路径与采纳报告无误后执行 `--no-ff` 合入，随后清理收件箱、登记任务表并安全清理 worktree。
5. **任务表单写**：`docs/TASKS.csv` 仅由当前主控台在主分支单写维护，每次更新后运行 `scripts/sync_tasks_xlsx.py`（完整模式）并独立提交。
6. **交接必附模板**：模板正文一律不写模型名称（推荐模型仅在模板上方注明）；正常完成开发、修复、方案或检验时，文末必须用 `text` 代码块完整附带下一阶段模板（阻塞停机或触发熔断除外）。
7. **派发即授权与一句话接管**：负责人派发开发或批准修复即授权当轮写入；新会话收到「你现在是主控台」即按标准动作读取主分支现状、更新 `MASTER_CONSOLE_STATE.md` 并输出《全局进度看板》。

## 按需加载指引

- **冷启动初始化与里程碑规划（`plan`）**：目标项目无协作文件或 `TASKS.csv` 为空时，阅读 [references/planning.md](references/planning.md)，按需运行 `python scripts/init_collab.py --target <项目目录> --mode full|lite` 并与负责人共商里程碑、Gate 与任务拆解。
- **主控台日常调度（`status` / `scan` / `merge` / `dispatch` / 一句话接管）**：阅读 [references/master-console.md](references/master-console.md)。
- **交接模板与标准检验报告**：阅读 [references/templates.md](references/templates.md)。
- **独立检验定级校准、R3 熔断与中文 Commit/Trailer 规范**：阅读 [references/review-and-git.md](references/review-and-git.md)。
- **跨平台工具脚本**：
  - `scripts/init_collab.py`：一键在目标项目生成第 2 层协作文件。
  - `scripts/sync_tasks_xlsx.py`：纯 Python 零依赖将 `TASKS.csv` 同步为带配色、筛选的本地 `TASKS.xlsx`。
  - `scripts/cleanup_worktree.py`：跨平台（Windows/macOS/Linux）三段式（预检→执行→复核）worktree 安全清理脚本。
