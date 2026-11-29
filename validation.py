"""Compile and run untrusted C++ in a disposable, offline Linux container."""
import base64
from contextlib import contextmanager
import json
import logging
import os
import uuid

from runtime import run

IMAGE = "gcc:14-bookworm"


def stop_idle_desktop():
    containers = run(["docker", "--context", "desktop-linux", "ps", "-q"])
    if containers.returncode or containers.stdout.strip():
        logging.info("Docker Desktop remains open because the container list is unavailable or nonempty.")
        return
    stopped = run(["docker", "desktop", "stop", "--timeout", "60"], timeout=65)
    if stopped.returncode:
        raise RuntimeError("Docker Desktop did not stop.")
    running = run(["wsl", "--list", "--running", "--quiet"])
    if running.returncode:
        raise RuntimeError("Could not check which WSL distributions are running.")
    if "docker-desktop" in running.stdout.replace("\x00", "").splitlines():
        terminated = run(["wsl", "--terminate", "docker-desktop"])
        if terminated.returncode:
            raise RuntimeError("Could not stop Docker's WSL distribution.")
    logging.info("Stopped Docker Desktop and released its WSL distribution.")


@contextmanager
def scheduled_desktop():
    if os.name != "nt":
        raise RuntimeError("Scheduled Docker Desktop management requires Windows.")
    status = run(["docker", "desktop", "status", "--format", "json"])
    if status.returncode:
        if "Is Docker Desktop running?" not in status.stderr:
            raise RuntimeError("Could not identify Docker Desktop's state.")
        started_here = True
    else:
        started_here = json.loads(status.stdout)["Status"] == "stopped"
    try:
        if started_here:
            started = run(["docker", "desktop", "start", "--timeout", "120"], timeout=125)
            if started.returncode:
                raise RuntimeError("Docker Desktop did not start.")
        yield
    finally:
        if started_here:
            try:
                stop_idle_desktop()
            except (RuntimeError, OSError) as exc:
                logging.error("Docker Desktop cleanup failed. %s", exc)


# Only the trusted driver is passed to the shell. Program source and input travel via stdin.
DRIVER = r"""
set -eu
cd /work
ulimit -f 256
IFS= read -r source
IFS= read -r sample
printf '%s' "$source" | base64 -d > solution.cpp
printf '%s' "$sample" | base64 -d > input.txt
if ! timeout -k 2s 120s g++ -std=c++17 -O2 -Wall -Wextra -pedantic solution.cpp -o solution > compile.log 2>&1; then
    head -c 8192 compile.log >&2
    exit 20
fi
set +e
timeout -k 1s 10s ./solution < input.txt > actual.txt 2> /dev/null
status=$?
set -e
case "$status" in
    0) cat actual.txt ;;
    124|137) exit 21 ;;
    *) exit 22 ;;
esac
"""


def isolated_output(source, sample):
    payload = b"\n".join(base64.b64encode(value) for value in (source, sample)) + b"\n"
    name = "dsa-autopilot-" + uuid.uuid4().hex
    try:
        result = run(
            ["docker", "run", "--rm", "--interactive", "--pull=never", "--name", name,
             "--network=none", "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
             "--user=65534:65534", "--pids-limit=32", "--memory=512m", "--memory-swap=512m",
             "--cpus=1", "--ulimit=core=0", "--log-driver=none",
             "--tmpfs", "/work:rw,exec,nosuid,nodev,size=32m,mode=1777",
             "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=32m,mode=1777",
             "--env", "HOME=/tmp", "--entrypoint", "/usr/bin/timeout",
             IMAGE, "-k", "2s", "135s", "/bin/sh", "-c", DRIVER],
            input_bytes=payload, timeout=150,
        )
    except RuntimeError as exc:
        try:
            run(["docker", "rm", "-f", name], timeout=10)
        except RuntimeError:
            pass  # The container's own deadline also bounds an abandoned invocation.
        raise exc
    messages = {20: "g++ compilation failed", 21: "Solution execution timed out",
                22: "Solution exited unsuccessfully"}
    if result.returncode:
        message = messages.get(result.returncode, f"Isolated runner failed (exit {result.returncode})")
        detail = result.stderr.strip() if result.returncode != 20 else ""
        raise RuntimeError(f"{message}. {detail[:500]}".strip())
    return result.stdout


def preflight():
    source = b"#include <iostream>\nint main() { int n; std::cin >> n; std::cout << n + 1; }"
    if isolated_output(source, b"41\n").split() != ["42"]:
        raise RuntimeError("Isolated compiler and execution probe returned unexpected output.")


def validate(files, independent_expected):
    actual = isolated_output(files["solution.cpp"], files["input.txt"])
    if actual.split() != independent_expected.split():
        raise RuntimeError("Solution output differs from the independent expected output.")
