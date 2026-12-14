$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$helper = Join-Path $here 'codex-relocate-files.ps1'
$fixture = Join-Path ([IO.Path]::GetTempPath()) ('taskflow-copy-test-' + [guid]::NewGuid().ToString('N'))
$source = Join-Path $fixture 'source'
$target = Join-Path $fixture 'target'
try {
    New-Item -ItemType Directory -Path $source | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $source 'nested') | Out-Null
    [IO.File]::WriteAllText((Join-Path $source 'nested/data.txt'), 'unaltered')
    [IO.File]::WriteAllText((Join-Path $source '.git'), 'gitdir: fixture')
    $sourceFile = Join-Path $source 'nested/data.txt'
    (Get-Item -LiteralPath $sourceFile).LastWriteTimeUtc = [datetime]::SpecifyKind([datetime]'2020-01-02T03:04:05', [DateTimeKind]::Utc)
    $acl = Get-Acl -LiteralPath $sourceFile
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent().User
    $rule = New-Object Security.AccessControl.FileSystemAccessRule($identity, 'Read', 'Allow')
    $acl.AddAccessRule($rule)
    Set-Acl -LiteralPath $sourceFile -AclObject $acl
    & $helper -Source $source -Target $target
    if (-not (Test-Path -LiteralPath $source)) { throw 'Source was removed before verification' }
    if ([IO.File]::ReadAllText((Join-Path $target 'nested/data.txt')) -ne 'unaltered') { throw 'Copied content differs' }
    if ((Get-Item -LiteralPath (Join-Path $target 'nested/data.txt')).LastWriteTimeUtc -ne (Get-Item -LiteralPath $sourceFile).LastWriteTimeUtc) { throw 'File timestamp was not preserved' }
    if ([IO.File]::ReadAllText((Join-Path $target '.git')) -ne 'gitdir: fixture') { throw 'Git link was not copied' }
    if (@((Get-Acl -LiteralPath (Join-Path $target 'nested/data.txt')).Access | Where-Object { -not $_.IsInherited }).Count -eq 0) { throw 'Explicit ACL was not preserved' }
    & $helper -Source $source -Target $target -VerifyOnly
    $fakeGitRejected = $false
    try { & $helper -Source $source -Target $target -VerifyOnly -AfterGitRepair } catch { $fakeGitRejected = $true }
    if (-not $fakeGitRejected) { throw 'Unverified Git control file was accepted' }
    & git --version | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Git is unavailable' }
    $targetFile = Join-Path $target 'nested/data.txt'
    Set-Content -LiteralPath $targetFile -Stream taskflow-test -Value 'alternate'
    $targetStreamRejected = $false
    try { & $helper -Source $source -Target $target -VerifyOnly } catch { $targetStreamRejected = $true }
    if (-not $targetStreamRejected) { throw 'Target alternate data stream was not protected' }
    Remove-Item -LiteralPath $targetFile -Stream taskflow-test
    [IO.File]::WriteAllText((Join-Path $target 'nested/data.txt'), 'changed')
    $mismatch = $false
    try { & $helper -Source $source -Target $target -VerifyOnly } catch { $mismatch = $true }
    if (-not $mismatch) { throw 'Modified copy was accepted' }
    $rejected = $false
    try { & $helper -Source $source -Target $target } catch { $rejected = $true }
    if (-not $rejected) { throw 'Existing target was accepted' }
    $streamSource = Join-Path $fixture 'stream-source'
    $streamTarget = Join-Path $fixture 'stream-target'
    New-Item -ItemType Directory -Path $streamSource | Out-Null
    $streamFile = Join-Path $streamSource 'stream.txt'
    [IO.File]::WriteAllText($streamFile, 'base')
    Set-Content -LiteralPath $streamFile -Stream taskflow-test -Value 'alternate'
    $streamRejected = $false
    try { & $helper -Source $streamSource -Target $streamTarget } catch { $streamRejected = $_.Exception.Message -match 'alternate data streams' }
    if (-not $streamRejected -or (Test-Path -LiteralPath $streamTarget)) { throw 'Alternate data stream was not protected' }
    $linkedSource = Join-Path $fixture 'linked-source'
    $linkedTarget = Join-Path $fixture 'linked-target'
    New-Item -ItemType Directory -Path $linkedSource | Out-Null
    $firstLink = Join-Path $linkedSource 'first.txt'
    $secondLink = Join-Path $linkedSource 'second.txt'
    [IO.File]::WriteAllText($firstLink, 'linked')
    New-Item -ItemType HardLink -Path $secondLink -Target $firstLink | Out-Null
    $linkRejected = $false
    try { & $helper -Source $linkedSource -Target $linkedTarget } catch { $linkRejected = $_.Exception.Message -match 'hard-linked' }
    if (-not $linkRejected -or (Test-Path -LiteralPath $linkedTarget)) { throw 'Hard-linked source was not protected' }
    'PASS: verified copy and existing target rejection'
} finally {
    if ((Split-Path -Parent $fixture) -ne ([IO.Path]::GetTempPath().TrimEnd('\'))) { throw 'Unexpected test directory' }
    if (Test-Path -LiteralPath $fixture) { Remove-Item -LiteralPath $fixture -Recurse -Force }
}
