# {{PROJECT_NAME}} 多模型协作操作手册（轻量模式）

主分支：`{{MAIN_BRANCH}}`。唯一规则源见 [AGENTS.md](../AGENTS.md)，任务状态见 [TASKS.csv](TASKS.csv)，主控台现场见 [MASTER_CONSOLE_STATE.md](MASTER_CONSOLE_STATE.md)。

## 一、三套精简交接模板

### 轻量模板 1：开发 / 修复

```text
会话标题：<任务ID>｜<中文描述，≤25字>｜<轮次>·<开发或修复>
负责人派发 <任务ID> <轮次>。<仓库路径>｜分支 <分支>｜基准 <基准commit>｜前轮报告 <报告路径或无>。
先读 {{MAIN_BRANCH}} 最新 AGENTS.md 与 docs/TASKS.csv 确认授权范围：<允许修改的路径>。
实现并运行相关轻量验证后独立提交（禁止修改 TASKS.csv 或提交 docs/reviews/inbox/），停止写入并汇报 commit、验证与 clean 状态，文末附轻量模板 2。
```

### 轻量模板 2：独立检验

```text
会话标题：<任务ID>｜<中文描述>｜<轮次>·检验
请独立检验 <任务ID>/<轮次>。<仓库路径>｜分支 <分支>｜基准 <基准commit>｜开发 <开发commit>。
核查 git diff 路径授权与逻辑，隔离运行一次轻量验证。不改受跟踪文件、不执行 git commit；将标准检验报告写入 docs/reviews/inbox/<任务ID>-<轮次>-<执行者简名>-<HHMMSS>.md 并在回复正文完整输出，文末附轻量模板 1（NEEDS_FIX 时改为下一轮修复）或轻量模板 3（PASS）。
```

### 轻量模板 3：批准合入

```text
我批准 <任务ID>/<轮次> 合入 {{MAIN_BRANCH}}。分支 <分支>｜开发 <开发commit>｜采纳 PASS 报告 <报告路径>。
请主控台预检路径授权与差异后执行 --no-ff 合入，更新 docs/TASKS.csv，清理 docs/reviews/inbox/<任务ID>-* 报告并删除已合并分支，最后输出《全局进度看板》。
```

## 二、标准检验报告模板

```markdown
# <任务ID> / <轮次> 独立检验报告

- **目标开发提交**：`<完整开发commit>`（分支 `<分支>`，基准 `<基准commit>`）
- **核验结论**：`PASS` / `NEEDS_FIX`（严重 <N> / 一般 <N> / T级建议 <N>）
- **报告文件**：`docs/reviews/inbox/<任务ID>-<轮次>-<执行者简名>-<HHMMSS>.md`
- **工作区与提交状态**：未修改受跟踪文件、未执行 Git 提交、工作区 clean

## 1. 提交与授权核查
- 提交范围与路径授权核对结论。

## 2. 问题清单
| 编号 | 级别 | 文件与行号 | 复现与影响 | 修复建议 |
| --- | --- | --- | --- | --- |
| - | 无 | - | 无阻断问题（级别仅用：严重 / 一般 / T级建议） | - |

## 3. 隔离轻量验证
- 实际执行的命令与结果摘要。

## 4. 下一阶段模板
（附已填入本报告路径的 `轻量模板 1` 或 `轻量模板 3` text 代码块）
```

## 三、Git Commit 格式

```text
<type>(<任务ID或{{MAIN_BRANCH}}>): <中文核心摘要> [<轮次，可选>]

变更：
- <模块/文件：改动内容与目的>
验证：<轻量验证命令与结果>

Task: <任务ID>
Round: <R1 / R2 / ->
Agent: <执行者简名>
Role: <Dev / Fix / Merge / Docs>
Target-Commit: <仅 Rn 修复填写，可选>
Adopted-Report: <仅 Rn 修复或 Merge 填写，可选>
```
