param(
    [ValidateSet("all", "antigravity", "agents", "codex", "claude")]
    [string[]]$Target = @("antigravity", "agents", "codex")
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSrc = Join-Path $RepoRoot "skills"

$TargetMap = @{
    "antigravity" = Join-Path $HOME ".gemini\config\skills"
    "agents"      = Join-Path $HOME ".agents\skills"
    "codex"       = Join-Path $HOME ".codex\skills"
    "claude"      = Join-Path $HOME ".claude\skills"
}

if ($Target -contains "all") {
    $Selected = @("antigravity", "agents", "codex", "claude")
} else {
    $Selected = $Target
}

$SkillDirs = Get-ChildItem -Path $SkillsSrc -Directory

foreach ($t in $Selected) {
    $destRoot = $TargetMap[$t]
    New-Item -ItemType Directory -Force -Path $destRoot | Out-Null
    foreach ($skill in $SkillDirs) {
        $destSkill = Join-Path $destRoot $skill.Name
        if (Test-Path $destSkill) {
            Remove-Item -Recurse -Force $destSkill
        }
        Copy-Item -Recurse -Force $skill.FullName $destSkill
        Write-Host "[OK] Installed '$($skill.Name)' -> $destSkill"
    }
}

Write-Host "`nDone. Restart or open a new session in Antigravity / Codex / Claude Code to load the updated skills."
