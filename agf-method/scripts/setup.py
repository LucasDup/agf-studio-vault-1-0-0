#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Install, status, update and repair agf-method in a vault (knowledge/scripts.md, row 4).

    setup.py status [--vault-root <folder>]
    setup.py setup [--answers <file.json>] [--apply] [--vault-root <folder>]
    setup.py move-to-inbox [--apply] [--vault-root <folder>]
    setup.py briefed [--apply] [--vault-root <folder>]

`status` reads and never writes: it compares the installed version with the package the script runs from, checks the
prerequisites, the setup answers, the agent files, the overrides, the declared repositories and the files setup adds.
`setup` prints its plan, and writes only with --apply.
Run from an unzipped package it installs and updates; run from the vault's own copy it repairs, adds the new answers
and clones the missing repositories.
The answers file is JSON: {"mode": "embedded" | "external", "repositories": [{"name", "remote", "branch", "readonly"}], "factory": true}.
`factory` is optional (a factory vault: transition.py accepts the reviewer role's recorded verdict); it is written once, never regenerated.
`readonly` is optional on a repository (external mode only: a read-only reference repository); it is written with the entry, only when true.
The script never prompts: the setup skill asks the questions and passes the answers in a file.
`status` keys: vault_root, installed, version {installed, package, state, briefed, pending}, prerequisites, config,
agents, overrides, repositories, files, env_tracked, logs_tracked, misplaced, content, installation, info, complete, next.
`version.briefed` is the version the user was last briefed on (`briefed_version` of config.toml; the installed version
when absent) and `version.pending` the versions of the shipped changelog newer than it, up to the installed one, oldest first.
`next` names the briefing while `version.pending` is not empty, after the prerequisites and before the config questions.
An update that finds no `briefed_version` records the version it replaces, so the first update of an existing vault is pending.
`briefed` records the installed version as briefed (`briefed_version` of config.toml); without --apply it only prints the change.
Its keys: vault_root, installed, previous, changed, applied.

Each call prints one JSON object (English keys and messages); exit code 0, 1 (findings or bad input) or 2 (usage).
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import agents as agents_script
import migrate
from config_utils import ConfigError, check_config, load_toml
from resolve import check_all, find_vault_root

PACKAGE_ROOT = Path(__file__).resolve().parents[2]


CONFIG_FILE = "agf-method/config.toml"
CHANGELOG_FILE = "agf-method/changelog.md"
CHANGELOG_HEADING_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.M)
BRIEFED_LINE_RE = re.compile(r"^briefed_version[ \t]*=.*$", re.M)


# Minimum versions of knowledge/capability-map.md, REQ-01.12.
def prerequisites(windows: bool) -> list[tuple[str, list[str], tuple[int, ...] | None, str]]:
    """name, command, minimum, how to install; the shell is the one the platform's usage hook runs (sh on Windows, bash elsewhere)."""
    again = " (ou relancez installer-agf-method-windows.bat)"
    brew_again = " (ou relancez installer-agf-method-macos.command)"
    return [
        (
            "uv",
            ["uv", "--version"],
            (0, 3, 0),
            "scoop install uv" + again if windows else "brew install uv" + brew_again,
        ),
        (
            "git",
            ["git", "--version"],
            None,
            "scoop install git" + again if windows else "brew install git" + brew_again,
        ),
        (
            ("sh", ["sh", "--version"], None, "scoop install git (it brings sh)" + again)
            if windows
            else ("bash", ["bash", "--version"], None, "install bash")
        ),
        (
            "jq",
            ["jq", "--version"],
            (1, 6),
            "scoop install jq" + again if windows else "brew install jq" + brew_again,
        ),
        ("copilot-cli", ["copilot", "--version"], (0, 0, 422), CLIENT_HINT),
        ("vscode", ["code", "--version"], (1, 109, 3), CLIENT_HINT),
    ]


CLIENTS = ("copilot-cli", "vscode")
CLIENT_HINT = "only the user installs or updates it, by hand: neither this script nor an agent ever does"

HOOK_FILE = ".github/hooks/agf-usage.json"
BLOCK_FILE = "agf-method/scripts/copilot-instructions.block.md"
INSTRUCTIONS_FILE = ".github/copilot-instructions.md"
INSTRUCTIONS_START = "<!-- agf-method:start -->"
INSTRUCTIONS_END = "<!-- agf-method:end -->"
ATTRIBUTES_FILE = ".gitattributes"
ATTRIBUTES_START = "# agf-method:start"
ATTRIBUTES_END = "# agf-method:end"
ATTRIBUTES_BLOCK = f"{ATTRIBUTES_START}\nagf-method/scripts/hooks/** text eol=lf\n{ATTRIBUTES_END}"
IGNORE_FILE = ".gitignore"
IGNORE_ALWAYS = ("agf-method/sessions/", "agf-method/cache/", "agf-method/.env", "agf-method/logs/", "__pycache__/")
# Only folders and .md files of the inbox are committed. The three lines are one unit: their order matters in git.
IGNORE_INBOX = ("inbox/**", "!inbox/**/", "!inbox/**/*.md")
INBOX_FOLDER = "inbox"
OLD_INBOX_FOLDER = "product-delivery/inbox"  # D79's place, moved to the vault root by D81
# D92: question states and history reasons are English values; a vault written before it holds the French ones.
FRENCH_VALUES = {
    "ouverte": "open",
    "répondue": "answered",
    "abandonnée": "dropped",
    "déplacée": "moved",
    "remplacée": "replaced",
    "corrigée": "corrected",
    "conservée": "kept",
}
# D91: the five living documents' files are named in uppercase; a vault written before it holds the lowercase names.
LIVING_DOCUMENTS = ("prd", "product-glossary", "architecture", "design", "experience")
QUESTION_LINE_RE = re.compile(r"^(- \*\*q\d+\*\* · [^·\r\n]+ · )(ouverte|répondue|abandonnée|déplacée)( · )", re.M)
ORIGIN_LINE_RE = re.compile(r"^(Origine : \S+ · )(" + "|".join(FRENCH_VALUES) + r")(?=(?: · .*)?\r?$)", re.M)
IGNORE_EXTERNAL = "/repositories/"  # anchored: a `repositories/` folder of the architecture is the vault's (D111)

# What the folder holds besides the method (G-047, D82): top-level names that are the method's own, never counted.
METHOD_ENTRIES = (
    "agf-method",
    "product-knowledge",
    "product-delivery",
    INBOX_FOLDER,
    "repositories",
    ".git",
    ".github",
    ".gitignore",
    ".gitattributes",
    "README.md",
)
# Not counted either, so that the classification and the move to the inbox agree: configuration and CI files.
CONFIG_ENTRIES = ("Jenkinsfile",)
CONFIG_PREFIXES = ("LICENSE",)  # and every dotfile or dot-folder
CODEBASE_FOLDERS = ("src", "packages", "apps", "app", "lib", "cmd", "backend", "frontend", "server", "client")
CODEBASE_FILES = (
    "package.json",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "settings.gradle",
    "pyproject.toml",
    "requirements.txt",
    "go.mod",
    "Cargo.toml",
    "composer.json",
    "Gemfile",
    "angular.json",
    "mvnw",
    "gradlew",
)
CODEBASE_SUFFIXES = (".sln", ".csproj")


class SetupError(Exception):
    """Bad input (exit code 1)."""


# ---------------------------------------------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------------------------------------------


def lf(text: str) -> str:
    return text.replace("\r\n", "\n")


def read_raw(path: Path) -> str | None:
    """The file's text without any newline translation, or None when it does not exist."""
    if not path.is_file():
        return None
    with path.open(encoding="utf-8", newline="") as stream:
        return stream.read()


def write_raw(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        stream.write(text)


def run_tool(command: list[str], cwd: Path | None = None, timeout: int = 15) -> tuple[int, str]:
    """(exit code, output) of a command; (127, "") when it cannot run."""
    resolved = shutil.which(command[0])  # finds the .cmd and .bat shims, which CreateProcess does not
    if resolved:
        command = [resolved, *command[1:]]
    try:
        done = subprocess.run(
            command,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""
    return done.returncode, (done.stdout + done.stderr).strip()


def parse_version(text: str) -> tuple[int, ...] | None:
    found = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", text)
    return tuple(int(part) for part in found.groups() if part is not None) if found else None


def dotted(version: tuple[int, ...] | None) -> str | None:
    return ".".join(str(part) for part in version) if version else None


def compare_versions(left: str, right: str) -> int | None:
    """-1, 0 or 1, or None when one of the two is not a dotted number."""
    first, second = parse_version(left), parse_version(right)
    if first is None or second is None:
        return None
    width = max(len(first), len(second))
    first, second = first + (0,) * (width - len(first)), second + (0,) * (width - len(second))
    return (first > second) - (first < second)


def manifest_of(root: Path) -> dict[str, Any]:
    try:
        with (root / "agf-method/manifest.toml").open("rb") as stream:
            return tomllib.load(stream)
    except (OSError, tomllib.TOMLDecodeError):
        return {}


def find_block(text: str, start: str, end: str) -> tuple[int, int] | None:
    """The span of the marked block, markers included: the first end marker and the start marker nearest before it."""
    finish = text.find(end)
    begin = text.rfind(start, 0, finish) if finish >= 0 else -1
    return None if begin < 0 else (begin, finish + len(end))


def block_state(text: str | None, start: str, end: str, expected: str | None) -> str:
    """`missing`, `outdated` (present but different from the expected block) or `current`."""
    span = find_block(text or "", start, end)
    if span is None:
        return "missing"
    if expected is not None and lf((text or "")[span[0] : span[1]]) != lf(expected):
        return "outdated"
    return "current"


def ignore_entries(mode: str | None) -> list[str]:
    always = [*IGNORE_ALWAYS, IGNORE_EXTERNAL] if mode == "external" else list(IGNORE_ALWAYS)
    return [*always, *IGNORE_INBOX]


def missing_ignore_entries(text: str | None, mode: str | None) -> list[str]:
    lines = {line.strip().lstrip("/") for line in lf(text or "").split("\n")}
    wanted = ignore_entries(mode)
    if any(entry not in lines for entry in IGNORE_INBOX):
        # The inbox lines are one unit: when one is missing, all three are added again, in order.
        return [entry for entry in wanted if entry not in IGNORE_INBOX and entry.lstrip("/") not in lines] + list(
            IGNORE_INBOX
        )
    return [entry for entry in wanted if entry.lstrip("/") not in lines]


def expected_instructions_block(package: Path) -> str | None:
    text = read_raw(package / BLOCK_FILE)
    return None if text is None else lf(text).strip("\n")


def load_config(vault: Path) -> dict[str, Any]:
    try:
        return load_toml(vault / "agf-method/config.toml")
    except ConfigError:
        return {}


# ---------------------------------------------------------------------------------------------------------------
# Status
# ---------------------------------------------------------------------------------------------------------------


def vscode_candidates(windows: bool) -> list[Path]:
    """VS Code's usual `code` files off the PATH, in the order tried."""
    if windows:
        bases = [
            (os.environ.get("LOCALAPPDATA"), "Programs/Microsoft VS Code/bin/code.cmd"),
            (os.environ.get("ProgramFiles"), "Microsoft VS Code/bin/code.cmd"),
            (os.environ.get("USERPROFILE"), "scoop/apps/vscode/current/bin/code.cmd"),
        ]
    else:
        app = "Visual Studio Code.app/Contents/Resources/app/bin/code"
        bases = [("/Applications", app), (str(Path.home() / "Applications"), app)]
    return [Path(base) / tail for base, tail in bases if base]


def git_identity(vault: Path) -> dict[str, Any]:
    """The `git-identity` prerequisite: `user.name` and `user.email`, from the repository or the global configuration (G-198).

    Without them `vault_git.py save` refuses (exit 6) and the usage logs name their author `unknown`; a warning, not an error,
    since the install itself works.
    """
    missing = [key for key in ("user.name", "user.email") if not run_tool(["git", "config", key], cwd=vault)[1]]
    scope = "--local" if (vault / ".git").exists() else "--global"
    fix = "; ".join(f'git config {scope} {key} "<{key.split(".")[1]}>"' for key in ("user.name", "user.email"))
    return {
        "name": "git-identity",
        "found": not missing,
        "version": None,
        "minimum": None,
        "level": "warning" if missing else "ok",
        "how_to_install": fix,
        "missing": missing,
    }


def check_prerequisites(windows: bool | None = None, vault: Path | None = None) -> list[dict[str, Any]]:
    entries = []
    on_windows = sys.platform == "win32" if windows is None else windows
    for name, command, minimum, how in prerequisites(on_windows):
        code, output = run_tool(command)
        if code == 127 and name == "vscode":
            usual = next((p for p in vscode_candidates(on_windows) if p.is_file()), None)
            if usual:
                code, output = run_tool([str(usual), *command[1:]])
        found = code != 127 and (code == 0 or bool(output))
        version = parse_version(output.split("\n")[0]) if found else None
        if not found:
            level = "error"
        elif minimum is None:
            level = "ok"
        elif version is None:
            level = "warning"
        else:
            level = "ok" if version >= minimum else "error"
        entries.append(
            {
                "name": name,
                "found": found,
                "version": dotted(version),
                "minimum": dotted(minimum),
                "level": level,
                "how_to_install": how,
            }
        )
    by_name = {entry["name"]: entry for entry in entries}
    for name in CLIENTS:
        # The user alone installs a client, by hand: it is never an error nor a warning, so nothing asks for it.
        if by_name[name]["level"] != "ok":
            by_name[name]["level"] = "info"
            by_name[name]["note"] = "not installed or below the minimum version; setup never asks for it"
    if vault is not None and by_name["git"]["found"]:
        entries.append(git_identity(vault))
    return entries


def version_state(installed: str | None, package: str | None) -> str:
    if installed is None:
        return "not-installed"
    if package is None:
        return "unknown"
    order = compare_versions(installed, package)
    return {None: "unknown", 0: "current", -1: "older", 1: "newer"}[order]


def briefing(vault: Path, package: Path, installed: str | None, config: dict[str, Any]) -> dict[str, Any]:
    """The version the user was last briefed on and the versions of the shipped changelog since: oldest first."""
    briefed = config.get("briefed_version")
    if not isinstance(briefed, str) or parse_version(briefed) is None:
        briefed = installed
    if installed is None or briefed is None:
        return {"briefed": briefed, "pending": []}
    changelog = read_raw(package / CHANGELOG_FILE) or ""
    versions = [v for v in CHANGELOG_HEADING_RE.findall(changelog) if parse_version(v)]
    pending = [v for v in versions if compare_versions(v, briefed) == 1 and compare_versions(v, installed) in (-1, 0)]
    return {"briefed": briefed, "pending": sorted(pending, key=lambda v: parse_version(v) or ())}


def with_briefed(text: str | None, version: str) -> str:
    """The config text with `briefed_version` set: the line replaced in place, or added first (before any table)."""
    line = f"briefed_version = {toml_string(version)}"
    text = text or ""
    if BRIEFED_LINE_RE.search(text):
        return BRIEFED_LINE_RE.sub(lambda _: line, text, count=1)
    return line + "\n" + text


def config_answers(vault: Path, package: Path) -> dict[str, Any]:
    """The setup answers still missing and the other problems of config.toml, against the package's schema."""
    schema = load_toml(package / "agf-method/schemas/config.toml", required=True)
    path = vault / "agf-method/config.toml"
    if not path.is_file():
        required = [key for key, entry in schema["attributes"].items() if entry.get("required")]
        return {"present": False, "missing": required, "problems": []}
    try:
        problems = check_config("agf-method/config.toml", load_toml(path), schema)
    except ConfigError as error:
        return {"present": True, "missing": [], "problems": [{"reason": str(error)}]}
    missing = [p["key"] for p in problems if p["reason"] == "missing answer"]
    return {"present": True, "missing": missing, "problems": [p for p in problems if p["reason"] != "missing answer"]}


def repository_states(vault: Path, config: dict[str, Any]) -> list[dict[str, Any]]:
    """For each declared repository: embedded, missing, current, behind or unknown (read-only: ls-remote, no fetch)."""
    states = []
    for repo in config.get("repositories", []):
        if not isinstance(repo, dict) or "name" not in repo:
            continue
        entry = {"name": repo["name"], "branch": repo.get("branch"), "remote": repo.get("remote")}
        if config.get("mode") != "external":
            states.append({**entry, "state": "embedded"})
            continue
        folder = vault / "repositories" / repo["name"]
        if not (folder / ".git").exists():
            states.append({**entry, "state": "missing"})
            continue
        states.append({**entry, "state": clone_state(folder, str(repo.get("branch", "")))})
    return states


def clone_state(folder: Path, branch: str) -> str:
    code, listing = run_tool(["git", "ls-remote", "origin", f"refs/heads/{branch}"], cwd=folder, timeout=30)
    remote = listing.split()[0] if code == 0 and listing else ""
    if not remote:
        return "unknown"
    code, head = run_tool(["git", "rev-parse", "HEAD"], cwd=folder)
    if code != 0 or head == remote:
        return "current" if head == remote else "unknown"
    # The remote tip is an ancestor of HEAD: the clone is ahead, not behind. Unknown commit or not an ancestor: behind.
    code, _ = run_tool(["git", "merge-base", "--is-ancestor", remote, "HEAD"], cwd=folder)
    return "current" if code == 0 else "behind"


def env_tracked(vault: Path) -> bool:
    code, _ = run_tool(["git", "ls-files", "--error-unmatch", "--", "agf-method/.env"], cwd=vault)
    return code == 0


def logs_tracked(vault: Path) -> bool:
    # run_tool returns stdout and stderr together: outside a git repository the output is an error, not a listing.
    code, output = run_tool(["git", "ls-files", "--", "agf-method/logs"], cwd=vault)
    return code == 0 and bool(output.strip()) and not output.lstrip().startswith("fatal:")


def agent_states(vault: Path) -> list[dict[str, Any]]:
    args = argparse.Namespace(command="check", agent=None, apply=False, vault_root=str(vault))
    try:
        return agents_script.run(args)[1]["agents"]
    except agents_script.AgentError as error:
        return [{"agent": "*", "file": "", "status": "error", "reason": str(error)}]


VAULT_FOLDERS = ("product-knowledge", "product-delivery")


def misplaced_root(vault: Path) -> Path | None:
    """The folder to give instead when the vault root is, or sits inside, a vault folder; else None."""
    for index, part in enumerate(vault.parts):
        if part in VAULT_FOLDERS:
            return Path(*vault.parts[:index])
    return None


def folder_content(vault: Path) -> dict[str, Any]:
    """Classify the vault root's top-level entries that are not the method's: bare, codebase or other."""
    items = (
        sorted(
            entry.name
            for entry in vault.iterdir()
            if entry.name not in METHOD_ENTRIES
            and entry.name not in CONFIG_ENTRIES
            and not entry.name.startswith((".", *CONFIG_PREFIXES))
        )
        if vault.is_dir()
        else []
    )
    codebase = any(
        name in CODEBASE_FOLDERS or name in CODEBASE_FILES or name.endswith(CODEBASE_SUFFIXES) for name in items
    )
    kind = "codebase" if codebase else "other" if items else "bare"
    return {"kind": kind, "items": items}


# What git must never receive from an installation save, even when .gitignore lacks the lines (D83).
NEVER_SAVED = ("agf-method/.env", "agf-method/logs/", "agf-method/sessions/", "agf-method/cache/")


def is_never_saved(path: str) -> bool:
    """True for a vault-relative path git must not receive: a NEVER_SAVED prefix, or any __pycache__ component (G-069)."""
    return path.startswith(NEVER_SAVED) or "__pycache__" in path.split("/")


MANIFEST_FILE = "agf-method/manifest.toml"
PATHS_COMMENT = (
    "# Top-level paths the installation holds, written by setup.py (an installation fact, not in the package)."
)
PATHS_BLOCK = re.compile(re.escape(PATHS_COMMENT) + r'\npaths = \[\n(?:  "[^"\n]*",\n)*\]\n?')


def method_paths(embedded: bool) -> list[str]:
    """The method's top-level paths, as the manifest lists them: `installation_paths` without the vault's own files.

    The shipped skills and agents are two globs, since only `agf-*` names are the package's; the team's vault folders,
    the README and the `.gitignore` and `.gitattributes` lines are the vault's, so a copy of the method leaves them out.
    """
    paths = ["agf-method", ".github/skills/agf-*", ".github/agents/agf-*.agent.md", HOOK_FILE]
    if not embedded:
        paths.append(INSTRUCTIONS_FILE)
    return sorted(paths)


def installation_paths(vault: Path) -> list[str]:
    """The paths the package installs in this vault (files or folders, relative to its root; they may not exist yet).

    The method's paths are the manifest's `paths` (`method_paths` for a manifest that has none yet), their globs expanded
    against the vault, so a skill or an agent the package no longer ships is still found; the vault's own files follow.
    In embedded mode the files setup only edits inside the application's own files are left out.
    """
    embedded = load_config(vault).get("mode") == "embedded"
    patterns = manifest_of(vault).get("paths") or method_paths(embedded)
    paths = []
    for pattern in patterns:
        found = sorted(p.relative_to(vault).as_posix() for p in vault.glob(pattern)) if "*" in pattern else []
        paths += found or ([] if "*" in pattern else [pattern])
    if not embedded:
        paths += [IGNORE_FILE, ATTRIBUTES_FILE]
    if readme_version(read_raw(vault / "README.md")) is not None:
        paths.append("README.md")
    return [*dict.fromkeys(paths), *VAULT_FOLDERS, INBOX_FOLDER]


def strip_paths(text: str) -> str:
    """The manifest text without the `paths` block setup appended, that is the text the package ships."""
    return PATHS_BLOCK.sub("", text).rstrip("\n") + "\n"


def with_paths(text: str | None, paths: list[str]) -> str:
    """The manifest text with its `paths` block written (or replaced) at the end."""
    items = "".join(f'  "{path}",\n' for path in paths)
    return f"{strip_paths(lf(text or ''))}\n{PATHS_COMMENT}\npaths = [\n{items}]\n"


def status(vault: Path, package: Path) -> dict[str, Any]:
    installed_manifest = manifest_of(vault)
    installed = installed_manifest.get("version")
    packaged = manifest_of(package).get("version")
    is_installed = (vault / "agf-method/manifest.toml").is_file()
    config = load_config(vault)
    answers = config_answers(vault, package)
    mode = config.get("mode")

    missing_files = []
    if not (vault / HOOK_FILE).is_file():
        missing_files.append({"file": HOOK_FILE, "what": "hook file", "state": "missing"})
    instructions = read_raw(vault / INSTRUCTIONS_FILE)
    wanted = expected_instructions_block(package)
    state = block_state(instructions, INSTRUCTIONS_START, INSTRUCTIONS_END, wanted)
    if state != "current":
        missing_files.append({"file": INSTRUCTIONS_FILE, "what": "supervisor block", "state": state})
    state = block_state(read_raw(vault / ATTRIBUTES_FILE), ATTRIBUTES_START, ATTRIBUTES_END, ATTRIBUTES_BLOCK)
    if state != "current":
        missing_files.append({"file": ATTRIBUTES_FILE, "what": "agf-method block", "state": state})
    for entry in missing_ignore_entries(read_raw(vault / IGNORE_FILE), mode):
        missing_files.append({"file": IGNORE_FILE, "what": f"entry {entry}", "state": "missing"})

    agents = agent_states(vault) if is_installed else []
    overrides = check_all(vault)["problems"] if is_installed else []
    repositories = repository_states(vault, config) if is_installed else []
    tracked = env_tracked(vault)
    logs_in_git = logs_tracked(vault)
    prerequisites = check_prerequisites(vault=vault)
    misplaced = misplaced_root(vault)

    errors = (
        not is_installed
        or version_state(installed, packaged) != "current"
        or bool(answers["missing"] or answers["problems"] or missing_files or overrides or tracked or logs_in_git)
        or any(a["status"] != "current" for a in agents)
        or any(r["state"] == "missing" for r in repositories)
        or any(p["level"] == "error" for p in prerequisites)
    )
    output = {
        "vault_root": str(vault),
        "installed": is_installed,
        "version": {
            "installed": installed,
            "package": packaged,
            "state": version_state(installed, packaged),
            **briefing(vault, package, installed, config),
        },
        "prerequisites": prerequisites,
        "config": answers,
        "agents": agents,
        "overrides": overrides,
        "repositories": repositories,
        "files": missing_files,
        "env_tracked": tracked,
        "logs_tracked": logs_in_git,
        "misplaced": str(misplaced) if misplaced else None,
        "content": folder_content(vault),
        "installation": installation_paths(vault),
        "info": [
            {"what": "manifest.toml lists no installed paths", "fix": "run `setup.py setup`, then again with --apply"}
        ]
        if is_installed and "paths" not in installed_manifest
        else [],
        "complete": not errors and not misplaced,
    }
    output["next"] = next_step(output)
    return output


def next_step(report: dict[str, Any]) -> str | None:
    """The one thing to do next, or None when the install is complete."""
    if report["misplaced"]:
        return f"the vault root is inside a vault folder: give {report['misplaced']} as the vault root instead"
    if not report["installed"]:
        return "run `setup.py setup` from the unzipped package, then again with --apply"
    state = report["version"]["state"]
    if state in ("older", "newer", "unknown"):
        return "run `setup.py setup` from the package you want to install, then again with --apply"
    broken = [p["name"] for p in report["prerequisites"] if p["level"] == "error"]
    if broken:
        return f"install the missing or outdated prerequisites: {', '.join(broken)}"
    if report["version"]["pending"]:
        return (
            f"présenter les nouveautés depuis la version {report['version']['briefed']} "
            "(le super-agent, puis setup.py briefed --apply)"
        )
    if report["env_tracked"]:
        return "stop tracking agf-method/.env: run `git rm --cached agf-method/.env`, and never commit it"
    if report["logs_tracked"]:
        return "stop tracking the logs: run `git rm --cached -r agf-method/logs`, then commit"
    if report["config"]["missing"] or report["config"]["problems"]:
        return "run agf-setup in Copilot to answer the setup questions"
    if report["files"] or any(a["status"] != "current" for a in report["agents"]):
        return "run `setup.py setup`, then again with --apply, to add the missing files and regenerate the agents"
    if report["overrides"]:
        return "fix the invalid overrides in agf-method/custom/ with agf-customize"
    if any(r["state"] == "missing" for r in report["repositories"]):
        return "run `setup.py setup`, then again with --apply, to clone the missing repositories"
    return None


# ---------------------------------------------------------------------------------------------------------------
# Setup: plan, then apply
# ---------------------------------------------------------------------------------------------------------------

# What belongs to the team or to the vault's life, never to the package.
VAULT_OWNED = {"config.toml", "custom", "logs", "sessions", "cache", ".env"}


def tree_files(root: Path) -> dict[str, Path]:
    """Every file under root, by posix path relative to it (bytecode caches and placeholders left out)."""
    if not root.is_dir():
        return {}
    return {
        path.relative_to(root).as_posix(): path
        for path in sorted(root.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts and path.name not in (".gitkeep", ".DS_Store")
    }


def mirror_ops(source: Path, target: Path, base: Path) -> list[dict[str, str]]:
    """Operations that make `target` a copy of `source`: add, replace, and remove what the source no longer holds."""
    ops = []
    wanted, present = tree_files(source), tree_files(target)
    for name, path in wanted.items():
        destination = target / name
        if name not in present:
            ops.append({"op": "add", "path": (destination).relative_to(base).as_posix(), "source": str(path)})
        elif path.read_bytes() != present[name].read_bytes():
            ops.append({"op": "replace", "path": destination.relative_to(base).as_posix(), "source": str(path)})
    for name in present:
        if name not in wanted:
            ops.append({"op": "remove", "path": (target / name).relative_to(base).as_posix()})
    return ops


def same_file(source: Path, target: Path) -> bool:
    """True when the target holds the source's bytes; the manifest's `paths` block is the vault's and is not compared."""
    if source.name == "manifest.toml":
        return strip_paths(lf(source.read_text(encoding="utf-8"))) == strip_paths(
            lf(target.read_text(encoding="utf-8"))
        )
    return source.read_bytes() == target.read_bytes()


def copy_ops(vault: Path, package: Path) -> list[dict[str, str]]:
    """The files the package ships: the method's folders, the manifest's skills, the hook file, the retired skills."""
    ops = []
    for entry in sorted((package / "agf-method").iterdir()):
        if entry.name in VAULT_OWNED or entry.name == "__pycache__":
            continue
        if entry.is_dir():
            ops += mirror_ops(entry, vault / "agf-method" / entry.name, vault)
        elif not (vault / "agf-method" / entry.name).is_file() or not same_file(
            entry, vault / "agf-method" / entry.name
        ):
            kind = "replace" if (vault / "agf-method" / entry.name).is_file() else "add"
            ops.append({"op": kind, "path": f"agf-method/{entry.name}", "source": str(entry)})
    new_skills = set(manifest_of(package).get("skills", []))
    old_skills = set(manifest_of(vault).get("skills", []))
    for name in sorted(new_skills):
        ops += mirror_ops(package / ".github/skills" / name, vault / ".github/skills" / name, vault)
    for name in sorted(old_skills - new_skills):
        ops += mirror_ops(package / ".github/skills" / name, vault / ".github/skills" / name, vault)
    hook = package / HOOK_FILE
    if hook.is_file():
        target = vault / HOOK_FILE
        if not target.is_file():
            ops.append({"op": "add", "path": HOOK_FILE, "source": str(hook)})
        elif hook.read_bytes() != target.read_bytes():
            ops.append({"op": "replace", "path": HOOK_FILE, "source": str(hook)})
    return ops


README_SOURCE = "vault-readme.md"
README_MARKER = re.compile(r"<!-- agf-method:readme version=(\S+) -->")


def readme_version(text: str | None) -> str | None:
    """The version in the marker on the first line of a README, or None when the line is not the marker."""
    match = README_MARKER.fullmatch(lf(text or "").split("\n")[0].strip())
    return match.group(1) if match else None


def readme_op(vault: Path, package: Path, name: str = "README.md") -> dict[str, str] | None:
    """The README at the vault root, from the package: written when absent, replaced while it carries an older marker.

    A file with no marker is never overwritten: it is reported as skipped so that agf-setup asks for another name.
    """
    source = package / README_SOURCE
    if not source.is_file():
        return None
    current = read_raw(vault / name)
    if current is None:
        return {"op": "add", "path": name, "source": str(source)}
    installed = readme_version(current)
    if installed is None:
        return {"op": "skip", "path": name, "reason": "a file without the agf-method marker already exists"}
    if installed != readme_version(read_raw(source)):
        return {"op": "replace", "path": name, "source": str(source)}
    return None


def retired_agents(vault: Path, package: Path) -> list[str]:
    """Generated agent files whose source the package no longer ships."""
    old = {path.stem for path in (vault / "agf-method/agents").glob("agf-*.toml")}
    new = {path.stem for path in (package / "agf-method/agents").glob("agf-*.toml")}
    return sorted(name for name in old - new if (vault / ".github/agents" / f"{name}.agent.md").is_file())


def agents_to_generate(vault: Path, package: Path, ops: list[dict[str, str]]) -> list[str]:
    """The agents to regenerate: all of them when the package changes their sources, otherwise the ones not current."""
    names = sorted(path.stem for path in (package / "agf-method/agents").glob("agf-*.toml"))
    sources = ("agf-method/agents/", "agf-method/schemas/", "agf-method/manifest.toml")
    if any(op["path"].startswith(sources) for op in ops):
        return names
    states = {entry["agent"]: entry["status"] for entry in agent_states(vault)}
    return [name for name in names if states.get(name, "missing") in ("differs", "missing")]


def validate_answers(answers: Any, package: Path, existing: dict[str, Any]) -> list[dict[str, str]]:
    if not isinstance(answers, dict):
        return [{"file": "answers", "key": "", "reason": "the answers must be a JSON object", "fix": "write an object"}]
    schema = load_toml(package / "agf-method/schemas/config.toml", required=True)
    problems = []
    for key, entry in schema["attributes"].items():
        if entry.get("required") and key not in answers and key not in existing:
            problems.append({"file": "answers", "key": key, "reason": "missing answer", "fix": "ask the question"})
    problems += [p for p in check_config("answers", answers, schema) if p["reason"] != "missing answer"]
    mode = existing.get("mode") or answers.get("mode")
    repositories = answers.get("repositories")
    if (
        isinstance(repositories, list)
        and mode == "embedded"
        and not existing.get("repositories")
        and len(repositories) != 1
    ):
        problems.append(
            {
                "file": "answers",
                "key": "repositories",
                "reason": "embedded mode declares exactly one repository: the application itself",
                "fix": "give the application's name, remote and branch",
            }
        )
    if mode == "embedded" and any(isinstance(r, dict) and r.get("readonly") is True for r in repositories or []):
        problems.append(
            {
                "file": "answers",
                "key": "repositories",
                "reason": "embedded mode declares only the application, which cannot be read-only",
                "fix": "a read-only repository needs external mode: remove `readonly` or choose external",
            }
        )
    names = [r.get("name") for r in repositories or [] if isinstance(r, dict)]
    for name in names:
        if isinstance(name, str) and (not name or "/" in name or "\\" in name or ".." in name):
            problems.append(
                {
                    "file": "answers",
                    "key": "repositories",
                    "reason": f"repository name {name!r} is not a plain folder name",
                    "fix": "use letters, digits and dashes, no slash, backslash or '..'",
                }
            )
    if len(names) != len(set(names)):
        problems.append(
            {
                "file": "answers",
                "key": "repositories",
                "reason": "a repository name is used twice",
                "fix": "name each repository once",
            }
        )
    return problems


def toml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def repository_block(repo: dict[str, Any]) -> str:
    return (
        "[[repositories]]\n"
        f"name = {toml_string(repo['name'])}\n"
        f"remote = {toml_string(repo['remote'])}\n"
        f"branch = {toml_string(repo['branch'])}\n" + ("readonly = true\n" if repo.get("readonly") is True else "")
    )


def config_text(existing: str | None, config: dict[str, Any], answers: dict[str, Any]) -> tuple[str, list[str]] | None:
    """The new text of config.toml and what it adds: only answers still missing, never an existing value."""
    text = existing
    added = []
    if text is None:
        text = ""
    if "mode" not in config and "mode" in answers:
        text = f"mode = {toml_string(answers['mode'])}\n" + ("\n" + text if text else "")
        added.append("mode")
    if "factory" not in config and answers.get("factory") is True:
        text = "factory = true\n" + ("\n" + text if text else "")
        added.append("factory")
    declared = {r.get("name") for r in config.get("repositories", []) if isinstance(r, dict)}
    new_repos = [r for r in answers.get("repositories", []) if r["name"] not in declared]
    if "repositories" not in config and "repositories" in answers and not new_repos:
        # An empty list is an answer: store it, so the install counts as complete.
        text += ("\n" if text and not text.endswith("\n\n") else "") + "repositories = []\n"
        added.append("repositories (none)")
    if new_repos and not config.get("repositories"):
        # An array of tables cannot follow `repositories = []`: drop the empty line first.
        text = re.sub(r"^repositories[ \t]*=[ \t]*\[\s*\][ \t]*(\r?\n)?", "", text, flags=re.MULTILINE)
    for repo in new_repos:
        text += ("\n" if text and not text.endswith("\n\n") else "") + repository_block(repo)
        added.append(f"repository {repo['name']}")
    return (text, added) if added else None


def with_block(text: str | None, start: str, end: str, block: str) -> str:
    """The text with the marked block added at the end or replaced in place; the rest is left as it is."""
    text = text or ""
    eol = "\r\n" if "\r\n" in text else "\n"
    block = block.replace("\n", eol)
    span = find_block(text, start, end)
    if span:
        return text[: span[0]] + block + text[span[1] :]
    if text and not text.endswith("\n"):
        text += eol
    return text + (eol if text else "") + block + eol


def with_lines(text: str | None, lines: list[str]) -> str:
    text = text or ""
    eol = "\r\n" if "\r\n" in text else "\n"
    if text and not text.endswith("\n"):
        text += eol
    return text + "".join(line + eol for line in lines)


def english_states(text: str) -> str:
    """The text with the French question states and history reasons replaced by their English values."""
    text = QUESTION_LINE_RE.sub(lambda m: m.group(1) + FRENCH_VALUES[m.group(2)] + m.group(3), text)
    return ORIGIN_LINE_RE.sub(lambda m: m.group(1) + FRENCH_VALUES[m.group(2)], text)


def french_state_files(vault: Path) -> list[str]:
    """The vault's markdown files (artefacts and history) that still hold a French state or reason."""
    found = []
    for folder in ("product-knowledge", "product-delivery"):
        for path in sorted((vault / folder).rglob("*.md")):
            text = read_raw(path)
            if text and english_states(text) != text:
                found.append(path.relative_to(vault).as_posix())
    return found


def living_document_ops(vault: Path) -> list[dict[str, Any]]:
    """Rename a lowercase living document, `skip` when both names exist; read from the folder's listing, never from
    `exists()`, which a case-insensitive file system answers for both names."""
    folder = vault / "product-knowledge"
    names = set(os.listdir(folder)) if folder.is_dir() else set()
    ops: list[dict[str, Any]] = []
    for stem in LIVING_DOCUMENTS:
        old, new = f"{stem}.md", f"{stem.upper()}.md"
        if old not in names:
            continue
        if new in names:
            ops.append({"op": "skip", "path": f"product-knowledge/{old}", "reason": f"{new} already exists"})
        else:
            ops.append({"op": "rename", "from": f"product-knowledge/{old}", "path": f"product-knowledge/{new}"})
    return ops


def rename_file(vault: Path, source: str, destination: str) -> None:
    """`git mv` a tracked file, so the save sees a rename; else rename through a temporary name, which also works on
    a case-insensitive file system, where a case-only rename in one step may do nothing."""
    if tracked_under(vault, source):
        moved = subprocess.run(
            ["git", "-C", str(vault), "mv", source, destination], capture_output=True, text=True, check=False
        )
        if moved.returncode != 0:
            raise OSError(f"git mv failed: {moved.stderr.strip()}")
        return
    origin, target = vault / source, vault / destination
    temporary = origin.with_name(origin.name + ".agf-rename")
    origin.rename(temporary)
    temporary.rename(target)


def migration_ops(vault: Path, package: Path, renames: list[tuple[str, str]]) -> list[dict[str, Any]]:
    """One plan item per operation of every migration between the installed version and the package's, in order.

    Each item says what the operation would do, read from a run on a copy of the vault's folders (`migrate.simulate`),
    so the dry run shows the files each one creates; the real run reads the operations again from the package.
    """
    try:
        chosen = migrate.pending(package, manifest_of(vault).get("version"), manifest_of(package).get("version"))
        results = migrate.simulate(vault, chosen, renames, package) if chosen else []
    except migrate.MigrationError as error:
        raise SetupError(f"the package's migrations cannot be run: {error}; nothing was changed") from error
    items = []
    for migration, outcome in zip(chosen, results, strict=True):
        for number, result in enumerate(outcome):
            items.append(
                {
                    "op": "migrate",
                    "migration": migration["version"],
                    "index": number,
                    "kind": result.kind,
                    "path": result.path,
                    "changes": result.changes,
                    "creates": result.created,
                    "edits": result.changed,
                    "hypotheses": len(result.hypotheses),
                    "notes": result.notes,
                }
            )
    return items


def build_plan(
    vault: Path, package: Path, answers: dict[str, Any] | None, readme_name: str = "README.md"
) -> dict[str, Any]:
    """Everything setup would do, in the order it does it. Nothing is written."""
    plan: list[dict[str, Any]] = []
    copies = copy_ops(vault, package)
    plan += [op for op in copies if op["path"] != MANIFEST_FILE]  # the manifest holds the version: it moves last
    readme = readme_op(vault, package, readme_name)
    if readme:
        plan.append(readme)
    for name in retired_agents(vault, package):
        plan.append({"op": "remove", "path": f".github/agents/{name}.agent.md"})
    existing = load_config(vault)
    needed = []
    if answers is not None:
        update = config_text(read_raw(vault / "agf-method/config.toml"), existing, answers)
        if update:
            plan.append({"op": "write-config", "path": CONFIG_FILE, "adds": update[1]})
    installed = manifest_of(vault).get("version")
    if (
        installed
        and "briefed_version" not in existing
        and (vault / CONFIG_FILE).is_file()
        and version_state(installed, manifest_of(package).get("version")) == "older"
    ):
        # The update is the first one since the user was last briefed: remember the version it replaces.
        plan.append({"op": "write-briefed", "path": CONFIG_FILE, "version": installed})
    needed = [k for k in ("mode", "repositories") if k not in existing and k not in (answers or {})]
    mode = existing.get("mode") or (answers or {}).get("mode")
    generated = [  # after the manifest copy: an agent is generated from the manifest's skills
        {"op": "generate-agent", "path": f".github/agents/{agent}.agent.md", "agent": agent}
        for agent in agents_to_generate(vault, package, copies)
    ]
    wanted = expected_instructions_block(package)
    if wanted is None:
        wanted = read_raw(vault / BLOCK_FILE) and lf(read_raw(vault / BLOCK_FILE) or "").strip("\n")
    if (
        wanted
        and block_state(read_raw(vault / INSTRUCTIONS_FILE), INSTRUCTIONS_START, INSTRUCTIONS_END, wanted) != "current"
    ):
        plan.append({"op": "write-block", "path": INSTRUCTIONS_FILE})
    absent = missing_ignore_entries(read_raw(vault / IGNORE_FILE), mode)
    if absent:
        plan.append({"op": "add-lines", "path": IGNORE_FILE, "lines": absent})
    if (vault / OLD_INBOX_FOLDER).is_dir() and (vault / INBOX_FOLDER).is_dir():
        plan.append({"op": "skip", "path": OLD_INBOX_FOLDER, "reason": "inbox/ already exists"})
    elif (vault / OLD_INBOX_FOLDER).is_dir():
        plan.append({"op": "move", "from": OLD_INBOX_FOLDER, "path": INBOX_FOLDER})
    elif not (vault / INBOX_FOLDER).is_dir():
        plan.append({"op": "mkdir", "path": INBOX_FOLDER})
    for name in french_state_files(vault):  # before the renames: the paths are those of the vault as it is today
        plan.append({"op": "rewrite-question-states", "path": name})
    living = living_document_ops(vault)
    plan += living
    if block_state(read_raw(vault / ATTRIBUTES_FILE), ATTRIBUTES_START, ATTRIBUTES_END, ATTRIBUTES_BLOCK) != "current":
        plan.append({"op": "write-block", "path": ATTRIBUTES_FILE})
    if mode == "external":
        repos = {r["name"]: r for r in [*existing.get("repositories", []), *(answers or {}).get("repositories", [])]}
        for name, repo in repos.items():
            if not (vault / "repositories" / name / ".git").exists():
                plan.append(
                    {"op": "clone", "path": f"repositories/{name}", "remote": repo["remote"], "branch": repo["branch"]}
                )
    renames = [(op["from"], op["path"]) for op in living if op["op"] == "rename"]
    plan += migration_ops(vault, package, renames)
    plan += [op for op in copies if op["path"] == MANIFEST_FILE]
    plan += generated
    paths = method_paths(mode == "embedded")
    if any(op["path"] == MANIFEST_FILE for op in copies) or manifest_of(vault).get("paths") != paths:
        plan.append({"op": "write-paths", "path": MANIFEST_FILE, "paths": paths})
    return {
        "plan": plan,
        "answers_needed": needed,
        "version": str(manifest_of(package).get("version", "")),
        "mode": mode,
    }


def move_folder(vault: Path, source: str, destination: str) -> None:
    """Rename a folder in place: `git mv` when it holds tracked files, so the save sees renames; else a plain rename."""
    origin, target = vault / source, vault / destination
    tracked = subprocess.run(
        ["git", "-C", str(vault), "ls-files", "--", source], capture_output=True, text=True, check=False
    )
    if tracked.returncode == 0 and tracked.stdout.strip():
        target.parent.mkdir(parents=True, exist_ok=True)
        moved = subprocess.run(
            ["git", "-C", str(vault), "mv", source, destination], capture_output=True, text=True, check=False
        )
        if moved.returncode != 0:
            raise OSError(f"git mv failed: {moved.stderr.strip()}")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        origin.rename(target)


def run_migration_op(
    vault: Path, package: Path, item: dict[str, Any], context: migrate.Context, shipped: dict[str, dict[str, Any]]
) -> migrate.OpResult:
    """One operation of a migration, read again from the package, run on the vault; a tracked file moves with git."""
    context.mover = lambda source, destination: rename_file(vault, source, destination)
    if item["migration"] not in shipped:
        shipped.update({m["version"]: m for m in migrate.load_migrations(package)})
    return migrate.run_op(context, shipped[item["migration"]]["ops"][item["index"]])


def apply_plan(
    vault: Path,
    package: Path,
    answers: dict[str, Any] | None,
    plan: list[dict[str, Any]],
    migrated: list[dict[str, Any]] | None = None,
) -> list[dict[str, str]]:
    """Run the operations in order; a failure is reported and does not stop the others, except a migration's, which
    stops the plan there, so the manifest copy that follows is never made and the installed version stays the old one.
    Returns the errors; the results of the migration operations are added to `migrated`."""
    errors = []
    wanted = expected_instructions_block(package)
    context, shipped = migrate.Context(vault, package=package), {}
    for item in plan:
        target = vault / item["path"]
        try:
            if item["op"] == "migrate":
                result = run_migration_op(vault, package, item, context, shipped)
                if migrated is not None:
                    migrated.append({"migration": item["migration"], **migrate_json(result)})
            elif item["op"] in ("add", "replace"):
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(item["source"], target)
            elif item["op"] == "remove":
                target.unlink()
                for parent in target.parents:
                    if parent == vault or any(parent.iterdir()):
                        break
                    parent.rmdir()
            elif item["op"] == "write-config":
                existing = read_raw(target)
                config = load_config(vault)
                update = config_text(existing, config, answers or {})
                if update:
                    write_raw(target, update[0])
            elif item["op"] == "write-briefed":
                write_raw(target, with_briefed(read_raw(target), item["version"]))
            elif item["op"] == "write-block" and item["path"] == INSTRUCTIONS_FILE:
                write_raw(target, with_block(read_raw(target), INSTRUCTIONS_START, INSTRUCTIONS_END, wanted or ""))
            elif item["op"] == "write-block":
                write_raw(target, with_block(read_raw(target), ATTRIBUTES_START, ATTRIBUTES_END, ATTRIBUTES_BLOCK))
            elif item["op"] == "write-paths":
                write_raw(target, with_paths(read_raw(target), item["paths"]))
            elif item["op"] == "add-lines":
                write_raw(target, with_lines(read_raw(target), item["lines"]))
            elif item["op"] == "mkdir":
                target.mkdir(parents=True, exist_ok=True)
            elif item["op"] == "move":
                move_folder(vault, item["from"], item["path"])
            elif item["op"] == "rename":
                rename_file(vault, item["from"], item["path"])
            elif item["op"] == "rewrite-question-states":
                write_raw(target, english_states(read_raw(target) or ""))
            elif item["op"] == "generate-agent":
                args = argparse.Namespace(command="generate", agent=item["agent"], apply=True, vault_root=str(vault))
                _, report = agents_script.run(args)
                errors += [{"path": item["path"], "error": p["reason"]} for p in report["problems"]]
            elif item["op"] == "clone":
                target.parent.mkdir(parents=True, exist_ok=True)
                code, output = run_tool(
                    ["git", "clone", "--branch", item["branch"], item["remote"], str(target)], timeout=600
                )
                if code != 0:
                    errors.append({"path": item["path"], "error": output or "git clone failed"})
        except migrate.MigrationError as error:
            errors.append({"path": item["path"], "error": f"migration {item['migration']}, {item['kind']}: {error}"})
            break
        except (OSError, agents_script.AgentError) as error:
            errors.append({"path": item["path"], "error": str(error)})
    return errors


def migrate_json(result: migrate.OpResult) -> dict[str, Any]:
    return {
        "kind": result.kind,
        "path": result.path,
        "changes": result.changes,
        "created": result.created,
        "edited": result.changed,
        "hypotheses": result.hypotheses,
        "notes": result.notes,
    }


def migrated_report(plan: list[dict[str, Any]], done: list[dict[str, Any]], package: Path) -> list[dict[str, Any]]:
    """The `migrated` output: per migration its summary, the operations that changed something, the files created and
    the lines tagged `[hypothèse]`."""
    shipped = {m["version"]: m for m in migrate.load_migrations(package)}
    report = []
    for version in dict.fromkeys(item["migration"] for item in plan if item["op"] == "migrate"):
        mine = [d for d in done if d["migration"] == version]
        report.append(
            {
                "version": version,
                "summary": shipped[version]["summary"],
                "operations": [{"kind": d["kind"], "path": d["path"]} for d in mine if d["changes"]],
                "files_created": [path for d in mine for path in d["created"]],
                "files_edited": sorted({path for d in mine for path in d["edited"]}),
                "hypotheses": [h for d in mine for h in d["hypotheses"]],
                "notes": [n for d in mine for n in d["notes"]],
            }
        )
    return report


def setup(
    vault: Path, package: Path, answers_file: str | None, apply: bool, readme_name: str = "README.md"
) -> tuple[int, dict[str, Any]]:
    outer = misplaced_root(vault)
    if outer:
        raise SetupError(
            f"{vault} is inside a vault folder (product-knowledge or product-delivery): "
            f"nothing was changed. Give {outer} as the vault root instead"
        )
    if not re.fullmatch(r"[\w.-]+\.md", readme_name):
        raise SetupError("the README name must be a file name ending in .md, with no folder")
    answers = None
    if answers_file:
        try:
            with open(answers_file, encoding="utf-8") as stream:
                answers = json.load(stream)
        except (OSError, json.JSONDecodeError) as error:
            raise SetupError(f"answers file unreadable: {error}") from error
        problems = validate_answers(answers, package, load_config(vault))
        if problems:
            return 1, {"error": "invalid answers", "problems": problems}
    absent = sorted(
        name for name in manifest_of(package).get("skills", []) if not (package / ".github/skills" / name).is_dir()
    )
    if absent:
        raise SetupError(
            f"the package manifest lists skills the package does not hold: {', '.join(absent)}; nothing was changed"
        )
    planned = build_plan(vault, package, answers, readme_name)
    output: dict[str, Any] = {
        "vault_root": str(vault),
        "source": "vault" if package == vault else "package",
        "version": {"installed": manifest_of(vault).get("version"), "package": planned["version"]},
        "prerequisites": [p for p in check_prerequisites() if p["level"] in ("error", "warning")],
        "answers_needed": planned["answers_needed"],
        "plan": planned["plan"],
        "skipped": [item for item in planned["plan"] if item["op"] == "skip"],
        "applied": apply,
    }
    if not apply:
        return 0, output
    if version_state(output["version"]["installed"], output["version"]["package"]) == "newer":
        output["applied"] = False
        output["error"] = (
            f"this package ({output['version']['package']}) is older than the version installed in the vault "
            f"({output['version']['installed']}): nothing was changed. Get the latest package, "
            "or run the vault's own agf-method/scripts/setup.py to clone the code repositories"
        )
        return 1, output
    done: list[dict[str, Any]] = []
    errors = apply_plan(vault, package, answers, planned["plan"], done)
    output["errors"] = errors
    if done or any(item["op"] == "migrate" for item in planned["plan"]):
        output["migrated"] = migrated_report(planned["plan"], done, package)
    failed = {error["path"] for error in errors}
    output["removed"] = [
        item["path"] for item in planned["plan"] if item["op"] == "remove" and item["path"] not in failed
    ]
    output["moved"] = [
        {"from": item["from"], "to": item["path"]}
        for item in planned["plan"]
        if item["op"] == "move" and item["path"] not in failed
    ]
    output["renamed"] = [
        {"from": item["from"], "to": item["path"]}
        for item in planned["plan"]
        if item["op"] == "rename" and item["path"] not in failed
    ]
    output["status"] = status(vault, vault)
    return (1 if errors else 0), output


def briefed(vault: Path, apply: bool) -> dict[str, Any]:
    """Record the installed version as the one the user was briefed on."""
    installed = manifest_of(vault).get("version")
    if not installed:
        raise SetupError("agf-method is not installed in this vault: run the setup first")
    path = vault / CONFIG_FILE
    text = read_raw(path)
    if text is None:
        raise SetupError(f"{CONFIG_FILE} is absent: run the setup first")
    previous = load_config(vault).get("briefed_version")
    changed = previous != installed
    if apply and changed:
        write_raw(path, with_briefed(text, installed))
    return {
        "vault_root": str(vault),
        "installed": installed,
        "previous": previous,
        "changed": changed,
        "applied": apply and changed,
    }


def tracked_under(vault: Path, name: str) -> bool:
    done = subprocess.run(
        ["git", "-C", str(vault), "ls-files", "--", name], capture_output=True, text=True, check=False
    )
    return done.returncode == 0 and bool(done.stdout.strip())


def untracked_non_markdown(vault: Path, name: str) -> list[str]:
    """Files under `name`, not `.md`, that git does not track today (the inbox's ignore lines will hide them)."""
    base = vault / name
    paths = [base] if base.is_file() else sorted(p for p in base.rglob("*") if p.is_file())
    found = []
    for path in paths:
        relative = path.relative_to(vault).as_posix()
        if path.suffix != ".md" and not tracked_under(vault, relative):
            found.append(f"{INBOX_FOLDER}/{relative}")
    return found


def move_to_inbox(vault: Path, apply: bool) -> dict[str, Any]:
    """Move the folder's other content (status `content.items`) into the inbox, keeping names and inner structure."""
    moves, skipped, ignored = [], [], []
    for name in folder_content(vault)["items"]:
        target = f"{INBOX_FOLDER}/{name}"
        if (vault / target).exists():
            skipped.append({"from": name, "reason": f"{target} already exists"})
            continue
        ignored += untracked_non_markdown(vault, name)
        moves.append({"from": name, "to": target})
    if apply:
        done = []
        for item in moves:
            try:
                move_folder(vault, item["from"], item["to"])
                done.append(item)
            except OSError as error:
                skipped.append({"from": item["from"], "reason": str(error)})
        moved = {item["from"] for item in done}
        ignored = [path for path in ignored if path.removeprefix(f"{INBOX_FOLDER}/").split("/")[0] in moved]
        moves = done
    return {"moves": moves, "skipped": skipped, "ignored_after": ignored, "applied": apply}


# ---------------------------------------------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------------------------------------------


def resolve_vault(given: str | None) -> Path:
    if given:
        return Path(given).resolve()
    return find_vault_root(Path.cwd()) or Path.cwd().resolve()


def write_json(output: Any) -> None:
    sys.stdout.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")


HELP_KEYS = {
    "status": (
        "JSON keys: vault_root, installed, version {installed, package, state, briefed, pending}, prerequisites,\n"
        "config, agents, overrides, repositories, files, env_tracked, logs_tracked, misplaced, content,\n"
        "installation, info, complete, next."
    ),
    "briefed": "JSON keys: vault_root, installed, previous, changed, applied.",
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install, check, update and repair agf-method in a vault.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("status", "setup", "move-to-inbox", "briefed"):
        sub = commands.add_parser(
            name, epilog=HELP_KEYS.get(name), formatter_class=argparse.RawDescriptionHelpFormatter
        )
        sub.add_argument("--vault-root", "-p", help="Vault root (default: nearest folder above here with agf-method/)")
        if name == "move-to-inbox":
            sub.add_argument("--apply", action="store_true", help="Move the items (without it, only print them)")
        if name == "briefed":
            sub.add_argument("--apply", action="store_true", help="Write briefed_version (without it, only print it)")
        if name == "setup":
            sub.add_argument("--answers", help="JSON file holding the setup answers")
            sub.add_argument("--readme-name", default="README.md", help="File name for the README (default: README.md)")
            sub.add_argument("--apply", action="store_true", help="Write the changes (without it, only print the plan)")
    args = parser.parse_args(argv)
    try:
        vault = resolve_vault(args.vault_root)
        if args.command == "status":
            report = status(vault, PACKAGE_ROOT)
            code = 0 if report["complete"] else 1
        elif args.command == "move-to-inbox":
            report, code = move_to_inbox(vault, args.apply), 0
        elif args.command == "briefed":
            report, code = briefed(vault, args.apply), 0
        else:
            code, report = setup(vault, PACKAGE_ROOT, args.answers, args.apply, args.readme_name)
    except (SetupError, ConfigError, OSError) as error:
        write_json({"error": str(error)})
        return 1
    write_json(report)
    return code


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
