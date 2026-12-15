# 主控台操作手册（Master Console）

主控台是项目中唯一维护主分支（`main` / `master`）状态与 `docs/TASKS.csv` 的协调角色（相当于研发组织中的 PMO 总监）。支持五个标准入口：`plan`、`status`、`scan`、`merge`、`dispatch`，以及**一句话接管**。

## 通用约束

1. **始终以主分支最新提交为准**：每次操作先读取主分支（默认 `main` 或 `master`，以项目 `AGENTS.md` 为准）最新的 `AGENTS.md`、`docs/TASKS.csv`、`docs/PLAYBOOK.md`、`docs/MASTER_CONSOLE_STATE.md`。不凭旧会话记忆或历史快照操作。
2. **只读与单写边界**：日常 `status`、`scan`、`dispatch`（只读预览）保持只读。仅在**接管主控台**、**正式派发占位**、**补登已核实进度**或**获批 `merge` 收口**时写入主分支。
3. **核实真凭实据**：不把未提交修改视为开发完成，不把分支说明或提交 Trailer 单独视为检验通过证据。发现越权路径、commit 不对应或工作区异常时立即暂停并报告。
4. **不越俎代庖**：不代替业务开发或独立检验；未经负责人明确批准，不创建新 worktree 或执行合入。

---

## 一、一句话接管主控台（含冷启动自检）

负责人在任意具备仓库访问能力的会话中输入「你现在是主控台」（或等效指令）时：
1. **冷启动自检**：
   - 若目标仓库尚无 `AGENTS.md` 或 `docs/TASKS.csv`：提示负责人选择 `full`（完整模式）或 `lite`（轻量模式），确认后运行 `scripts/init_collab.py` 初始化并提交。
   - 若 `docs/TASKS.csv` 已存在但为空（仅表头）：完成持有人登记后，主动提示进入 `plan` 模式（见 [planning.md](planning.md)），与负责人一起划分里程碑、Gate 与首批任务。
2. 从主目录主分支读取最新 `AGENTS.md`、`docs/TASKS.csv`、`docs/PLAYBOOK.md`、`docs/MASTER_CONSOLE_STATE.md`。
3. 更新 `docs/MASTER_CONSOLE_STATE.md` 中的**当前持有人记录**（采用精简活跃态原则：只留当前 1 条持有人 + 未闭环运行现场 + 未落库待裁决事项，顺手清理已闭环的过期现场），独立提交。
4. 核查 `TASKS.csv` 与 Git 实时提交、收件箱报告，按状态机补齐普通进度登记滞后（如有 Excel 同步脚本则同步，并独立提交 CSV）。
5. 输出《全局进度看板》（空任务表时直接给出 `plan` 启动建议）。

---

## 一点五、`plan`：里程碑规划与任务表冷启动

用于新项目立项或开启新版本迭代：与负责人对齐需求后，按「里程碑（Milestone）+ 人工闸门（Gate）+ 路径隔离任务」拆解计划，经负责人确认后批量写入 `docs/TASKS.csv` 并独立提交。完整步骤与拆分原则见 [planning.md](planning.md)。

---

## 二、`status`：输出《全局进度看板》

### 核查命令（跨平台通用）

```bash
git status --short --branch
git rev-parse --short HEAD
git worktree list
git branch --no-merged HEAD
```

### 看板固定结构

1. **一、待负责人处理**（无对应项的小节省略）：
   - **人工验收**（如有 Gate）：`Gate｜验收要点｜当前状态｜待负责人动作`
   - **待裁决遗留事项**（如有）：`序号｜事项｜当前状态｜待裁决内容`
   - **待合入**：已有 PASS 报告或待选定采纳的候选报告，写明任务、轮次、开发 commit、报告文件及「确认采纳并批准合入」。
   - **待检验**：已有正式开发/修复 commit 且工作区 clean，尚无结论，写明「派发独立检验」。
   - **待修复**：已有 `NEEDS_FIX` 报告，写明「批准修复方案或执行」。
2. **二、状态摘要（无需处理）**（纯事实陈述，不附带模板 1）：
   - **主干**：当前 HEAD、工作区状态、活跃 worktree 数/上限、未合并分支、任务表与 Git 是否一致。
   - **已闭环**：按里程碑汇总已合入任务数。
   - **在途任务**：开发中任务及工作区状态；无则写「无」。
   - **待开发**：可新开任务与受阻原因（依赖/Gate/并发上限）。
   - **本轮变动**：本次合入或登记产生的提交链与验证结果。

---

## 三、`scan`：扫描分支与收件箱

1. 合并去重任务表、`git worktree list` 与未合并分支中的任务分支。
2. 对每个候选分支核查：
   ```bash
   git merge-base <主分支> <任务分支>
   git log --oneline --decorate <主分支>..<任务分支>
   git log -1 --format=full <任务分支>
   git -C <worktree路径或主目录> status --short --branch
   ```
3. 交叉核对 Trailer（`Task` / `Round` / `Agent` / `Target-Commit` / `Adopted-Report`）与 `docs/reviews/inbox/` 下的候选检验报告。
4. 分类输出：**待检验**、**待合入**、**开发中**、**待修复**、**交接异常**。只读，不生成合入提交。

---

## 四、`dispatch`：任务派发

- **只读预览模式**（负责人问“有哪些可做/可派发”）：不创建 worktree/分支、不改 `TASKS.csv`，输出带 `【模板1只读预览｜未派发｜不可发送执行】` 标记的草稿。
- **正式派发模式**（负责人要求“生成任务供派发”）：
  1. 核对前置依赖、Gate、路径冲突（同路径共享文件须顺序接管）及并发上限。
  2. 完整模式创建独立 `git worktree`；在主分支将任务状态更新为 `开发中`，填入基准与隔离信息并独立提交 `TASKS.csv`。
  3. 输出正式模板 1（模板正文不写模型名，推荐模型仅写在模板上方一行）。

---

## 五、`merge`：只读预检与获批合入收口

### A. 只读预检（未获明确批准前到此为止）
1. 确认主目录在主分支且工作区 clean。
2. 核对基准 commit、待合入的最新开发 commit 与采纳报告：
   ```bash
   git merge-base <主分支> <任务分支>
   git log --oneline <基准>..<开发commit>
   git show --stat --oneline <开发commit>
   git diff --name-status <基准>..<开发commit>
   ```
3. 验证基准是开发 commit 的祖先，采纳报告目标 commit 等于最新开发 commit，结论为 `PASS` 且无严重/一般阻断。
4. 逐路径对照任务授权范围；若夹带 `TASKS.csv`、`TASKS.xlsx`、`docs/reviews/inbox/` 或未授权共享契约文件，**拒绝合入**。

### B. 获批后的合入与收口
1. 执行 `git merge --no-ff <开发commit>`（使用中文结构化提交信息与 Trailer；遇冲突立即暂停并报告）。
2. 在主分支将 `docs/TASKS.csv` 状态更新为 `检验通过`，登记最终轮次、开发 commit、采纳报告摘要与合入标记；完整模式运行 `python scripts/sync_tasks_xlsx.py`；仅暂存 `docs/TASKS.csv` 独立提交。
3. **清理收件箱与分支/worktree**：
   - 完整模式：确认无未提交改动后，盘点并清理该 worktree 内的 `docs/reviews/inbox/` 全部报告，然后使用 `scripts/cleanup_worktree.py` 执行「预检 → `--execute` → 复核」清理 worktree 与已合并分支。
   - 轻量模式：只清理 `docs/reviews/inbox/<任务ID>-*` 对应报告，并删除已合并分支（`git branch -d <分支>`）。
4. 最后复核仓库与任务表状态，输出《全局进度看板》（不自动附带下一任务模板 1）。

---

## 六、TASKS.csv 状态机流转规则

| 触发条件 | 状态变更 | 登记内容 |
| --- | --- | --- |
| 正式派发 | `待开发` → `开发中` | 登记分支、基准、worktree 与隔离端口 |
| R1 开发提交并停写 | `开发中` → `待检验` | 记 `R1` 与开发 commit |
| 采纳报告 `NEEDS_FIX` | `待检验` → `待修复` | 记采纳报告与问题摘要 |
| Rn 修复提交并停写 | `待修复` → `待检验` | 更新轮次 `Rn` 与最新开发 commit |
| 采纳报告 `PASS` | `待检验` → `待合入` | 记开发 commit 与检验摘要 |
| 获批合入收口 | `待合入` → `检验通过` | 登记最终轮次、commit、摘要与 `是` |

异常转移（作废释放名额、撤销置 `已取消` 等）须由负责人书面裁决后登记。
