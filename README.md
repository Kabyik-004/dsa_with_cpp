# DSA AutoPilot for Windows

DSA AutoPilot publishes one original interview-style DSA problem and C++17
solution to [Kabyik-004/dsa_with_cpp](https://github.com/Kabyik-004/dsa_with_cpp)
at most once per Windows local calendar date during normal operation. A login
task checks every five minutes. After a shutdown or sleep, the next eligible
check publishes one problem for the current date.

## Setup

1. Keep the checkout available offline in OneDrive and use a local Windows
   session with Python 3.10+ (including pythonw.exe), Git, GitHub CLI, and
   the native GitHub Copilot CLI executable on PATH.
2. Sign in with GitHub CLI and Copilot CLI if needed. The project uses
   the existing Kabyik-004 session. Run the setup script to verify the
   account, configure HTTPS with GitHub CLI's credential helper, and
   perform a non-interactive dry-run push. It works with the existing
   repository and tracked branch.

   ```powershell
   .\setup.ps1
   ```

3. Install [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
   with its WSL 2 Linux backend if it is missing. Windows can require
   administrator approval and a restart to enable WSL 2. Complete Docker
   Desktop onboarding and leave **Start Docker Desktop when you sign in**
   off to let AutoPilot start Docker on demand. The compiler lives in the Docker image, so a host
   compiler installation is optional.
4. Pull the compiler image once and test the isolated runner. These
   commands use zero Copilot generations.

   ```powershell
   docker pull gcc:14-bookworm
   python .\autopilot.py --preflight
   python -m unittest -v
   ```

5. From clean, synchronized main, run the first publication. Verify the
   reported commit on GitHub and run the command again to check that it
   skips generation on the same local date. Then register and start the login
   task.

   ```powershell
   python .\autopilot.py
   Get-Content .\logs\autopilot.log -Tail 20
   git log -1 --oneline
   python .\autopilot.py
   .\setup.ps1 -EnableSchedule
   Get-ScheduledTaskInfo -TaskName 'DSA AutoPilot'
   ```

The task runs one check at sign-in and every five minutes while signed in.
It uses pythonw.exe with limited privileges, works on AC or battery, and ignores
overlapping starts. A due generation run starts Docker Desktop's Linux engine
if needed. When the run ends, it closes the Docker instance it started if no
containers are running and releases Docker's WSL distribution. Each check exits
and Windows Task Scheduler handles the next launch.

## Manual and scheduled operation

`python .\autopilot.py` performs one eligible check. `--force` bypasses
the time and retry guards for a manual run. `--daemon` repeats the check
every five minutes. Avoid running manual checks with `--force` unless
you intend to bypass the daily cadence or retry a known resolved error.

```powershell
Get-ScheduledTask -TaskName 'DSA AutoPilot'
Get-ScheduledTaskInfo -TaskName 'DSA AutoPilot'
Start-ScheduledTask -TaskName 'DSA AutoPilot'
Stop-ScheduledTask -TaskName 'DSA AutoPilot'
Disable-ScheduledTask -TaskName 'DSA AutoPilot'
Enable-ScheduledTask -TaskName 'DSA AutoPilot'
Unregister-ScheduledTask -TaskName 'DSA AutoPilot' -Confirm:$false
```

To pause immediately, disable the task and stop any running instance.
To resume immediately, enable and start it. Unregistering the task
leaves the repository and local state in place.

## Pipeline, recovery, and troubleshooting

- `autopilot.py` owns cadence and retries. `runtime.py` provides atomic
  state replacement, the operating-system process lock, and noninteractive
  subprocesses.
- `generation.py` rotates topics, compares normalized titles and text
  fingerprints against history, and passes a bounded sample of previous
  titles to Copilot. Text similarity is heuristic, and a paraphrased
  duplicate can still pass.
- `validation.py` compiles and executes the candidate in separate
  disposable container runs for the original and independent inputs.
  A separate Copilot session derives expected outputs from the statement
  and input without seeing the answer or solution, then adds edge cases.
  This detects some correlated mistakes, and even agreeing finite tests
  can miss bugs or performance problems.
- `publication.py` journals the validated bytes, commits the four problem
  files plus `state/solved.json`, and confirms remote main before writing
  `state/last_success.json`. A pending run is retried before new
  generation. A locally committed history entry can precede its remote
  publication. Preserve `state/pending.json` and `state/validated` while
  resolving a Git failure. Unexpected branch changes stop publication
  until resolved. After a crash during push, the local date of remote
  confirmation determines when the next publication is due.
- Check `logs/autopilot.log` for failures. Logs rotate locally. A missing
  container engine, network failure before generation, or dirty branch
  backs off for 15 minutes. Publication retries after one hour. If generation
  or validation fails, AutoPilot can start one more attempt five minutes after the
  first started. It allows two automatic attempts per local date, including
  across restarts. A new date starts a fresh allowance. If Copilot exits
  with code 1 after writing the complete file set, AutoPilot logs the exit
  and continues through the usual independent review and execution checks.
  A successful run on the first attempt uses two Copilot CLI
  sessions. Usage and charges depend on the account and model.
- GitHub CLI manages credentials. If HTTPS access fails, verify the
  active GitHub account with `gh api user --jq .login` and rerun setup.
  If state is corrupt, restore the affected file from a known good
  copy before retrying. Keep one active checkout and machine. The local
  lock prevents duplicate processes on this laptop, and OneDrive sync
  does not provide a distributed lock.

## Execution isolation

Compilation and execution use a non-root Linux user, a read-only root
filesystem, no container network, no host-directory mounts, dropped
capabilities, bounded temporary storage, and process, CPU, memory, output,
and wall-clock limits. Generated programs can still use processes and
files inside the container within its restrictions. The container depends
on the trustworthiness of Docker, its Linux VM and kernel, and the
locally installed compiler image. There is no fallback to native execution.
Copilot's file-tool permissions and path verification are separate from
the container boundary. Keep the checkout, local tool configuration and
Docker installation under your account's control.

References for the tool permissions and container options are available
in the [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
and [Docker container run reference](https://docs.docker.com/reference/cli/docker/container/run/).
