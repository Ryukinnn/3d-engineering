# Platform support — v1.4.0

3D Engineering is targeted at these four AI agent hosts. It is not a general-purpose website or web-game generator. The host runs the agent; the selected 3D DCC/renderer or game engine runs the 3D project.

| AI host | Source folder / install target | Skill invocation | Slash alias status |
|---|---|---|---|
| Codex | `.agents/skills/` | `$ryu-animation`, `$ryu-games-3d` or skill picker | No uppercase project slash alias; use native skill invocation. |
| Claude Code | `.claude/skills/` (installer can also retain shared `.agents/skills/`) | `/RyuAnimation`, `/RyuGames3D` | Uppercase prompt aliases live in `.claude/commands/`. |
| Antigravity | `.agents/skills/` | `/ryu-animation`, `/ryu-games-3d` | Native skill ID; `/skills` in CLI lists/reloads skills. |
| OpenCode | `.opencode/skills/` (also supports `.agents/skills/`) | `/RyuAnimation`, `/RyuGames3D` | Uppercase prompt aliases live in `.opencode/commands/`. |

## Install target behavior

The existing `scripts/install.sh` and `scripts/install.ps1` remain the installers. `--target codex`, `claude`, `antigravity`, and `opencode` install only the respective native location. `--target all` writes the skill to all supported project/global locations and installs the two custom-command alias folders for Claude Code and OpenCode. `auto` is a convenience profile, not the same as explicitly installing every native folder; use `all` when all four host-specific paths are desired.

No new skill ID or slash command is introduced. Portable skill IDs stay lowercase because the Agent Skills format is shared across hosts. User-facing uppercase aliases are retained only where the host supports the repository's custom-command mechanism.

## Engine choice is separate from AI host choice

Selecting Codex, Claude Code, Antigravity, or OpenCode determines which AI agent executes the instructions. It does not select the 3D application or game engine. `/RyuAnimation` separately offers Blender, Unreal Sequencer, Unity Timeline, or Other. `/RyuGames3D` separately offers Unreal Engine, Unity, Godot, or Other. Existing project configuration takes precedence over a new selection. Browser-based work is only selected when explicitly requested or when modifying an existing browser project.

## Runtime monitoring caveat

A skill and its command alias do not provide a persistent scheduler by themselves. The shared Python watchdog runs only when the host allows local process execution and a background process to persist. Hooks/background sessions are host-specific and are not installed automatically. See `WATCHDOG-PROTOCOL-v1.4.md` and each skill's `runtime-adapters-v1.4.md`.
