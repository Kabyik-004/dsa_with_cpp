[CmdletBinding()]
param([switch]$EnableSchedule)

$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    foreach ($name in @('python.exe','git.exe','gh.exe','copilot.exe')) {
        Get-Command $name -CommandType Application -ErrorAction Stop | Out-Null
    }
    $repo = 'https://github.com/Kabyik-004/dsa_with_cpp.git'
    $account = gh api user --jq .login
    if ($LASTEXITCODE -ne 0 -or $account -ne 'Kabyik-004') {
        throw 'GitHub CLI must be authenticated as Kabyik-004.'
    }
    $origin = git remote get-url origin 2>$null
    if ($LASTEXITCODE -ne 0) {
        git remote add origin $repo
    } elseif ($origin -in @($repo, 'git@github.com:Kabyik-004/dsa_with_cpp.git')) {
        git remote set-url origin $repo
    } else {
        throw 'Existing origin points elsewhere. Check this checkout before running setup.'
    }
    if ($LASTEXITCODE -ne 0) { throw 'Could not configure origin.' }
    $pushUrls = @(git remote get-url --push --all origin)
    if ($LASTEXITCODE -ne 0 -or $pushUrls.Count -ne 1 -or $pushUrls[0] -ne $repo) {
        throw 'Unexpected origin push URL. Check clone-local Git configuration.'
    }
    gh auth setup-git --hostname github.com
    if ($LASTEXITCODE -ne 0) { throw 'Could not configure the GitHub CLI credential helper.' }
    $env:GIT_TERMINAL_PROMPT = '0'
    $env:GCM_INTERACTIVE = 'Never'
    if ((git symbolic-ref HEAD) -ne 'refs/heads/main') { throw 'Switch to main before running setup.' }
    git push --dry-run origin HEAD:refs/heads/main
    if ($LASTEXITCODE -ne 0) { throw 'The non-interactive Git push probe failed.' }

    if ($EnableSchedule) {
        python .\autopilot.py --check-deployment
        if ($LASTEXITCODE -ne 0) { throw 'Complete the isolated end-to-end publication before enabling login automation.' }
        $python = python -c 'import sys; print(sys.executable)'
        if ($LASTEXITCODE -ne 0) { throw 'Could not resolve the Python interpreter.' }
        $pythonw = Join-Path (Split-Path -Parent $python) 'pythonw.exe'
        if (!(Test-Path -LiteralPath $pythonw -PathType Leaf)) {
            throw 'A Python installation with pythonw.exe is required for silent scheduling.'
        }
        $taskName = 'DSA AutoPilot'
        $task = Get-ScheduledTask -TaskName $taskName -TaskPath '\' -ErrorAction SilentlyContinue
        if ($task -and $task.State -eq 'Running') {
            throw 'Stop the running DSA AutoPilot task before changing its registration.'
        }
        $script = Join-Path $PSScriptRoot 'autopilot.py'
        $user = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
        $action = New-ScheduledTaskAction -Execute $pythonw -Argument "`"$script`" --scheduled" -WorkingDirectory $PSScriptRoot
        $login = New-ScheduledTaskTrigger -AtLogOn -User $user
        $periodic = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) `
            -RepetitionInterval (New-TimeSpan -Minutes 5)
        $principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
        $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew `
            -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 1)
        Register-ScheduledTask -TaskName $taskName -TaskPath '\' -Action $action -Trigger $login,$periodic `
            -Principal $principal -Settings $settings -Description 'Publish one validated DSA problem when due.' -Force | Out-Null
        Start-ScheduledTask -TaskName $taskName -TaskPath '\'
    }
}
finally {
    Pop-Location
}
