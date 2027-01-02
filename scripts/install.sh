#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SOURCE_ROOT="$REPO_ROOT/.agents/skills"
CLAUDE_COMMAND_SOURCE="$REPO_ROOT/.claude/commands"
OPENCODE_COMMAND_SOURCE="$REPO_ROOT/.opencode/commands"
TARGET="auto"
SCOPE="project"
DEST="$(pwd)"
FORCE=0

usage() {
  cat <<'USAGE'
Ryu 3D AI Skills installer

Usage:
  bash scripts/install.sh [--target auto|codex|claude|antigravity|opencode|all]
                          [--scope project|global] [--dest PATH] [--force]

Examples:
  bash scripts/install.sh --target auto --scope project
  bash scripts/install.sh --target all --scope project --dest /path/to/game
  bash scripts/install.sh --target antigravity --scope global

Targets:
  codex        .agents/skills (project) or ~/.agents/skills (global)
  antigravity  .agents/skills (project) or ~/.gemini/config/skills (global)
  claude       .claude/skills + /RyuAnimation aliases (project/global)
  opencode     .opencode/skills + /RyuAnimation aliases (project/global)
  auto         shared Agent Skills + Claude/OpenCode uppercase command aliases
  all          all supported native skill locations and uppercase command aliases

Existing managed skills/commands are backed up automatically when their contents differ; identical files are skipped. --force is accepted for compatibility and does not disable backups.
USAGE
}

while (($#)); do
  case "$1" in
    --target) TARGET="${2:?Missing value for --target}"; shift 2 ;;
    --scope) SCOPE="${2:?Missing value for --scope}"; shift 2 ;;
    --dest) DEST="${2:?Missing value for --dest}"; shift 2 ;;
    --force) FORCE=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

TARGET="$(printf '%s' "$TARGET" | tr '[:upper:]' '[:lower:]')"
SCOPE="$(printf '%s' "$SCOPE" | tr '[:upper:]' '[:lower:]')"
case "$TARGET" in auto|codex|claude|antigravity|opencode|all) ;; *) echo "Invalid target: $TARGET" >&2; exit 2 ;; esac
case "$SCOPE" in project|global) ;; *) echo "Invalid scope: $SCOPE" >&2; exit 2 ;; esac

if (( FORCE )); then
  echo "Note: --force is retained for compatibility; changed managed folders are still backed up before replacement."
fi

for skill in ryu-animation ryu-games-3d ryu-design-blender ryu-clone; do
  [[ -d "$SOURCE_ROOT/$skill" ]] || { echo "Missing skill source: $SOURCE_ROOT/$skill" >&2; exit 1; }
done
[[ -d "$CLAUDE_COMMAND_SOURCE" && -d "$OPENCODE_COMMAND_SOURCE" ]] || { echo "Missing command alias source folder." >&2; exit 1; }

if [[ "$SCOPE" == "global" ]]; then
  BASE="$HOME"
else
  mkdir -p "$DEST"
  BASE="$(cd "$DEST" && pwd)"
fi

skill_destinations=()
command_destinations=()
add_skill_dest() { skill_destinations+=("$1"); }
add_command_dest() { command_destinations+=("$1"); }

if [[ "$SCOPE" == "project" ]]; then
  case "$TARGET" in
    auto)
      add_skill_dest "$BASE/.agents/skills"
      add_skill_dest "$BASE/.claude/skills"
      add_command_dest "$BASE/.claude/commands"
      add_command_dest "$BASE/.opencode/commands"
      ;;
    codex|antigravity) add_skill_dest "$BASE/.agents/skills" ;;
    claude)
      add_skill_dest "$BASE/.claude/skills"
      add_command_dest "$BASE/.claude/commands"
      ;;
    opencode)
      add_skill_dest "$BASE/.opencode/skills"
      add_command_dest "$BASE/.opencode/commands"
      ;;
    all)
      add_skill_dest "$BASE/.agents/skills"
      add_skill_dest "$BASE/.claude/skills"
      add_skill_dest "$BASE/.opencode/skills"
      add_command_dest "$BASE/.claude/commands"
      add_command_dest "$BASE/.opencode/commands"
      ;;
  esac
else
  case "$TARGET" in
    auto)
      add_skill_dest "$HOME/.agents/skills"
      add_skill_dest "$HOME/.gemini/config/skills"
      add_skill_dest "$HOME/.claude/skills"
      add_command_dest "$HOME/.claude/commands"
      add_command_dest "$HOME/.config/opencode/commands"
      ;;
    codex) add_skill_dest "$HOME/.agents/skills" ;;
    antigravity) add_skill_dest "$HOME/.gemini/config/skills" ;;
    claude)
      add_skill_dest "$HOME/.claude/skills"
      add_command_dest "$HOME/.claude/commands"
      ;;
    opencode)
      add_skill_dest "$HOME/.config/opencode/skills"
      add_command_dest "$HOME/.config/opencode/commands"
      ;;
    all)
      add_skill_dest "$HOME/.agents/skills"
      add_skill_dest "$HOME/.gemini/config/skills"
      add_skill_dest "$HOME/.claude/skills"
      add_skill_dest "$HOME/.config/opencode/skills"
      add_command_dest "$HOME/.claude/commands"
      add_command_dest "$HOME/.config/opencode/commands"
      ;;
  esac
fi

install_dir() {
  local source="$1" target_dir="$2" parent source_real target_real stamp backup suffix
  parent="$(dirname "$target_dir")"
  mkdir -p "$parent"
  source_real="$(cd "$source" && pwd)"
  parent="$(cd "$parent" && pwd)"
  target_real="$parent/$(basename "$target_dir")"
  if [[ "$source_real" == "$target_real" ]]; then
    echo "Already in canonical location: $target_real"
    return 0
  fi
  if [[ -d "$target_dir" ]] && diff -qr -- "$source" "$target_dir" >/dev/null 2>&1; then
    echo "Already current: $target_dir"
    return 0
  fi
  if [[ -e "$target_dir" || -L "$target_dir" ]]; then
    stamp="$(date +%Y%m%d-%H%M%S)"
    backup="$target_dir.backup-$stamp"
    suffix=1
    while [[ -e "$backup" || -L "$backup" ]]; do
      backup="$target_dir.backup-$stamp-$suffix"
      suffix=$((suffix + 1))
    done
    mv -- "$target_dir" "$backup"
    echo "Backed up previous skill to: $backup"
  fi
  cp -R -- "$source" "$target_dir"
  echo "Installed/updated $(basename "$source") -> $target_dir"
}

for dest in "${skill_destinations[@]}"; do
  install_dir "$SOURCE_ROOT/ryu-animation" "$dest/ryu-animation"
  install_dir "$SOURCE_ROOT/ryu-games-3d" "$dest/ryu-games-3d"
  install_dir "$SOURCE_ROOT/ryu-design-blender" "$dest/ryu-design-blender"
  install_dir "$SOURCE_ROOT/ryu-clone" "$dest/ryu-clone"
done
install_command_files() {
  local source="$1" target_dir="$2" file target stamp backup suffix
  mkdir -p "$target_dir"
  for file in "$source"/*.md; do
    [[ -f "$file" ]] || continue
    target="$target_dir/$(basename "$file")"
    if [[ -f "$target" ]] && cmp -s -- "$file" "$target"; then
      echo "Command already current: $target"
      continue
    fi
    if [[ -e "$target" || -L "$target" ]]; then
      stamp="$(date +%Y%m%d-%H%M%S)"
      backup="$target.backup-$stamp"
      suffix=1
      while [[ -e "$backup" || -L "$backup" ]]; do
        backup="$target.backup-$stamp-$suffix"
        suffix=$((suffix + 1))
      done
      mv -- "$target" "$backup"
      echo "Backed up previous command to: $backup"
    fi
    cp -- "$file" "$target"
    echo "Installed/updated command $(basename "$file") -> $target"
  done
}

for dest in "${command_destinations[@]}"; do
  if [[ "$dest" == *".claude/commands" ]]; then
    install_command_files "$CLAUDE_COMMAND_SOURCE" "$dest"
  else
    install_command_files "$OPENCODE_COMMAND_SOURCE" "$dest"
  fi
done

echo
echo "Done. Reload the agent if its skill/command list does not refresh automatically."
