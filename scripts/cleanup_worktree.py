#!/usr/bin/env python3
"""
跨平台（Windows / macOS / Linux）worktree 与已合并分支三段式安全清理脚本：
1. 预检（默认只读，不删除任何文件）
2. 执行（显式传入 --execute，且仅在预检通过时运行）
3. 复核（再次只读运行，确认 PhysicalStatus=Absent, RegistrationStatus=Absent, BranchStatus=Absent）

用法：
    python scripts/cleanup_worktree.py --repo /path/to/repo --worktree /path/to/wt --branch feat/x --allowed-root /path/to/worktrees
    python scripts/cleanup_worktree.py --repo /path/to/repo --worktree /path/to/wt --branch feat/x --allowed-root /path/to/worktrees --execute
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class CleanupResult:
    success: bool
    mode: str
    repository_path: str
    worktree_path: str
    branch: str | None
    integration_ref: str
    physical_status: str
    registration_status: str
    branch_status: str
    approved_ignored_paths: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    actions: list[str] = field(default_factory=list)


def _win_long_path(abs_p: str) -> str:
    import ctypes

    buf = ctypes.create_unicode_buffer(32768)
    length = ctypes.windll.kernel32.GetLongPathNameW(abs_p, buf, len(buf))
    if 0 < length < len(buf):
        return buf.value
    # If leaf doesn't exist yet (e.g. post-cleanup verify), expand nearest existing ancestor
    cur = Path(abs_p)
    tail: list[str] = []
    while cur.parent != cur and not cur.exists():
        tail.append(cur.name)
        cur = cur.parent
    if cur.exists():
        length = ctypes.windll.kernel32.GetLongPathNameW(str(cur), buf, len(buf))
        if 0 < length < len(buf):
            expanded = Path(buf.value)
            for part in reversed(tail):
                expanded = expanded / part
            return str(expanded)
    return abs_p


def normalize_path(p: Path) -> Path:
    abs_p = os.path.abspath(os.path.expanduser(str(p)))
    if os.name == "nt":
        try:
            abs_p = _win_long_path(abs_p)
        except Exception:
            pass
    return Path(abs_p)


def is_reparse_or_symlink(p: Path) -> bool:
    if p.is_symlink():
        return True
    try:
        st = p.lstat()
        # Windows reparse point (junction / symlink)
        if hasattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT") and hasattr(st, "st_file_attributes"):
            if st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                return True
    except OSError:
        return False
    return False


def is_strictly_within(child: Path, parent: Path) -> bool:
    c = normalize_path(child)
    p = normalize_path(parent)
    if os.name == "nt":
        c_str = str(c).lower()
        p_str = str(p).lower()
        if c_str == p_str:
            return False
        return c_str.startswith(p_str.rstrip("\\") + "\\")
    if c == p:
        return False
    try:
        c.relative_to(p)
        return True
    except ValueError:
        return False


def paths_equal(a: Path, b: Path) -> bool:
    na = str(normalize_path(a))
    nb = str(normalize_path(b))
    if os.name == "nt":
        return na.lower() == nb.lower()
    return na == nb


def run_git(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    cmd = ["git"]
    if cwd is not None:
        cmd.extend(["-C", str(cwd)])
    cmd.extend(args)
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def detect_integration_ref(repo: Path, requested: str | None) -> str | None:
    if requested:
        res = run_git(["rev-parse", "--verify", f"{requested}^{{commit}}"], cwd=repo)
        return requested if res.returncode == 0 else None
    for candidate in ("refs/heads/main", "refs/heads/master"):
        res = run_git(["rev-parse", "--verify", f"{candidate}^{{commit}}"], cwd=repo)
        if res.returncode == 0:
            return candidate
    return None


def parse_worktrees(repo: Path) -> list[dict[str, str]]:
    res = run_git(["worktree", "list", "--porcelain"], cwd=repo)
    if res.returncode != 0:
        raise RuntimeError(f"git worktree list failed: {res.stderr.strip()}")
    entries: list[dict[str, str]] = []
    current: dict[str, str] = {}
    for line in res.stdout.splitlines():
        if not line.strip():
            if current:
                entries.append(current)
                current = {}
            continue
        if " " in line:
            k, v = line.split(" ", 1)
            current[k] = v
        else:
            current[line] = "true"
    if current:
        entries.append(current)
    return entries


def check_no_symlinks_between(target: Path, stop_at: Path) -> str | None:
    cur = normalize_path(target)
    stop = normalize_path(stop_at)
    while True:
        if cur.exists() and is_reparse_or_symlink(cur):
            return f"Refusing to operate on symlink/reparse point: {cur}"
        if paths_equal(cur, stop):
            break
        parent = cur.parent
        if parent == cur:
            break
        cur = parent
    return None


def remove_approved_ignored(worktree: Path, rel_paths: list[str], errors: list[str], actions: list[str]) -> None:
    for rel in rel_paths:
        target = normalize_path(worktree / rel)
        if not is_strictly_within(target, worktree):
            errors.append(f"Approved ignored path escapes worktree: {rel}")
            continue
        sym_err = check_no_symlinks_between(target, worktree)
        if sym_err:
            errors.append(sym_err)
            continue
        if not target.exists():
            continue
        try:
            if target.is_dir():
                shutil.rmtree(target)
            else:
                target.unlink()
            actions.append(f"Removed approved ignored path: {rel}")
        except OSError as exc:
            errors.append(f"Failed to remove approved ignored path {rel}: {exc}")


def cleanup_worktree(
    repo_path: Path,
    worktree_path: Path,
    allowed_roots: list[Path],
    branch: str | None = None,
    integration_ref: str | None = None,
    approved_ignored: list[str] | None = None,
    execute: bool = False,
) -> CleanupResult:
    repo = normalize_path(repo_path)
    wt = normalize_path(worktree_path)
    roots = [normalize_path(r) for r in allowed_roots]
    approved = list(approved_ignored or [])
    errors: list[str] = []
    actions: list[str] = []

    # 1. Validate repo & integration ref
    if not repo.is_dir():
        errors.append(f"Repository path does not exist: {repo}")
    else:
        git_chk = run_git(["rev-parse", "--is-inside-work-tree"], cwd=repo)
        if git_chk.returncode != 0 or git_chk.stdout.strip() != "true":
            errors.append(f"Not a valid git repository: {repo}")

    resolved_ref = detect_integration_ref(repo, integration_ref) if not errors else (integration_ref or "refs/heads/main")
    if not errors and resolved_ref is None:
        errors.append(f"Integration ref not found: {integration_ref or 'refs/heads/main|master'}")
        resolved_ref = integration_ref or "refs/heads/main"

    # 2. Boundary & symlink safety checks
    if paths_equal(wt, repo):
        errors.append("Refusing to clean the main repository directory itself.")

    matched_root = next((r for r in roots if is_strictly_within(wt, r)), None)
    if matched_root is None:
        errors.append(f"Worktree path {wt} is not strictly within any --allowed-root.")
    else:
        sym_err = check_no_symlinks_between(wt, matched_root)
        if sym_err:
            errors.append(sym_err)

    for rel in approved:
        if any(ch in rel for ch in ("*", "?", "[")) or Path(rel).is_absolute():
            errors.append(f"Approved ignored path must be an exact relative path without wildcards: {rel}")

    # 3. Inspect physical, registration, and branch states
    physical_present = wt.exists()
    physical_status = "Present" if physical_present else "Absent"

    registered_entry: dict[str, str] | None = None
    if not errors:
        try:
            for entry in parse_worktrees(repo):
                ep = entry.get("worktree")
                if ep and paths_equal(Path(ep), wt):
                    registered_entry = entry
                    break
        except RuntimeError as exc:
            errors.append(str(exc))

    registration_status = "Registered" if registered_entry is not None else "Absent"

    branch_status = "NotRequested"
    branch_ref = f"refs/heads/{branch}" if branch else None
    if branch and not errors:
        b_chk = run_git(["show-ref", "--verify", branch_ref], cwd=repo)
        branch_status = "Present" if b_chk.returncode == 0 else "Absent"
        if branch_status == "Present":
            anc = run_git(["merge-base", "--is-ancestor", branch_ref, resolved_ref], cwd=repo)
            if anc.returncode != 0:
                errors.append(f"Branch '{branch}' is NOT merged into '{resolved_ref}'.")

    # 4. Inspect worktree cleanliness if present
    if physical_present and not errors:
        if registered_entry is None:
            errors.append(
                f"Directory {wt} exists on disk but is not registered in git worktree list; "
                "refusing automatic cleanup of unregistered directory."
            )
        else:
            st = run_git(["status", "--porcelain=v1", "--ignored=matching"], cwd=wt)
            if st.returncode != 0:
                errors.append(f"Failed to check git status in worktree: {st.stderr.strip()}")
            else:
                norm_approved = {p.replace("\\", "/").rstrip("/") for p in approved}
                for line in st.stdout.splitlines():
                    if len(line) < 4:
                        continue
                    code = line[:2]
                    rel_path = line[3:].strip().strip('"')
                    norm_rel = rel_path.replace("\\", "/").rstrip("/")
                    if code == "!!":
                        if norm_rel not in norm_approved:
                            errors.append(f"Unapproved ignored path in worktree: {rel_path}")
                    else:
                        errors.append(f"Uncommitted/untracked change in worktree ({code}): {rel_path}")

            if branch and registered_entry.get("branch") and registered_entry["branch"] != branch_ref:
                errors.append(
                    f"Worktree is on {registered_entry['branch']}, expected {branch_ref}."
                )

    # 5. Execute if requested and preflight passed
    mode = "Execute" if execute else "DryRun"
    if execute and not errors:
        if physical_present and approved:
            remove_approved_ignored(wt, approved, errors, actions)

        if not errors and registered_entry is not None:
            rm = run_git(["worktree", "remove", str(wt)], cwd=repo)
            if rm.returncode != 0:
                errors.append(f"git worktree remove failed: {rm.stderr.strip()}")
            else:
                actions.append(f"Removed git worktree: {wt}")
            run_git(["worktree", "prune"], cwd=repo)

        if not errors and branch and branch_status == "Present":
            bd = run_git(["branch", "-d", branch], cwd=repo)
            if bd.returncode != 0:
                errors.append(f"git branch -d {branch} failed: {bd.stderr.strip()}")
            else:
                actions.append(f"Deleted merged branch: {branch}")

        # Re-evaluate post-execution statuses
        physical_status = "Present" if wt.exists() else "Absent"
        try:
            still_reg = any(
                entry.get("worktree") and paths_equal(Path(entry["worktree"]), wt)
                for entry in parse_worktrees(repo)
            )
            registration_status = "Registered" if still_reg else "Absent"
        except RuntimeError:
            pass
        if branch:
            b_chk = run_git(["show-ref", "--verify", branch_ref], cwd=repo)
            branch_status = "Present" if b_chk.returncode == 0 else "Absent"

    return CleanupResult(
        success=(len(errors) == 0),
        mode=mode,
        repository_path=str(repo),
        worktree_path=str(wt),
        branch=branch,
        integration_ref=resolved_ref or "",
        physical_status=physical_status,
        registration_status=registration_status,
        branch_status=branch_status,
        approved_ignored_paths=approved,
        errors=errors,
        actions=actions,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cross-platform 3-phase safe git worktree and merged-branch cleanup."
    )
    parser.add_argument("--repo", type=Path, required=True, help="Main repository path")
    parser.add_argument("--worktree", type=Path, required=True, help="Target worktree path")
    parser.add_argument(
        "--allowed-root",
        type=Path,
        action="append",
        required=True,
        help="Allowed parent root directory containing worktrees (repeatable)",
    )
    parser.add_argument("--branch", type=str, default=None, help="Merged branch name to delete")
    parser.add_argument(
        "--integration-ref",
        type=str,
        default=None,
        help="Integration ref (default: auto-detect refs/heads/main or refs/heads/master)",
    )
    parser.add_argument(
        "--approve-ignored",
        action="append",
        default=[],
        help="Exact relative path of an approved ignored entry (no wildcards)",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually perform cleanup after preflight passes (default is dry-run preflight)",
    )
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    result = cleanup_worktree(
        repo_path=args.repo,
        worktree_path=args.worktree,
        allowed_roots=args.allowed_root,
        branch=args.branch,
        integration_ref=args.integration_ref,
        approved_ignored=args.approve_ignored,
        execute=args.execute,
    )

    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    else:
        for k, v in asdict(result).items():
            print(f"{k}: {v}")

    return 0 if result.success else 1


if __name__ == "__main__":
    raise SystemExit(main())
