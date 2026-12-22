# Ryanabcraft/skills installer (Windows)
# One command: detects your coding agents and installs every skill in all of
# them. No menus of skills or agents to pick from.
#
#   .\install.ps1            ask once: global (default) or project
#   .\install.ps1 -Global    install for your whole machine (default)
#   .\install.ps1 -Project   install into the current project folder
#   .\install.ps1 -Update    update to the latest version (same as re-running)
#   .\install.ps1 -Yes       never ask, use global
#
# Re-running this script always installs the latest version, including any
# new skills added to the repo. That is the update command.
param(
  [switch]$Global,
  [switch]$Project,
  [switch]$Update,
  [switch]$Yes
)
$ErrorActionPreference = "Stop"
$Repo = "Ryanabcraft/skills"

# Person chooses, global is the default. Enter = global.
if ($Project) { $Scope = "project" }
elseif ($Global -or $Yes) { $Scope = "global" }
else {
  Write-Host "Install Ryanabcraft skills where?"
  Write-Host "  1) Global  - every project on this machine (default)"
  Write-Host "  2) Project - only this folder: $(Get-Location)"
  $choice = Read-Host "Choose [1]"
  if ($choice -eq "2" -or $choice -eq "p" -or $choice -eq "project") { $Scope = "project" }
  else { $Scope = "global" }
}

# --- Detect installed agents -------------------------------------------------
# Most agents read the universal ~\.agents\skills folder; the skills CLI
# knows each agent's real path and links the rest, so we only pass it the
# agents that are actually here.
$known = @(
  @{ id = "claude-code";    dir = ".claude";           cmd = "claude";   label = "Claude Code" },
  @{ id = "opencode";       dir = ".config\opencode";  cmd = "opencode"; label = "OpenCode" },
  @{ id = "codex";          dir = ".codex";            cmd = "codex";    label = "Codex" },
  @{ id = "cursor";         dir = ".cursor";           cmd = "cursor";   label = "Cursor" },
  @{ id = "gemini-cli";     dir = ".gemini";           cmd = "gemini";   label = "Gemini CLI" },
  @{ id = "github-copilot"; dir = ".copilot";          cmd = "";         label = "GitHub Copilot" },
  @{ id = "windsurf";       dir = ".codeium\windsurf"; cmd = "windsurf"; label = "Windsurf" },
  @{ id = "cline";          dir = ".cline";            cmd = "";         label = "Cline" },
  @{ id = "roo";            dir = ".roo";              cmd = "";         label = "Roo Code" },
  @{ id = "augment";        dir = ".augment";          cmd = "";         label = "Augment" },
  @{ id = "continue";       dir = ".continue";         cmd = "";         label = "Continue" },
  @{ id = "qoder";          dir = ".qoder";            cmd = "";         label = "Qoder" },
  @{ id = "warp";           dir = ".warp";             cmd = "";         label = "Warp" },
  @{ id = "openclaw";       dir = ".openclaw";         cmd = "openclaw"; label = "OpenClaw" },
  @{ id = "pi";             dir = ".pi";               cmd = "pi";       label = "Pi" }
)
$agents = @(); $names = @()
foreach ($a in $known) {
  $hasDir = Test-Path (Join-Path $HOME $a.dir)
  $hasCmd = $a.cmd -and (Get-Command $a.cmd -ErrorAction SilentlyContinue)
  if ($hasDir -or $hasCmd) { $agents += $a.id; $names += $a.label }
}
if ($agents.Count -eq 0) {
  $agents = @("codex", "claude-code")
  Write-Host "No agent detected, installing to the universal skills folder."
} else {
  Write-Host "Detected: $($names -join ', ')"
}
Write-Host "Scope: $Scope"

# --- Install -----------------------------------------------------------------
if (Get-Command npx -ErrorAction SilentlyContinue) {
  $flag = if ($Scope -eq "global") { "-g" } else { "-p" }
  $agentArgs = @()
  foreach ($id in $agents) { $agentArgs += @("-a", $id) }
  # --skill '*' = every skill, -y = no selection menus.
  & npx -y skills@latest add $Repo $flag --skill '*' @agentArgs -y
  if ($LASTEXITCODE -ne 0) { throw "skills CLI failed with exit code $LASTEXITCODE" }
} else {
  Write-Host "npx not found, downloading the skills directly..."
  $tmp = Join-Path $env:TEMP ("ryan-skills-" + [guid]::NewGuid().ToString("N"))
  New-Item -ItemType Directory -Path $tmp | Out-Null
  try {
    $zip = Join-Path $tmp "skills.zip"
    Invoke-WebRequest "https://codeload.github.com/$Repo/zip/refs/heads/main" -OutFile $zip
    Expand-Archive $zip -DestinationPath $tmp
    $src = Join-Path $tmp "skills-main\skills"
    if ($Scope -eq "global") {
      $dests = @((Join-Path $HOME ".agents\skills"), (Join-Path $HOME ".claude\skills"))
    } else {
      $dests = @(".\.agents\skills", ".\.claude\skills")
    }
    foreach ($dest in $dests) {
      New-Item -ItemType Directory -Force -Path $dest | Out-Null
      Copy-Item "$src\*" $dest -Recurse -Force
    }
    Write-Host "Installed to: $($dests -join ', ')"
  } finally {
    Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
  }
}

Write-Host ""
Write-Host "Done. All skills installed ($Scope). Update anytime by running this again:"
Write-Host "  .\install.ps1 -Update"
