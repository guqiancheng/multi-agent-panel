#!/usr/bin/env python3
"""
将 multi-agent-panel 协作体系（第 2 层项目契约）初始化到目标仓库。
支持 full（完整模式）与 lite（轻量模式），跨平台支持 Windows / macOS / Linux。

用法：
    python scripts/init_collab.py --target /path/to/project --mode full --branch main
    python scripts/init_collab.py --target /path/to/project --mode lite
"""
from __future__ import annotations

import argparse
import datetime as _dt
import shutil
import subprocess
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
BOOTSTRAP_DIR = SKILL_ROOT / "references" / "bootstrap"


def detect_default_branch(target: Path) -> str:
    """Detect current branch or existing main/master in target git repo."""
    if not (target / ".git").exists():
        return "main"
    try:
        res = subprocess.run(
            ["git", "-C", str(target), "symbolic-ref", "--short", "HEAD"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip()
        for candidate in ("main", "master"):
            chk = subprocess.run(
                ["git", "-C", str(target), "show-ref", "--verify", f"refs/heads/{candidate}"],
                capture_output=True,
                text=True,
                check=False,
            )
            if chk.returncode == 0:
                return candidate
    except OSError:
        pass
    return "main"


def render_template(template_name: str, replacements: dict[str, str]) -> str:
    content = (BOOTSTRAP_DIR / template_name).read_text(encoding="utf-8")
    for key, value in replacements.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


def write_if_allowed(dest: Path, content: str, force: bool, actions: list[str]) -> None:
    if dest.exists() and not force:
        actions.append(f"SKIP (exists): {dest}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8", newline="\n")
    actions.append(f"WRITE: {dest}")


def append_gitignore(target: Path, actions: list[str]) -> None:
    snippet = (BOOTSTRAP_DIR / "gitignore.snippet").read_text(encoding="utf-8").strip()
    gitignore_path = target / ".gitignore"
    marker = "docs/reviews/inbox/"
    if gitignore_path.exists():
        existing = gitignore_path.read_text(encoding="utf-8")
        if marker in existing:
            actions.append(f"SKIP (.gitignore already contains {marker}): {gitignore_path}")
            return
        separator = "" if existing.endswith("\n") or existing == "" else "\n"
        gitignore_path.write_text(f"{existing}{separator}\n{snippet}\n", encoding="utf-8", newline="\n")
        actions.append(f"UPDATE: {gitignore_path}")
    else:
        gitignore_path.write_text(f"{snippet}\n", encoding="utf-8", newline="\n")
        actions.append(f"WRITE: {gitignore_path}")


def copy_helper_scripts(target: Path, force: bool, actions: list[str]) -> None:
    scripts_dir = target / "scripts"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    for script_name in ("sync_tasks_xlsx.py", "cleanup_worktree.py"):
        src = SKILL_ROOT / "scripts" / script_name
        dest = scripts_dir / script_name
        if dest.exists() and not force:
            actions.append(f"SKIP (exists): {dest}")
            continue
        shutil.copy2(src, dest)
        actions.append(f"COPY: {dest}")


def init_collab(
    target: Path,
    mode: str = "full",
    branch: str | None = None,
    project_name: str | None = None,
    max_worktrees: int = 10,
    force: bool = False,
) -> list[str]:
    target = target.resolve()
    target.mkdir(parents=True, exist_ok=True)

    resolved_branch = branch or detect_default_branch(target)
    resolved_name = project_name or target.name
    today = _dt.date.today().isoformat()

    replacements = {
        "PROJECT_NAME": resolved_name,
        "MAIN_BRANCH": resolved_branch,
        "MAX_WORKTREES": str(max_worktrees),
        "DATE": today,
        "MODE": mode,
    }

    actions: list[str] = []
    write_if_allowed(
        target / "AGENTS.md",
        render_template(f"AGENTS.{mode}.template.md", replacements),
        force=force,
        actions=actions,
    )
    write_if_allowed(
        target / "docs" / "PLAYBOOK.md",
        render_template(f"PLAYBOOK.{mode}.template.md", replacements),
        force=force,
        actions=actions,
    )
    write_if_allowed(
        target / "docs" / "MASTER_CONSOLE_STATE.md",
        render_template("MASTER_CONSOLE_STATE.template.md", replacements),
        force=force,
        actions=actions,
    )
    # Never overwrite TASKS.csv unless explicitly forced (to protect existing state)
    write_if_allowed(
        target / "docs" / "TASKS.csv",
        render_template("TASKS.template.csv", replacements),
        force=force,
        actions=actions,
    )
    append_gitignore(target, actions)

    if mode == "full":
        copy_helper_scripts(target, force=force, actions=actions)

    return actions


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bootstrap multi-agent-panel collaboration files into a target repository."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.cwd(),
        help="Target project directory (default: current working directory)",
    )
    parser.add_argument(
        "--mode",
        choices=("full", "lite"),
        default="full",
        help="Collaboration mode: full (worktrees + Excel + 5 templates) or lite (branches + 3 templates)",
    )
    parser.add_argument(
        "--branch",
        type=str,
        default=None,
        help="Main integration branch name (default: auto-detect or main)",
    )
    parser.add_argument(
        "--project-name",
        type=str,
        default=None,
        help="Project display name (default: target directory name)",
    )
    parser.add_argument(
        "--max-worktrees",
        type=int,
        default=10,
        help="Max concurrent worktrees in full mode (default: 10)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing AGENTS.md / PLAYBOOK.md / scripts if already present",
    )
    args = parser.parse_args()

    actions = init_collab(
        target=args.target,
        mode=args.mode,
        branch=args.branch,
        project_name=args.project_name,
        max_worktrees=args.max_worktrees,
        force=args.force,
    )
    for line in actions:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
