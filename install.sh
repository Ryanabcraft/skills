#!/bin/sh
# Ryanabcraft/skills installer
# One command: detects your coding agents and installs every skill in all of
# them. No menus of skills or agents to pick from.
#
#   sh install.sh              ask once: global (default) or project
#   sh install.sh --global     install for your whole machine (default)
#   sh install.sh --project    install into the current project folder
#   sh install.sh --update     update to the latest version (same as re-running)
#   sh install.sh --yes        never ask, use global
#   sh install.sh --no-auto-update
#                              turn off the silent login auto-update (and
#                              remove it if it was registered before)
#
# Re-running this script always installs the latest version, including any
# new skills added to the repo. That is the update command.
#
# A global install also registers a silent auto-update at login (systemd
# user service or XDG autostart on Linux, LaunchAgent on macOS): every time
# you turn the PC on and log in, it quietly installs the latest global
# skills in the background. No window, no prompt, one small log file at
# ~/.local/share/ryanabcraft-skills/auto-update.log
set -eu

REPO="Ryanabcraft/skills"
SCOPE=""
ASSUME_YES=0
AUTO_UPDATE=1
# Set by the login auto-update script itself, so it does not re-register.
AUTO_UPDATE_RUN="${RYAN_SKILLS_AUTO_UPDATE_RUN:-0}"

for arg in "$@"; do
  case "$arg" in
    -g|--global) SCOPE="global" ;;
    -p|--project) SCOPE="project" ;;
    --update|update) ;; # updating is just installing the latest again
    -y|--yes) ASSUME_YES=1 ;;
    --auto-update) AUTO_UPDATE=1 ;;
    --no-auto-update) AUTO_UPDATE=0 ;;
    -h|--help)
      echo "Usage: sh install.sh [--global|--project] [--update] [--yes] [--no-auto-update]"
      echo "  --global   install for your whole machine (default)"
      echo "  --project  install into the current project folder"
      echo "  --update   update to the latest version"
      echo "  --yes      never ask, use global"
      echo "  --no-auto-update  turn off the silent login auto-update"
      exit 0 ;;
    *) echo "Unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done

# Person chooses, global is the default. Enter = global.
if [ -z "$SCOPE" ]; then
  if [ "$ASSUME_YES" = "1" ] || [ ! -t 0 ]; then
    SCOPE="global"
  else
    echo "Install Ryanabcraft skills where?"
    echo "  1) Global  - every project on this machine (default)"
    echo "  2) Project - only this folder: $(pwd)"
    printf "Choose [1]: "
    read -r choice || choice=""
    case "$choice" in
      2|p|project) SCOPE="project" ;;
      *) SCOPE="global" ;;
    esac
  fi
fi

# --- Detect installed agents -------------------------------------------------
# id|config-dir (relative to HOME)|command name
# Most agents read the universal ~/.agents/skills folder; the skills CLI
# knows each agent's real path and links the rest, so we only pass it the
# agents that are actually here. That keeps it from creating folders for
# agents you do not have.
AGENTS=""
NAMES=""
DETECTED_IDS=""
detect() {
  id="$1"; dir="$2"; cmd="$3"; label="$4"
  if [ -d "$HOME/$dir" ] || { [ -n "$cmd" ] && command -v "$cmd" >/dev/null 2>&1; }; then
    AGENTS="$AGENTS -a $id"
    NAMES="$NAMES $label"
    DETECTED_IDS="$DETECTED_IDS $id"
  fi
}
detect claude-code    ".claude"            claude   "Claude Code"
detect opencode       ".config/opencode"   opencode "OpenCode"
detect codex          ".codex"             codex    "Codex"
detect cursor         ".cursor"            cursor   "Cursor"
detect gemini-cli     ".gemini"            gemini   "Gemini CLI"
detect github-copilot ".copilot"           ""       "GitHub Copilot"
detect windsurf       ".codeium/windsurf"  windsurf "Windsurf"
detect cline          ".cline"             ""       "Cline"
detect roo            ".roo"               ""       "Roo Code"
detect augment        ".augment"           ""       "Augment"
detect continue       ".continue"          ""       "Continue"
detect qoder          ".qoder"             ""       "Qoder"
detect warp           ".warp"              ""       "Warp"
detect zed            ".config/zed"        zed      "Zed"
detect goose          ".config/goose"      goose    "Goose"
detect amp            ".config/amp"        amp      "Amp"
detect kiro-cli       ".kiro"              kiro-cli "Kiro CLI"
detect openclaw       ".openclaw"          openclaw "OpenClaw"
detect pi             ".pi"                pi       "Pi"

if [ -z "$AGENTS" ]; then
  # Nothing detected: install to the universal folder plus Claude Code's,
  # so the skills are already there when an agent shows up.
  AGENTS=" -a codex -a claude-code"
  DETECTED_IDS=" codex claude-code"
  NAMES=" universal (~/.agents/skills) + Claude Code"
  echo "No agent detected, installing to the universal skills folder."
else
  echo "Detected:$NAMES"
fi
echo "Scope: $SCOPE"

# --- Install -----------------------------------------------------------------
if command -v npx >/dev/null 2>&1; then
  if [ "$SCOPE" = "global" ]; then FLAG="-g"; else FLAG="-p"; fi
  # --skill '*' = every skill, -y = no selection menus, explicit -a list =
  # only the agents detected above.
  # shellcheck disable=SC2086
  npx -y skills@latest add "$REPO" "$FLAG" --skill '*' $AGENTS -y
else
  echo "npx not found, downloading the skills directly..."
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  URL="https://codeload.github.com/$REPO/tar.gz/refs/heads/main"
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$URL" -o "$TMP/skills.tar.gz"
  elif command -v wget >/dev/null 2>&1; then
    wget -q "$URL" -O "$TMP/skills.tar.gz"
  else
    echo "Need npx, curl, or wget to install. Install Node.js and re-run." >&2
    exit 1
  fi
  tar -xzf "$TMP/skills.tar.gz" -C "$TMP"
  SRC="$TMP/skills-main/skills"
  if [ "$SCOPE" = "global" ]; then
    DESTS=".agents/skills .claude/skills"
  else
    DESTS="./.agents/skills ./.claude/skills"
  fi
  for dest in $DESTS; do
    if [ "$SCOPE" = "global" ]; then dest="$HOME/$dest"; fi
    mkdir -p "$dest"
    cp -R "$SRC"/. "$dest"/
  done
  echo "Installed to:$DESTS"
fi

# --- Deliver references and complete skill bundles ------------------------------
# The skills CLI installs skills/*/ only, so the repo-root references/
# catalog would never reach the machine. Copy it into every installed
# skill folder (skills look for references/ beside their SKILL.md first),
# and synchronize skill entry points and tools in case the CLI stripped
# subfolders. Only folders that already hold our skills are touched; no
# agent folders are created here.
SKILL_NAMES="frontend-design website-compliance gsap-animation webgl-animation debugging security-check ship-it research code-review planning motion-design motion-apple animacao-viral animacao-viral-prompt chart-animation kinetic-typography product-demo-video explainer-video lower-thirds caption-animation video-editing social-ad-design ux-design app-idea-mining grill-me"
if [ "$SCOPE" = "global" ]; then
  SKILL_ROOTS=".agents/skills .claude/skills .codex/skills .cursor/skills .gemini/skills .copilot/skills .config/opencode/skills .codeium/windsurf/skills .cline/skills .roo/skills .config/zed/skills .config/goose/skills .qoder/skills .warp/skills .openclaw/skills .pi/skills .kiro/skills .augment/skills .continue/skills .config/amp/skills"
else
  SKILL_ROOTS="./.agents/skills ./.claude/skills ./.codex/skills ./.cursor/skills ./.gemini/skills ./.copilot/skills ./.opencode/skills ./.windsurf/skills ./.cline/skills ./.roo/skills ./.zed/skills ./.goose/skills ./.qoder/skills ./.warp/skills ./.openclaw/skills ./.pi/skills ./.kiro/skills ./.augment/skills ./.continue/skills ./.amp/skills"
fi
REF_TMP="$(mktemp -d)"
if { command -v curl >/dev/null 2>&1 && curl -fsSL "https://codeload.github.com/$REPO/tar.gz/refs/heads/main" -o "$REF_TMP/repo.tar.gz"; } \
   || { command -v wget >/dev/null 2>&1 && wget -q "https://codeload.github.com/$REPO/tar.gz/refs/heads/main" -O "$REF_TMP/repo.tar.gz"; }; then
  tar -xzf "$REF_TMP/repo.tar.gz" -C "$REF_TMP"
  REF_SRC="$REF_TMP/skills-main/references"
  BUNDLE_ROOT="$REF_TMP/skills-main/skills"
  MD_EXAMPLES="$REF_TMP/skills-main/examples/motion-design"
  copied=0
  for root in $SKILL_ROOTS; do
    if [ "$SCOPE" = "global" ]; then root="$HOME/$root"; fi
    [ -d "$root" ] || continue
    for name in $SKILL_NAMES; do
      if [ -f "$root/$name/SKILL.md" ] && [ -d "$REF_SRC" ]; then
        mkdir -p "$root/$name/references"
        cp -R "$REF_SRC"/. "$root/$name/references"/
        copied=$((copied + 1))
      fi
    done
    for bundle in frontend-design motion-design animacao-viral animacao-viral-prompt; do
      dest="$root/$bundle"
      [ -f "$dest/SKILL.md" ] || continue
      source_dir="$BUNDLE_ROOT/$bundle"
      case "$bundle" in
        frontend-design) required="appendices/product-page.md appendices/anti-slop.md appendices/copy-voice.md appendices/scroll-story-and-splash.md appendices/component-variants.md appendices/craft-systems-and-states.md appendices/craft-hover-css-color.md appendices/conversion-and-ecosystem.md examples/micro-interacoes.html" ;;
        animacao-viral-prompt) required="references/example.md agents/openai.yaml" ;;
        animacao-viral) required="scripts/episode.py scripts/rhythm.py references/pilot.md scripts/voices.py references/voices.md example/cast.json example/score.py references/direction.md references/production.md example/art.py example/lines.json agents/openai.yaml" ;;
        motion-design) required="scripts/render.mjs scripts/motion.js scripts/review.html scripts/check_motion.py" ;;
      esac
      for item in $required SKILL.md; do
        [ -f "$source_dir/$item" ] || { echo "Incomplete bundle: $bundle/$item" >&2; exit 1; }
      done
      # Copy dependencies first, including nested directories, then the entry point.
      manifest="$REF_TMP/bundle-files"
      find "$source_dir" -type f ! -path "$source_dir/SKILL.md" -print > "$manifest"
      printf '%s\n' "$source_dir/SKILL.md" >> "$manifest"
      while IFS= read -r file; do
        relative=${file#"$source_dir"/}
        target="$dest/$relative"
        mkdir -p "$(dirname "$target")"
        if ! cmp -s "$file" "$target"; then
          cp "$file" "$target"
          cmp -s "$file" "$target" || { echo "Verification failed: $target" >&2; exit 1; }
        fi
      done < "$manifest"
    done
    if [ -f "$root/motion-design/SKILL.md" ] && [ -d "$MD_EXAMPLES" ]; then
      mkdir -p "$root/motion-design/examples"
      cp -R "$MD_EXAMPLES"/. "$root/motion-design/examples"/
    fi
  done
  echo "Reference catalog copied into $copied installed skill folder(s); installed skill bundles synchronized and checked."
else
  echo "Warning: reference download failed. Skill bundles could not be verified. Retry the update." >&2
fi
rm -rf "$REF_TMP"


# --- Skills router block in global instruction files ----------------------
# Ryan approved: installer writes an idempotent marked router block into each
# detected agent's global instructions file, preserving all user content.
# Re-running replaces only the marked block. Agents with native skills also
# auto-trigger from each SKILL.md description; this block is the always-on
# lean router for agents that read a global instructions file.
write_router_block() {
  file="$1"
  mkdir -p "$(dirname "$file")"
  tmp="$(mktemp)"
  if [ -f "$file" ]; then
    awk '
      /<!-- ryanabcraft-skills-router:start -->/ {skip=1; next}
      /<!-- ryanabcraft-skills-router:end -->/ {skip=0; next}
      !skip {lines[++n]=$0; if ($0 ~ /[^ \t]/) last=n}
      END {for (i=1;i<=last;i++) print lines[i]}
    ' "$file" > "$tmp"
  fi
  # Ensure exactly one blank line before block when file has content.
  if [ -s "$tmp" ]; then printf '\n' >> "$tmp"; fi
  cat >> "$tmp" <<'ROUTER_EOF'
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
ROUTER_EOF
  mv "$tmp" "$file"
  echo "Router block written: $file"
}
if [ "$SCOPE" = "global" ]; then
  for id in $DETECTED_IDS; do
    case "$id" in
      claude-code) write_router_block "$HOME/.claude/CLAUDE.md" ;;
      codex) write_router_block "$HOME/.codex/AGENTS.md" ;;
      opencode) write_router_block "$HOME/.config/opencode/AGENTS.md" ;;
      gemini-cli) write_router_block "$HOME/.gemini/GEMINI.md" ;;
      cursor) write_router_block "$HOME/.cursor/rules/ryanabcraft-skills.mdc" ;;
      github-copilot) write_router_block "$HOME/.copilot/muse-instructions.md" ;;
      windsurf) write_router_block "$HOME/.codeium/windsurf/memories/global_rules.md" ;;
      *) : ;; # native skills description triggers; no known global file
    esac
  done
else
  write_router_block "./AGENTS.md"
  write_router_block "./CLAUDE.md"
  write_router_block "./GEMINI.md"
fi

# --- Silent auto-update at login (global installs only) --------------------
AU_DIR="$HOME/.local/share/ryanabcraft-skills"
AU_SCRIPT="$AU_DIR/auto-update.sh"
AU_LOG="$AU_DIR/auto-update.log"
AU_UNIT="$HOME/.config/systemd/user/ryanabcraft-skills-auto-update.service"
AU_DESKTOP="$HOME/.config/autostart/ryanabcraft-skills-auto-update.desktop"
AU_PLIST="$HOME/Library/LaunchAgents/com.ryanabcraft.skills-auto-update.plist"
AU_MSG=""

write_auto_update_script() {
  mkdir -p "$AU_DIR"
  cat > "$AU_SCRIPT" <<'EOS'
#!/bin/sh
# Ryanabcraft/skills silent auto-update. Runs at login, updates the global
# skills to the latest version, writes only to the log next to this file.
# Turn it off with: sh install.sh --no-auto-update
AU_DIR="$HOME/.local/share/ryanabcraft-skills"
mkdir -p "$AU_DIR"
# Keep the log small: last 200 lines once it passes ~256 KB.
if [ -f "$AU_DIR/auto-update.log" ]; then
  size="$(wc -c < "$AU_DIR/auto-update.log" 2>/dev/null || echo 0)"
  if [ "$size" -gt 262144 ] 2>/dev/null; then
    tail -n 200 "$AU_DIR/auto-update.log" > "$AU_DIR/.log.tmp" 2>/dev/null \
      && mv "$AU_DIR/.log.tmp" "$AU_DIR/auto-update.log"
  fi
fi
exec >> "$AU_DIR/auto-update.log" 2>&1
echo "[$(date '+%Y-%m-%d %H:%M:%S')] auto-update start"
# Login environments have a minimal PATH; add the usual places node lives.
PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
for d in "$HOME"/.nvm/versions/node/*/bin; do
  [ -d "$d" ] && PATH="$d:$PATH"
done
export PATH
# Give the network a moment after login, then retry a few times.
sleep 15
TMP="$(mktemp -d)" || exit 0
trap 'rm -rf "$TMP"' EXIT
attempt=1
while [ "$attempt" -le 5 ]; do
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.sh \
      -o "$TMP/install.sh" && DL=1 || DL=0
  elif command -v wget >/dev/null 2>&1; then
    wget -q https://raw.githubusercontent.com/Ryanabcraft/skills/main/install.sh \
      -O "$TMP/install.sh" && DL=1 || DL=0
  else
    echo "no curl or wget, cannot auto-update"
    exit 0
  fi
  if [ "$DL" = "1" ] && RYAN_SKILLS_AUTO_UPDATE_RUN=1 sh "$TMP/install.sh" --global --yes; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] auto-update done"
    exit 0
  fi
  echo "attempt $attempt failed, retrying in 60s"
  attempt=$((attempt + 1))
  sleep 60
done
echo "[$(date '+%Y-%m-%d %H:%M:%S')] auto-update gave up after 5 attempts"
exit 0
EOS
  chmod +x "$AU_SCRIPT"
}

remove_auto_update() {
  if command -v systemctl >/dev/null 2>&1; then
    systemctl --user disable ryanabcraft-skills-auto-update.service \
      >/dev/null 2>&1 || true
    systemctl --user daemon-reload >/dev/null 2>&1 || true
  fi
  if command -v launchctl >/dev/null 2>&1; then
    launchctl bootout "gui/$(id -u)/com.ryanabcraft.skills-auto-update" \
      >/dev/null 2>&1 || true
    launchctl unload "$AU_PLIST" >/dev/null 2>&1 || true
  fi
  rm -f "$AU_UNIT" "$AU_DESKTOP" "$AU_PLIST" "$AU_SCRIPT"
}

register_auto_update() {
  case "${PREFIX:-}" in
    *com.termux*)
      AU_MSG="Auto-update: not registered (Termux has no login service here)."
      return ;;
  esac
  write_auto_update_script
  case "$(uname -s)" in
    Darwin)
      mkdir -p "$(dirname "$AU_PLIST")"
      cat > "$AU_PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.ryanabcraft.skills-auto-update</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/sh</string>
    <string>$AU_SCRIPT</string>
  </array>
  <key>RunAtLoad</key>
  <true/>
  <key>StandardOutPath</key>
  <string>$AU_LOG</string>
  <key>StandardErrorPath</key>
  <string>$AU_LOG</string>
</dict>
</plist>
EOF
      if command -v launchctl >/dev/null 2>&1; then
        launchctl bootout "gui/$(id -u)/com.ryanabcraft.skills-auto-update" \
          >/dev/null 2>&1 || true
        launchctl bootstrap "gui/$(id -u)" "$AU_PLIST" >/dev/null 2>&1 \
          || launchctl load "$AU_PLIST" >/dev/null 2>&1 || true
      fi
      AU_MSG="Auto-update: ON, silent at every login (macOS LaunchAgent)." ;;
    Linux)
      if command -v systemctl >/dev/null 2>&1 \
         && systemctl --user show-environment >/dev/null 2>&1; then
        mkdir -p "$(dirname "$AU_UNIT")"
        cat > "$AU_UNIT" <<EOF
[Unit]
Description=Ryanabcraft skills silent auto-update
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/bin/sh $AU_SCRIPT

[Install]
WantedBy=default.target
EOF
        systemctl --user daemon-reload >/dev/null 2>&1 || true
        if systemctl --user enable ryanabcraft-skills-auto-update.service \
             >/dev/null 2>&1; then
          AU_MSG="Auto-update: ON, silent at every login (systemd user service)."
        else
          AU_MSG="Auto-update: service written but enable failed; check: systemctl --user status ryanabcraft-skills-auto-update"
        fi
      else
        mkdir -p "$(dirname "$AU_DESKTOP")"
        cat > "$AU_DESKTOP" <<EOF
[Desktop Entry]
Type=Application
Name=Ryanabcraft skills auto-update
Exec=/bin/sh $AU_SCRIPT
X-GNOME-Autostart-enabled=true
NoDisplay=true
EOF
        AU_MSG="Auto-update: ON, silent at every login (XDG autostart)."
      fi ;;
    *)
      AU_MSG="Auto-update: not registered (unsupported system: $(uname -s))." ;;
  esac
}

if [ "$AUTO_UPDATE" = "0" ]; then
  remove_auto_update
  AU_MSG="Auto-update: OFF (removed)."
elif [ "$AUTO_UPDATE_RUN" = "1" ]; then
  AU_MSG="Auto-update: ON (this run came from it)."
elif [ "$SCOPE" != "global" ]; then
  AU_MSG="Auto-update: only registered on global installs, skipped."
else
  register_auto_update
fi

echo ""
echo "Done. All skills installed ($SCOPE). Update anytime by running this again:"
echo "  sh install.sh --update"
[ -n "$AU_MSG" ] && echo "$AU_MSG"
if [ "$AUTO_UPDATE" = "1" ] && [ "$SCOPE" = "global" ]; then
  echo "Turn auto-update off with: sh install.sh --no-auto-update"
fi
