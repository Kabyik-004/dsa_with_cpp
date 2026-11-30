import datetime as dt
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from contextlib import ExitStack
from unittest.mock import patch

import autopilot
import generation
import publication
import runtime
import validation


STATEMENT = """# Interval Rotations
Topic: Arrays
Difficulty: Easy
## Description
Rotate a segment of the array and count the positions that keep their values.
## Input Format
Read the array.
## Output Format
Print the count.
## Constraints
Use a nonempty array.
## Examples
See the test input.
## Approach
Compare the original and rotated positions.
Time complexity: O(n)
Space complexity: O(n)
"""
FILES = {"problem.md": STATEMENT.encode(), "solution.cpp": b"int main() {}\n",
         "input.txt": b"1\n", "expected.txt": b"0\n"}
FOLDER = "problems/problem-20261129T123456123456Z"


class LocalStateTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_first_run_and_local_midnight(self):
        local_zone = dt.timezone(dt.timedelta(hours=5, minutes=30))
        stamp = dt.datetime(2026, 1, 1, 18, tzinfo=dt.timezone.utc)
        path = self.root / "last.json"
        with (patch.object(autopilot, "LAST_SUCCESS", path),
              patch.object(autopilot, "local_date", side_effect=lambda instant: instant.astimezone(local_zone).date()),
              patch.object(autopilot, "now") as clock):
            self.assertTrue(autopilot.check_due())
            runtime.save_json(path, {"last_success_utc": stamp.isoformat()})
            clock.return_value = stamp + dt.timedelta(minutes=29, seconds=59)
            self.assertFalse(autopilot.check_due())
            self.assertTrue(autopilot.check_due(force=True))
            retry = {"generation_started_utc": clock.return_value.isoformat()}
            self.assertTrue(autopilot.retry_waiting(retry))
            clock.return_value = stamp + dt.timedelta(minutes=30)
            self.assertTrue(autopilot.check_due())
            self.assertFalse(autopilot.retry_waiting(retry))

    def test_corrupt_state_fails_closed_and_failed_replace_preserves_prior_state(self):
        path = self.root / "state.json"
        runtime.save_json(path, [1])
        with patch.object(os, "replace", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                runtime.save_json(path, [2])
        self.assertEqual(runtime.load_json(path, []), [1])
        self.assertEqual(list(self.root.iterdir()), [path])
        path.write_text("{", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Invalid local state"):
            runtime.load_json(path, [])

    def test_lock_reopens_after_crashed_process(self):
        lock = self.root / "worker.lock"
        script = (
            "import sys, time; from pathlib import Path; from runtime import run_lock\n"
            "with run_lock(Path(sys.argv[1])) as acquired:\n"
            "    print(acquired, flush=True); time.sleep(30)\n"
        )
        child = subprocess.Popen([sys.executable, "-c", script, str(lock)],
                                 stdout=subprocess.PIPE, text=True)
        try:
            self.assertEqual(child.stdout.readline().strip(), "True")
            with runtime.run_lock(lock) as acquired:
                self.assertFalse(acquired)
        finally:
            child.kill()
            child.wait(timeout=10)
            child.stdout.close()
        with runtime.run_lock(lock) as acquired:
            self.assertTrue(acquired)


class GenerationTests(unittest.TestCase):
    def test_copilot_failure_and_missing_files(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp) / "generation"
            folder.mkdir()
            with patch.object(generation, "run", return_value=subprocess.CompletedProcess([], 1)):
                with self.assertRaisesRegex(RuntimeError, "Copilot generation failed"):
                    generation.generate_problem(folder, [])
            with patch.object(generation, "run", return_value=subprocess.CompletedProcess([], 0)):
                with self.assertRaisesRegex(RuntimeError, "exactly the requested"):
                    generation.generate_problem(folder, [])

    def test_exit_one_with_complete_files_still_requires_independent_agreement(self):
        with TemporaryDirectory() as temp, patch.object(generation, "run", return_value=subprocess.CompletedProcess([], 1)):
            folder = Path(temp) / "generation"
            review = Path(temp) / "review"
            folder.mkdir()
            review.mkdir()
            for name, data in FILES.items():
                (folder / name).write_bytes(data)
            with self.assertLogs(level="WARNING"):
                files = generation.generate_problem(folder, [])
            self.assertEqual(files, FILES)
            (review / "review-expected.txt").write_bytes(b"1")
            (review / "extra-input.txt").write_bytes(b"2")
            (review / "extra-expected.txt").write_bytes(b"3")
            with self.assertLogs(level="WARNING"), self.assertRaisesRegex(RuntimeError, "reviewer disagreed"):
                generation.independent_review(review, files)
            (review / "review-expected.txt").write_bytes(b"0")
            with self.assertLogs(level="WARNING"):
                self.assertEqual(generation.independent_review(review, files), ("0", b"2", "3"))

    def test_joined_metadata_in_generated_statement(self):
        history = [{"title": "First"}, {"title": "Second"}]
        for topic in ("Hashing", "Arrays"):
            with self.subTest(topic=topic):
                labels = f"Topic: {topic} and Difficulty: Medium."
                draft = STATEMENT.replace("Topic: Arrays\nDifficulty: Easy", labels)
                files = {**FILES, "problem.md": draft.encode()}
                with patch.object(generation, "copilot_write", return_value=files):
                    result = generation.generate_problem(None, history)["problem.md"].decode()
                if topic == "Hashing":
                    self.assertEqual(result, draft.replace(labels, "Topic: Hashing\nDifficulty: Medium"))
                    self.assertEqual(generation.describe(result, history)["difficulty"], "Medium")
                else:
                    with self.assertRaisesRegex(RuntimeError, "scheduled topic"):
                        generation.describe(result, history)

    def test_duplicate_title_and_near_copy(self):
        entry = generation.describe(STATEMENT, [])
        rotated = STATEMENT.replace("Topic: Arrays", "Topic: Strings")
        with self.assertRaisesRegex(RuntimeError, "resembles"):
            generation.describe(rotated.replace("Interval Rotations", "INTERVAL--ROTATIONS"), [entry])
        with self.assertRaisesRegex(RuntimeError, "resembles"):
            generation.describe(rotated.replace("Interval Rotations", "Segment Cycling"), [entry])

    def test_output_mismatch(self):
        with patch.object(validation, "isolated_output", return_value="1"):
            with self.assertRaisesRegex(RuntimeError, "differs"):
                validation.validate(FILES, "0")

    def test_compile_failure_and_timeout(self):
        for code, message in [(20, "compilation failed"), (21, "timed out")]:
            with self.subTest(code=code):
                with patch.object(validation, "run", return_value=subprocess.CompletedProcess([], code, "", "")):
                    with self.assertRaisesRegex(RuntimeError, message):
                        validation.isolated_output(b"x", b"y")

    def test_docker_failure_does_not_fall_back_to_host(self):
        with patch.object(validation, "run", side_effect=RuntimeError("unavailable")) as runner:
            with self.assertRaisesRegex(RuntimeError, "unavailable"):
                validation.preflight()
        self.assertEqual([call.args[0][:2] for call in runner.call_args_list],
                         [["docker", "run"], ["docker", "rm"]])


class PipelineTests(unittest.TestCase):
    def test_scheduled_desktop_starts_and_cleans_up_when_cli_reports_stopped(self):
        status = subprocess.CompletedProcess([], 1, "", "Could not retrieve status. Is Docker Desktop running?")
        started = subprocess.CompletedProcess([], 0, "", "")
        with (patch.object(validation, "os", SimpleNamespace(name="nt")),
              patch.object(validation, "run", side_effect=[status, started]) as run,
              patch.object(validation, "stop_idle_desktop") as stop):
            with validation.scheduled_desktop():
                stop.assert_not_called()
            run.assert_called_with(["docker", "desktop", "start", "--timeout", "120"], timeout=125)
            stop.assert_called_once()

    def test_pending_work_recovers_before_schedule_without_generation(self):
        with TemporaryDirectory() as temp, ExitStack() as stack:
            root = Path(temp)
            stack.enter_context(patch.object(autopilot, "STATE", root))
            stack.enter_context(patch.object(autopilot, "PENDING", root / "pending.json"))
            stack.enter_context(patch.object(autopilot, "RETRY", root / "retry.json"))
            stack.enter_context(patch.object(autopilot, "setup_logging"))
            due = stack.enter_context(patch.object(autopilot, "check_due", return_value=False))
            generate = stack.enter_context(patch.object(autopilot, "generate_problem"))
            publish = stack.enter_context(patch.object(autopilot, "publish", return_value="commit"))
            runtime.save_json(autopilot.PENDING, {"entry": "existing"})
            runtime.save_json(autopilot.RETRY, {"after": (runtime.now() + dt.timedelta(hours=1)).isoformat()})
            self.assertEqual(autopilot.execute_once(), 0)
            publish.assert_called_once_with({"entry": "existing"})
            generate.assert_not_called()
            due.assert_not_called()

    def test_generation_failure_persists_cooldown(self):
        with TemporaryDirectory() as temp, ExitStack() as stack:
            root = Path(temp)
            for name in ("PENDING", "RETRY", "LAST_SUCCESS", "HISTORY"):
                stack.enter_context(patch.object(autopilot, name, root / (name + ".json")))
            stack.enter_context(patch.object(autopilot, "STATE", root))
            stack.enter_context(patch.object(autopilot, "setup_logging"))
            stack.enter_context(patch.object(autopilot, "preflight"))
            ready = stack.enter_context(patch.object(autopilot, "ready_to_generate", return_value="base"))
            clock = stack.enter_context(patch.object(autopilot, "now"))
            start = dt.datetime(2026, 11, 30, 1).astimezone()
            clock.return_value = start
            generate = stack.enter_context(patch.object(autopilot, "generate_problem",
                                                        side_effect=RuntimeError("fixture failure")))
            with self.assertLogs(level="ERROR"):
                self.assertEqual(autopilot.execute_once(), 1)
            self.assertEqual(autopilot.execute_once(), 0)
            generate.assert_called_once()
            # Existing installations recorded the first attempt without a count.
            runtime.save_json(autopilot.RETRY, {"generation_started_utc": start.isoformat()})
            clock.return_value = start + dt.timedelta(minutes=4, seconds=59)
            self.assertEqual(autopilot.execute_once(), 0)
            generate.assert_called_once()
            clock.return_value = start + dt.timedelta(minutes=5)
            ready.side_effect = RuntimeError("offline")
            with self.assertLogs(level="ERROR"):
                self.assertEqual(autopilot.execute_once(), 1)
            ready.side_effect = None
            self.assertEqual(autopilot.execute_once(), 0)
            clock.return_value += dt.timedelta(minutes=15)
            with self.assertLogs(level="ERROR"):
                self.assertEqual(autopilot.execute_once(), 1)
            self.assertEqual(generate.call_count, 2)
            clock.return_value += dt.timedelta(hours=2)
            self.assertEqual(autopilot.execute_once(), 0)
            self.assertEqual(generate.call_count, 2)
            clock.return_value = start + dt.timedelta(days=1)
            with self.assertLogs(level="ERROR"):
                self.assertEqual(autopilot.execute_once(), 1)
            self.assertEqual(generate.call_count, 3)
            self.assertEqual(runtime.load_json(autopilot.RETRY, {})["attempts"], 1)
            self.assertFalse(autopilot.LAST_SUCCESS.exists())


class PublicationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        parent = Path(temp.name)
        self.root = parent / "work"
        self.root.mkdir()
        remote = parent / "remote.git"
        state = self.root / "state"
        stack = ExitStack()
        self.addCleanup(stack.close)
        for name, value in {
            "ROOT": self.root, "STATE": state, "HISTORY": state / "solved.json",
            "PENDING": state / "pending.json", "LAST_SUCCESS": state / "last_success.json",
            "REMOTE": remote.as_posix(),
        }.items():
            stack.enter_context(patch.object(publication, name, value))
        self.git = publication.git
        self.git("init", "--quiet", "--initial-branch=main")
        self.git("init", "--quiet", "--bare", remote.as_posix())
        self.git("config", "user.name", "Local integration test")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        (self.root / ".gitignore").write_text("/state/*\n!/state/solved.json\n", encoding="utf-8")
        runtime.save_json(publication.HISTORY, [])
        self.git("add", ".gitignore", "state/solved.json")
        self.git("commit", "--quiet", "-m", "Fixture")
        self.git("remote", "add", "origin", remote.as_posix())
        self.git("push", "origin", "HEAD:refs/heads/main")
        base = publication.ready_to_generate()
        self.journal = publication.stage_publication(FOLDER, FILES, generation.describe(STATEMENT, []), base)

    def fail_git(self, verb):
        def run_git(*args, **kwargs):
            if args[0] == verb:
                raise RuntimeError("simulated Git failure")
            return self.git(*args, **kwargs)
        return patch.object(publication, "git", side_effect=run_git)

    def test_commit_failure_then_restart(self):
        (self.root / "unrelated.txt").write_text("keep", encoding="utf-8")
        with self.fail_git("commit"), self.assertRaisesRegex(RuntimeError, "simulated"):
            publication.publish(self.journal)
        self.assertFalse(publication.LAST_SUCCESS.exists())
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "")
        self.check_recovery()

    def test_push_failure_then_restart_reuses_commit(self):
        with self.fail_git("push"), self.assertRaisesRegex(RuntimeError, "simulated"):
            publication.publish(self.journal)
        self.assertFalse(publication.LAST_SUCCESS.exists())
        original = self.git("rev-parse", "HEAD")
        self.assertEqual(self.check_recovery(), original)

    def test_restart_after_git_add_before_commit(self):
        with patch.object(publication, "git") as runner:
            def interrupt(*args, **kwargs):
                if args[0] == "commit":
                    raise KeyboardInterrupt
                return self.git(*args, **kwargs)
            runner.side_effect = interrupt
            with self.assertRaises(KeyboardInterrupt):
                publication.publish(self.journal)
        self.assertTrue(self.git("diff", "--cached", "--name-only"))
        self.check_recovery()

    def test_push_succeeded_before_state_update(self):
        original_save = publication.save_json
        def interrupted(path, data):
            if path == publication.PENDING:
                raise OSError("interrupted")
            original_save(path, data)
        with patch.object(publication, "save_json", side_effect=interrupted):
            with self.assertRaisesRegex(OSError, "interrupted"):
                publication.publish(self.journal)
        expected = publication.remote_tip()
        with self.fail_git("push"):
            self.assertEqual(self.check_recovery(), expected)

    def test_first_run_publishes_and_second_run_skips_generation(self):
        publication.PENDING.unlink()
        with ExitStack() as stack:
            for name in ("STATE", "PENDING", "HISTORY", "LAST_SUCCESS"):
                stack.enter_context(patch.object(autopilot, name, getattr(publication, name)))
            stack.enter_context(patch.object(autopilot, "RETRY", publication.STATE / "retry.json"))
            stack.enter_context(patch.object(autopilot, "setup_logging"))
            stack.enter_context(patch.object(autopilot, "preflight"))
            generate = stack.enter_context(patch.object(autopilot, "generate_problem", return_value=FILES))
            stack.enter_context(patch.object(autopilot, "independent_review",
                                             return_value=("0", b"2\n", "0")))
            check = stack.enter_context(patch.object(validation, "isolated_output", return_value="0"))
            extra = stack.enter_context(patch.object(autopilot, "isolated_output", return_value="0"))
            desktop = stack.enter_context(patch.object(autopilot, "scheduled_desktop"))
            self.assertEqual(autopilot.execute_once(), 0)
            self.assertEqual(autopilot.execute_once(scheduled=True), 0)
            desktop.assert_not_called()
            generate.assert_called_once()
            check.assert_called_once_with(FILES["solution.cpp"], FILES["input.txt"])
            extra.assert_called_once_with(FILES["solution.cpp"], b"2\n")
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "2")
        self.assertEqual(publication.remote_tip(),
                         runtime.load_json(publication.LAST_SUCCESS, {})["commit"])

    def check_recovery(self):
        journal = runtime.load_json(publication.PENDING, None)
        head = publication.publish(journal)
        self.assertEqual(publication.remote_tip(), head)
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "2")
        self.assertEqual(len(runtime.load_json(publication.HISTORY, [])), 1)
        self.assertEqual(runtime.load_json(publication.LAST_SUCCESS, {})["commit"], head)
        self.assertFalse(publication.PENDING.exists())
        return head


if __name__ == "__main__":
    unittest.main()
