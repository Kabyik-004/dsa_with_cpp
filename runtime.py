"""Local state, cross-process locking, and subprocess defaults."""
from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "state"
LOGS = ROOT / "logs"
LAST_SUCCESS = STATE / "last_success.json"
HISTORY = STATE / "solved.json"
PENDING = STATE / "pending.json"
RETRY = STATE / "retry.json"


def now():
    return dt.datetime.now(dt.timezone.utc)


def read_time(value):
    parsed = dt.datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def load_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return default
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError(f"Invalid local state in {path.name}; restore it before retrying.") from exc


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".autopilot-", delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(data)
            file.flush()
            os.fsync(file.fileno())
        except BaseException:
            file.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def save_json(path, value):
    atomic_write(path, (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


@contextmanager
def run_lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as file:
        file.seek(0)
        if os.name == "nt":
            import msvcrt

            acquire = lambda: msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            acquire = lambda: fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            acquire()
        except OSError as exc:
            if exc.errno not in (11, 13, 36):
                raise
            yield False
        else:
            yield True  # Closing the handle releases the lock, including after a crash.


def command(name):
    # Native executables only. CMD and PowerShell launchers would need shell parsing.
    found = shutil.which(name + ".exe" if os.name == "nt" else name)
    if not found and os.name == "nt" and name == "docker" and os.environ.get("LOCALAPPDATA"):
        docker = Path(os.environ["LOCALAPPDATA"]) / "Programs/DockerDesktop/resources/bin/docker.exe"
        if docker.is_file():
            found = docker
    if not found:
        raise RuntimeError(f"Required executable {name} is unavailable on PATH.")
    return str(Path(found).absolute())


def run(args, *, cwd=ROOT, timeout=30, input_text=None, input_bytes=None, env=None):
    options = {"stdin": subprocess.DEVNULL} if input_text is None else {"input": input_text}
    if input_bytes is not None:
        if input_text is not None:
            raise ValueError("Specify either input_text or input_bytes.")
        options = {"input": input_bytes}
    else:
        options.update(encoding="utf-8", errors="replace")
    try:
        result = subprocess.run(
            [command(args[0]), *args[1:]], cwd=cwd, timeout=timeout,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=env, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            **options,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"{args[0]} timed out after {timeout} seconds.") from None
    if input_bytes is not None:
        result.stdout = result.stdout.decode("utf-8", errors="replace")
        result.stderr = result.stderr.decode("utf-8", errors="replace")
    return result
