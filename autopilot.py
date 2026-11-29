from __future__ import annotations

import argparse
import datetime as dt
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
STATE = ROOT / "state"
LOGS = ROOT / "logs"
LAST_SUCCESS = STATE / "last_success.json"
HISTORY = STATE / "solved.json"
LOG_FILE = LOGS / "autopilot.log"
INTERVAL = dt.timedelta(hours=24)


def setup_logging() -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[logging.FileHandler(LOG_FILE, encoding="utf-8")],
    )


def run(cmd: list[str], *, cwd: Path = ROOT, timeout: int = 900, input_text: str | None = None) -> subprocess.CompletedProcess:
    logging.info("Running: %s", " ".join(cmd))
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        input=input_text,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        encoding="utf-8",
        errors="replace",
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check_due(force: bool) -> bool:
    if force:
        return True
    data = load_json(LAST_SUCCESS, {})
    raw = data.get("last_success_utc")
    if not raw:
        return True
    try:
        last = dt.datetime.fromisoformat(raw)
        if last.tzinfo is None:
            last = last.replace(tzinfo=dt.timezone.utc)
        remaining = INTERVAL - (dt.datetime.now(dt.timezone.utc) - last.astimezone(dt.timezone.utc))
        if remaining.total_seconds() > 0:
            logging.info("Skipped: last successful run was less than 24 hours ago (%s remaining).", remaining)
            return False
    except ValueError:
        logging.warning("Could not parse last-success timestamp; continuing.")
    return True


def require_command(name: str) -> None:
    if shutil.which(name) is None:
        raise RuntimeError(f"Required command not found: {name}. Install it and ensure it is on PATH.")


def make_prompt(out_dir: Path, history: list[dict]) -> str:
    recent = history[-100:]
    history_text = "\n".join(f"- {item.get('title', '')} [{item.get('topic', '')}]" for item in recent) or "(none yet)"
    return f"""Create exactly ONE original data-structures-and-algorithms practice problem and a complete C++17 solution in the current workspace.

Write exactly these four files in the current directory:
1. problem.md — clear problem statement, input/output format, constraints, 2-3 examples, and a short explanation of the intended approach.
2. solution.cpp — complete standalone C++17 program reading stdin and writing stdout. No markdown fences. Use simple beginner-friendly code and traditional index-based loops (for (int i = 0; i < ...; i++)); avoid range-based for loops. Include no file/network/process operations and no platform-specific APIs.
3. input.txt — a multi-case or representative test input matching the problem's input format. Include edge cases.
4. expected.txt — exact expected stdout for input.txt, with one output per line where appropriate.

Requirements:
- Choose a sensible topic and difficulty (mostly Easy/Medium, varied across arrays, strings, sorting, binary search, recursion, linked lists, stacks, queues, trees, graphs, greedy, and dynamic programming).
- Do not repeat or closely paraphrase any previous problem in this list:
{history_text}
- Make the problem self-contained and original; do not claim it is an official LeetCode problem.
- Ensure input.txt is valid and expected.txt is exactly what solution.cpp should print. Test cases should cover normal and edge cases.
- Keep solution.cpp compilable with g++ -std=c++17.
- Do not create or modify any other files. Do not run shell commands. Do not push or commit anything.
- Output only the files requested; the automation will compile, run and verify them.
"""


def generate_problem() -> Path:
    PROBLEMS.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    out_dir = PROBLEMS / f"problem-{stamp}"
    out_dir.mkdir(parents=True, exist_ok=False)
    history = load_json(HISTORY, [])
    prompt = make_prompt(out_dir, history)
    # Only allow Copilot to read and write files in this problem's working directory.
    result = run(
        ["copilot", "-p", prompt, "--allow-tool=read,write", "--no-ask-user", "--autopilot", "--max-autopilot-continues", "6", "-s"],
        cwd=out_dir,
        timeout=1200,
    )
    (out_dir / "copilot-output.log").write_text(result.stdout or "", encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"Copilot CLI failed (exit {result.returncode}). See {out_dir / 'copilot-output.log'}")
    required = ["problem.md", "solution.cpp", "input.txt", "expected.txt"]
    missing = [name for name in required if not (out_dir / name).is_file()]
    if missing:
        raise RuntimeError("Copilot did not create required files: " + ", ".join(missing))
    return out_dir


def compile_and_test(folder: Path) -> tuple[str, str]:
    source = folder / "solution.cpp"
    # A lightweight denylist catches obvious non-algorithmic/system access patterns.
    code = source.read_text(encoding="utf-8", errors="replace")
    suspicious = [r"\bsystem\s*\(", r"\bpopen\s*\(", r"\bCreateProcess\b", r"\bWinExec\b", r"#\s*include\s*[<\"]windows\.h"]
    if any(re.search(pattern, code, re.IGNORECASE) for pattern in suspicious):
        raise RuntimeError("Generated source contains a blocked system/process API; refusing to execute it.")

    exe = folder / "solution.exe"
    compile_result = run(["g++", "-std=c++17", "-O2", "-Wall", "-Wextra", "-pedantic", str(source), "-o", str(exe)], cwd=folder, timeout=120)
    (folder / "compile.log").write_text(compile_result.stdout or "", encoding="utf-8")
    if compile_result.returncode != 0:
        raise RuntimeError(f"g++ compilation failed. See {folder / 'compile.log'}")

    test_input = (folder / "input.txt").read_text(encoding="utf-8")
    expected = (folder / "expected.txt").read_text(encoding="utf-8")
    test_result = run([str(exe)], cwd=folder, timeout=10, input_text=test_input)
    actual = test_result.stdout or ""
    (folder / "actual.txt").write_text(actual, encoding="utf-8")
    if test_result.returncode != 0:
        raise RuntimeError(f"Test executable exited with code {test_result.returncode}.")
    if actual.split() != expected.split():
        raise RuntimeError(
            "Sample test mismatch. See input.txt, expected.txt and actual.txt. "
            "Nothing was committed or pushed."
        )
    report = "PASS: g++ compilation succeeded and actual output matches expected output (whitespace-normalized).\n"
    (folder / "test-result.txt").write_text(report, encoding="utf-8")
    return report, actual


def extract_title_and_topic(problem_md: str) -> tuple[str, str]:
    title = "Untitled DSA Problem"
    for line in problem_md.splitlines():
        if line.strip().startswith("#"):
            title = re.sub(r"^#+\s*", "", line.strip())[:160]
            break
    topic_match = re.search(r"(?im)^\s*(?:topic|category)\s*:\s*(.+)$", problem_md)
    topic = topic_match.group(1).strip()[:80] if topic_match else "DSA"
    return title, topic


def git_push(folder: Path) -> None:
    # Commit only the newly generated problem folder and history file.
    rel = folder.relative_to(ROOT).as_posix()
    for cmd in (["git", "add", rel, "state/solved.json"], ["git", "commit", "-m", f"Add DSA solution: {folder.name}"], ["git", "push", "origin", "HEAD"]):
        result = run(list(cmd), cwd=ROOT, timeout=180)
        if result.stdout:
            logging.info(result.stdout.strip())
        if result.returncode != 0:
            raise RuntimeError(f"Git command failed: {' '.join(cmd)}\n{result.stdout}")


def execute_once(force: bool = False) -> int:
    try:
        if not check_due(force):
            return 0
        for command in ("copilot", "g++", "git"):
            require_command(command)
        if not (ROOT / ".git").exists():
            raise RuntimeError("This folder is not a Git repository. Run setup.ps1 first.")
        folder = generate_problem()
        problem_text = (folder / "problem.md").read_text(encoding="utf-8")
        report, _ = compile_and_test(folder)
        history = load_json(HISTORY, [])
        title, topic = extract_title_and_topic(problem_text)
        history.append({"title": title, "topic": topic, "folder": folder.relative_to(ROOT).as_posix(), "created_at": dt.datetime.now(dt.timezone.utc).isoformat()})
        save_json(HISTORY, history)
        git_push(folder)
        save_json(LAST_SUCCESS, {"last_success_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "last_problem": title})
        logging.info("SUCCESS: %s | %s", title, report.strip())
        return 0
    except Exception as exc:
        logging.exception("Run failed: %s", exc)
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate, test and publish one DSA problem using GitHub Copilot CLI.")
    parser.add_argument("--force", action="store_true", help="Bypass the 24-hour guard for a manual run.")
    parser.add_argument("--daemon", action="store_true", help="Stay running and check every five minutes; intended for Task Scheduler.")
    args = parser.parse_args()
    setup_logging()
    logging.info("DSA AutoPilot started.")
    if not args.daemon:
        return execute_once(args.force)

    logging.info("Daemon mode: checking for an eligible run every five minutes.")
    while True:
        result = execute_once(False)
        # Avoid repeatedly calling Copilot after a failed attempt. A later retry is automatic.
        time.sleep(3600 if result != 0 else 300)


if __name__ == "__main__":
    raise SystemExit(main())
