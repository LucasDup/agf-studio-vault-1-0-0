#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Save the vault's work in git, with the user's consent (knowledge/scripts.md, new 12; D70, G-017).

Commands:
  status                                     the vault's git state: repository, branch, modified artefact files,
                                             conflict markers, operation in progress, identity
  save --message <text>                      commits the modified artefact files (`product-knowledge/`, `product-delivery/`, `inbox/`)
                                             on the current branch, in practice the main branch (D78); never a new branch
  save --paths <p> [<p> …] --message <text> (G-216) likewise, but stages only the changed files equal to or under the named paths
                                             (relative to the vault, or absolute); the other changes stay as they are; a path that matches
                                             no changed file refuses the save (exit 1, nothing committed); `status --paths` lists them as `selected`
  save --installation --message <text>       (D83) likewise commits the files the installation wrote (list from
                                             `setup.py status`, field `installation`); never `agf-method/.env`, the logs, the sessions,
                                             the cache or any `__pycache__` file, even if `.gitignore` does not ignore them: they are listed in `excluded`; the `__pycache__`
                                             files the vault already tracks are untracked (kept on disk), listed in `untracked`
  init                                       (D83) runs `git init -b main` when the folder is not a git repository
  history <id|path>                          (G-144) the commits that touched one artefact file, newest first, following renames:
                                             `commits` with commit, date (ISO 8601), author, subject and the path the file had then
  diff <path> <rev> <rev>                    (G-144) the unified diff of one file between two revisions, as text in `diff`
                                             with `from` and `to` echoed; empty when the file did not change

Never push, merge, rebase, force or `--no-verify`; never `git add -A`: files are staged one by one.
Nothing outside `product-knowledge/`, `product-delivery/` and `inbox/` is staged (not `agf-method/`, nor the logs, nor the sessions).
The vault is the nearest folder, from the current folder upwards, that contains agf-method/ (option --vault to force it).
Prints a JSON object; exit code 0, 1 (invalid input or git failure), 3 (not a git repository), 4 (conflict marker),
5 (merge or rebase in progress), 6 (no git identity), 7 (nothing to commit) or 2 (usage).
Error messages are in English: the skill tells them to the user in French.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import setup as agf_setup
import vault as vl

sys.dont_write_bytecode = True

OPERATION_FILES = ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply")


class GitError(Exception):
    def __init__(self, message: str, code: int = 1):
        super().__init__(message)
        self.code = code


def git(vault: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    done = subprocess.run(
        ["git", "-C", str(vault), *args], capture_output=True, text=True, stdin=subprocess.DEVNULL, check=False
    )
    if check and done.returncode != 0:
        raise GitError(f"git {args[0]} failed: {(done.stderr or done.stdout).strip()}")
    return done


def top_level(vault: Path) -> Path:
    done = git(vault, "rev-parse", "--show-toplevel", check=False)
    if done.returncode != 0:
        raise GitError("this folder is not a git repository", 3)
    return Path(done.stdout.strip())


def current_branch(vault: Path) -> str:
    return git(vault, "symbolic-ref", "--short", "-q", "HEAD", check=False).stdout.strip()


def operation_in_progress(vault: Path) -> bool:
    for name in OPERATION_FILES:
        path = git(vault, "rev-parse", "--git-path", name).stdout.strip()
        if (vault / path).exists() or Path(path).exists():
            return True
    return False


def has_identity(vault: Path) -> bool:
    return all(git(vault, "config", key, check=False).stdout.strip() for key in ("user.name", "user.email"))


def changed_files(vault: Path, root: Path) -> list[Path]:
    """Absolute paths of the files changed under the vault's artefact folders and its inbox (git ignores the rest of it)."""
    folders = [str(vault / folder) for folder in (*vl.VAULT_FOLDERS, vl.INBOX_FOLDER) if (vault / folder).is_dir()]
    if not folders:
        return []
    files = parse_status(git(vault, "status", "--porcelain=v1", "-z", "-uall", "--", *folders).stdout, root)
    return [p for p in files if not agf_setup.is_never_saved(p.relative_to(vault.resolve()).as_posix())]


def parse_status(out: str, root: Path) -> list[Path]:
    entries = out.split("\0")
    files: list[Path] = []
    i = 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        files.append(root / path)
        if status[0] in "RC":
            # The origin of a rename follows as its own field: it is saved too, so the commit holds the rename whole.
            files.append(root / entries[i])
            i += 1
    return files


def installation_files(vault: Path, root: Path) -> tuple[list[Path], list[Path]]:
    """The changed files under the installation's paths (from setup.py), and the ones never saved (.env, logs, sessions, cache)."""
    paths = [str(vault / name) for name in agf_setup.installation_paths(vault) if (vault / name).exists()]
    if not paths:
        return [], []
    files = parse_status(git(vault, "status", "--porcelain=v1", "-z", "-uall", "--", *paths).stdout, root)
    excluded = [p for p in files if agf_setup.is_never_saved(p.relative_to(vault.resolve()).as_posix())]
    return [p for p in files if p not in excluded], excluded


def tracked_bytecode(vault: Path, root: Path) -> list[Path]:
    """The __pycache__ files git already tracks under the installation's own paths, never the application's (G-069)."""
    paths = [str(vault / name) for name in agf_setup.installation_paths(vault)]
    if not paths:
        return []
    out = git(vault, "ls-files", "-z", "--", *paths).stdout
    return [root / n for n in out.split("\0") if n and "__pycache__" in n.split("/")]


def conflict_files(files: list[Path]) -> list[Path]:
    found = []
    for path in files:
        try:
            if path.is_file() and vl.find_conflict_markers(vl.read_text(path)):
                found.append(path)
        except (OSError, UnicodeDecodeError):
            continue
    return found


def select_paths(vault: Path, root: Path, files: list[Path], paths: list[str]) -> list[Path]:
    """The changed files equal to or under one of the named paths; a path matching none is an error."""
    chosen: list[Path] = []
    for name in paths:
        wanted = Path(name) if Path(name).is_absolute() else vault / name
        wanted = wanted.resolve() if wanted.exists() else wanted.parent.resolve() / wanted.name
        hits = [p for p in files if p.resolve() == wanted or wanted in p.resolve().parents or p == wanted]
        if not hits:
            raise GitError(f"--paths: no change under {name}: nothing was committed")
        chosen.extend(p for p in hits if p not in chosen)
    return chosen


def state(vault: Path, paths: list[str] | None = None) -> dict[str, Any]:
    root = top_level(vault)
    branch = current_branch(vault)
    files = changed_files(vault, root)
    selected = {}
    if paths:
        selected = {"selected": sorted(p.relative_to(root).as_posix() for p in select_paths(vault, root, files, paths))}
    return {
        **selected,
        "in_repo": True,
        "branch": branch,
        "changed": sorted(p.relative_to(root).as_posix() for p in files),
        "installation_changed": sorted(p.relative_to(root).as_posix() for p in installation_files(vault, root)[0]),
        "conflict_markers": sorted(p.relative_to(root).as_posix() for p in conflict_files(files)),
        "operation_in_progress": operation_in_progress(vault),
        "identity": has_identity(vault),
    }


def save(vault: Path, message: str, installation: bool = False, paths: list[str] | None = None) -> dict[str, Any]:
    root = top_level(vault)
    current = current_branch(vault)
    if not current:
        raise GitError("HEAD is detached: switch to a branch first")
    if operation_in_progress(vault):
        raise GitError("a merge, a rebase or a cherry-pick is in progress", 5)
    if not has_identity(vault):
        raise GitError("no git identity is configured (user.name and user.email)", 6)
    excluded: list[Path] = []
    untracked: list[Path] = []
    if installation:
        files, excluded = installation_files(vault, root)
        untracked = tracked_bytecode(vault, root)
        files = [*files, *(p for p in untracked if p not in files)]
    else:
        files = changed_files(vault, root)
        if paths and files:
            files = select_paths(vault, root, files, paths)
    if not files:
        raise GitError(
            "nothing to commit under "
            + ("the installation's files" if installation else "the artefact folders and the inbox"),
            7,
        )
    marked = conflict_files(files)
    if marked:
        raise GitError(f"conflict markers in: {', '.join(p.relative_to(root).as_posix() for p in marked)}", 4)
    result = commit(vault, root, files, message, untracked)
    if installation:
        result["untracked"] = sorted(p.relative_to(root).as_posix() for p in untracked)
        result["excluded"] = sorted(p.relative_to(root).as_posix() for p in excluded)
    return result


def case_rename_origins(vault: Path, root: Path, files: list[Path]) -> set[str]:
    """The old names, relative to the repository, of renames that only change the case of a file name.

    On a case-insensitive file system both spellings are listed as changed and both exist on disk, as the same file;
    the old one is the one the index no longer holds."""
    spellings: dict[str, list[str]] = {}
    for p in files:
        name = p.relative_to(root).as_posix()
        spellings.setdefault(name.lower(), []).append(name)
    twins = [names for names in spellings.values() if len(names) > 1]
    twins = [names for names in twins if all((root / n).exists() for n in names) and same_file(root, names)]
    if not twins:
        return set()
    tracked = {n for n in git(vault, "ls-files", "-z").stdout.split("\0") if n}
    return {n for names in twins for n in names if n not in tracked and any(m in tracked for m in names)}


def same_file(root: Path, names: list[str]) -> bool:
    return all((root / names[0]).samefile(root / n) for n in names[1:])


def commit(
    vault: Path, root: Path, files: list[Path], message: str, untrack: list[Path] | None = None
) -> dict[str, Any]:
    kept = {str(p) for p in untrack or []}  # tracked files to remove from the index and keep on disk
    case_origins = case_rename_origins(vault, root, files)
    if case_origins:
        # On a case-insensitive file system the origin of a case-only rename is an alias of the new name: git refuses both
        # in one pathspec, so only the new name is added and the whole index is committed (G-108).
        files = [p for p in files if p.relative_to(root).as_posix() not in case_origins]
    if kept or case_origins:
        # Committing the whole index: refuse when the user staged anything else by hand.
        mine = {p.relative_to(root).as_posix() for p in files} | case_origins
        staged = git(vault, "diff", "--cached", "--name-only", "--no-renames", "-z").stdout.split("\0")
        if any(n and n not in mine for n in staged):
            raise GitError("other changes are staged: unstage them or commit them first, nothing was committed")
    names = [str(p) for p in files]
    present = [n for n in names if Path(n).exists() and n not in kept]
    gone = [n for n in names if not Path(n).exists() or n in kept]  # deleted, untracked, or the origin of a rename
    if present:
        git(vault, "add", "--", *present)
    if gone:
        git(vault, "rm", "-q", "--cached", "--ignore-unmatch", "--", *gone)
    # A path-limited commit would re-add an untracked file still on disk, so untracking commits the whole index.
    git(
        vault, "commit", "-m", message, *([] if kept or case_origins else ["--", *names])
    )  # no --no-verify: a hook that refuses is reported as is
    return {
        "branch": current_branch(vault),
        "commit": git(vault, "rev-parse", "--short", "HEAD").stdout.strip(),
        "files": sorted(p.relative_to(root).as_posix() for p in files),
    }


def init(vault: Path) -> dict[str, Any]:
    if git(vault, "rev-parse", "--show-toplevel", check=False).returncode == 0:
        return {"initialized": False}
    git(vault, "init", "-q", "-b", "main")
    return {"initialized": True}


def resolve_path(vault: Path, target: str) -> Path:
    """A file of the vault named by a path (relative to the vault, or absolute) or by an artefact ID."""
    given = Path(target)
    candidate = given if given.is_absolute() else vault / given
    if candidate.is_file() or candidate.parent.is_dir() and target.endswith(".md"):
        return candidate
    try:
        found = vl.Vault(vault).find(target)
    except vl.VaultError as error:
        raise GitError(str(error)) from error
    if found is None:
        raise GitError(f"no artefact with the ID or the path {target}")
    return found.path


def history(vault: Path, target: str) -> dict[str, Any]:
    root = top_level(vault)
    path = resolve_path(vault, target)
    done = git(
        vault,
        "log",
        "--follow",
        "--name-only",
        "--format=%x1e%h%x1f%aI%x1f%an%x1f%s",
        "--",
        str(path),
    )
    commits = []
    for record in done.stdout.split("\x1e")[1:]:
        head, _, names = record.partition("\n")
        short, date, author, subject = head.split("\x1f", 3)
        files = [n for n in names.split("\n") if n]
        commits.append(
            {"commit": short, "date": date, "author": author, "subject": subject, "path": files[0] if files else ""}
        )
    return {"path": path.resolve().relative_to(root.resolve()).as_posix(), "commits": commits}


def diff(vault: Path, target: str, old: str, new: str) -> dict[str, Any]:
    root = top_level(vault)
    path = resolve_path(vault, target)
    for rev in (old, new):
        if git(vault, "rev-parse", "--verify", "-q", f"{rev}^{{commit}}", check=False).returncode != 0:
            raise GitError(f"unknown revision: {rev}")
    text = git(vault, "diff", "--no-color", old, new, "--", str(path)).stdout
    return {"path": path.resolve().relative_to(root.resolve()).as_posix(), "from": old, "to": new, "diff": text}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--vault", type=Path, help="the vault root (default: nearest folder with agf-method/)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status").add_argument(
        "--paths", nargs="+", metavar="PATH", help="show which changes --paths would save"
    )
    saving = sub.add_parser("save")
    saving.add_argument("--message", required=True)
    saving.add_argument("--installation", action="store_true", help="save the files the installation wrote")
    saving.add_argument(
        "--paths", nargs="+", metavar="PATH", help="save only the changed files equal to or under these paths"
    )
    sub.add_parser("init")
    sub.add_parser("history").add_argument("target", metavar="ID_OR_PATH")
    comparing = sub.add_parser("diff")
    comparing.add_argument("path")
    comparing.add_argument("old", metavar="REV")
    comparing.add_argument("new", metavar="REV")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    vault = args.vault.resolve() if args.vault else vl.find_vault(Path.cwd())
    if vault is None:
        print(json.dumps({"error": "no vault found (a folder holding agf-method/)"}))
        return 1
    try:
        if args.command == "status":
            result = state(vault, args.paths)
        elif args.command == "init":
            result = init(vault)
        elif args.command == "history":
            result = history(vault, args.target)
        elif args.command == "diff":
            result = diff(vault, args.path, args.old, args.new)
        else:
            if args.paths and args.installation:
                raise GitError("--paths and --installation cannot be combined", 2)
            result = save(vault, args.message, args.installation, args.paths)
        code = 0
    except GitError as error:
        result, code = {"error": str(error)}, error.code
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
