from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from cleanup_worktree import cleanup_worktree  # noqa: E402
from init_collab import init_collab  # noqa: E402
from sync_tasks_xlsx import sync_tasks_xlsx  # noqa: E402


def git(cwd: Path, *args: str) -> str:
    res = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout.strip()


class MultiAgentPanelTests(unittest.TestCase):
    def test_init_collab_full_and_lite_and_xlsx(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            full_dir = Path(tmp) / "proj-full"
            full_dir.mkdir()
            actions = init_collab(full_dir, mode="full", branch="main", project_name="DemoFull")
            self.assertTrue((full_dir / "AGENTS.md").is_file())
            self.assertTrue((full_dir / "docs" / "PLAYBOOK.md").is_file())
            self.assertTrue((full_dir / "docs" / "TASKS.csv").is_file())
            self.assertTrue((full_dir / "docs" / "MASTER_CONSOLE_STATE.md").is_file())
            self.assertTrue((full_dir / "scripts" / "sync_tasks_xlsx.py").is_file())
            self.assertTrue((full_dir / "scripts" / "cleanup_worktree.py").is_file())
            self.assertIn("docs/reviews/inbox/", (full_dir / ".gitignore").read_text(encoding="utf-8"))
            self.assertTrue(any(a.startswith("WRITE:") for a in actions))

            # Idempotent second run should skip existing files
            actions2 = init_collab(full_dir, mode="full", branch="main", project_name="DemoFull")
            self.assertTrue(all(a.startswith("SKIP") for a in actions2))

            # Append a task row and test sync_tasks_xlsx
            csv_path = full_dir / "docs" / "TASKS.csv"
            with csv_path.open("a", encoding="utf-8", newline="") as f:
                f.write("T-1,M1,核心模块,示例任务,src/,feat/t-1,ModelA,ModelB,开发中,R1,abc1234,,,否\n")
            xlsx_path = full_dir / "docs" / "TASKS.xlsx"
            sync_tasks_xlsx(csv_path, xlsx_path)
            self.assertTrue(xlsx_path.is_file())
            with zipfile.ZipFile(xlsx_path, "r") as zf:
                self.assertIn("xl/worksheets/sheet1.xml", zf.namelist())
                sheet = zf.read("xl/worksheets/sheet1.xml").decode("utf-8")
                self.assertIn("示例任务", sheet)

            # Lite mode should not copy worktree scripts
            lite_dir = Path(tmp) / "proj-lite"
            lite_dir.mkdir()
            init_collab(lite_dir, mode="lite", branch="master", project_name="DemoLite")
            self.assertTrue((lite_dir / "AGENTS.md").is_file())
            self.assertFalse((lite_dir / "scripts" / "cleanup_worktree.py").exists())
            self.assertIn("轻量模式", (lite_dir / "AGENTS.md").read_text(encoding="utf-8"))

    def test_cleanup_worktree_three_phase_safety(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo = tmp_path / "repo"
            wt_root = tmp_path / "worktrees"
            wt_root.mkdir()
            repo.mkdir()

            git(repo, "init", "-b", "main")
            git(repo, "config", "user.email", "test@example.com")
            git(repo, "config", "user.name", "Tester")
            init_collab(repo, mode="full", branch="main")
            (repo / "app.txt").write_text("base\n", encoding="utf-8")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "chore(main): init")

            wt = wt_root / "task-1"
            git(repo, "worktree", "add", str(wt), "-b", "feat/task-1", "main")
            (wt / "app.txt").write_text("feature\n", encoding="utf-8")
            git(wt, "add", "app.txt")
            git(wt, "commit", "-m", "feat(T-1): update app")

            # 1. Unmerged branch must fail preflight
            res_unmerged = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                execute=False,
            )
            self.assertFalse(res_unmerged.success)
            self.assertTrue(any("NOT merged" in e for e in res_unmerged.errors))

            # Merge into main
            git(repo, "merge", "--no-ff", "feat/task-1", "-m", "merge(T-1): merge task-1")

            # 2. Boundary violation (equal to allowed_root) must fail
            res_boundary = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt_root,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                execute=False,
            )
            self.assertFalse(res_boundary.success)

            # 3. Ignored file in inbox must block unless explicitly approved
            inbox = wt / "docs" / "reviews" / "inbox"
            inbox.mkdir(parents=True)
            (inbox / "T-1-R1-reviewer-120000.md").write_text("# report", encoding="utf-8")

            res_ignored = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                execute=False,
            )
            self.assertFalse(res_ignored.success)
            self.assertIn("Unapproved ignored path", " | ".join(res_ignored.errors))

            # 4. Dry-run preflight with approved ignored path succeeds and keeps worktree
            res_preflight = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                approved_ignored=["docs/reviews/inbox/"],
                execute=False,
            )
            self.assertTrue(res_preflight.success, res_preflight.errors)
            self.assertEqual(res_preflight.physical_status, "Present")
            self.assertEqual(res_preflight.registration_status, "Registered")

            # 5. Execute cleanup
            res_exec = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                approved_ignored=["docs/reviews/inbox/"],
                execute=True,
            )
            self.assertTrue(res_exec.success, res_exec.errors)
            self.assertEqual(res_exec.physical_status, "Absent")
            self.assertEqual(res_exec.registration_status, "Absent")
            self.assertEqual(res_exec.branch_status, "Absent")

            # 6. Verify (read-only) confirms all Absent
            res_verify = cleanup_worktree(
                repo_path=repo,
                worktree_path=wt,
                allowed_roots=[wt_root],
                branch="feat/task-1",
                execute=False,
            )
            self.assertTrue(res_verify.success, res_verify.errors)
            self.assertEqual(res_verify.physical_status, "Absent")
            self.assertEqual(res_verify.registration_status, "Absent")
            self.assertEqual(res_verify.branch_status, "Absent")


if __name__ == "__main__":
    unittest.main()
