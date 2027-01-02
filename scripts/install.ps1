[CmdletBinding()]
param(
    [ValidateSet('Auto', 'Codex', 'Claude', 'Antigravity', 'OpenCode', 'All')]
    [string]$Target = 'Auto',
    [ValidateSet('Project', 'Global')]
    [string]$Scope = 'Project',
    [string]$Dest = (Get-Location).Path,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
if ($Force) { Write-Host 'Note: -Force is retained for compatibility; changed managed folders are still backed up before replacement.' }
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SourceRoot = Join-Path $RepoRoot '.agents/skills'
$ClaudeCommandSource = Join-Path $RepoRoot '.claude/commands'
$OpenCodeCommandSource = Join-Path $RepoRoot '.opencode/commands'
$SkillNames = @('ryu-animation', 'ryu-games-3d', 'ryu-design-blender', 'ryu-clone')

foreach ($name in $SkillNames) {
    if (-not (Test-Path (Join-Path $SourceRoot $name) -PathType Container)) {
        throw "Skill source folder missing: $(Join-Path $SourceRoot $name)"
    }
}
if (-not (Test-Path $ClaudeCommandSource -PathType Container) -or -not (Test-Path $OpenCodeCommandSource -PathType Container)) {
    throw 'Command alias source folders are missing.'
}

if ($Scope -eq 'Global') {
    $Base = $HOME
} else {
    if (-not (Test-Path $Dest)) { New-Item -ItemType Directory -Path $Dest -Force | Out-Null }
    $Base = (Resolve-Path $Dest).Path
}

$SkillDestinations = @()
$CommandDestinations = @()
if ($Scope -eq 'Project') {
    switch ($Target) {
        'Auto' {
            $SkillDestinations = @((Join-Path $Base '.agents/skills'), (Join-Path $Base '.claude/skills'))
            $CommandDestinations = @((Join-Path $Base '.claude/commands'), (Join-Path $Base '.opencode/commands'))
        }
        { $_ -in 'Codex', 'Antigravity' } { $SkillDestinations = @((Join-Path $Base '.agents/skills')) }
        'Claude' {
            $SkillDestinations = @((Join-Path $Base '.claude/skills'))
            $CommandDestinations = @((Join-Path $Base '.claude/commands'))
        }
        'OpenCode' {
            $SkillDestinations = @((Join-Path $Base '.opencode/skills'))
            $CommandDestinations = @((Join-Path $Base '.opencode/commands'))
        }
        'All' {
            $SkillDestinations = @((Join-Path $Base '.agents/skills'), (Join-Path $Base '.claude/skills'), (Join-Path $Base '.opencode/skills'))
            $CommandDestinations = @((Join-Path $Base '.claude/commands'), (Join-Path $Base '.opencode/commands'))
        }
    }
} else {
    switch ($Target) {
        'Auto' {
            $SkillDestinations = @((Join-Path $HOME '.agents/skills'), (Join-Path $HOME '.gemini/config/skills'), (Join-Path $HOME '.claude/skills'))
            $CommandDestinations = @((Join-Path $HOME '.claude/commands'), (Join-Path $HOME '.config/opencode/commands'))
        }
        'Codex' { $SkillDestinations = @((Join-Path $HOME '.agents/skills')) }
        'Antigravity' { $SkillDestinations = @((Join-Path $HOME '.gemini/config/skills')) }
        'Claude' {
            $SkillDestinations = @((Join-Path $HOME '.claude/skills'))
            $CommandDestinations = @((Join-Path $HOME '.claude/commands'))
        }
        'OpenCode' {
            $SkillDestinations = @((Join-Path $HOME '.config/opencode/skills'))
            $CommandDestinations = @((Join-Path $HOME '.config/opencode/commands'))
        }
        'All' {
            $SkillDestinations = @((Join-Path $HOME '.agents/skills'), (Join-Path $HOME '.gemini/config/skills'), (Join-Path $HOME '.claude/skills'), (Join-Path $HOME '.config/opencode/skills'))
            $CommandDestinations = @((Join-Path $HOME '.claude/commands'), (Join-Path $HOME '.config/opencode/commands'))
        }
    }
}

function Test-SameDirectory {
    param([string]$Source, [string]$TargetPath)
    if (-not (Test-Path $TargetPath -PathType Container)) { return $false }
    $sourceFiles = @(Get-ChildItem -LiteralPath $Source -File -Recurse -Force | ForEach-Object {
        [PSCustomObject]@{ Relative = $_.FullName.Substring($Source.Length).TrimStart([IO.Path]::DirectorySeparatorChar, [IO.Path]::AltDirectorySeparatorChar); Hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }
    } | Sort-Object Relative)
    $targetFiles = @(Get-ChildItem -LiteralPath $TargetPath -File -Recurse -Force | ForEach-Object {
        [PSCustomObject]@{ Relative = $_.FullName.Substring($TargetPath.Length).TrimStart([IO.Path]::DirectorySeparatorChar, [IO.Path]::AltDirectorySeparatorChar); Hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }
    } | Sort-Object Relative)
    if ($sourceFiles.Count -ne $targetFiles.Count) { return $false }
    for ($i = 0; $i -lt $sourceFiles.Count; $i++) {
        if ($sourceFiles[$i].Relative -ne $targetFiles[$i].Relative -or $sourceFiles[$i].Hash -ne $targetFiles[$i].Hash) { return $false }
    }
    return $true
}
function Get-UniqueBackupPath {
    param([string]$Path)
    $Stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $Backup = "$Path.backup-$Stamp"
    $Suffix = 1
    while (Test-Path -LiteralPath $Backup) {
        $Backup = "$Path.backup-$Stamp-$Suffix"
        $Suffix++
    }
    return $Backup
}
function Install-Directory {
    param([string]$Source, [string]$TargetPath)
    $Parent = Split-Path -Parent $TargetPath
    New-Item -ItemType Directory -Path $Parent -Force | Out-Null
    $SourceResolved = (Resolve-Path $Source).Path
    $ParentResolved = (Resolve-Path $Parent).Path
    $TargetResolved = Join-Path $ParentResolved (Split-Path -Leaf $TargetPath)
    if ($SourceResolved -eq $TargetResolved) {
        Write-Host "Already in canonical location: $TargetResolved"
        return
    }
    if (Test-SameDirectory -Source $SourceResolved -TargetPath $TargetResolved) {
        Write-Host "Already current: $TargetResolved"
        return
    }
    if (Test-Path -LiteralPath $TargetResolved) {
        $Backup = Get-UniqueBackupPath -Path $TargetResolved
        Move-Item -LiteralPath $TargetResolved -Destination $Backup
        Write-Host "Backed up previous skill to: $Backup"
    }
    Copy-Item -LiteralPath $SourceResolved -Destination $TargetResolved -Recurse
    Write-Host "Installed/updated $(Split-Path -Leaf $SourceResolved) -> $TargetResolved"
}

foreach ($destination in $SkillDestinations) {
    foreach ($name in $SkillNames) {
        Install-Directory -Source (Join-Path $SourceRoot $name) -TargetPath (Join-Path $destination $name)
    }
}
foreach ($destination in $CommandDestinations) {
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    if ((Split-Path -Leaf (Split-Path -Parent $destination)) -eq '.claude') {
        $CommandSource = $ClaudeCommandSource
    } else {
        $CommandSource = $OpenCodeCommandSource
    }
    foreach ($CommandFile in Get-ChildItem -Path $CommandSource -Filter '*.md' -File) {
        $TargetFile = Join-Path $destination $CommandFile.Name
        if (Test-Path -LiteralPath $TargetFile) {
            $existingHash = (Get-FileHash -LiteralPath $TargetFile -Algorithm SHA256).Hash
            $incomingHash = (Get-FileHash -LiteralPath $CommandFile.FullName -Algorithm SHA256).Hash
            if ($existingHash -eq $incomingHash) {
                Write-Host "Command already current: $TargetFile"
                continue
            }
            $Backup = Get-UniqueBackupPath -Path $TargetFile
            Move-Item -LiteralPath $TargetFile -Destination $Backup
            Write-Host "Backed up previous command to: $Backup"
        }
        Copy-Item -LiteralPath $CommandFile.FullName -Destination $TargetFile
        Write-Host "Installed/updated command $($CommandFile.Name) -> $TargetFile"
    }
}

Write-Host 'Done. Reload the agent if its skill/command list does not refresh automatically.'
