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
#
# Re-running this script always installs the latest version, including any
# new skills added to the repo. That is the update command.
set -eu

REPO="Ryanabcraft/skills"
SCOPE=""
ASSUME_YES=0

for arg in "$@"; do
  case "$arg" in
    -g|--global) SCOPE="global" ;;
    -p|--project) SCOPE="project" ;;
    --update|update) ;; # updating is just installing the latest again
    -y|--yes) ASSUME_YES=1 ;;
    -h|--help)
      echo "Usage: sh install.sh [--global|--project] [--update] [--yes]"
      echo "  --global   install for your whole machine (default)"
      echo "  --project  install into the current project folder"
      echo "  --update   update to the latest version"
      echo "  --yes      never ask, use global"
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
detect() {
  id="$1"; dir="$2"; cmd="$3"; label="$4"
  if [ -d "$HOME/$dir" ] || { [ -n "$cmd" ] && command -v "$cmd" >/dev/null 2>&1; }; then
    AGENTS="$AGENTS -a $id"
    NAMES="$NAMES $label"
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
    DESTS="$HOME/.agents/skills $HOME/.claude/skills"
  else
    DESTS="./.agents/skills ./.claude/skills"
  fi
  for dest in $DESTS; do
    mkdir -p "$dest"
    cp -R "$SRC"/. "$dest"/
  done
  echo "Installed to:$DESTS"
fi

echo ""
echo "Done. All skills installed ($SCOPE). Update anytime by running this again:"
echo "  sh install.sh --update"
