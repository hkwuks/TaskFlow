param(
    [Parameter(Mandatory = $true)][string]$Source,
    [Parameter(Mandatory = $true)][string]$Target,
    [switch]$VerifyOnly,
    [switch]$AfterGitRepair,
    [switch]$RemoveVerifiedSource,
    [string]$ExpectedCommit,
    [string]$ExpectedBranch
)
$ErrorActionPreference = 'Stop'
if ($RemoveVerifiedSource -and -not $VerifyOnly) { throw 'Source removal requires verification.' }
if ($AfterGitRepair -and -not $VerifyOnly) { throw 'Git repair verification requires verification mode.' }
if ($RemoveVerifiedSource -and -not $AfterGitRepair) { throw 'Source removal requires Git repair verification.' }
if (-not ('TaskFlowRelocateFileIdentity' -as [type])) {
    Add-Type -TypeDefinition @'
using System;
using System.IO;
using System.ComponentModel;
using System.Runtime.InteropServices;
using Microsoft.Win32.SafeHandles;
public static class TaskFlowRelocateFileIdentity {
    [StructLayout(LayoutKind.Sequential)]
    private struct FileInformation {
        public uint Attributes;
        public System.Runtime.InteropServices.ComTypes.FILETIME Created, Accessed, Written;
        public uint VolumeSerial, SizeHigh, SizeLow, Links, IndexHigh, IndexLow;
    }
    [DllImport("kernel32.dll", SetLastError = true)]
    private static extern bool GetFileInformationByHandle(SafeFileHandle handle, out FileInformation info);
    public static uint LinkCount(string path) {
        using (FileStream stream = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.ReadWrite | FileShare.Delete)) {
            FileInformation info;
            if (!GetFileInformationByHandle(stream.SafeFileHandle, out info)) throw new Win32Exception(Marshal.GetLastWin32Error());
            return info.Links;
        }
    }
}
'@
}
function Get-ContentDigest([string]$Path) {
    $stream = [IO.File]::OpenRead($Path)
    $algorithm = [Security.Cryptography.SHA256]::Create()
    try { return [Convert]::ToBase64String($algorithm.ComputeHash($stream)) }
    finally { $stream.Dispose(); $algorithm.Dispose() }
}
function Get-ExplicitAcl([string]$Path) {
    $acl = Get-Acl -LiteralPath $Path
    $rules = @($acl.Access | Where-Object { -not $_.IsInherited } | ForEach-Object {
        '{0}|{1}|{2}|{3}|{4}' -f $_.IdentityReference.Value, $_.AccessControlType, $_.FileSystemRights, $_.InheritanceFlags, $_.PropagationFlags
    } | Sort-Object)
    return $acl.Owner + '|' + $acl.AreAccessRulesProtected + '|' + ($rules -join ';')
}
$sourcePath = (Resolve-Path -LiteralPath $Source).Path.TrimEnd('\')
$targetPath = [IO.Path]::GetFullPath($Target).TrimEnd('\')
if (-not $VerifyOnly -and (Test-Path -LiteralPath $targetPath)) { throw 'Target already exists.' }
if ($VerifyOnly -and -not (Test-Path -LiteralPath $targetPath -PathType Container)) { throw 'Target is missing.' }
if (-not (Test-Path -LiteralPath (Split-Path -Parent $targetPath) -PathType Container)) { throw 'Target parent does not exist.' }
if ($targetPath.Equals($sourcePath, [StringComparison]::OrdinalIgnoreCase) -or
    $targetPath.StartsWith($sourcePath + '\', [StringComparison]::OrdinalIgnoreCase) -or
    $sourcePath.StartsWith($targetPath + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Source and target overlap.' }
$sourceItem = Get-Item -LiteralPath $sourcePath -Force
if ($sourceItem.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Source is a link.' }
$items = @(Get-ChildItem -LiteralPath $sourcePath -Recurse -Force)
if (@($items | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint }).Count) { throw 'Source contains links.' }
foreach ($item in @($sourceItem) + $items) {
    if (-not $item.PSIsContainer -and [TaskFlowRelocateFileIdentity]::LinkCount($item.FullName) -gt 1) {
        throw 'Source contains hard-linked files. Source was preserved.'
    }
    $streams = @(Get-Item -LiteralPath $item.FullName -Force -Stream * -ErrorAction Stop)
    if (@($streams | Where-Object { $_.Stream -ne ':$DATA' }).Count) {
        throw 'Source contains alternate data streams. Source was preserved.'
    }
}
if (-not $VerifyOnly) {
    New-Item -ItemType Directory -Path $targetPath | Out-Null
    foreach ($item in $items) {
        $relative = $item.FullName.Substring($sourcePath.Length).TrimStart('\')
        $destination = Join-Path $targetPath $relative
        if ($item.PSIsContainer) { New-Item -ItemType Directory -Path $destination -Force | Out-Null }
        else { Copy-Item -LiteralPath $item.FullName -Destination $destination -ErrorAction Stop }
    }
    # Parent ACLs can alter inherited child ACLs, so apply them before children.
    foreach ($item in @($sourceItem) + $items) {
        $relative = $item.FullName.Substring($sourcePath.Length).TrimStart('\')
        $destination = if ($relative) { Join-Path $targetPath $relative } else { $targetPath }
        Set-Acl -LiteralPath $destination -AclObject (Get-Acl -LiteralPath $item.FullName)
    }
    # Set directory metadata last because creating children changes directory times.
    $metadataItems = @($items)
    [array]::Reverse($metadataItems)
    $metadataItems += $sourceItem
    foreach ($item in $metadataItems) {
        $relative = $item.FullName.Substring($sourcePath.Length).TrimStart('\')
        $destination = if ($relative) { Join-Path $targetPath $relative } else { $targetPath }
        $copyItem = Get-Item -LiteralPath $destination -Force
        $copyItem.CreationTimeUtc = $item.CreationTimeUtc
        $copyItem.LastWriteTimeUtc = $item.LastWriteTimeUtc
        $copyItem.Attributes = $item.Attributes
    }
}
$copied = @(Get-ChildItem -LiteralPath $targetPath -Recurse -Force)
if (@($copied | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint }).Count) { throw 'Target contains links.' }
foreach ($item in @((Get-Item -LiteralPath $targetPath -Force)) + $copied) {
    if (@(Get-Item -LiteralPath $item.FullName -Force -Stream * -ErrorAction Stop | Where-Object { $_.Stream -ne ':$DATA' }).Count) {
        throw 'Target contains alternate data streams. Both directories were preserved.'
    }
}
if ($copied.Count -ne $items.Count) { throw 'Copied tree differs. Both directories were preserved.' }
$current = @(Get-ChildItem -LiteralPath $sourcePath -Recurse -Force)
if ($current.Count -ne $items.Count -or @($current | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint }).Count) {
    throw 'Source changed during copying. Both directories were preserved.'
}
$targetRoot = Get-Item -LiteralPath $targetPath -Force
if ($targetRoot.Attributes -ne $sourceItem.Attributes -or $targetRoot.CreationTimeUtc -ne $sourceItem.CreationTimeUtc -or
    (Get-ExplicitAcl $targetPath) -ne (Get-ExplicitAcl $sourcePath)) {
    throw 'Copied root metadata differs. Both directories were preserved.'
}
if ($AfterGitRepair) {
    $gitDir = (& git -C $sourcePath rev-parse --absolute-git-dir).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Source Git metadata is unavailable.' }
    $targetGitDir = (& git -C $targetPath rev-parse --absolute-git-dir).Trim()
    if ($LASTEXITCODE -ne 0 -or $targetGitDir -ne $gitDir) { throw 'Git identities differ.' }
    $registered = @(& git -C $targetPath worktree list --porcelain)
    if ($LASTEXITCODE -ne 0) { throw 'Cannot read Git worktree registration.' }
    $normalizedTarget = $targetPath.Replace('\', '/')
    $normalizedSource = $sourcePath.Replace('\', '/')
    if (-not ($registered -ccontains "worktree $normalizedTarget") -or ($registered -ccontains "worktree $normalizedSource")) {
        throw 'Git has not registered the target as the moved worktree.'
    }
}
foreach ($item in $items) {
    $relative = $item.FullName.Substring($sourcePath.Length).TrimStart('\')
    $destination = Join-Path $targetPath $relative
    if (-not (Test-Path -LiteralPath $destination)) { throw 'Copied entry is missing. Both directories were preserved.' }
    $targetItem = Get-Item -LiteralPath $destination -Force
    if ($targetItem.PSIsContainer -ne $item.PSIsContainer) { throw 'Copied entry type differs. Both directories were preserved.' }
    if ($AfterGitRepair -and $relative -ieq '.git') {
        if ($item.PSIsContainer) { throw 'Git control entry is not a file.' }
        continue
    }
    if ($targetItem.Attributes -ne $item.Attributes -or $targetItem.CreationTimeUtc -ne $item.CreationTimeUtc -or
        (-not $item.PSIsContainer -and $targetItem.LastWriteTimeUtc -ne $item.LastWriteTimeUtc) -or
        (Get-ExplicitAcl $destination) -ne (Get-ExplicitAcl $item.FullName)) {
        throw "Copied metadata differs for $relative. Both directories were preserved."
    }
    if (-not $item.PSIsContainer -and (Get-ContentDigest $item.FullName) -ne (Get-ContentDigest $destination)) {
        throw 'Copied file differs. Both directories were preserved.'
    }
}
if ($RemoveVerifiedSource) {
    if ($ExpectedCommit -notmatch '^[0-9a-f]{40,64}$' -or -not $ExpectedBranch) { throw 'Expected commit and branch are required for removal.' }
    $actualCommit = (& git -C $targetPath rev-parse --verify HEAD).Trim()
    if ($LASTEXITCODE -ne 0 -or $actualCommit -ne $ExpectedCommit) { throw 'Target commit changed.' }
    $actualBranch = (& git -C $targetPath symbolic-ref --short HEAD).Trim()
    if ($LASTEXITCODE -ne 0 -or $actualBranch -ne $ExpectedBranch) { throw 'Target branch changed.' }
    $codexRoot = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
    $worktreeRoot = if ($env:TASKFLOW_CODEX_WORKTREE_ROOT) { $env:TASKFLOW_CODEX_WORKTREE_ROOT } else { Join-Path $codexRoot 'worktrees' }
    $allowed = [IO.Path]::GetFullPath($worktreeRoot).TrimEnd('\') + '\'
    if (-not $sourcePath.StartsWith($allowed, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source is outside the Codex worktree directory.' }
    $relative = $sourcePath.Substring($allowed.Length)
    if (@($relative.Split('\')).Count -ne 2) { throw 'Unexpected Codex worktree layout.' }
    foreach ($ancestor in @((Split-Path -Parent $sourcePath), $allowed.TrimEnd('\'), (Split-Path -Parent ($allowed.TrimEnd('\'))))) {
        if ((Get-Item -LiteralPath $ancestor -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Source parent is a link.' }
    }
    if ((Resolve-Path -LiteralPath $sourcePath).Path.TrimEnd('\') -ne $sourcePath) { throw 'Source identity changed.' }
    Remove-Item -LiteralPath $sourcePath -Recurse -Force -ErrorAction Stop
    if (Test-Path -LiteralPath $sourcePath) { throw 'Source removal was incomplete.' }
    Write-Output 'Copy verified and registered source removed.'
} else {
    Write-Output 'Copy verified. Source retained.'
}
