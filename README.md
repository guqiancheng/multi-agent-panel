# Multi-Agent Panel

[中文](#中文) | [English](#english)

> **别再当 AI 的“代码保姆”了——把你手头所有的 AI 平台组建成一支正规工程团队，你来当项目经理、CEO，甚至坐镇朝堂批奏折的“皇帝”。**
>
> **Stop babysitting a single AI—turn all your AI coding platforms into a disciplined engineering org, and run it like a CEO.**

---

<a id="中文"></a>
## 中文

你是不是也同时开着好几个 AI 工具（Antigravity、Claude Code、Codex、OpenCode、Trae、Cursor，甚至网页端大模型），却总觉得多开反而更乱：
- 两个 AI 同时改一个文件，代码互相覆盖、合并冲突修到怀疑人生；
- 让 AI 自测，它永远自信满满地说“完美通过”，一跑全是坑；
- 某个平台额度用完了换个窗口，上下文全丢，重新解释项目背景半小时；
- 自己每天像个打杂的，复制报错、盯进度、手动管分支，比自己写代码还累。

**Multi-Agent Panel** 就是一套在真实全栈 + 移动端中大型项目里摸爬滚打提炼出来的**跨平台多 AI 协作协议**。

装上它之后，你的角色彻底变了：
- **你是负责人 / CEO / 皇帝**：不写业务代码，不记琐碎路径，只负责**听汇报、批复派发、挑审查报告、朱批“准奏合入”**。
- **主控台（任意一个 AI 窗口）是你的“内阁首辅 / PMO”**：管全局任务表、建隔离工作树、扫描在途进度、预检并合入代码、打扫战场。额度用完？换个平台说一句「你现在是主控台」，30 秒无缝换人。
- **开发窗口（兵部）**：在专属的隔离分支/工作树里干活，只能动授权文件，写完提交就停手，**自动在回复末尾把下一棒的“交接模板”写好递给你**。
- **独立检验窗口（御史台）**：你可以把同一份提交**同时甩给 2~3 个不同模型并行挑刺**！他们只读不改、不提交代码，把审查报告放进“零冲突收件箱”，同样在末尾把下一棒模板递给你。

**日常最大乐趣**：你根本不需要手写复杂的提示词，只需要像“批奏折 + 传圣旨”一样，**把上一个 AI 末尾自动吐出来的模板，复制粘贴甩给下一个平台的 AI**，看着整条研发流水线丝滑运转。

---

### 一、你日常真正会用到的 5 句“上朝口令”

底层那些同步 Excel、安全清理 worktree 的 Python 脚本，**平时都是主控台 AI 自己去跑的，你根本不用手敲**。你每天只需要在**主控台窗口**里说下面这 5 句话：

| 你对主控台说的话 | 相当于你在做什么 | 主控台会自动帮你做什么 |
| --- | --- | --- |
| **`你现在是主控台`** | **一句话换首辅** | 从主分支读取最新规则、任务表和运行现场，更新交接记录，核对 Git 进度并直接端上《全局进度看板》（不依赖旧聊天记录，随时跨平台无缝切换）。 |
| **`status`** | **早朝看全局看板** | 输出结构化的《全局进度看板》：最上面只列**“待你拍板的事项”**（待合入、待检验、待修复、待验收 Gate），下面附客观状态摘要。 |
| **`scan`** | **派钦差巡查进度** | 扫描所有未合并分支、worktree 状态、Git Trailer 与评审收件箱，把“谁写完了没汇报、谁有未提交草稿、哪份报告和代码对不上”抓得一清二楚。 |
| **`dispatch`** | **点兵派活** | 问“有哪些可派发”→ 只读预览不改仓库；说“生成任务供派发”→ 主控台直接建好隔离 worktree、登记为开发中，并**直接吐出可直接复制发给开发 AI 的「模板 1」**。 |
| **`merge`**（直接粘贴模板 4） | **朱批“准奏合入”** | 完整预检基准、差异与授权路径（防越权、防夹带任务表）→ `--no-ff` 合入主干 → 清理评审收件箱 → 更新 `TASKS.csv` 并生成本地彩色 Excel → 安全清理 worktree 与分支 → 输出最新看板。 |

---

### 二、实战 Demo：体验一趟“皇帝批奏折”的完整流转

假设我们要并行开发一个功能 `M2-1：管理员登录与赛事 CRUD`。看看你在不同 AI 平台之间是怎么用**交接模板**轻松把活跑完的：

```text
[你] --("生成 M2-1 供派发")--> [主控台 (如 Antigravity / OpenCode)]
                                  │ 自动建 worktree、登记任务表，吐出【模板 1】
                                  ▼
[你] --(复制模板 1 粘贴)------> [开发 AI (如 Codex / Claude Code)]
                                  │ 隔离目录编码 + 跑轻量单测 + 提交，吐出【模板 2】
                                  ▼
[你] --(复制模板 2 同时甩给)---> [检验 AI A (如 DeepSeek)]  +  [检验 AI B (如 Gemini)]
                                  │ 零提交并行评审，报告落盘收件箱，吐出【模板 3A 或 模板 4】
                                  ▼
                     ┌─ NEEDS_FIX：复制【模板 3A】→ 方案 AI 吐出【模板 3B】→ 批准修复
                     └─ PASS：挑你最满意的一份，复制【模板 4】甩回主控台 → 预检、合入、清场！
```

#### 第 1 步：主控台拟旨，吐出「模板 1（正式开发）」
你在主控台说一句：“生成 M2-1 供派发”。主控台建好隔离目录并登记状态后，直接在回复末尾给你一段干净的 `text` 代码块（正文不写死模型名，你可以自由决定发给谁）：

```text
会话标题：M2-1｜管理员登录与赛事CRUD｜R1·开发
负责人派发 M2-1 R1。
D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d。先读 main 最新 AGENTS.md、docs/TASKS.csv、docs/PLAYBOOK.md，核对并简记后立即执行，无需二次确认。
成果与验收：实现管理员登录与赛事 CRUD 接口｜仅授权：server/app/api/admin_*.py; server/tests/unit/test_admin.py｜隔离与依赖：后端端口 18461，独立数据目录。
按需求与设计文档实现，收尾跑一次直接相关的轻量验证。提交后停止写入，汇报 commit、验证结果与 clean 状态，文末直接附模板 2，不合入。
```

#### 第 2 步：你把模板 1 甩给开发窗口 → 它写完自动递上「模板 2（独立检验）」
开发 AI 收到后立刻干活，提交 commit `7e8f9a0` 并确认工作区 clean，然后在回复最后**自动填好真实参数，吐出模板 2**：

```text
会话标题：M2-1｜管理员登录与赛事CRUD｜R1·检验
请独立检验 M2-1/R1。D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d｜开发 7e8f9a0｜前轮报告 无。
按 main 最新 AGENTS.md 与任务授权，用 git show / git diff 核查全部提交、路径、契约、并发和测试，在隔离目录跑一次相关轻量验证（勿在任务 worktree 内残留测试或运行产物）。
【红线】不改受跟踪文件、不执行 git add/commit；将完整报告按标准模板写入 D:/worktrees/m2-1/docs/reviews/inbox/M2-1-R1-<执行者简名>-<HHMMSS>.md（禁覆盖，勿写主目录），并在最终回复正文完整输出同一份报告，文末直接附已填报告路径的模板 3A（NEEDS_FIX）或模板 4（PASS）。
```

#### 第 3 步：你把模板 2 同时甩给 2 个不同平台并行审 → 拿到「模板 4（批准合入）」
- 如果审出真实 Bug（`NEEDS_FIX`）：检验 AI 会给你**模板 3A（只读修复方案）**，你甩给任意 AI 确认方案后拿到**模板 3B（批准修复）**，再交回开发窗口修完复检。
- 如果检验通过（`PASS`）：检验 AI 会在收件箱落盘报告，并直接在文末递上**模板 4**：

```text
我批准 M2-1/R1 合入 main。D:/worktrees/m2-1｜feat/M2-admin-crud｜基准 a1b2c3d｜开发 7e8f9a0｜采纳 PASS 报告文件 D:/worktrees/m2-1/docs/reviews/inbox/M2-1-R1-Claude-211530.md。
按主控台规范完整预检，核实提交对应关系、路径授权及阻断项；越权或冲突即停。
合入开发提交后一次性清理收件箱、登记任务表并同步视图，安全清理已合并分支与工作树，最后仅输出全局进度看板。
```

#### 第 4 步：你把模板 4 甩回主控台 → 坐等收工看看板
主控台收到你的“准奏”指令后，自动完成差异核对、`--no-ff` 合入、清空收件箱、更新 `TASKS.csv` + 彩色 Excel、三段式安全销毁 worktree 与分支，最后把最新的《全局进度看板》呈到你面前。**全程你一行代码没敲，一条复杂提示词没手写。**

---

### 三、这套体系为什么能稳稳跑通几十个任务不翻车？

#### 1. 六组核心文件，各司其职
本仓库采用**双层结构**：本仓库本身是装在全局的 **Skill 层（通用工具箱）**；在新项目里一键初始化后，会生成 **项目层（现场施工规范）**——哪怕你临时拉一个没装 Skill 的网页端 AI，只要读项目里的文件，照样 100% 守规矩：

| 文件 | 角色 | 核心职责 |
| --- | --- | --- |
| `AGENTS.md` | **唯一规则源（宪法）** | 7 条协作铁律、一句话接管主控台、R3 架构熔断、定级现实校准、中文结构化 Git Commit & Trailer 规范 + 本项目私有约定。 |
| `docs/PLAYBOOK.md` | **操作手册与交接协议** | 5 套（完整模式）或 3 套（轻量模式）标准化交接模板、标准独立检验报告模板。 |
| `SKILL.md` + `references/` | **主控台大脑（Skill 层）** | 渐进式按需加载：`status` / `scan` / `merge` / `dispatch` 细则、模板库与双档模式说明，不浪费上下文 token。 |
| `docs/MASTER_CONSOLE_STATE.md` | **精简活跃态现场** | 只留「当前 1 条持有人 + 未闭环运行现场 + 未落库待裁决事项」，支撑任意平台“一句话接管”。 |
| `docs/TASKS.csv` + `sync_tasks_xlsx.py` | **全局状态机与本地视图** | 主分支单写 CSV 状态机（待开发→开发中→待检验→待修复/待合入→检验通过/已取消）+ 纯 Python 零依赖自动生成带配色与筛选的本地 Excel（不入库）。 |
| `docs/reviews/inbox/` + `cleanup_worktree.py` | **零冲突收件箱与安全护栏** | `.gitignore` 忽略的并行评审收件箱；跨平台（Windows/macOS/Linux）三段式（预检→执行→复核）防误删清理脚本。 |

#### 2. 五大实战硬核亮点
1. **无耦合跨平台接管**：不依赖聊天历史，换工具、换账号、换模型，只需一句“你现在是主控台”。
2. **并行评审零冲突（收件箱机制）**：同一轮可同时派给多名 AI 独立核验，报告落盘被忽略的 `docs/reviews/inbox/` 且正文完整输出，绝不污染 Git 历史，合入时一次性清理。
3. **防失控护栏**：路径白名单授权、**R3 架构熔断**（防止到第 3 轮还在死循环局部打补丁）、**定级现实校准**（杜绝 AI 拿纯理论吹毛求疵阻断合入）、模板正文去模型名（随时自由指派模型）。
4. **强可溯源性**：Git Commit Trailer（`Task / Round / Agent / Role / Target-Commit / Adopted-Report`）让主控台只信 Git 事实，不轻信 AI 口头汇报。
5. **双档模式随时切换**：
   - **完整模式（`full`）**：独立 `git worktree` + CSV/Excel 双视图 + 5 套模板 + 人工 Gate，适合中大型多任务并行项目。
   - **轻量模式（`lite`）**：普通功能分支 + 精简 `TASKS.csv` + 3 套模板，适合小型或快节奏项目，随时可平滑升级为 `full`。

---

### 四、30 秒上手

#### 1. 安装 Skill 到你的 AI 平台
克隆本仓库后，放入（或软链/Junction 到）对应平台的全局 Skills 目录：

| 平台 | 常见全局 Skills 目录 |
| --- | --- |
| Antigravity | `~/.gemini/antigravity/skills/multi-agent-panel` 或 `~/.gemini/config/skills/multi-agent-panel` |
| Claude Code | `~/.claude/skills/multi-agent-panel` |
| Codex CLI | `~/.codex/skills/multi-agent-panel` |
| Trae / OpenCode / Cursor | 放入对应全局 `.trae/skills/`、`.opencode/skills/` 或项目 `.agents/skills/` |

#### 2. 给你的业务项目一键初始化（只在开新项目时跑一次）

```bash
# 完整模式（中大型并行项目推荐）
python scripts/init_collab.py --target /path/to/your-project --mode full --branch main

# 轻量模式（小型/快节奏项目）
python scripts/init_collab.py --target /path/to/your-project --mode lite --branch main
```

初始化完成后，打开任意一个 AI 窗口对它说一句：**「你现在是主控台」**，你的多 AI 工程团队就可以开张了！

> 注：`scripts/sync_tasks_xlsx.py` 和 `scripts/cleanup_worktree.py` 为纯 Python 3 标准库实现（零外部依赖，支持 Windows / macOS / Linux），由主控台在更新进度与合入收口时自动调用，人类无需日常手敲。

---

<a id="english"></a>
## English

> **Stop babysitting one AI window at a time. Turn all your AI coding platforms into a real engineering organization—and run it like a CEO / Tech Lead.**

Using Antigravity, Claude Code, Codex, OpenCode, Trae, Cursor, and web LLMs at the same time usually turns into chaos: overlapping edits, merge conflicts, self-reviewing AIs claiming "all good," and lost context whenever you hit a rate limit.

**Multi-Agent Panel** is a battle-tested, cross-platform multi-agent collaboration protocol extracted from real full-stack + mobile production projects.

With it, your role changes completely:
- **You = CEO / Engineering Lead**: You don't write boilerplate or wrangle git branches. You review dashboards, approve dispatches, pick the best review report, and give the final "merge approved" stamp.
- **Master Console (any AI session) = Chief of Staff / PMO**: Owns the single-writer task table (`TASKS.csv`), spins up isolated worktrees, scans branches & reviews, preflights and merges code, and cleans up. Hit a quota limit? Open any other platform and say `"You are now the Master Console"` (or `"你现在是主控台"`) for a 30-second stateless takeover.
- **Dev Sessions = Builders**: Work inside isolated branches/worktrees with strict path allowlists, run lightweight verification, commit, stop writing, and **automatically emit the ready-to-paste next-stage handoff template**.
- **Independent Reviewers = QA / Auditors**: Send the exact same commit to **2–3 different models in parallel**. They never edit tracked files or commit—they drop reports into a git-ignored inbox (`docs/reviews/inbox/`) and emit the next-stage template.

**The daily joy**: You don't hand-craft long prompts. Every agent ends its turn with a filled-in handoff template—you simply copy-paste the "edict" from one AI platform to the next and watch the pipeline hum.

### 1. The Only 5 Master-Console Commands You Actually Say

The underlying Python helper scripts (`sync_tasks_xlsx.py`, `cleanup_worktree.py`) are invoked automatically by the Master Console. Your daily interface is just 5 simple phrases:

| What you say to Master Console | What it does |
| --- | --- |
| **`You are now the Master Console`** (`你现在是主控台`) | Stateless takeover on any platform: reads latest `main`, updates `MASTER_CONSOLE_STATE.md`, reconciles `TASKS.csv` with Git, and prints the Global Dashboard. |
| **`status`** | Prints the Global Progress Dashboard: **Action Required** (ready to merge, pending review, pending fix, human gates) at the top, factual summary below. |
| **`scan`** | Audits all unmerged branches, worktrees, Git Commit Trailers, and `docs/reviews/inbox/` to surface completed work or handoff anomalies. |
| **`dispatch`** | Read-only preview ("what can be dispatched?") or formal dispatch ("generate tasks to dispatch"): creates isolated worktrees, marks `In Progress`, and emits ready-to-paste **Template 1**. |
| **`merge`** (paste Template 4) | Preflights diff & path allowlists → `--no-ff` merges → clears inbox → updates `TASKS.csv` & local colored Excel → safely removes worktree & merged branch → prints updated dashboard. |

### 2. End-to-End Handoff Flow (Demo)

```text
[You] --("dispatch M2-1")----------> [Master Console (e.g., Antigravity / OpenCode)]
                                       │ Creates worktree & emits [Template 1]
                                       ▼
[You] --(copy-paste Template 1)----> [Dev Agent (e.g., Codex / Claude Code)]
                                       │ Codes, tests, commits, emits [Template 2]
                                       ▼
[You] --(paste Template 2 to 2+ AIs)> [Reviewer A (DeepSeek)] + [Reviewer B (Gemini)]
                                       │ Zero-commit parallel review -> inbox -> [Template 3A or 4]
                                       ▼
                     ┌─ NEEDS_FIX: [Template 3A] (read-only plan) -> [Template 3B] (approved fix)
                     └─ PASS: Pick winning report, paste [Template 4] to Master Console -> Merge & Cleanup!
```

### 3. Why It Scales Without Breaking

- **Two-Layer Architecture**: Install the **Skill Layer** (this repo) once globally; bootstrap the **Project Layer** (`AGENTS.md`, `docs/PLAYBOOK.md`, `docs/TASKS.csv`, `docs/MASTER_CONSOLE_STATE.md`) into each target repo so even non-skill or web-based AI sessions follow the exact same protocol.
- **Dual Modes (`full` vs `lite`)**:
  - `full`: Isolated `git worktree`s, CSV + zero-dependency styled local Excel view, 5 handoff templates, human Gates, and 3-phase safe cleanup.
  - `lite`: Standard feature branches, lightweight `TASKS.csv`, and 3 streamlined templates—upgradable to `full` anytime.
- **Built-in Guardrails**: Zero-commit parallel review inbox (`docs/reviews/inbox/`), strict path allowlists, **R3 architecture circuit breaker** (stops endless patch loops), severity reality calibration, and structured Git Commit Trailers (`Task`, `Round`, `Agent`, `Role`, `Target-Commit`, `Adopted-Report`).

### 4. Quick Start (30 Seconds)

1. **Install the Skill**: Clone or symlink this repo into your platform's global skills directory (`~/.gemini/antigravity/skills/multi-agent-panel`, `~/.claude/skills/multi-agent-panel`, `~/.codex/skills/multi-agent-panel`, etc.).
2. **Bootstrap a Target Project** (one-time setup):
   ```bash
   python scripts/init_collab.py --target /path/to/your-project --mode full --branch main
   # or --mode lite for smaller projects
   ```
3. **Take Command**: Open any AI session in your project and say `"You are now the Master Console"` (or `"你现在是主控台"`).

### License

MIT License — see [LICENSE](LICENSE).
