"""Recoverable Git publication of exactly one validated problem."""
import hashlib
import json
import os
import re

from generation import FILES
from runtime import HISTORY, LAST_SUCCESS, PENDING, ROOT, STATE, atomic_write, load_json, now, run, save_json

REMOTE = "https://github.com/Kabyik-004/dsa_with_cpp.git"
BRANCH = "refs/heads/main"


def git(*args, allowed=(0,)):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never",
               GH_PROMPT_DISABLED="1")
    result = run(["git", *args], env=env, cwd=ROOT, timeout=180)
    if result.returncode not in allowed:
        raise RuntimeError(f"Git {args[0]} failed (exit {result.returncode}). Check branch, credentials and connectivity.")
    return result.stdout.strip()


def verify_checkout():
    for options in (("--all",), ("--push", "--all")):
        if git("remote", "get-url", *options, "origin").splitlines() != [REMOTE]:
            raise RuntimeError("origin must use the configured GitHub HTTPS URL for fetch and push.")
    if git("symbolic-ref", "HEAD") != BRANCH:
        raise RuntimeError("Switch to main before running AutoPilot.")


def remote_tip():
    response = git("ls-remote", "--exit-code", "origin", BRANCH).split()
    if len(response) != 2 or response[1] != BRANCH:
        raise RuntimeError("Could not identify the remote main commit.")
    return response[0]


def ready_to_generate():
    verify_checkout()
    if git("status", "--porcelain", "--untracked-files=no"):
        raise RuntimeError("Commit or set aside tracked changes before generation.")
    base = git("rev-parse", "HEAD")
    if remote_tip() != base:
        raise RuntimeError("Local main must match origin/main before generation.")
    git("push", "--dry-run", "origin", f"{base}:{BRANCH}")
    return base


def stage_publication(folder, files, entry, base):
    # These files are written before the journal becomes visible. Incomplete work
    # cannot reach Git. Keep the validated bytes for recovery after interruption.
    work = STATE / "validated"
    for name, contents in files.items():
        atomic_write(work / name, contents)
    entry.update(folder=folder, created_at=now().isoformat())
    journal = {"entry": entry, "base": base,
               "sha256": {name: hashlib.sha256(files[name]).hexdigest() for name in FILES}}
    save_json(PENDING, journal)
    return journal


def publish(journal):
    verify_checkout()
    entry = journal["entry"]
    folder = entry["folder"]
    if not re.fullmatch(r"problems/problem-[0-9]{8}T[0-9]{12}Z", folder):
        raise RuntimeError("Invalid pending problem path.")
    paths = [f"{folder}/{name}" for name in FILES] + ["state/solved.json"]
    base = journal["base"]
    if not re.fullmatch(r"[0-9a-f]{40,64}", base):
        raise RuntimeError("Invalid pending base commit.")
    head = git("rev-parse", "HEAD")
    if head == base:
        previous = json.loads(git("show", f"{base}:state/solved.json").lstrip("\ufeff"))
        history = [*previous, entry]
        if load_json(HISTORY, []) not in (previous, history):
            raise RuntimeError("Pending publication conflicts with local history.")
        staged = set(git("diff", "--cached", "--name-only").splitlines())
        if staged.difference(paths):
            raise RuntimeError("Git index has staged changes. The pending publication is preserved.")
        for name in FILES:
            contents = (STATE / "validated" / name).read_bytes()
            if hashlib.sha256(contents).hexdigest() != journal["sha256"][name]:
                raise RuntimeError("Pending files failed their integrity check.")
            path = ROOT / folder / name
            if path.is_symlink() or (path.exists() and path.read_bytes() != contents):
                raise RuntimeError("Pending publication conflicts with an existing file.")
            if path.parent.resolve() != ROOT / folder:
                raise RuntimeError("Pending problem directory resolves outside its expected path.")
            atomic_write(path, contents)
        save_json(HISTORY, history)
        if staged and git("diff", "--name-only", "--", *sorted(staged)):
            raise RuntimeError("Staged publication files differ from their validated copy.")
        # Add only the allowlist. Clean up AutoPilot's staged paths on retryable
        # commit errors while preserving the journal and working files.
        try:
            git("add", "--", *paths)
            git("commit", "--only", "-m", f"Add DSA solution: {folder.split('/')[-1]}", "--", *paths)
        except RuntimeError:
            if git("rev-parse", "HEAD") == base:
                git("reset", "--quiet", "HEAD", "--", *paths)
            raise
        head = git("rev-parse", "HEAD")
    changed = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", head).splitlines())
    if (git("rev-list", "--parents", "-n", "1", head).split() != [head, base]
            or changed != set(paths)
            or git("diff", "HEAD", "--name-only", "--", *paths)
            or load_json(HISTORY, []) != [
                *json.loads(git("show", f"{base}:state/solved.json").lstrip("\ufeff")), entry
            ]):
        raise RuntimeError("HEAD does not match the pending publication. Resolve the local branch before retrying.")
    for name in FILES:
        path = ROOT / folder / name
        if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != journal["sha256"][name]:
            raise RuntimeError("Committed problem differs from its validated copy.")
    if "published_at" not in journal:
        remote = remote_tip()
        if remote != head:
            if remote == base:
                git("push", "origin", f"{head}:{BRANCH}")
            if remote_tip() != head:
                git("fetch", "--no-tags", "origin", BRANCH)
                if git("merge-base", head, "FETCH_HEAD") != head:
                    raise RuntimeError("Remote main does not contain the pending commit.")
        journal["published_at"] = now().isoformat()
        save_json(PENDING, journal)
    save_json(LAST_SUCCESS, {"last_success_utc": journal["published_at"],
                             "last_problem": entry["title"], "commit": head})
    PENDING.unlink()
    return head
