# Ryanabcraft/skills installer (Windows)
# One command: detects your coding agents and installs every skill in all of
# them. No menus of skills or agents to pick from.
#
#   .\install.ps1            ask once: global (default) or project
#   .\install.ps1 -Global    install for your whole machine (default)
#   .\install.ps1 -Project   install into the current project folder
#   .\install.ps1 -Update    update to the latest version (same as re-running)
#   .\install.ps1 -Yes       never ask, use global
#   .\install.ps1 -NoAutoUpdate
#                            turn off the silent logon auto-update (and
#                            remove it if it was registered before)
#
# Re-running this script always installs the latest version, including any
# new skills added to the repo. That is the update command.
#
# A global install also registers a silent auto-update at logon (hidden
# scheduled task): every time you turn the PC on and log in, it quietly
# installs the latest global skills in the background. No window, no
# prompt, one small log file at ~\.ryanabcraft-skills\auto-update.log
param(
  [switch]$Global,
  [switch]$Project,
  [switch]$Update,
  [switch]$Yes,
  [switch]$NoAutoUpdate
)
# Set by the logon auto-update script itself, so it does not re-register.
$AutoUpdateRun = $env:RYAN_SKILLS_AUTO_UPDATE_RUN -eq "1"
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
  @{ id = "claude-code";    dir = ".claude";           cmd = "claude";   label = "Claude Code"; router = ".claude\CLAUDE.md" },
  @{ id = "opencode";       dir = ".config\opencode";  cmd = "opencode"; label = "OpenCode"; router = ".config\opencode\AGENTS.md" },
  @{ id = "codex";          dir = ".codex";            cmd = "codex";    label = "Codex"; router = ".codex\AGENTS.md" },
  @{ id = "cursor";         dir = ".cursor";           cmd = "cursor";   label = "Cursor"; router = ".cursor\rules\ryanabcraft-skills.mdc" },
  @{ id = "gemini-cli";     dir = ".gemini";           cmd = "gemini";   label = "Gemini CLI"; router = ".gemini\GEMINI.md" },
  @{ id = "github-copilot"; dir = ".copilot";          cmd = "";         label = "GitHub Copilot"; router = ".copilot\muse-instructions.md" },
  @{ id = "windsurf";       dir = ".codeium\windsurf"; cmd = "windsurf"; label = "Windsurf"; router = ".codeium\windsurf\memories\global_rules.md" },
  @{ id = "cline";          dir = ".cline";            cmd = "";         label = "Cline" },
  @{ id = "roo";            dir = ".roo";              cmd = "";         label = "Roo Code" },
  @{ id = "augment";        dir = ".augment";          cmd = "";         label = "Augment" },
  @{ id = "continue";       dir = ".continue";         cmd = "";         label = "Continue" },
  @{ id = "qoder";          dir = ".qoder";            cmd = "";         label = "Qoder" },
  @{ id = "warp";           dir = ".warp";             cmd = "";         label = "Warp" },
  @{ id = "openclaw";       dir = ".openclaw";         cmd = "openclaw"; label = "OpenClaw" },
  @{ id = "pi";             dir = ".pi";               cmd = "pi";       label = "Pi" }
)
$agents = @(); $names = @(); $detected = @()
foreach ($a in $known) {
  $hasDir = Test-Path (Join-Path $HOME $a.dir)
  $hasCmd = $a.cmd -and (Get-Command $a.cmd -ErrorAction SilentlyContinue)
  if ($hasDir -or $hasCmd) { $agents += $a.id; $names += $a.label; $detected += $a }
}
if ($agents.Count -eq 0) {
  $agents = @("codex", "claude-code")
  $detected = @($known | Where-Object { $_.id -in @("codex","claude-code") })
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

# --- Deliver references and complete skill bundles ------------------------------
# The skills CLI installs skills/*/ only, so the repo-root references/
# catalog would never reach the machine. Copy it into every installed
# skill folder (skills look for references/ beside their SKILL.md first),
# and synchronize skill entry points and tools in case the CLI stripped
# subfolders. Only folders that already hold our skills are touched.
$skillNames = @("frontend-design","website-compliance","gsap-animation","webgl-animation","debugging","security-check","ship-it","research","code-review","planning","motion-design","motion-apple","animacao-viral","animacao-viral-prompt","chart-animation","kinetic-typography","product-demo-video","explainer-video","lower-thirds","caption-animation","video-editing","social-ad-design","ux-design","app-idea-mining","grill-me")
if ($Scope -eq "global") {
  $skillRoots = @(".agents\skills",".claude\skills",".codex\skills",".cursor\skills",".gemini\skills",".copilot\skills",".config\opencode\skills",".codeium\windsurf\skills",".cline\skills",".roo\skills",".config\zed\skills",".config\goose\skills",".qoder\skills",".warp\skills",".openclaw\skills",".pi\skills",".kiro\skills",".augment\skills",".continue\skills",".config\amp\skills") | ForEach-Object { Join-Path $HOME $_ }
} else {
  $skillRoots = @(".\.agents\skills",".\.claude\skills",".\.codex\skills",".\.cursor\skills",".\.gemini\skills",".\.copilot\skills",".\.opencode\skills",".\.windsurf\skills",".\.cline\skills",".\.roo\skills",".\.zed\skills",".\.goose\skills",".\.qoder\skills",".\.warp\skills",".\.openclaw\skills",".\.pi\skills",".\.kiro\skills",".\.augment\skills",".\.continue\skills",".\.amp\skills")
}
$archiveReady = $false
$refTmp = Join-Path $env:TEMP ("ryan-skills-refs-" + [guid]::NewGuid().ToString("N"))
try {
  New-Item -ItemType Directory -Path $refTmp | Out-Null
  $refZip = Join-Path $refTmp "repo.zip"
  Invoke-WebRequest "https://codeload.github.com/$Repo/zip/refs/heads/main" -OutFile $refZip
  Expand-Archive $refZip -DestinationPath $refTmp
  $archiveReady = $true
  $refSrc = Join-Path $refTmp "skills-main\references"
  $bundleRoot = Join-Path $refTmp "skills-main\skills"
  $mdExamples = Join-Path $refTmp "skills-main\examples\motion-design"
  $copied = 0
  foreach ($root in $skillRoots) {
    if (-not (Test-Path $root)) { continue }
    foreach ($name in $skillNames) {
      $skillDir = Join-Path $root $name
      if ((Test-Path (Join-Path $skillDir "SKILL.md")) -and (Test-Path $refSrc)) {
        $refDest = Join-Path $skillDir "references"
        New-Item -ItemType Directory -Force -Path $refDest | Out-Null
        Copy-Item "$refSrc\*" $refDest -Recurse -Force
        $copied++
      }
    }
    foreach ($bundle in @("frontend-design","motion-design","animacao-viral","animacao-viral-prompt")) {
      $dest = Join-Path $root $bundle
      if (-not (Test-Path -LiteralPath (Join-Path $dest "SKILL.md") -PathType Leaf)) { continue }
      $source = Join-Path $bundleRoot $bundle
      $required = if ($bundle -eq "frontend-design") {
        @("appendices\product-page.md","appendices\anti-slop.md","appendices\copy-voice.md","appendices\scroll-story-and-splash.md","appendices\component-variants.md","appendices\craft-systems-and-states.md","appendices\craft-hover-css-color.md","appendices\conversion-and-ecosystem.md","examples\micro-interacoes.html")
      } elseif ($bundle -eq "animacao-viral-prompt") {
        @("references\example.md","agents\openai.yaml")
      } elseif ($bundle -eq "animacao-viral") {
        @("scripts\episode.py","scripts\rhythm.py","references\pilot.md","scripts\voices.py","references\voices.md","example\cast.json","example\score.py","references\direction.md","references\production.md","example\art.py","example\lines.json","agents\openai.yaml")
      } else {
        @("scripts\render.mjs","scripts\motion.js","scripts\review.html","scripts\check_motion.py")
      }
      foreach ($item in ($required + "SKILL.md")) {
        if (-not (Test-Path -LiteralPath (Join-Path $source $item) -PathType Leaf)) {
          throw "Incomplete bundle: $bundle/$item"
        }
      }
      # Publish the entry point after its dependencies. Keep user-added files.
      $files = Get-ChildItem -LiteralPath $source -Recurse -File | Sort-Object { $_.Name -eq "SKILL.md" }
      foreach ($file in $files) {
        $relative = $file.FullName.Substring($source.Length + 1)
        $target = Join-Path $dest $relative
        $parent = Split-Path -Parent $target
        if (-not (Test-Path -LiteralPath $parent)) {
          New-Item -ItemType Directory -Force -Path $parent | Out-Null
        }
        $hash = (Get-FileHash -LiteralPath $file.FullName).Hash
        if ((Test-Path -LiteralPath $target -PathType Leaf) -and (Get-FileHash -LiteralPath $target).Hash -eq $hash) { continue }
        Copy-Item -LiteralPath $file.FullName -Destination $target -Force
        if ((Get-FileHash -LiteralPath $target).Hash -ne $hash) { throw "Verification failed: $target" }
      }
    }
    $mdDir = Join-Path $root "motion-design"
    if ((Test-Path (Join-Path $mdDir "SKILL.md")) -and (Test-Path $mdExamples)) {
      $mdDest = Join-Path $mdDir "examples"
      New-Item -ItemType Directory -Force -Path $mdDest | Out-Null
      Copy-Item "$mdExamples\*" $mdDest -Recurse -Force
    }
  }
  Write-Host "Reference catalog copied into $copied installed skill folder(s); installed skill bundles synchronized and checked."
} catch {
  if ($archiveReady) { throw }
  Write-Host "Warning: reference download failed. Skill bundles could not be verified. Retry the update."
} finally {
  Remove-Item $refTmp -Recurse -Force -ErrorAction SilentlyContinue
}


# --- Skills router block in global instruction files ----------------------
# Ryan approved: idempotent marked block, preserving all user content.
function Write-RouterBlock($file) {
  $dir = Split-Path -Parent $file
  if ($dir) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
  $existing = ""
  if (Test-Path $file) { $existing = Get-Content -Raw $file }
  $existing = [regex]::Replace($existing, '(?s)<!-- ryanabcraft-skills-router:start -->.*?<!-- ryanabcraft-skills-router:end -->\r?\n?', '')
  $existing = $existing.TrimEnd()
  $block = @'
<!-- ryanabcraft-skills-router:start -->
## Ryanabcraft skills router (auto-load)

Before any task, detect the subject (Portuguese included) and load only the
1-3 matching installed SKILL.md files before working; do not load all skills.
Switch skills when the subject changes. Direct order with no open decision:
execute. Vague build with open decisions: grill-me first.

- site/pagina/landing/portfolio/loja/frontend/UI -> frontend-design (+ ux-design)
- UX/usabilidade/checkout/formulario/onboarding/acessibilidade -> ux-design
- grill-me/me pergunta/plano vago -> grill-me; planejar/decisao -> planning
- video motion/motion graphics/showreel -> motion-design
- prompt para desenho animado/aprimorar ideia de filme em prompt -> animacao-viral-prompt only (text, no render)
- Guerra no Telhado/historia em desenho/filme animado POV -> animacao-viral
- Apple-style motion/montion apple/estilo Apple -> motion-apple
- demo de produto -> product-demo-video; explicativo -> explainer-video
- editar footage -> video-editing; legenda animada -> caption-animation
- grafico animado -> chart-animation; tipografia animada -> kinetic-typography
- lower third/OBS -> lower-thirds; post/anuncio estatico -> social-ad-design
- GSAP/scroll -> gsap-animation; WebGL/shader/3D -> webgl-animation
- bug/erro/crash -> debugging; revisar codigo/PR -> code-review
- seguranca/pentest -> security-check; LGPD/Pix/termos -> website-compliance
- publicar/deploy/release -> ship-it; pesquisar/comparar -> research
- ideia de app/SaaS/demanda -> app-idea-mining

Full table: ROUTER.md in the Ryanabcraft/skills repo / installed skills.
<!-- ryanabcraft-skills-router:end -->
'@
  $out = if ($existing) { $existing + "`r`n`r`n" + $block + "`r`n" } else { $block + "`r`n" }
  Set-Content -Path $file -Value $out -Encoding utf8 -NoNewline
  Write-Host "Router block written: $file"
}
if ($Scope -eq "global") {
  foreach ($a in $detected) {
    if ($a.router) { Write-RouterBlock (Join-Path $HOME $a.router) }
  }
} else {
  Write-RouterBlock ".\AGENTS.md"
  Write-RouterBlock ".\CLAUDE.md"
  Write-RouterBlock ".\GEMINI.md"
}

# --- Silent auto-update at logon (global installs only) --------------------
$AuDir = Join-Path $HOME ".ryanabcraft-skills"
$AuScript = Join-Path $AuDir "auto-update.ps1"
$AuLog = Join-Path $AuDir "auto-update.log"
$AuTask = "RyanabcraftSkillsAutoUpdate"
$AuStartupVbs = Join-Path ([Environment]::GetFolderPath("Startup")) "RyanabcraftSkillsAutoUpdate.vbs"
$AuMsg = ""

function Write-AutoUpdateScript {
  New-Item -ItemType Directory -Force -Path $AuDir | Out-Null
  $body = @'
# Ryanabcraft/skills silent auto-update. Runs at logon, updates the global
# skills to the latest version, writes only to the log next to this file.
# Turn it off with: .\install.ps1 -NoAutoUpdate
$ErrorActionPreference = "Continue"
$AuDir = Join-Path $HOME ".ryanabcraft-skills"
$AuLog = Join-Path $AuDir "auto-update.log"
New-Item -ItemType Directory -Force -Path $AuDir | Out-Null
# Keep the log small: last 200 lines once it passes ~256 KB.
if ((Test-Path $AuLog) -and (Get-Item $AuLog).Length -gt 262144) {
  Get-Content $AuLog -Tail 200 | Set-Content $AuLog
}
function Log($msg) {
  "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] $msg" |
    Out-File -FilePath $AuLog -Append -Encoding utf8
}
Log "auto-update start"
# Give the network a moment after logon, then retry a few times.
Start-Sleep -Seconds 15
$tmp = Join-Path $env:TEMP ("ryan-skills-autoupdate-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
try {
  $installer = Join-Path $tmp "install.ps1"
  foreach ($attempt in 1..5) {
    try {
      Invoke-WebRequest "https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.ps1" -OutFile $installer
      $env:RYAN_SKILLS_AUTO_UPDATE_RUN = "1"
      & powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File $installer -Global -Yes *>> $AuLog
      if ($LASTEXITCODE -eq 0) { Log "auto-update done"; exit 0 }
      Log "installer exited with code $LASTEXITCODE"
    } catch {
      Log "attempt $attempt failed: $($_.Exception.Message)"
    }
    if ($attempt -lt 5) { Start-Sleep -Seconds 60 }
  }
  Log "auto-update gave up after 5 attempts"
} finally {
  Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
}
exit 0
'@
  Set-Content -Path $AuScript -Value $body -Encoding utf8
}

function Remove-AutoUpdate {
  try {
    Unregister-ScheduledTask -TaskName $AuTask -Confirm:$false -ErrorAction Stop
  } catch { }
  Remove-Item $AuStartupVbs -Force -ErrorAction SilentlyContinue
  Remove-Item $AuScript -Force -ErrorAction SilentlyContinue
}

function Register-AutoUpdate {
  Write-AutoUpdateScript
  try {
    $action = New-ScheduledTaskAction -Execute "powershell.exe" `
      -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$AuScript`""
    $trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
    $settings = New-ScheduledTaskSettingsSet -Hidden -StartWhenAvailable `
      -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
      -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    Register-ScheduledTask -TaskName $AuTask -Action $action -Trigger $trigger `
      -Settings $settings -Description "Ryanabcraft skills silent auto-update at logon" `
      -Force | Out-Null
    Remove-Item $AuStartupVbs -Force -ErrorAction SilentlyContinue
    return "Auto-update: ON, silent at every logon (hidden scheduled task)."
  } catch {
    # Fallback: a hidden launcher in the Startup folder.
    try {
      $vbs = "CreateObject(`"WScript.Shell`").Run " +
        "`"powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"`"$AuScript`"`"`", 0, False"
      Set-Content -Path $AuStartupVbs -Value $vbs -Encoding ascii
      return "Auto-update: ON, silent at every logon (Startup folder fallback)."
    } catch {
      return "Auto-update: could not register ($($_.Exception.Message))."
    }
  }
}

if ($NoAutoUpdate) {
  Remove-AutoUpdate
  $AuMsg = "Auto-update: OFF (removed)."
} elseif ($AutoUpdateRun) {
  $AuMsg = "Auto-update: ON (this run came from it)."
} elseif ($Scope -ne "global") {
  $AuMsg = "Auto-update: only registered on global installs, skipped."
} else {
  $AuMsg = Register-AutoUpdate
}

Write-Host ""
Write-Host "Done. All skills installed ($Scope). Update anytime by running this again:"
Write-Host "  .\install.ps1 -Update"
if ($AuMsg) { Write-Host $AuMsg }
if (-not $NoAutoUpdate -and $Scope -eq "global") {
  Write-Host "Turn auto-update off with: .\install.ps1 -NoAutoUpdate"
}
