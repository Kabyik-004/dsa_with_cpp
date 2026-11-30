"""Windows DSA AutoPilot entry point."""
from __future__ import annotations

import argparse
from contextlib import ExitStack
import datetime as dt
import logging
from logging.handlers import RotatingFileHandler
import os
import tempfile
import time
from pathlib import Path

from generation import describe, generate_problem, independent_review
from publication import git, publish, ready_to_generate, remote_tip, stage_publication, verify_checkout
from runtime import HISTORY, LAST_SUCCESS, LOGS, PENDING, RETRY, STATE
from runtime import load_json, now, read_time, run_lock, save_json
from validation import isolated_output, preflight, scheduled_desktop, validate


GENERATION_RETRY_DELAY = dt.timedelta(minutes=5)
MAX_DAILY_ATTEMPTS = 2


def setup_logging():
    if logging.getLogger().handlers:
        return
    LOGS.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[RotatingFileHandler(LOGS / "autopilot.log", encoding="utf-8",
                                     maxBytes=1_000_000, backupCount=3)],
    )


def local_date(instant):
    return instant.astimezone().date()


def check_due(force=False):
    data = load_json(LAST_SUCCESS, None)
    if data is None:
        return True
    return force or local_date(now()) > local_date(read_time(data["last_success_utc"]))


def retry_waiting(retry):
    current = now()
    if "generation_started_utc" in retry:
        started = read_time(retry["generation_started_utc"])
        if local_date(current) <= local_date(started):
            if retry.get("attempts", 1) >= MAX_DAILY_ATTEMPTS or current < started + GENERATION_RETRY_DELAY:
                return True
        if "after" not in retry:
            return False
    return current < read_time(retry["after"])


def execute_once(force=False, scheduled=False):
    with run_lock(STATE / "autopilot.lock") as acquired, ExitStack() as resources:
        if not acquired:
            return 0
        setup_logging()
        try:
            pending = load_json(PENDING, None)
            if pending is None and not check_due(force):
                logging.info("Skipped. A problem has already been published for this local date.")
                return 0
            retry = load_json(RETRY, {}) or {}
            if (not force and retry and (pending is None or retry.get("phase") == "publication")
                    and retry_waiting(retry)):
                return 0

            if pending is None:
                save_json(RETRY, {**retry, "after": (now() + dt.timedelta(minutes=15)).isoformat()})
                history = load_json(HISTORY, [])
                base = ready_to_generate()
                if scheduled:
                    resources.enter_context(scheduled_desktop())
                preflight()
                started = now()
                attempts = 1
                previous = retry.get("generation_started_utc")
                if previous and local_date(read_time(previous)) == local_date(started):
                    attempts += retry.get("attempts", 1)
                # Reserve the attempt before calling Copilot so a restart respects the limit.
                save_json(RETRY, {"generation_started_utc": started.isoformat(), "attempts": attempts})
                logging.info("Starting generation attempt %d for %s (automatic limit %d).",
                             attempts, local_date(started), MAX_DAILY_ATTEMPTS)
                with tempfile.TemporaryDirectory(prefix="dsa-autopilot-") as work:
                    generation = Path(work) / "generation"
                    review = Path(work) / "review"
                    generation.mkdir()
                    review.mkdir()
                    files = generate_problem(generation, history)
                    entry = describe(files["problem.md"].decode("utf-8"), history)
                    expected, extra_input, extra_expected = independent_review(review, files)
                    validate(files, expected)
                    if isolated_output(files["solution.cpp"], extra_input).split() != extra_expected.split():
                        raise RuntimeError("Solution output differs on the independent edge cases.")
                    folder = now().strftime("problems/problem-%Y%m%dT%H%M%S%fZ")
                    pending = stage_publication(folder, files, entry, base)

            save_json(RETRY, {"after": (now() + dt.timedelta(hours=1)).isoformat(),
                              "phase": "publication"})
            commit = publish(pending)
            RETRY.unlink(missing_ok=True)
            logging.info("Published verified problem at %s.", commit)
            return 0
        except (RuntimeError, OSError, ValueError, KeyError, TypeError) as exc:
            logging.error("Run failed (%s). %s", type(exc).__name__, exc)
            return 1


def main():
    parser = argparse.ArgumentParser(description="Generate, validate and publish one daily DSA problem.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--force", action="store_true", help="Bypass the schedule and retry guard once.")
    mode.add_argument("--daemon", action="store_true", help="Check every five minutes.")
    mode.add_argument("--scheduled", action="store_true", help="Check once and manage the local Docker Desktop instance.")
    mode.add_argument("--preflight", action="store_true", help="Probe the isolated compiler without using Copilot.")
    mode.add_argument("--check-deployment", action="store_true", help="Check the sandbox and a confirmed publication.")
    args = parser.parse_args()

    if args.preflight or args.check_deployment:
        try:
            preflight()
            if args.check_deployment:
                verify_checkout()
                state = load_json(LAST_SUCCESS, {})
                tip = remote_tip()
                if (not state.get("commit") or git("rev-parse", "HEAD") != tip
                        or git("merge-base", state["commit"], tip) != state["commit"]):
                    raise RuntimeError("Local main must match remote main and include a successful publication.")
            print("Preflight passed.")
            return 0
        except (RuntimeError, OSError, ValueError) as exc:
            print(str(exc))
            return 1
    if not args.daemon:
        if args.scheduled:
            os.environ["DOCKER_CONTEXT"] = "desktop-linux"
        result = execute_once(args.force, scheduled=args.scheduled)
        if result and not args.scheduled:
            print("AutoPilot failed. See logs/autopilot.log.")
        return result
    while True:
        execute_once()
        time.sleep(300)


if __name__ == "__main__":
    raise SystemExit(main())
