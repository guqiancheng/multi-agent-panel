# Multi-Agent Panel

[中文](#中文) | [English](#english)

> **别再当 AI 的“代码保姆”了——用现代公司的工程组织架构，把手头所有的 AI 平台整合成一支正规研发团队，你来当 CEO / 研发总监。**
>
> **Stop babysitting one AI window at a time—organize all your AI coding platforms into a disciplined engineering org, and run it like a CEO.**

---

<a id="中文"></a>
## 中文

你是不是也同时开着好几个 AI 工具（Antigravity、Claude Code、Codex、OpenCode、Trae、Cursor，甚至网页端大模型），却总觉得多开反而更乱：
- 两个 AI 同时改一个文件，代码互相覆盖、合并冲突修到怀疑人生；
- 让 AI 自测，它永远自信满满地说“完美通过”，一跑全是坑；
- 某个平台额度用完了换个窗口，上下文全丢，重新解释项目背景半小时；
- 全自动 Agent 框架像个黑盒，一觉醒来改烂半个仓库还烧光了额度。

**Multi-Agent Panel** 是一套在真实全栈 + 移动端中大型项目里实战打磨出来的**跨平台多 AI 工程协作协议**。它把现代科技公司的**科层分工与治理机制**搬进了多 AI 协作里：

- **你是 CEO / 研发负责人（VP of Engineering）**：不写业务代码，不记琐碎路径，只负责**定里程碑方向、审批派发工单、挑选审计报告、验收阶段性成果并拍板合入**。
- **主控台 AI（任意一个会话窗口）= PMO 总监 / 幕僚长（Chief of Staff）**：管规划、管全局进度表、分配隔离工位（worktree）、巡检在途进度、做合入前合规审查并清理现场。
- **开发 AI = 一线研发小组**：在专属隔离分支/工作树里按工单开发，写完跑通轻量验证并提交，**自动在回复末尾生成下一环节的“标准流转工单（模板）”递给你**。
- **独立检验 AI = 独立 QA / 架构审计组**：对同一份提交**背靠背并行评审**，只读不改、不提交代码，同样在文末把下一棒工单递给你。

---

### 一、为什么选择 Multi-Agent Panel？五大核心优势

不同于容易失控、绑定单一工具的“黑盒全自动 Agent 框架”，本协议专为**真实可控的工程交付**而生：

1. **无耦合跨平台接管（换工具、换账号 30 秒无缝交接）**
   不绑定任何单一 IDE 或模型。某个平台额度用光了？在任意新平台打开仓库说一句「你现在是主控台」，PMO 自动读取主分支与精简现场 `MASTER_CONSOLE_STATE.md` 立即接班，**完全不依赖旧聊天历史**。
2. **并行评审零冲突（独立收件箱机制）**
   告别“让写代码的 AI 自己夸自己”。同一份提交可同时派发给多个不同模型/平台并行审计；报告只落盘到 `.gitignore` 忽略的 `docs/reviews/inbox/` 并在回复正文完整输出，**严禁核验者改代码或提交**，零合并冲突，合入时一次性清场。
3. **企业级防失控护栏（不越权、不死循环、不吹毛求疵）**
   - **路径白名单授权**：严格限定每项任务能改的文件范围，杜绝多 AI 并行踩踏；
   - **R3 架构熔断**：同一任务修到第 3 轮仍未过或同类机制反复失效，自动叫停局部打补丁，先做跨轮根因盘点；
   - **定级现实校准**：仅真实可触发的功能/体验/数据风险才阻断合入，防止 AI 拿纯理论吹毛求疵；
   - **工单去模型名**：交接模板正文不写死模型名，调度与模型解耦，随时自由指派。
4. **Git 事实强溯源（只信代码证据，不轻信 AI 口头汇报）**
   通过标准化 Commit Trailer（`Task / Round / Agent / Role / Target-Commit / Adopted-Report`），主控台仅凭 Git 历史即可交叉核验真实进度与交付归属，彻底杜绝 AI “口头宣称已完成”。
5. **人类在环，掌控全局（Human-in-the-Loop）**
   拒绝失控的“全自动盲盒烧钱”。所有关键节点——**里程碑规划、派发工单、批准修复、采纳哪份审计报告、合入主干、人工 Gate 验收**——均由你一句话拍板；AI 负责执行脏活累活，并把确定性的下一阶段标准工单递到你手上。

---

### 二、用「里程碑 + 人工闸门」管大局，不陷进琐碎任务里

如果一个项目只有几十条零散的任务，管理成本会瞬间爆炸。本协议把项目按现代研发节奏分成三层：

1. **里程碑（Milestone：`M0` / `M1` / `M2`…）**：相当于阶段性 OKR，把几十个零散任务收拢成 3~5 个**可演示、可验证的阶段性成果包**（例如 M0 基础设施探针、M1 骨架与契约冻结、M2 核心业务闭环、M3 集成发布）。
2. **人工验收闸门（Gate：`GATE-0` / `GATE-1`…）**：每个里程碑末尾设一道闸门，由 CEO 亲自验收可运行成果，确认方向和质量没跑偏再放行下一个里程碑。
3. **隔离任务（Tasks）**：每个里程碑下拆出边界清晰、文件路径互不重叠的具体工单，交给不同 AI 并行开发、交叉审计。

> **冷启动无忧**：哪怕你的新项目本地**还没有任务表（`TASKS.csv`）甚至还没初始化协作文件**，只要对主控台说一句「你现在是主控台」，PMO 会自动检测并引导你一键初始化，随后进入 **`plan`（立项与里程碑规划）**，陪你把想法拆成清晰的里程碑、Gate 和首批任务表。

---

### 三、你日常真正会用到的 6 句管理口令

底层同步 Excel、安全清理 worktree 的 Python 脚本，**平时都是主控台（PMO）自己去跑的，你根本不用手敲**。你每天只需要在**主控台窗口**里下达这 6 句指令：

| 你对主控台说的话 | 对应管理动作 | 主控台（PMO）会自动帮你做什么 |
| --- | --- | --- |
| **`你现在是主控台`** | **任命/更换 PMO（自带冷启动自检）** | 读取主分支最新规则与现场、更新持有人记录；若项目未初始化则引导一键初始化，若任务表为空则引导进入 `plan`，否则直接呈上《全局进度看板》。 |
| **`plan`** | **立项会：定里程碑与拆任务** | 与你对齐需求和边界，划分里程碑（M0/M1…）与人工闸门（Gate），按“路径互不踩踏”原则拆解任务；经你确认后直接写入 `docs/TASKS.csv` 并生成彩色看板。 |
| **`status`** | **看高管驾驶舱（全局进度看板）** | 最上方只聚焦**“待 CEO 决策事项”**（待合入、待检验、待修复、待验收 Gate），下方按里程碑汇总客观状态摘要。 |
| **`scan`** | **派 PMO 巡检所有部门** | 扫描所有未合并分支、worktree 状态、Git Trailer 与评审收件箱，把“谁写完了没提审、谁有未提交草稿、哪份报告和代码对不上”查得一清二楚。 |
| **`dispatch`** | **签发研发工单** | 问“有哪些可派发”→ 只读预览不改仓库；说“生成任务供派发”→ 自动建好隔离 worktree、登记开发中，并**直接吐出可复制发给开发 AI 的「模板 1」**。 |
| **`merge`**（直接粘贴模板 4） | **最终签字批准合入** | 完整预检基准、差异与授权路径（防越权、防夹带任务表）→ `--no-ff` 合入主干 → 清理收件箱 → 更新 `TASKS.csv` 与本地彩色 Excel → 安全销毁 worktree 与分支 → 输出最新看板。 |

---

### 四、实战 Demo：体验一趟“CEO 调度多部门”的标准工单流转

假设 `M2` 里程碑下有一个任务 `M2-1：管理员登录与赛事 CRUD`。看看你在不同 AI 平台之间是怎么靠**标准流转工单（模板）**轻松跑完闭环的：

```text
[你 (CEO)] --("生成 M2-1 供派发")--> [主控台 PMO (如 Antigravity / OpenCode)]
                                       │ 建隔离 worktree、登记任务表，吐出【模板 1】
                                       ▼
[你 (CEO)] --(复制模板 1 转发)------> [研发 AI (如 Codex / Claude Code)]
                                       │ 隔离目录编码 + 跑轻量单测 + 提交，吐出【模板 2】
                                       ▼
[你 (CEO)] --(复制模板 2 并行发给)---> [审计 AI A (如 DeepSeek)]  +  [审计 AI B (如 Gemini)]
                                       │ 零提交背靠背评审，报告落盘收件箱，吐出【模板 3A 或 模板 4】
                                       ▼
                     ┌─ NEEDS_FIX：复制【模板 3A】→ 方案评估吐出【模板 3B】→ 批准修复
                     └─ PASS：选定最满意的报告，复制【模板 4】发回 PMO → 预检、合入、清场！
```

#### 第 1 步：PMO 签发「模板 1（正式开发工单）」
你对主控台说：“生成 M2-1 供派发”。主控台准备好隔离目录并占位后，直接在回复末尾给你一段干净的 `text` 代码块（正文不绑定模型名，你可以自由指派给任何平台）：

```text
会话标题：M2-1｜管理员登录与赛事CRUD｜R1·开发
负责人派发 M2-1 R1。
D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d。先读 main 最新 AGENTS.md、docs/TASKS.csv、docs/PLAYBOOK.md，核对并简记后立即执行，无需二次确认。
成果与验收：实现管理员登录与赛事 CRUD 接口｜仅授权：server/app/api/admin_*.py; server/tests/unit/test_admin.py｜隔离与依赖：后端端口 18461，独立数据目录。
按需求与设计文档实现，收尾跑一次直接相关的轻量验证。提交后停止写入，汇报 commit、验证结果与 clean 状态，文末直接附模板 2，不合入。
```

#### 第 2 步：你把模板 1 转发给研发窗口 → 交付后自动吐出「模板 2（独立审计工单）」
研发 AI 收到后立刻开工，提交 commit `7e8f9a0` 并核实工作区 clean，随后在回复末尾**自动填好真实 commit 与路径，递上模板 2**：

```text
会话标题：M2-1｜管理员登录与赛事CRUD｜R1·检验
请独立检验 M2-1/R1。D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d｜开发 7e8f9a0｜前轮报告 无。
按 main 最新 AGENTS.md 与任务授权，用 git show / git diff 核查全部提交、路径、契约、并发和测试，在隔离目录跑一次相关轻量验证（勿在任务 worktree 内残留测试或运行产物）。
【红线】不改受跟踪文件、不执行 git add/commit；将完整报告按标准模板写入 D:/worktrees/m2-1/docs/reviews/inbox/M2-1-R1-<执行者简名>-<HHMMSS>.md（禁覆盖，勿写主目录），并在最终回复正文完整输出同一份报告，文末直接附已填报告路径的模板 3A（NEEDS_FIX）或模板 4（PASS）。
```

#### 第 3 步：你把模板 2 同时甩给 2 个平台背靠背评审 → 拿到「模板 4（合入批准单）」
- 如果审出真实缺陷（`NEEDS_FIX`）：审计 AI 会附带**模板 3A（只读修复方案）**，确认方案后生成**模板 3B（批准修复）**，再发回研发窗口修复复检。
- 如果评审通过（`PASS`）：审计 AI 将报告写入收件箱，并在文末直接给出**模板 4**：

```text
我批准 M2-1/R1 合入 main。D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d｜开发 7e8f9a0｜采纳 PASS 报告文件 D:/worktrees/m2-1/docs/reviews/inbox/M2-1-R1-Claude-211530.md。
按主控台规范完整预检，核实提交对应关系、路径授权及阻断项；越权或冲突即停。
合入开发提交后一次性清理收件箱、登记任务表并同步视图，安全清理已合并分支与工作树，最后仅输出全局进度看板。
```

#### 第 4 步：你把模板 4 发回 PMO（主控台）→ 自动合入与收尾
主控台收到批准后，自动执行差异核查、`--no-ff` 合入、清空收件箱、更新 `TASKS.csv` + 本地彩色 Excel、三段式安全销毁 worktree 与分支，最后把最新的《全局进度看板》交给你。**全程你一行代码没写，一条复杂提示词没手敲。**

---

### 五、架构一览：双层结构 + 双档模式

本仓库采用**双层结构**：全局安装 **Skill 层（公司治理手册与工具箱）**；在业务项目初始化后生成 **项目层（该项目的规章制度与进度表）**——哪怕临时拉入不支持 Skill 的网页端 AI，只要读项目文件就能 100% 遵守同一套流程：

| 文件 | 组织角色 | 核心职责 |
| --- | --- | --- |
| `AGENTS.md` | **公司章程（唯一规则源）** | 7 条协作铁律、一句话交接 PMO、R3 架构熔断、定级现实校准、中文结构化 Commit & Trailer 规范 + 项目私有约定。 |
| `docs/PLAYBOOK.md` | **标准作业程序（SOP）** | 5 套（完整模式）或 3 套（轻量模式）标准化流转工单、标准独立检验报告模板。 |
| `SKILL.md` + `references/` | **PMO 工具箱（Skill 层）** | 渐进式按需加载：`planning.md`、`master-console.md`、`templates.md`、`modes.md`，不浪费上下文。 |
| `docs/MASTER_CONSOLE_STATE.md` | **值班交接日志** | 精简活跃态：只留「当前 1 条持有人 + 未闭环运行现场 + 未落库待裁决事项」，支撑跨平台秒级接管。 |
| `docs/TASKS.csv` + `sync_tasks_xlsx.py` | **全局进度总表与可视化视图** | 主分支单写 CSV 状态机 + 纯 Python 零依赖自动生成彩色 Excel（不入库）。 |
| `docs/reviews/inbox/` + `cleanup_worktree.py` | **审计收件箱与安全清理护栏** | `.gitignore` 忽略的并行评审收件箱；跨平台（Windows/macOS/Linux）三段式安全清理脚本。 |

**双档模式随时切换**：
- **完整模式（`full`）**：独立 `git worktree` + CSV/Excel 双视图 + 5 套工单 + 里程碑与 Gate，适合中大型多任务并行项目。
- **轻量模式（`lite`）**：普通功能分支 + 精简 `TASKS.csv` + 3 套工单，适合小型或快节奏项目，随时可平滑升级为 `full`。

---

### 六、30 秒上手

#### 1. 安装 Skill 到你的 AI 平台
克隆本仓库后，放入（或软链/Junction 到）对应平台的全局 Skills 目录：

| 平台 | 常见全局 Skills 目录 |
| --- | --- |
| Antigravity | `~/.gemini/antigravity/skills/multi-agent-panel` 或 `~/.gemini/config/skills/multi-agent-panel` |
| Claude Code | `~/.claude/skills/multi-agent-panel` |
| Codex CLI | `~/.codex/skills/multi-agent-panel` |
| Trae / OpenCode / Cursor | 放入对应全局 `.trae/skills/`、`.opencode/skills/` 或项目 `.agents/skills/` |

#### 2. 在目标项目中启动（两种方式任选）
- **最省心方式**：直接在你的项目里打开任意已装本 Skill 的 AI 窗口，说一句 **「你现在是主控台」**——它会自动检测项目是否已初始化，引导你选 `full`/`lite` 模式并直接进入 `plan` 一起定里程碑和任务表。
- **手动先初始化骨架**：
  ```bash
  # 完整模式（中大型并行项目推荐）
  python scripts/init_collab.py --target /path/to/your-project --mode full --branch main

  # 轻量模式（小型/快节奏项目）
  python scripts/init_collab.py --target /path/to/your-project --mode lite --branch main
  ```

> 注：`scripts/sync_tasks_xlsx.py` 和 `scripts/cleanup_worktree.py` 为纯 Python 3 标准库实现（零外部依赖，支持 Windows / macOS / Linux），由主控台 AI 自动调用，日常无需手动敲命令。

---

<a id="english"></a>
## English

> **Stop babysitting one AI window at a time. Organize all your AI coding platforms into a modern engineering organization—and run it like a CEO / VP of Engineering.**

Using Antigravity, Claude Code, Codex, OpenCode, Trae, Cursor, and web LLMs simultaneously often creates chaos: conflicting edits, self-reviewing AIs claiming "looks good," lost context when hitting rate limits, and black-box autonomous loops that burn tokens and break codebases.

**Multi-Agent Panel** brings **modern engineering org structure and governance** to cross-platform multi-agent workflows:

- **You = CEO / Engineering Lead**: Set milestone goals, approve dispatches, pick the winning audit report, sign off on human Gates, and give final merge approval.
- **Master Console (any AI session) = PMO Director / Chief of Staff**: Runs planning (`plan`), owns the single-writer task table (`TASKS.csv`), provisions isolated worktrees, audits progress, preflights merges, and cleans up.
- **Dev Agents = Engineering Squads**: Build inside isolated branches/worktrees with strict path allowlists, run lightweight checks, commit, stop writing, and **automatically emit the ready-to-paste next-stage handoff ticket**.
- **Independent Reviewers = Independent QA / Code Audit Panel**: Review the exact same commit in parallel—read-only, zero commits—and emit the next-stage ticket.

### 1. Why Multi-Agent Panel? 5 Core Strengths

1. **Decoupled Cross-Platform Takeover**: Not locked to any single IDE or model. Hit a quota limit? Open any other platform and say `"You are now the Master Console"`—it reads `main` + `MASTER_CONSOLE_STATE.md` and takes over in 30 seconds with zero reliance on prior chat history.
2. **Zero-Conflict Parallel Review Inbox**: Send the same commit to 2–3 different models concurrently. Reviewers write to a git-ignored inbox (`docs/reviews/inbox/`) and echo the full report in chat—never editing tracked files or committing. Cleared cleanly upon merge.
3. **Enterprise-Grade Anti-Runaway Guardrails**: Strict path allowlists prevent overlapping edits; **R3 architecture circuit breaker** stops endless patch loops by Round 3; **severity reality calibration** keeps theoretical nitpicks from blocking merges; **model-agnostic tickets** let you assign any model on the fly.
4. **Git-Native Traceability**: Structured Commit Trailers (`Task / Round / Agent / Role / Target-Commit / Adopted-Report`) let the PMO cross-check real Git state instead of trusting an AI's verbal claim.
5. **Human-in-the-Loop Control**: Every high-stakes decision—milestones, dispatches, fix approvals, winning review selection, merges, and human Gates—stays one sentence away from you, while AIs do the heavy lifting and prepare deterministic next-stage handoff tickets.

### 2. Milestones & Human Gates (Plus Cold-Start `plan`)

- **Milestones (`M0`, `M1`, `M2`…) + Human Gates (`GATE-0`, `GATE-1`…)**: Group dozens of micro-tasks into 3–5 demoable checkpoints, each verified by you before unlocking the next phase.
- **Cold-start friendly**: Even if a brand-new repo has no `TASKS.csv` or `AGENTS.md` yet, saying `"You are now the Master Console"` triggers an automatic self-check—bootstrapping the project (`full` or `lite`) and entering **`plan`** to co-design milestones, Gates, and your initial task table.

### 3. The 6 Management Commands You Actually Use

| What you say to Master Console | What PMO does |
| --- | --- |
| **`You are now the Master Console`** (`你现在是主控台`) | Stateless takeover + cold-start self-check: bootstraps missing files, enters `plan` if `TASKS.csv` is empty, or prints the Global Dashboard. |
| **`plan`** | Co-designs Milestones (`M0`/`M1`…), Human Gates, and conflict-free path-scoped tasks with you, then writes them into `docs/TASKS.csv`. |
| **`status`** | Prints the Executive Dashboard: **Action Required** at the top, milestone summary below. |
| **`scan`** | Audits all unmerged branches, worktrees, Git Commit Trailers, and `docs/reviews/inbox/` for completed work or handoff anomalies. |
| **`dispatch`** | Read-only preview or formal dispatch: creates isolated worktrees, marks `In Progress`, and emits ready-to-paste **Template 1**. |
| **`merge`** (paste Template 4) | Preflights diff & path allowlists → `--no-ff` merges → clears inbox → updates `TASKS.csv` & local colored Excel → safely removes worktree & branch → prints updated dashboard. |

### 4. End-to-End Ticket Flow (Demo)

```text
[You (CEO)] --("dispatch M2-1")------> [Master Console / PMO (Antigravity / OpenCode)]
                                         │ Provisions worktree & emits [Template 1]
                                         ▼
[You (CEO)] --(forward Template 1)---> [Dev Agent (Codex / Claude Code)]
                                         │ Codes, tests, commits, emits [Template 2]
                                         ▼
[You (CEO)] --(send Template 2 to 2+)-> [Audit AI A (DeepSeek)] + [Audit AI B (Gemini)]
                                         │ Zero-commit parallel review -> inbox -> [Template 3A or 4]
                                         ▼
                     ┌─ NEEDS_FIX: [Template 3A] (read-only plan) -> [Template 3B] (approved fix)
                     └─ PASS: Pick winning report, send [Template 4] to PMO -> Merge & Cleanup!
```

### 5. Quick Start (30 Seconds)

1. **Install the Skill**: Clone or symlink this repo into your platform's global skills directory (`~/.gemini/antigravity/skills/multi-agent-panel`, `~/.claude/skills/multi-agent-panel`, `~/.codex/skills/multi-agent-panel`, etc.).
2. **Start in Any Project**: Open an AI session in your target repo and say `"You are now the Master Console"` (or `"你现在是主控台"`), or bootstrap manually:
   ```bash
   python scripts/init_collab.py --target /path/to/your-project --mode full --branch main
   # or --mode lite for smaller projects
   ```

### License

MIT License — see [LICENSE](LICENSE).
