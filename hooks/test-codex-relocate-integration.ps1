$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$fixture = Join-Path ([IO.Path]::GetTempPath()) ('taskflow-relocate-integration-' + [guid]::NewGuid().ToString('N'))
$repo = Join-Path $fixture 'repo'
$codex = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
$worktreesRoot = if ($env:TASKFLOW_CODEX_WORKTREE_ROOT) { $env:TASKFLOW_CODEX_WORKTREE_ROOT } else { Join-Path $codex 'worktrees' }
$slug = 'relocate-test-' + [guid]::NewGuid().ToString('N')
$source = Join-Path $worktreesRoot "$slug/repo"
$resumeSource = $null
$previousSession = $env:TASKFLOW_SESSION_ID
$previousDesktop = $env:TASKFLOW_CODEX_DESKTOP
try {
    New-Item -ItemType Directory -Path $repo -Force | Out-Null
    $env:TASKFLOW_SESSION_ID = 'relocate-fixture'
    $env:TASKFLOW_CODEX_DESKTOP = '1'
    & git -C $repo init -q -b main
    if ($LASTEXITCODE -ne 0) { throw 'Fixture init failed' }
    [IO.File]::WriteAllText((Join-Path $repo '.gitignore'), ".worktrees/`n")
    [IO.File]::WriteAllText((Join-Path $repo 'tracked.txt'), 'baseline')
    & git -C $repo add .
    & git -C $repo -c user.name=Test -c user.email=test@example.invalid -c commit.gpgsign=false commit -qm baseline
    if ($LASTEXITCODE -ne 0) { throw 'Fixture commit failed' }
    Push-Location $repo
    try {
        & "$here\run-hook.cmd" task-workspace start "fix/$slug" main
        if ($LASTEXITCODE -ne 0) { throw 'Codex worktree start failed' }
        $target = Join-Path $repo ".worktrees/$slug"
        if (-not (Test-Path -LiteralPath $source)) { throw 'Temporary checkout missing' }
        [IO.File]::WriteAllText((Join-Path $source 'untracked.txt'), 'retained')
        $fixtureHead = (& git -C $source rev-parse HEAD).Trim()
        & git -C $source update-index --add --cacheinfo "160000,$fixtureHead,submodule-fixture"
        if ($LASTEXITCODE -ne 0) { throw 'Could not create submodule index fixture' }
        $submoduleFixture = Join-Path $source 'submodule-fixture'
        New-Item -ItemType Directory -Path $submoduleFixture | Out-Null
        [IO.File]::WriteAllText((Join-Path $submoduleFixture '.git'), 'initialized fixture')
        $ErrorActionPreference = 'Continue'
        & "$here\run-hook.cmd" task-workspace relocate $source main 2>&1 | Out-Null
        $blockedExit = $LASTEXITCODE
        $ErrorActionPreference = 'Stop'
        if ($blockedExit -eq 0 -or (Test-Path -LiteralPath $target)) { throw 'Submodule was not blocked' }
        Remove-Item -LiteralPath (Join-Path $submoduleFixture '.git')
        Remove-Item -LiteralPath $submoduleFixture
        & git -C $source update-index --force-remove submodule-fixture
        if ($LASTEXITCODE -ne 0) { throw 'Could not remove submodule index fixture' }
        $env:TASKFLOW_SESSION_ID = 'another-fixture-session'
        & "$here\run-hook.cmd" worktree-owner claim --root $source
        if ($LASTEXITCODE -ne 0) { throw 'Second owner claim failed' }
        $env:TASKFLOW_SESSION_ID = 'relocate-fixture'
        $ErrorActionPreference = 'Continue'
        & "$here\run-hook.cmd" task-workspace relocate $source main 2>&1 | Out-Null
        $blockedExit = $LASTEXITCODE
        $ErrorActionPreference = 'Stop'
        if ($blockedExit -eq 0) { throw 'Relocation ignored another session' }
        if (Test-Path -LiteralPath $target) { throw 'Blocked relocation created target' }
        $env:TASKFLOW_SESSION_ID = 'another-fixture-session'
        & "$here\run-hook.cmd" worktree-owner release --root $source
        if ($LASTEXITCODE -ne 0) { throw 'Second owner release failed' }
        $env:TASKFLOW_SESSION_ID = 'relocate-fixture'
        & "$here\run-hook.cmd" task-workspace relocate $source main
        if ($LASTEXITCODE -ne 0) { throw 'Codex relocation failed' }
        if (Test-Path -LiteralPath $source) { throw 'Temporary checkout was not removed' }
        if ([IO.File]::ReadAllText((Join-Path $target 'untracked.txt')) -ne 'retained') { throw 'Untracked data lost' }
        $branch = (& git -C $target branch --show-current).Trim()
        if ($branch -ne "fix/$slug") { throw 'Branch changed' }
        $owner = (& "$here\run-hook.cmd" worktree-owner status --root $target | Out-String)
        if ($owner -notmatch 'occupied.*session=relocate-fixture') { throw 'Owner was not retained' }
        $env:TASKFLOW_BASE_BRANCH = 'main'
        & "$here\run-hook.cmd" worktree-entry plan $target
        if ($LASTEXITCODE -ne 0) { throw 'Planning base receipt was not retained' }
        $completedGitDir = (& git -C $target rev-parse --absolute-git-dir).Trim()
        $completed = @(Get-ChildItem -LiteralPath (Join-Path $completedGitDir 'taskflow') -Directory -Filter 'relocation-completed-*')
        if ($completed.Count -ne 1) { throw 'Completed relocation record missing' }
        $pending = Join-Path $completedGitDir 'taskflow/relocation.pending'
        Move-Item -LiteralPath $completed[0].FullName -Destination $pending
        [IO.File]::WriteAllText((Join-Path $pending 'phase'), "target-recorded`n")
        & "$here\run-hook.cmd" task-workspace relocate --resume $target main
        if ($LASTEXITCODE -ne 0 -or (Test-Path -LiteralPath $pending)) { throw 'Post-removal recovery failed' }
        $resumeSlug = 'relocate-resume-' + [guid]::NewGuid().ToString('N')
        & "$here\run-hook.cmd" task-workspace start "fix/$resumeSlug" main
        if ($LASTEXITCODE -ne 0) { throw 'Resume checkout creation failed' }
        $resumeSource = Join-Path $worktreesRoot "$resumeSlug/repo"
        $resumeTarget = Join-Path $repo ".worktrees/$resumeSlug"
        $resumeGitDir = (& git -C $resumeSource rev-parse --absolute-git-dir).Trim()
        $resumeHead = (& git -C $resumeSource rev-parse HEAD).Trim()
        $resumeRoot = (& git -C $resumeSource rev-parse --show-toplevel).Trim()
        $repoRoot = (& git -C $repo rev-parse --show-toplevel).Trim()
        $journal = Join-Path $resumeGitDir 'taskflow/relocation.pending'
        New-Item -ItemType Directory -Path $journal | Out-Null
        $journalValues = @{
            source = $resumeRoot; target = "$repoRoot/.worktrees/$resumeSlug"; base = 'main';
            commit = $resumeHead; branch = "fix/$resumeSlug"; session = 'relocate-fixture'; project = '.'; phase = 'copying'
        }
        foreach ($key in $journalValues.Keys) { [IO.File]::WriteAllText((Join-Path $journal $key), $journalValues[$key] + "`n") }
        & "$here\codex-relocate-files.ps1" -Source $resumeSource -Target $resumeTarget
        & git -C $repo worktree repair $resumeTarget
        if ($LASTEXITCODE -ne 0) { throw 'Could not prepare repaired fixture' }
        (Get-Item -LiteralPath (Join-Path $resumeTarget '.git') -Force).LastWriteTimeUtc = [datetime]::UtcNow.AddDays(-10)
        [IO.File]::WriteAllText((Join-Path $journal 'phase'), "repaired`n")
        & "$here\run-hook.cmd" task-workspace relocate --resume $resumeSource main
        if ($LASTEXITCODE -ne 0 -or (Test-Path -LiteralPath $resumeSource)) { throw 'Interrupted relocation did not resume' }
        $resumeOwner = (& "$here\run-hook.cmd" worktree-owner status --root $resumeTarget | Out-String)
        if ($resumeOwner -notmatch 'occupied.*session=relocate-fixture') { throw 'Resumed owner was not retained' }
        Remove-Item Env:TASKFLOW_CODEX_DESKTOP -ErrorAction SilentlyContinue
        foreach ($hostName in @('claude-code', 'codex-cli', 'codebuddy', 'dsh', 'trae')) {
            $env:TASKFLOW_SESSION_ID = "fixture-$hostName"
            & "$here\run-hook.cmd" task-workspace start "fix/host-$hostName" main
            if ($LASTEXITCODE -ne 0) { throw "Standard start failed for $hostName" }
            $hostWorktree = Join-Path $repo ".worktrees/host-$hostName"
            if ((& git -C $hostWorktree branch --show-current).Trim() -ne "fix/host-$hostName") { throw "Wrong branch for $hostName" }
            $hostOwner = (& "$here\run-hook.cmd" worktree-owner status --root $hostWorktree | Out-String)
            if ($hostOwner -notmatch "occupied.*session=fixture-$hostName") { throw "Missing owner for $hostName" }
            & "$here\run-hook.cmd" worktree-owner release --root $hostWorktree
            if ($LASTEXITCODE -ne 0) { throw "Release failed for $hostName" }
        }
        'PASS: Codex checkout created, relocated, registered and verified'
    } finally { Pop-Location }
} finally {
    $env:TASKFLOW_SESSION_ID = $previousSession
    $env:TASKFLOW_CODEX_DESKTOP = $previousDesktop
    Remove-Item Env:TASKFLOW_BASE_BRANCH -ErrorAction SilentlyContinue
    function Remove-FixtureSource([string]$Path, [string]$Expected) {
        if (-not (Test-Path -LiteralPath $Path)) { return }
        if ((Resolve-Path -LiteralPath $Path).Path -ne [IO.Path]::GetFullPath($Expected)) { throw 'Unexpected source cleanup path' }
        if (@(Get-ChildItem -LiteralPath $Path -Recurse -Force -Attributes ReparsePoint).Count -ne 0) { throw 'Fixture contains indirect paths' }
        $metadata = (& git -C $Path rev-parse --absolute-git-dir).Trim()
        $allowedMetadata = [IO.Path]::GetFullPath((Join-Path $repo '.git/worktrees')).Replace('\', '/') + '/'
        if ($LASTEXITCODE -ne 0 -or -not $metadata.StartsWith($allowedMetadata, [StringComparison]::OrdinalIgnoreCase)) { throw 'Unexpected fixture Git metadata' }
        $registered = @(& git -C $repo worktree list --porcelain)
        if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect fixture worktrees' }
        if ($registered -contains ('worktree ' + $Path.Replace('\', '/'))) {
            $untracked = Join-Path $Path 'untracked.txt'
            if (Test-Path -LiteralPath $untracked) { Remove-Item -LiteralPath $untracked }
            & git -C $repo worktree remove $Path
            if ($LASTEXITCODE -ne 0) { throw 'Could not remove fixture worktree' }
        } else {
            Remove-Item -LiteralPath $Path -Recurse -Force
        }
    }
    if (Test-Path -LiteralPath $source) {
        $expectedSource = [IO.Path]::GetFullPath((Join-Path $worktreesRoot "$slug/repo"))
        Remove-FixtureSource $source $expectedSource
    }
    if ($resumeSource -and (Test-Path -LiteralPath $resumeSource)) {
        $expectedResume = [IO.Path]::GetFullPath((Join-Path $worktreesRoot "$resumeSlug/repo"))
        Remove-FixtureSource $resumeSource $expectedResume
    }
    $sourceParent = Split-Path -Parent $source
    if ((Test-Path -LiteralPath $sourceParent) -and @(Get-ChildItem -LiteralPath $sourceParent -Force).Count -eq 0) { Remove-Item -LiteralPath $sourceParent }
    if ($resumeSource) {
        $resumeParent = Split-Path -Parent $resumeSource
        if ((Test-Path -LiteralPath $resumeParent) -and @(Get-ChildItem -LiteralPath $resumeParent -Force).Count -eq 0) { Remove-Item -LiteralPath $resumeParent }
    }
    if ((Split-Path -Parent $fixture) -ne ([IO.Path]::GetTempPath().TrimEnd('\'))) { throw 'Unexpected fixture root' }
    if (Test-Path -LiteralPath $fixture) { Remove-Item -LiteralPath $fixture -Recurse -Force }
}
