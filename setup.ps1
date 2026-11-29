$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

function Has-Command([string]$Name) {
    return [bool](Get-Command $Name -ErrorAction SilentlyContinue)
}

function Install-WingetPackage([string]$Id) {
    if (-not (Has-Command 'winget')) { throw "WinGet is not available. Install App Installer or install $Id manually." }
    Write-Host "Installing $Id ..." -ForegroundColor Cyan
    winget install --id $Id -e --accept-source-agreements --accept-package-agreements
}

Write-Host "=== DSA AutoPilot setup ===" -ForegroundColor Cyan
if (-not (Has-Command 'python')) { throw 'Python 3 is required. Install Python 3.10+ and enable Add Python to PATH, then rerun setup.' }
if (-not (Has-Command 'git')) { Install-WingetPackage 'Git.Git' }
if (-not (Has-Command 'gh')) { Install-WingetPackage 'GitHub.cli' }
if (-not (Has-Command 'copilot')) { Install-WingetPackage 'GitHub.Copilot' }

# Refresh PATH in this PowerShell process after WinGet installations.
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
foreach ($cmd in @('python','git','gh','copilot','g++')) {
    if (-not (Has-Command $cmd)) {
        if ($cmd -eq 'g++') {
            throw 'g++ was not found. Install a C++17 MinGW-w64 toolchain (MSYS2 UCRT64 recommended), add its bin folder to PATH, reopen PowerShell, and rerun setup.'
        }
        throw "$cmd was not found after installation. Reopen PowerShell and rerun setup."
    }
}

Write-Host "`nAuthenticate GitHub CLI (for repository creation and Git push)." -ForegroundColor Yellow
gh auth status 2>$null
if ($LASTEXITCODE -ne 0) { gh auth login; if ($LASTEXITCODE -ne 0) { throw 'GitHub CLI authentication failed.' } }

Write-Host "`nAuthenticate Copilot CLI (same GitHub account with Copilot access)." -ForegroundColor Yellow
copilot login
if ($LASTEXITCODE -ne 0) { throw 'Copilot CLI login failed.' }

# Configure a local Git author identity from the authenticated GitHub account.
$ghLogin = gh api user --jq .login
$ghName = gh api user --jq .name 2>$null
$ghEmail = gh api user --jq .email 2>$null
if ([string]::IsNullOrWhiteSpace($ghName) -or $ghName -eq 'null') { $ghName = $ghLogin }
if ([string]::IsNullOrWhiteSpace($ghEmail) -or $ghEmail -eq 'null') { $ghEmail = "$ghLogin@users.noreply.github.com" }
$repoName = Read-Host 'New GitHub repository name [dsa-autopilot]'
if ([string]::IsNullOrWhiteSpace($repoName)) { $repoName = 'dsa-autopilot' }
$visibility = Read-Host 'Repository visibility: public or private [private]'
if ([string]::IsNullOrWhiteSpace($visibility)) { $visibility = 'private' }
if ($visibility -notin @('public','private')) { throw 'Visibility must be public or private.' }

New-Item -ItemType Directory -Force -Path 'problems','state','logs' | Out-Null
if (-not (Test-Path '.git')) { git init; if ($LASTEXITCODE -ne 0) { throw 'git init failed.' } }
git config user.name $ghName
git config user.email $ghEmail
if (-not (Test-Path '.gitignore')) {
@'
__pycache__/
*.pyc
state/last_success.json
logs/*.log
problems/*/solution.exe
problems/*/actual.txt
problems/*/compile.log
problems/*/copilot-output.log
'@ | Set-Content -Encoding UTF8 '.gitignore'
}
if (-not (Test-Path 'state/solved.json')) { '[]' | Set-Content -Encoding UTF8 'state/solved.json' }
if (-not (Test-Path 'README.md')) { '# DSA AutoPilot' | Set-Content -Encoding UTF8 'README.md' }

git add .
git commit -m 'Initialize DSA AutoPilot'
if ($LASTEXITCODE -ne 0) {
    # An empty initial commit is harmless if there was nothing new to commit.
    Write-Host 'Initial commit may already exist; continuing.' -ForegroundColor Yellow
}

# Create the new remote repository and push the local project.
gh repo create $repoName "--$visibility" --source $Root --remote origin --push
if ($LASTEXITCODE -ne 0) { throw 'Repository creation/push failed. Check the repository name, authentication and network, then rerun setup.' }

$python = (Get-Command python).Source
$pythonw = Join-Path (Split-Path -Parent $python) 'pythonw.exe'
if (-not (Test-Path $pythonw)) { $pythonw = $python }
$script = Join-Path $Root 'autopilot.py'
$action = New-ScheduledTaskAction -Execute $pythonw -Argument "`"$script`" --daemon" -WorkingDirectory $Root
$logon = New-ScheduledTaskTrigger -AtLogOn
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName 'DSA AutoPilot' -Action $action -Trigger $logon -Principal $principal -Settings $settings -Description 'Checks every five minutes and generates, tests and pushes at most one DSA problem per 24 hours using GitHub Copilot CLI.' -Force | Out-Null

Write-Host "`nSetup complete." -ForegroundColor Green
Write-Host "Repository: https://github.com/$((gh api user --jq .login))/$repoName"
Write-Host 'Scheduled task: DSA AutoPilot (starts at logon and checks every five minutes; 24-hour success guard).'
Write-Host 'Run a test now with: python .\autopilot.py --force'
Write-Host 'The first automatic run will occur at the next eligible trigger.'
