# Multi-Agent Panel

[English](#english) | [中文](#中文)

---

<a id="中文"></a>
## 中文

**Multi-Agent Panel** 是一套经过实战验证的**跨平台、多 AI / 多 Agent 工程协作协议与工具包**。它让人类负责人能够像指挥工程团队一样，同时调度多个不同平台与模型（如 Antigravity、Claude Code、Codex、OpenCode、Trae、Cursor，甚至网页端 AI）并行开发、交叉独立检验、安全合入主干，并随时无缝切换“主控台”会话。

### 核心特性

- **双层架构，零门槛跨平台**：
  - **Skill 层（本仓库）**：供主控台及支持 Agent Skills 的工具加载。
  - **项目层（初始化生成）**：通过 `init_collab.py` 在目标项目生成精简的 `AGENTS.md`、`docs/PLAYBOOK.md`、`docs/TASKS.csv` 与 `docs/MASTER_CONSOLE_STATE.md`。哪怕临时拉入不支持 Skill 的网页端 AI，只要读取项目文件即可遵守同一套规矩。
- **双档模式（`full` / `lite`）**：
  - **完整模式（`full`）**：`git worktree` 物理隔离 + CSV/Excel 状态机 + 5 套交接模板 + 人工 Gate + 三段式安全清理。
  - **轻量模式（`lite`）**：普通分支隔离 + 精简状态表 + 3 套精简模板，适合小型或快节奏项目。
- **零提交并行评审收件箱（`docs/reviews/inbox/`）**：
  - 支持同一开发提交同时派发给多个不同 AI 独立检验，报告写入被 `.gitignore` 忽略的收件箱，互不覆盖、不污染 Git 历史，由负责人选定采纳报告后在合入时统一清理。
- **强可溯源与防失控护栏**：
  - 路径白名单授权、中文结构化 Commit & Trailer、R3 架构熔断、定级现实校准、以及“一句话接管主控台”。
- **纯 Python 零外部依赖脚本（Windows / macOS / Linux 全平台）**：
  - 无需 `openpyxl` 或第三方库即可生成带配色与筛选的本地 Excel 看板；提供跨平台三段式（预检 → 执行 → 复核）worktree 安全清理脚本。

### 快速开始

#### 1. 安装到你的 AI 平台

将本仓库克隆或复制到对应平台的全局 Skills 目录（或建立符号链接 / Junction）：

| 平台 | 常见全局 Skills 目录 |
| --- | --- |
| Antigravity | `~/.gemini/antigravity/skills/multi-agent-panel` 或 `~/.gemini/config/skills/multi-agent-panel` |
| Claude Code | `~/.claude/skills/multi-agent-panel` |
| Codex CLI | `~/.codex/skills/multi-agent-panel` |
| Trae / OpenCode / Cursor | 放入对应全局 `.trae/skills/`、`.opencode/skills/` 或项目 `.agents/skills/` |

#### 2. 为目标项目初始化协作体系

```bash
# 完整模式（默认 main 分支，适合中大型多任务并行项目）
python scripts/init_collab.py --target /path/to/your-project --mode full --branch main

# 轻量模式（适合小型或快速迭代项目）
python scripts/init_collab.py --target /path/to/your-project --mode lite --branch main
```

#### 3. 常用日常命令

```bash
# 从 TASKS.csv 生成本地带配色与自动筛选的 Excel 视图（不入库）
python scripts/sync_tasks_xlsx.py --csv docs/TASKS.csv --xlsx docs/TASKS.xlsx

# 清理已合入的 worktree（默认只读预检，确认无误后加 --execute 执行）
python scripts/cleanup_worktree.py --repo /path/to/repo --worktree /path/to/wt --branch feat/xxx --allowed-root /path/to/worktrees
python scripts/cleanup_worktree.py --repo /path/to/repo --worktree /path/to/wt --branch feat/xxx --allowed-root /path/to/worktrees --execute
```

### 目录结构

```text
multi-agent-panel/
├── SKILL.md                  # Skill 入口与 7 条协作铁律
├── README.md                 # 中英双语说明
├── LICENSE                   # MIT License
├── references/
│   ├── master-console.md     # 主控台手册（status / scan / merge / dispatch / 一句话接管）
│   ├── templates.md          # 完整模式与轻量模式交接模板 + 标准检验报告模板
│   ├── review-and-git.md     # 独立检验规范、R3 熔断、定级校准与 Git Commit/Trailer 规范
│   ├── modes.md              # 完整模式 vs 轻量模式对照与平滑升级指南
│   └── bootstrap/            # init_collab.py 使用的项目骨架模板
└── scripts/
    ├── init_collab.py        # 跨平台项目协作初始化脚本
    ├── sync_tasks_xlsx.py    # 纯 Python 零依赖 CSV -> Excel 生成器
    └── cleanup_worktree.py   # 跨平台三段式 worktree 安全清理脚本
```

---

<a id="english"></a>
## English

**Multi-Agent Panel** is a battle-tested, cross-platform engineering collaboration protocol and toolkit for coordinating multiple AI models and agent platforms (Antigravity, Claude Code, Codex, OpenCode, Trae, Cursor, or web-based LLMs) under a single human lead.

### Key Highlights

- **Two-Layer Architecture**:
  - **Skill Layer (this repo)**: Installed once globally for the Master Console and skill-aware agents.
  - **Project Layer (bootstrapped)**: Generated into each target repository (`AGENTS.md`, `docs/PLAYBOOK.md`, `docs/TASKS.csv`, `docs/MASTER_CONSOLE_STATE.md`, `.gitignore` inbox rules) so even non-skill or web-based AI sessions follow the exact same rules.
- **Dual Modes (`full` / `lite`)**:
  - **Full Mode**: Isolated `git worktree` per task, CSV + styled local Excel state machine, 5-stage handoff templates, human Gates, and 3-phase safe cleanup.
  - **Lite Mode**: Standard branch isolation, lightweight `TASKS.csv`, and 3 streamlined templates for smaller or fast-moving projects.
- **Zero-Commit Parallel Review Inbox (`docs/reviews/inbox/`)**:
  - Dispatch the same commit to multiple independent AI reviewers concurrently. Reviews are written to an ignored local inbox and echoed in full in the reply—zero tracked file edits, zero merge conflicts.
- **Guardrails & Traceability**:
  - Strict path allowlists, structured Git Commit Trailers (`Task`, `Round`, `Agent`, `Role`, `Target-Commit`, `Adopted-Report`), R3 architecture circuit breaker, severity reality calibration, and one-sentence Master Console takeover.
- **Zero-Dependency Cross-Platform Python Scripts (Windows / macOS / Linux)**:
  - `scripts/init_collab.py`: Bootstrap `full` or `lite` collaboration files into any project.
  - `scripts/sync_tasks_xlsx.py`: Generate a styled, filtered `TASKS.xlsx` from `TASKS.csv` using pure Python stdlib.
  - `scripts/cleanup_worktree.py`: 3-phase (dry-run preflight → `--execute` → verify) safe worktree & branch cleanup with symlink/junction protection.

### Quick Start

1. **Install the Skill**: Clone or symlink this repository into your agent platform's skills directory (e.g. `~/.claude/skills/multi-agent-panel`, `~/.codex/skills/multi-agent-panel`, `~/.gemini/antigravity/skills/multi-agent-panel`).
2. **Bootstrap a Project**:
   ```bash
   python scripts/init_collab.py --target /path/to/your-project --mode full --branch main
   ```
3. **Run in Master Console**: Tell any capable session `"你现在是主控台"` (or `"You are now the Master Console"`), and manage work via `status`, `scan`, `dispatch`, and `merge`.

### License

MIT License — see [LICENSE](LICENSE).
