# {{PROJECT_NAME}} 多模型协作操作手册（完整模式）

主分支：`{{MAIN_BRANCH}}`。唯一规则源见 [AGENTS.md](../AGENTS.md)，任务状态机见 [TASKS.csv](TASKS.csv)，主控台现场见 [MASTER_CONSOLE_STATE.md](MASTER_CONSOLE_STATE.md)。

## 一、主控台常用命令

```bash
git status --short --branch
git worktree list
git branch --no-merged {{MAIN_BRANCH}}
git rev-parse {{MAIN_BRANCH}}
# 准备独立 worktree（仅主控台在正式派发时执行）：
# git worktree add "<worktree路径>" -b "<分支名>" "<基准commit>"
```

## 二、五套交接模板

> 正文不写模型名；推荐模型仅在模板上方注明。正常交付必须在文末用 `text` 代码块附带下一阶段模板。

### 模板 1：正式开发（R1）

```text
会话标题：<任务ID>｜<中文描述，≤25字>｜R1·开发
负责人派发 <任务ID> R1。
<worktree路径>｜<分支>｜基准 <基准commit>。先读 {{MAIN_BRANCH}} 最新 AGENTS.md、docs/TASKS.csv、docs/PLAYBOOK.md，核对并简记后立即执行，无需二次确认。
成果与验收：<目标与验收标准>｜仅授权：<允许修改的路径及限制>｜隔离与依赖：<端口、数据目录、前置依赖等>。
按需求与设计文档实现，收尾跑一次直接相关的轻量验证。提交后停止写入，汇报 commit、验证结果与 clean 状态，文末直接附模板 2，不合入。
```

### 模板 2：独立检验（R1 / Rn）

```text
会话标题：<任务ID>｜<中文描述>｜<轮次>·检验
请独立检验 <任务ID>/<轮次>。<worktree路径>｜<分支>｜基准 <基准commit>｜开发 <开发commit>｜前轮报告 <报告路径或无>。
按 {{MAIN_BRANCH}} 最新 AGENTS.md 与任务授权，用 git show / git diff 核查全部提交、路径、契约、并发和测试，在隔离目录跑一次相关轻量验证（勿在任务 worktree 内残留测试或运行产物）。
【红线】不改受跟踪文件、不执行 git add/commit；将完整报告按标准模板写入 <worktree路径>/docs/reviews/inbox/<任务ID>-<轮次>-<执行者简名>-<HHMMSS>.md（禁覆盖，勿写主目录），并在最终回复正文完整输出同一份报告，文末直接附已填报告路径的模板 3A（NEEDS_FIX）或模板 4（PASS）。
```

### 模板 3A：只读修复方案

```text
会话标题：<任务ID>｜<中文描述>｜<计划修复轮次>·方案
请只读分析 <任务ID>/<轮次>。<worktree路径>｜<分支>｜基准 <基准commit>｜开发 <开发commit>｜报告文件 <报告路径>。
从指定报告读取问题，核实根因、改动路径、修复及验证方案；区分可整批批准项与须逐项确认项。仅只读回复方案，文末直接附已填真实范围与同一报告路径的模板 3B。
```

### 模板 3B：批准执行修复

```text
会话标题：<任务ID>｜<中文描述>｜<Rn>·修复
我批准执行 <任务ID>/<Rn，n≥2> 修复，范围：<批准项和路径>。
<worktree路径>｜<分支>｜基准 <基准commit>｜前序开发 <开发commit>｜报告文件 <报告路径>。
按 {{MAIN_BRANCH}} 最新 AGENTS.md 核对并简记后立即执行，无需二次确认。收尾跑一次相关轻量验证，独立提交（严禁提交 docs/reviews/inbox/，在 Trailer 注明 Target-Commit 与 Adopted-Report），停止写入并汇报 commit、验证与 clean 状态，文末直接附模板 2，不合入。
```

### 模板 4：批准合入（交当前主控台）

```text
我批准 <任务ID>/<轮次> 合入 {{MAIN_BRANCH}}。<worktree路径>｜<分支>｜基准 <基准commit>｜开发 <开发commit>｜采纳 PASS 报告文件 <报告路径>。
按主控台规范完整预检，核实提交对应关系、路径授权及阻断项；越权或冲突即停。
合入开发提交后一次性清理收件箱、登记任务表并同步视图，安全清理已合并分支与工作树，最后仅输出全局进度看板。
```

## 三、标准检验报告模板

```markdown
# <任务ID> / <轮次> 独立检验报告

- **目标开发提交**：`<完整开发commit>`（分支 `<分支>`，基准 `<基准commit>`）
- **核验结论**：`PASS` / `NEEDS_FIX`（严重 <N> / 一般 <N> / T级建议 <N>）
- **报告文件**：`<worktree路径>/docs/reviews/inbox/<任务ID>-<轮次>-<执行者简名>-<HHMMSS>.md`
- **工作区与提交状态**：未修改受跟踪文件、未执行 Git 提交、工作区 clean

## 1. 提交与授权核查
- 提交范围、路径授权、共享契约与并发隔离核对结论。

## 2. 问题清单
| 编号 | 级别 | 文件与行号 | 复现与影响 | 修复建议 |
| --- | --- | --- | --- | --- |
| - | 无 | - | 无阻断问题（级别仅用：严重 / 一般 / T级建议） | - |

## 3. 隔离轻量验证
- 隔离方式及实际执行的命令与结果摘要。

## 4. 下一阶段模板
（附已填入本报告路径的 `模板 3A` 或 `模板 4` text 代码块）
```

## 四、Git Commit 格式

```text
<type>(<任务ID或{{MAIN_BRANCH}}>): <中文核心摘要> [<轮次，可选>]

变更：
- <模块/文件：改动内容与目的>
影响：<无共享契约变更 / 具体影响>
验证：<轻量验证命令与结果>

Task: <任务ID>
Round: <R1 / R2 / ->
Agent: <执行者简名>
Role: <Dev / Fix / Merge / Docs>
Target-Commit: <仅 Rn 修复填写前序 commit，可选>
Adopted-Report: <仅 Rn 修复或 Merge 填写采纳报告文件名，可选>
```
