"""Exercise the production CLI with synthetic repos and disposable policy copies."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

controls = Path(__file__).resolve().parent
cases = ["allowed", "staged", "unstaged", "untracked", "deleted", "renamed",
         "committed", "overlap", "suspended", "inactive", "outside custody"]
for case in cases:
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        tree = tmp / "repo"
        tree.mkdir()
        def git(*args):
            return subprocess.check_output(["git", "-C", tree, *args]).decode().strip()
        git("init", "-q", "-b", "ticket")
        git("config", "user.name", "Fixture")
        git("config", "user.email", "fixture@example.invalid")
        git("config", "commit.gpgsign", "false")
        git("config", "core.hooksPath", str(tmp / "no-hooks"))
        shared = tree / "contracts" / "fixture"
        shared.parent.mkdir()
        shared.write_text("original")
        android = tree / "android"
        android.mkdir()
        git("add", "--", "contracts")
        git("commit", "-qm", "base")
        release = dict(owner="antigravity", paths=["android/"], worktree=str(tree),
                       branch="ticket", base=git("rev-parse", "HEAD"), status="active")
        registry = json.loads((controls / "ownership.json").read_text())
        registry["releases"] = [release]
        if case == "allowed":
            (android / "file").write_text("ok")
        if case in ("staged", "unstaged", "committed"):
            shared.write_text("changed")
            if case != "unstaged":
                git("add", "--", "contracts")
            if case == "committed":
                git("commit", "-qm", "unauthorized")
        if case == "untracked":
            (shared.parent / "new").touch()
        if case == "deleted":
            shared.unlink()
        if case == "renamed":
            git("mv", "contracts/fixture", "android/file")
        if case == "overlap":
            registry["releases"].append(dict(release, paths=["Android/ui/"]))
        if case == "outside custody":
            release["paths"] = ["contracts/"]
        if case == "suspended":
            release["status"] = "suspended"
        if case == "inactive":
            registry["releases"] = []
        (tmp / "ownership.json").write_text(json.dumps(registry))
        script = tmp / "check_ownership.py"
        shutil.copyfile(controls / script.name, script)
        result = subprocess.run([sys.executable, script, tree], capture_output=True, text=True)
        observed = (result.stdout + result.stderr).strip()
        expected = {"allowed": "PASS ticket: 1", "overlap": "REJECT overlapping",
                    "outside custody": "REJECT outside custody", "suspended": "REJECT no exclusive",
                    "inactive": "REJECT no exclusive"}.get(case, "REJECT unauthorized: ['contracts/")
        if result.returncode != int(case != "allowed") or not observed.startswith(expected):
            sys.exit(f"FAIL {case}: {result.returncode} {observed}")
        print(f"{case}: {result.returncode} {observed}")
