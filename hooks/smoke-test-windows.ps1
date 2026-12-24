param([string]$Root, [ValidateSet('all', 'core', 'fixtures', 'fixtures-a', 'fixtures-b', 'remote')][string]$Shard = 'all')

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$createdRoot = -not $Root
if ($createdRoot) {
    $chinese = [string]([char]0x4E2D) + [char]0x6587
    $Root = Join-Path ([IO.Path]::GetTempPath()) ("TaskFlow Windows $chinese " + [guid]::NewGuid())
}

function Invoke-TaskFlow {
    param([string[]]$Arguments, [switch]$MustFail, [switch]$RequireGuidance)
    $oldPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $output = & "$here\run-hook.cmd" task @Arguments 2>&1
    $exitCode = $LASTEXITCODE
    $ErrorActionPreference = $oldPreference
    if ($MustFail -and $exitCode -eq 0) { throw "Expected failure: $($Arguments -join ' ')" }
    if (-not $MustFail -and $exitCode -ne 0) { throw "Command failed: $($Arguments -join ' '): $output" }
    if ($RequireGuidance -and ($output -join "`n") -notmatch 'available capabilities') { throw 'promotion capability guidance missing on Windows' }
}

function Invoke-SessionStart {
    param([string]$Phase)
    $oldRoot = $env:TASKFLOW_REPO_ROOT
    $oldPhase = $env:TASKFLOW_PHASE
    $oldClaudeRoot = $env:CLAUDE_PLUGIN_ROOT
    try {
        $env:TASKFLOW_REPO_ROOT = $Root
        $env:TASKFLOW_PHASE = $Phase
        $env:CLAUDE_PLUGIN_ROOT = Split-Path -Parent $here
        # Feed `session-start` an empty event rather than letting it inherit ours.
        # The hook reads its event from stdin by contract (`event_json="$(cat)"`),
        # so with no stdin of its own it takes the runner's - and an idle open
        # one (a terminal, a held pipe) never reaches EOF, so the read blocks and
        # this whole suite stops here with nothing printed. Measured 2026-10-28:
        # the suite hangs at this call and nowhere else; throw probes at eight
        # later lines all printed and exited 1 in under 14s, while probes after
        # this line timed out. `hooks/smoke-test:564-566` carries the same lesson
        # for the bash suite and passes `< /dev/null`. CI has never shown the hang
        # because a runner's stdin is empty already.
        #
        # `< nul` through `cmd`, not `'' |`. An empty PowerShell string is not an
        # empty stdin: it is encoded and written as a line, and what that line is
        # depends on `$OutputEncoding` - measured 0x0d 0x0a here, and a BOM on the
        # CI runner, where `session-start` rejected it as invalid JSON and the
        # suite failed. A redirection is zero bytes on every host.
        $output = & cmd /c "`"$here\run-hook.cmd`" session-start < nul" 2>&1
        if ($LASTEXITCODE -ne 0) { throw "SessionStart failed: $output" }
        return (($output -join [Environment]::NewLine) | ConvertFrom-Json)
    }
    finally {
        $env:TASKFLOW_REPO_ROOT = $oldRoot
        $env:TASKFLOW_PHASE = $oldPhase
        $env:CLAUDE_PLUGIN_ROOT = $oldClaudeRoot
    }
}

$previousWriterThread = $env:CODEX_THREAD_ID
try {
    $env:CODEX_THREAD_ID = "taskflow-smoke-writer"
    if ($Shard -in @('fixtures', 'fixtures-a', 'fixtures-b', 'remote')) { New-Item -ItemType Directory -Path $Root -Force | Out-Null }
    if ($Shard -in @('all', 'core') -and $env:TASKFLOW_STDIN_SELFCHECK -eq '1') {
    # This file must stay 7-bit ASCII, and this assertion is what keeps it so.
    # Windows PowerShell 5.1 reads a .ps1 with no BOM using the system ANSI code
    # page, not UTF-8, so a literal non-ASCII character is decoded into bytes the
    # parser does not expect: measured 2026-10-28, an em dash in a throw message
    # arrived as three UTF-8 bytes, the third one swallowed the closing quote, and
    # the whole file failed to parse with "The string is missing the terminator"
    # -- after the suite had already shipped green on Linux and macOS. Every other
    # non-ASCII string this suite needs is built at runtime from [char] codes,
    # which is the pattern to follow.
    $selfText = [IO.File]::ReadAllText($MyInvocation.MyCommand.Path, [Text.Encoding]::UTF8)
    $nonAscii = [regex]::Matches($selfText, '[^\x00-\x7F]')
    if ($nonAscii.Count -gt 0) {
        $first = $nonAscii[0]
        $line = ($selfText.Substring(0, $first.Index) -split "`n").Count
        throw "hooks/smoke-test-windows.ps1 holds $($nonAscii.Count) non-ASCII character(s) and Windows PowerShell 5.1 will misparse it; first is at line $line, U+$([int][char]$first.Value | ForEach-Object { $_.ToString('X4') })"
    }
    'WINDOWS SCRIPT IS ASCII'

    & "$here\run-hook.cmd" test-release-write-gate
    if ($LASTEXITCODE -ne 0) { throw 'Release write gate regression failed' }

        # Exercise the configured commands, not only the launcher invoked directly.
        $codexHooks = [IO.File]::ReadAllText((Join-Path $here 'hooks-codex.json')) | ConvertFrom-Json
        foreach ($event in $codexHooks.hooks.PSObject.Properties) {
            foreach ($group in $event.Value) {
                foreach ($handler in $group.hooks) {
                    $configured = $handler.commandWindows.Replace('${PLUGIN_ROOT}', (Split-Path -Parent $here))
                    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($configured))
                    $shellOutput = & cmd.exe /d /c "powershell.exe -NoProfile -NonInteractive -EncodedCommand $encoded < nul" 2>&1
                    if ($LASTEXITCODE -ne 0) { throw "Codex Windows hook $($event.Name) failed to launch: $shellOutput" }
                    $shellOutput = & cmd.exe /d /s /c "$configured < nul" 2>&1
                    if ($LASTEXITCODE -ne 0) { throw "Codex cmd hook $($event.Name) failed to launch: $shellOutput" }
                }
            }
        }
        'CODEX WINDOWS HOOK COMMANDS PASSED'

    $launcherArgs = @('space value', ([string]([char]0x4E2D) + [char]0x6587), 'quoted value', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten')
    $launcherOutput = @(& "$here\run-hook.cmd" smoke-test --echo-args @launcherArgs 2>&1)
    if ($LASTEXITCODE -ne 0) { throw "Launcher argument check failed: $launcherOutput" }
    $expected = (($launcherArgs | ForEach-Object { "<$_>" }) -join '|') + '|'
    $actual = ($launcherOutput -join '').Replace("`r", '').Replace("`n", '').Trim()
    $tokens = @($actual -split '\|' | Where-Object { $_ })
    if ($tokens.Count -ne $launcherArgs.Count) { throw "Launcher argument count changed: $launcherOutput" }
    for ($i = 0; $i -lt $launcherArgs.Count; $i++) {
        $expectedToken = '<' + ([BitConverter]::ToString([Text.Encoding]::UTF8.GetBytes([string]$launcherArgs[$i])).Replace('-', '').ToLowerInvariant()) + '>'
        if ($tokens[$i].Trim() -ne $expectedToken) { throw "Launcher argument $i changed: $launcherOutput" }
    }
    'WINDOWS LAUNCHER ARGS PASSED'

        & "$here\run-hook.cmd" test-environment-context
        if ($LASTEXITCODE -ne 0) { throw 'Environment context test failed' }
        'WINDOWS ENVIRONMENT CONTEXT PASSED'

    New-Item -ItemType Directory -Path $Root | Out-Null
    $common = @('--root', $Root)
    $goal = 'Windows ' + [char]0x5B8C + [char]0x6574 + [char]0x751F + [char]0x547D + [char]0x5468 + [char]0x671F + '.'
    Invoke-TaskFlow (@('intake', $goal, 'PowerShell 5.1 fixture') + $common)
    $todo = Join-Path $Root 'TaskFlowDocs\todo.md'
    # The suffix is a hex digest of the goal, not a counter, so this must accept
    # both hex digits and any future letter case.
    $todoId = ([regex]::Match([IO.File]::ReadAllText($todo), '(?m)^- ID: (TF-\d{8}-[0-9a-f]{6})$')).Groups[1].Value
    if (-not $todoId) { throw 'Todo ID missing' }
    if ([IO.File]::ReadAllText($todo) -notmatch [regex]::Escape($goal)) { throw 'Unicode goal was not preserved' }

    Invoke-TaskFlow (@('intake', $goal, 'PowerShell 5.1 fixture') + $common) -MustFail
    # `--kind` is required by promote and this fixture predates it, so it has to
    # name one. `capability` because that is what an unclassified promotion
    # would have meant, not because this fixture cares: the assertion below is
    # about a Windows path with a non-ASCII segment surviving the round trip.
    Invoke-TaskFlow (@('promote', $todoId, '2026-09-11-windows-smoke', 'small', '--kind', 'capability') + $common) -RequireGuidance
    $task = Join-Path $Root 'TaskFlowDocs\2026-09-11-windows-smoke'
    $plan = Join-Path $task 'plan.md'

    Invoke-TaskFlow (@('state', '2026-09-11-windows-smoke', 'in_progress') + $common) -MustFail
    $utf8 = New-Object Text.UTF8Encoding($false)
    # The approval gate reads the approver as well as the version: the template
    # ships `pending` in every Approval field, so a version match alone still
    # admits an unapproved task. `progress` and `complete` use the same gate as
    # `state in_progress`, which is why this fixture has to record a real one.
    $text = [IO.File]::ReadAllText($plan).Replace('- Status: requested', '- Status: approved').Replace('- Approved by: pending', '- Approved by: user').Replace('- Approved version: pending', '- Approved version: v1')
    [IO.File]::WriteAllText($plan, $text, $utf8)
    Invoke-TaskFlow (@('state', '2026-09-11-windows-smoke', 'in_progress') + $common)
    Invoke-TaskFlow (@('progress', '2026-09-11-windows-smoke', '1', 'done') + $common) -MustFail

    $text = [IO.File]::ReadAllText($plan).Replace('- [ ]', '- [x]')
    [IO.File]::WriteAllText($plan, $text, $utf8)
    $verification = 'Windows Unicode path verification'
    Invoke-TaskFlow (@('progress', '2026-09-11-windows-smoke', '1', 'done', $verification) + $common)
    Invoke-TaskFlow (@('complete', '2026-09-11-windows-smoke') + $common) -MustFail
    Invoke-TaskFlow (@('complete', '2026-09-11-windows-smoke', '--user-accepted') + $common)

    $achieved = Join-Path $Root 'TaskFlowDocs\achieved\2026-09-11-windows-smoke'
    if (Test-Path $task) { throw 'Active task still exists' }
    if (-not (Test-Path $achieved)) { throw 'Achieved task missing' }
    if ([IO.File]::ReadAllText($todo) -notmatch '(?m)^- Status: done\r?$') { throw 'Todo is not done' }

    [IO.File]::WriteAllText((Join-Path $Root 'CONTRIBUTING.md'), "# Contributing`n", $utf8)
    $first = Invoke-SessionStart 'pr'
    $index = Join-Path $Root 'TaskFlowDocs\repository-docs\index.md'
    if (-not (Test-Path $index)) { throw 'SessionStart did not create repository-docs index' }
    $context = $first.hookSpecificOutput.additionalContext
    if ($context -notmatch 'Repository document routes \(pr\)') { throw 'PR phase route missing from SessionStart JSON' }
    if ($context -notmatch 'CONTRIBUTING\.md') { throw 'Applicable source missing from SessionStart JSON' }
    if ([IO.File]::ReadAllText($index) -notmatch '\| repository-rule \| `CONTRIBUTING\.md` \| design,code,review,commit,pr,release \| yes \|') { throw 'Index did not record existing source' }
    $before = [Convert]::ToBase64String([IO.File]::ReadAllBytes($index))
    $second = Invoke-SessionStart 'pr'
    $after = [Convert]::ToBase64String([IO.File]::ReadAllBytes($index))
    if ($before -ne $after) { throw 'Repeated SessionStart changed an up-to-date index' }
    if ($second.hookSpecificOutput.additionalContext -notmatch 'Read routing record first') { throw 'Repeated SessionStart context missing' }
    'WINDOWS SESSIONSTART PASSED'
    'WINDOWS LIFECYCLE PASSED'

    # The pre-write gate, driven through the same launcher, on a repository path
    # that carries both a space and Chinese characters - the two things the
    # launcher exists for. It needs a real Git repository because the gate
    # resolves its store with `git -C` on the target file's own directory, and
    # the event carries a forward-slash drive path, which is what Claude Code
    # reports on Windows.
    $gateRepo = Join-Path $Root 'gate repo'
    $gateTask = Join-Path $gateRepo 'TaskFlowDocs\2026-09-11-gate'
    New-Item -ItemType Directory -Path $gateTask -Force | Out-Null
    & git -C $gateRepo init -q 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'gate fixture git init failed' }
    [IO.File]::WriteAllText((Join-Path $gateTask 'plan.md'), "# Plan`n> Task version: v1`n> Status: planning`n", $utf8)

    # The event goes through a file and a `cmd` redirect rather than the
    # PowerShell pipeline. PowerShell 5.1 encodes a piped string with a UTF-8 BOM,
    # and the hook reads the event as JSON, where a leading BOM is not whitespace
    # - the hook would no-op and the test would prove nothing about it. A file
    # written without a BOM is the bytes a host actually sends.
    function Invoke-Hook {
        param([string]$Hook, [string]$Event)
        $eventFile = Join-Path $gateRepo 'event.json'
        [IO.File]::WriteAllText($eventFile, $Event, $utf8)
        $oldPreference = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        $out = & cmd /c "`"$here\run-hook.cmd`" $Hook < `"$eventFile`"" 2>&1
        $code = $LASTEXITCODE
        $ErrorActionPreference = $oldPreference
        Remove-Item -LiteralPath $eventFile -Force
        return [pscustomobject]@{ Output = ($out -join "`n"); Exit = $code }
    }

    $planningEvent = '{"hook_event_name":"UserPromptSubmit","cwd":"' + $gateRepo.Replace('\', '\\') + '"}'
    $planningReminder = Invoke-Hook 'prompt-reminder' $planningEvent
    if ($planningReminder.Exit -ne 0) { throw 'planning reminder failed' }
    $planningContext = ($planningReminder.Output | ConvertFrom-Json).hookSpecificOutput.additionalContext
    if ($planningContext -notmatch 'available capability descriptions' -or $planningContext -notmatch 'task-specific expertise') { throw 'planning capability guidance missing on Windows' }

    $prdPath = Join-Path $gateTask 'prd.md'
    $specPath = Join-Path $gateTask 'spec.md'
    # The host delivers `tool_input.file_path` with backslashes on Windows
    # (claude-code #83877, #64432), so the backslash spelling is the one that must
    # be asserted. The forward-slash event is kept beside it because a gate that
    # answers differently for two spellings of one file is the defect this pair
    # exists to catch - and because this fixture used to feed only the forward
    # form, which is how 1.1.1 shipped that defect behind a green Windows job.
    function New-PathEvent {
        param([string]$Path, [string]$Tool)
        return '{"hook_event_name":"PreToolUse","session_id":"windows-smoke","tool_name":"' + $Tool + '","tool_input":{"file_path":"' + $Path.Replace('\', '\\') + '"}}'
    }
    function New-PathEventFwd {
        param([string]$Path, [string]$Tool)
        return '{"hook_event_name":"PreToolUse","session_id":"windows-smoke","tool_name":"' + $Tool + '","tool_input":{"file_path":"' + $Path.Replace('\', '/') + '"}}'
    }
    $prdEvents = @((New-PathEvent $prdPath 'Edit'), (New-PathEventFwd $prdPath 'Edit'))
    $specEvents = @((New-PathEvent $specPath 'Write'), (New-PathEventFwd $specPath 'Write'))

    foreach ($ev in $prdEvents) {
        $verdict = Invoke-Hook 'capability-gate' $ev
        if ($verdict.Exit -ne 0) { throw "capability-gate exited $($verdict.Exit): $($verdict.Output)" }
        if ($verdict.Output -notmatch '"permissionDecision":"deny"') { throw "gate did not deny an unreleased stage: $ev -> $($verdict.Output)" }
        if ($verdict.Output -notmatch 'task unaided PRD --considered') { throw 'gate deny message omits the escape command' }
    }

    # The capture hook gets the native form too: it resolves its store from the
    # event cwd, so a backslash cwd that it could not resolve would leave the gate
    # below with nothing to release.
    & "$here\run-hook.cmd" capability-context stage $gateRepo '2026-09-11-gate' PRD 'windows-smoke' 'windows:cap'
    if ($LASTEXITCODE -ne 0) { throw 'capability stage selection failed' }
    $startEvent = '{"hook_event_name":"PreToolUse","tool_name":"Skill","tool_input":{"skill":"windows:cap"},"cwd":"' + $gateRepo.Replace('\', '\\') + '","session_id":"windows-smoke","tool_use_id":"call-1"}'
    $verdict = Invoke-Hook 'capability-context start' $startEvent
    if ($verdict.Exit -ne 0) { throw 'capability start failed' }
    $skillEvent = '{"hook_event_name":"PostToolUse","tool_name":"Skill","cwd":"' + $gateRepo.Replace('\', '\\') + '","session_id":"windows-smoke","tool_use_id":"call-1","tool_input":{"skill":"windows:cap"}}'
    $verdict = Invoke-Hook 'capability-evidence' $skillEvent
    if ($verdict.Exit -ne 0) { throw "capability-evidence exited $($verdict.Exit): $($verdict.Output)" }
    foreach ($ev in $prdEvents) {
        $verdict = Invoke-Hook 'capability-gate' $ev
        if ($verdict.Output -match '"permissionDecision":"deny"') { throw "gate denied a stage that had a real invocation: $ev" }
    }

    # One invocation is spent by one stage, and the escape hatch is a real command
    # that has to work on this host too.
    foreach ($ev in $specEvents) {
        $verdict = Invoke-Hook 'capability-gate' $ev
        if ($verdict.Output -notmatch '"permissionDecision":"deny"') { throw "gate released a second stage on spent evidence: $ev" }
    }
    Invoke-TaskFlow (@('unaided', 'Spec', '--considered', 'architecture and design', '--checked', 'fixture capability inventory', '--none') + @('--root', $gateRepo))
    foreach ($ev in $specEvents) {
        $verdict = Invoke-Hook 'capability-gate' $ev
        if ($verdict.Output -match '"permissionDecision":"deny"') { throw "gate denied a stage the escape hatch had released: $ev" }
    }

    # An out-of-step store, on this host specifically. The new denial embeds the
    # store path, and `--absolute-git-dir` returns a backslash path on Windows -
    # unnormalized, those bytes end the JSON string early and the message becomes
    # unparseable rather than merely ugly. The bash suite cannot see that: it runs
    # on paths with forward slashes, where the same code is silently correct.
    $gateStore = Join-Path (Join-Path $gateRepo '.git') 'taskflow'
    New-Item -ItemType Directory -Path $gateStore -Force | Out-Null
    [IO.File]::WriteAllText((Join-Path $gateStore 'released'), "v1|PRD|5|invoke|a:prd`n", $utf8)
    [IO.File]::WriteAllText((Join-Path $gateStore 'evidence'), '', $utf8)
    # `plan.md`, not the PRD: the released line above already covers `v1|PRD`, and
    # the gate returns early for a stage it has released - the desync check is
    # never reached. The stage under test has to be one `released` does not name.
    $planPath = Join-Path $gateTask 'plan.md'
    $verdict = Invoke-Hook 'capability-gate' (New-PathEvent $planPath 'Edit')
    if ($verdict.Output -notmatch 'out of step') { throw "gate did not name an out-of-step store: $($verdict.Output)" }
    if ($verdict.Output -match 'already spent by an earlier document') { throw 'gate reported a desynced store as a spent invocation' }
    # Windows PowerShell 5.1's ConvertFrom-Json is the strictest parser available
    # here, and an unparseable message is the failure mode this asserts against.
    try { $parsed = $verdict.Output | ConvertFrom-Json } catch { throw "the desync message is not valid JSON on Windows: $($_.Exception.Message)" }
    $reason = $parsed.hookSpecificOutput.permissionDecisionReason
    if ($reason -notmatch 'released reaches seq 5' -or $reason -notmatch 'evidence holds 0 line') {
        throw "the desync message lost its numbers on Windows: $reason"
    }
    'WINDOWS PRE-WRITE GATE PASSED'

    # The base edit guard must handle native paths containing spaces and Unicode.
    $guardTodo = Join-Path $gateRepo 'TaskFlowDocs\todo.md'
    [IO.File]::WriteAllText($guardTodo, "# Todo`n", $utf8)
    $gitPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & git -C $gateRepo add TaskFlowDocs/todo.md 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'base guard fixture git add failed' }
    & git -C $gateRepo -c user.name=fixture -c user.email=fixture@example.invalid -c commit.gpgsign=false commit -qm fixture 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'base guard fixture commit failed' }
    $guardLinked = Join-Path $Root 'guard linked'
    & git -C $gateRepo worktree add -q -b guard-fixture $guardLinked 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'base guard fixture worktree failed' }
    $ErrorActionPreference = $gitPreference
    $baseFile = Join-Path $gateRepo 'source.txt'
    $linkedFile = Join-Path $guardLinked 'source.txt'
    foreach ($tool in @('Edit', 'Write', 'MultiEdit', 'edit', 'write')) {
        $blocked = Invoke-Hook 'base-write-gate' (New-PathEvent $baseFile $tool)
        if ($blocked.Exit -ne 0 -or $blocked.Output -notmatch '"permissionDecision":"deny"') { throw "base guard did not deny $tool" }
        $allowed = Invoke-Hook 'base-write-gate' (New-PathEvent $linkedFile $tool)
        if ($allowed.Exit -ne 0 -or $allowed.Output -match '"permissionDecision":"deny"') { throw "base guard denied linked worktree $tool" }
    }
    $todoAllowed = Invoke-Hook 'base-write-gate' (New-PathEvent $guardTodo 'Edit')
    if ($todoAllowed.Output -match '"permissionDecision":"deny"') { throw 'base guard denied Todo edit' }
    'WINDOWS BASE WRITE GUARD PASSED'

    [IO.File]::WriteAllText($baseFile, "changed`n", $utf8)
    $statusEvent = @{ hook_event_name = 'PostToolUse'; tool_name = 'Bash'; cwd = $guardLinked } | ConvertTo-Json -Compress
    $statusResult = Invoke-Hook 'base-status-reminder' $statusEvent
    if ($statusResult.Exit -ne 0 -or $statusResult.Output -notmatch 'may predate this command or come from another process') { throw "base status reminder did not report changes without attribution: $($statusResult.Output)" }
    $null = $statusResult.Output | ConvertFrom-Json
    $failureEvent = @{ hook_event_name = 'PostToolUseFailure'; tool_name = 'PowerShell'; cwd = $guardLinked } | ConvertTo-Json -Compress
    $failureResult = Invoke-Hook 'base-status-reminder' $failureEvent
    if ($failureResult.Exit -ne 0 -or $failureResult.Output -notmatch 'may predate this command') { throw "failed shell event did not report base status: $($failureResult.Output)" }
    $codexConfig = [IO.File]::ReadAllText((Join-Path $here 'hooks-codex.json')) | ConvertFrom-Json
    $claudeConfig = [IO.File]::ReadAllText((Join-Path $here 'hooks.json')) | ConvertFrom-Json
    $codexReminder = @($codexConfig.hooks.PostToolUse | Where-Object { $_.matcher -eq 'Bash' } | ForEach-Object { $_.hooks } | Where-Object { $_.command -match 'base-status-reminder' -and $_.commandWindows -match 'base-status-reminder' -and $_.async -eq $true })
    if ($codexReminder.Count -ne 1) { throw 'Codex base status reminder must be wired asynchronously for Bash on both platforms' }
    foreach ($eventName in @('PostToolUse', 'PostToolUseFailure')) {
        $claudeReminder = @($claudeConfig.hooks.$eventName | Where-Object { $_.matcher -eq 'Bash|PowerShell' } | ForEach-Object { $_.hooks } | Where-Object { $_.command -match 'base-status-reminder' -and $_.async -eq $true })
        if ($claudeReminder.Count -ne 1) { throw "Claude base status reminder must be wired asynchronously for $eventName" }
    }
    'WINDOWS BASE STATUS REMINDER PASSED'
    }


    # Run the core checks with a stdin that is redirected and never written to
    # or closed - the shape a terminal gives a command a person typed, and the one
    # CI's own runner does not have. Anything the suite calls without a stdin of
    # its own inherits that pipe; `session-start` reads its event from stdin, so
    # the read blocks forever and the suite stops after its first banner with
    # nothing printed. Measured 2026-10-28: with the `session-start` call left
    # inheriting, this child never returns and is killed at 90s; with the call
    # given `< nul`, it exits 0 in about 28s.
    #
    # Here rather than in `hooks/smoke-test`, because that suite does not run on
    # the Windows runner at all (`if: runner.os != 'Windows'`), so an assertion
    # living there is skipped by every CI job. This file is the only TaskFlow
    # check a Windows runner executes, which makes it the only place the defect
    # can be caught automatically.
    #
    if ($env:TASKFLOW_STDIN_SELFCHECK -ne '1' -and $Shard -in @('all', 'fixtures', 'fixtures-a', 'fixtures-b')) {
        $fixtureTests = @()
        if ($Shard -in @('all', 'fixtures', 'fixtures-a')) { $fixtureTests += @('test-ledger-lock', 'test-reuse-worktree', 'test-project-scope', 'test-project-workspace', 'test-recurring-tasks', 'test-recurring-schedule') }
        if ($Shard -in @('all', 'fixtures', 'fixtures-b')) { $fixtureTests += @('test-repository-rule-checks', 'test-repository-assets', 'test-version-baseline', 'test-version-inheritance', 'test-research-evidence') }
        foreach ($fixtureTest in $fixtureTests) {
            $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
            & "$here\run-hook.cmd" $fixtureTest (Join-Path $Root $fixtureTest)
            $fixtureClock.Stop()
            "WINDOWS FIXTURE TIMING: $fixtureTest $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
            if ($LASTEXITCODE -ne 0) { throw "$fixtureTest failed" }
        }
        if ($Shard -in @('all', 'fixtures', 'fixtures-b')) {
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\test-codex-relocate.ps1"
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-codex-relocate $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\test-codex-relocate-integration.ps1"
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-codex-relocate-integration $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-legacy-codex-requests (Join-Path $Root 'legacy-codex-requests')
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-legacy-codex-requests $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'Legacy Codex request fixture failed' }
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-multi-todo (Join-Path $Root 'multi-todo')
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-multi-todo $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'multi Todo test failed' }
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-research-planning (Join-Path $Root 'research-planning')
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-research-planning $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'Research planning test failed' }
        $parityRoot = Join-Path $Root 'host-parity'
        $diagnosticRoot = Join-Path $Root 'diagnostic-fixture'
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-diagnostic-log $diagnosticRoot
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-diagnostic-log $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'Diagnostic log test failed' }
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-host-parity $parityRoot
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-host-parity $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'host parity fixture failed' }
        & "$here\run-hook.cmd" test-agent-replay (Join-Path $Root 'agent-replay')
        if ($LASTEXITCODE -ne 0) { throw 'agent replay fixture failed' }
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-gemini-package (Join-Path $Root 'gemini-package')
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-gemini-package $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'Gemini package fixture failed' }
        $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
        & "$here\run-hook.cmd" test-capability-contribution (Join-Path $Root 'capability-contribution')
        $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-capability-contribution $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
        if ($LASTEXITCODE -ne 0) { throw 'capability contribution fixture failed' }
        foreach ($jsonTest in @('test-json-field-numbers', 'test-json-field-arrays')) {
            $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
            & "$here\run-hook.cmd" $jsonTest
            $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: $jsonTest $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
            if ($LASTEXITCODE -ne 0) { throw "$jsonTest failed" }
        }
        }
    }
    if ($env:TASKFLOW_STDIN_SELFCHECK -ne '1' -and $Shard -in @('all', 'remote')) {
        foreach ($remoteTest in @('todo', 'todo-configure', 'todo-list', 'todo-mixed-list', 'todo-snapshot', 'todo-create', 'todo-recover', 'todo-concurrency', 'todo-edit', 'todo-stage', 'todo-label', 'todo-migrate', 'todo-migrate-dedup', 'todo-migrate-stage', 'todo-to-local', 'todo-detach', 'todo-detach-task', 'todo-detach-archived', 'todo-promote', 'todo-link', 'todo-task-state', 'todo-intake', 'todo-reminders', 'todo-archive', 'todo-private')) {
            $fixtureClock = [Diagnostics.Stopwatch]::StartNew()
            & "$here\run-hook.cmd" "test-remote-$remoteTest" (Join-Path $Root "remote-$remoteTest")
            $fixtureClock.Stop(); "WINDOWS FIXTURE TIMING: test-remote-$remoteTest $([math]::Round($fixtureClock.Elapsed.TotalSeconds, 1))s"
            if ($LASTEXITCODE -ne 0) { throw "test-remote-$remoteTest failed" }
        }
    }
    # `TASKFLOW_STDIN_SELFCHECK` stops the recursion: the child is this same
    # script and must not spawn a third.
    if ($env:TASKFLOW_STDIN_SELFCHECK -ne '1' -and $Shard -in @('all', 'core')) {
        $self = $MyInvocation.MyCommand.Path
        $psi = New-Object Diagnostics.ProcessStartInfo
        $psi.FileName = (Get-Command powershell.exe).Source
        $childRoot = Join-Path $Root 'stdin-selfcheck'
        $psi.Arguments = '-NoProfile -ExecutionPolicy Bypass -File "' + $self + '" -Root "' + $childRoot + '" -Shard core'
        $psi.RedirectStandardInput = $true   # a pipe nobody writes or closes
        $psi.RedirectStandardOutput = $true
        $psi.RedirectStandardError = $true
        $psi.UseShellExecute = $false
        $psi.EnvironmentVariables['TASKFLOW_STDIN_SELFCHECK'] = '1'
        $clock = [Diagnostics.Stopwatch]::StartNew()
        $child = [Diagnostics.Process]::Start($psi)
        $childOutTask = $child.StandardOutput.ReadToEndAsync()
        $childErrTask = $child.StandardError.ReadToEndAsync()
        # Slow Windows hosts need a wider bound for the core suite.
        $finished = $child.WaitForExit(600000)
        $clock.Stop()
        $elapsed = [int]$clock.Elapsed.TotalSeconds
        if (-not $finished) {
            # The child launches hook processes; stop the tree before fixture cleanup.
            try { & taskkill.exe /PID $child.Id /T /F 2>$null | Out-Null } catch { }
            if (-not $child.HasExited) { try { $child.Kill() } catch { } }
            [void]$child.WaitForExit(10000)
            throw "the Windows suite did not finish within ${elapsed}s with an inherited open stdin"
        }
        $childOut = $childOutTask.Result
        $childErr = $childErrTask.Result
        if ($child.ExitCode -ne 0) { throw "the Windows suite failed with an inherited open stdin (rc $($child.ExitCode)): $childOut $childErr" }
        if ($childOut -notmatch 'WINDOWS PRE-WRITE GATE PASSED') { throw 'the Windows suite with an inherited open stdin did not reach its last section' }
        Write-Output $childOut
        "WINDOWS OPEN STDIN PASSED in ${elapsed}s"
    }
}
finally {
    $env:CODEX_THREAD_ID = $previousWriterThread
    if ($createdRoot -and (Test-Path $Root)) { Remove-Item -LiteralPath $Root -Recurse -Force }
}
