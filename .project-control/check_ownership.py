"""Run this trusted copy against a ticket worktree. Python standard library."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def git(tree, *args):
    return subprocess.check_output(["git", "-C", tree, *args])


def covers(scope, path):
    scope, path = scope.casefold(), path.casefold()
    return path == scope or (scope.endswith("/") and path.startswith(scope))


def validate(registry, tree):
    policy = json.loads(Path(registry).read_text(encoding="utf-8-sig"))
    for group in ("custody", "releases"):
        scopes = []
        for row in policy[group]:
            for scope in row["paths"]:
                parts = scope.removesuffix("/").split("/")
                if any(p in ("", ".", "..") or p.endswith((" ", ".")) for p in parts) or any(c in scope for c in '\\:*?"<>|'):
                    raise ValueError(f"invalid scope {scope}")
                if any(covers(old, scope) or covers(scope, old) or
                       old.rstrip("/").casefold() == scope.rstrip("/").casefold() for old in scopes):
                    raise ValueError(f"overlapping {group}: {scope}")
                scopes.append(scope)
    branch = git(tree, "symbolic-ref", "--short", "HEAD").decode().strip()
    root = Path(os.fsdecode(git(tree, "rev-parse", "--show-toplevel").rstrip())).resolve()
    releases = []
    for row in policy["releases"]:
        for scope in row["paths"]:
            if not any(covers(s, scope) for r in policy["custody"] if r["owner"] == row["owner"] for s in r["paths"]):
                raise ValueError(f"outside custody: {scope}")
        if row["branch"] == branch and Path(row["worktree"]).resolve() == root:
            releases.append(row)
    if len(releases) != 1 or releases[0]["status"] != "active":
        raise ValueError(f"no exclusive active release for {branch}")
    row = releases[0]
    base = row["base"]
    git(root, "merge-base", "--is-ancestor", base, "HEAD")
    paths = set()
    # Disable rename detection so both endpoints always appear.
    for args in [("diff", base, "HEAD"), ("diff", "--cached"), ("diff",)]:
        data = git(root, *args, "--name-only", "--no-renames", "-z", "--")
        paths.update(os.fsdecode(p) for p in data.split(b"\0") if p)
    data = git(root, "ls-files", "--others", "--exclude-standard", "-z")
    paths.update(os.fsdecode(p) for p in data.split(b"\0") if p)
    denied = sorted(p for p in paths if not any(covers(s, p) for s in row["paths"]))
    if denied:
        raise ValueError("unauthorized: " + repr(denied))
    print(f"PASS {branch}: {len(paths)} changed paths")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("tree")
    args = parser.parse_args()
    try:
        validate(Path(__file__).with_name("ownership.json"), args.tree)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"REJECT {exc}")
