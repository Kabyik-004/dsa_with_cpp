# DSA AutoPilot (Windows)

A Windows Task Scheduler + Python automation that asks GitHub Copilot CLI to create one new DSA problem and C++17 solution no more often than once every 24 hours, compiles and tests it with `g++`, then commits and pushes it to your GitHub repository.

## Important distinction

The VS Code Copilot extension is not itself a headless scripting interface. This project uses the official GitHub Copilot CLI, authenticated with the same GitHub account/Copilot entitlement. The CLI supports non-interactive prompts (`copilot -p`) and selective file permissions. See the official docs:

- https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically
- https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli
- https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-programmatic-reference

## Requirements

- Windows 10/11, PowerShell 5.1+
- Python 3.10+
- Git
- GitHub CLI (`gh`)
- GitHub Copilot CLI (`copilot`)
- `g++` (C++17 capable; e.g. MinGW-w64/MSYS2)
- GitHub account with Copilot access and permission to create repositories

## Install

1. Extract this folder somewhere permanent, e.g. `%USERPROFILE%\\DSA-AutoPilot`.
2. Open PowerShell in the extracted folder.
3. Run:

   ```powershell
   Set-ExecutionPolicy -Scope Process Bypass
   .\\setup.ps1
   ```

4. The setup script installs Git, GitHub CLI and Copilot CLI with WinGet when missing, guides you through `gh auth login` and `copilot login`, creates a new GitHub repository, initializes Git, and registers a scheduled task.
5. If `g++` is missing, install a C++17 MinGW-w64 toolchain (MSYS2 UCRT64 is recommended), add its `bin` directory to PATH, reopen PowerShell, and run setup again.

## Schedule behavior

The task starts a hidden background Python process at logon. It checks every five minutes, and a state file (`state/last_success.json`) prevents successful runs from happening more often than once per 24 hours. If the PC is off, the process stops; the next logon starts it again and it runs if the 24-hour window has elapsed. Failed runs do not consume the 24-hour window; failures are retried after one hour.

## Output structure

```text
problems/
  2026-01-01-120000/
    problem.md
    solution.cpp
    input.txt
    expected.txt
    test-result.txt
state/
  solved.json
  last_success.json
logs/
  autopilot.log
```

## Manual test

```powershell
python .\\autopilot.py --force
```

`--force` bypasses the 24-hour guard for a manual test. It still generates, compiles, tests, and pushes one problem.

## Manage the scheduled task

```powershell
Get-ScheduledTask -TaskName 'DSA AutoPilot'
Start-ScheduledTask -TaskName 'DSA AutoPilot'
Disable-ScheduledTask -TaskName 'DSA AutoPilot'
Enable-ScheduledTask -TaskName 'DSA AutoPilot'
Unregister-ScheduledTask -TaskName 'DSA AutoPilot' -Confirm:$false
```

## Safety and reliability notes

- The AI's own sample tests are not a proof of correctness. Review solutions before relying on them for interviews or coursework.
- The runner compiles and executes AI-generated C++ code to validate sample I/O. Generated code is still untrusted code; run this only on a machine/account where you accept that risk. This starter does not provide an OS-level sandbox.
- Copilot CLI usage is subject to your Copilot plan, usage limits, and any organization policy. The CLI may need to be updated as GitHub changes its interface.
- The automation only pushes if the compiler succeeds and the generated program's output matches the expected output.
- Git credentials are handled by Git Credential Manager / `gh`; no GitHub token is stored in this project.
