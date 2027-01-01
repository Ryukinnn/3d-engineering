# Runtime adapters for Codex, Claude Code, Antigravity, and OpenCode — v1.4.0

This project targets exactly four AI agent hosts. The Agent Skill format and the two portable skill folders are the shared source of truth. Host invocation syntax and background-process behavior are not identical.

## Host compatibility matrix

| Host | Skill location used by the project | Native invocation | What the alias/config does |
|---|---|---|---|
| Codex | `.agents/skills/` or `~/.agents/skills/` | `$ryu-animation`, `$ryu-games-3d` (or skill picker) | Portable skill is loaded; there is no project-specific uppercase slash alias. |
| Claude Code | `.claude/skills/` or compatible skill locations | `/RyuAnimation`, `/RyuGames3D` | `.claude/commands/` contains prompt templates that direct Claude to the portable skill. |
| Antigravity | `.agents/skills/` or `~/.gemini/config/skills/` | `/ryu-animation`, `/ryu-games-3d` | These are native skill IDs. `/skills` in the CLI is for listing/reloading/management, not the skill invocation name. |
| OpenCode | `.opencode/skills/` or supported `.agents/skills/` compatibility location | `/RyuAnimation`, `/RyuGames3D` | `.opencode/commands/` contains the project's uppercase prompt aliases; the portable skill remains lowercase. |

Do not rename the portable skill IDs to uppercase, and do not add extra skills just to imitate a host's command syntax. The repository continues to contain only `ryu-animation` and `ryu-games-3d`.

## Watchdog behavior shared by all hosts

The 60-second watcher is a local Python process, not a feature automatically created by a `SKILL.md`, slash-command file, scheduled task, or background subagent. A host adapter may launch the process only when local shell execution and persistent background processes are permitted. Do not write to user-level host settings, install hooks, or change MCP configuration automatically.

1. Resolve the actual project root (prefer the Git root; otherwise use the known workspace root).
2. Set one absolute database path: `<project-root>/.ryu/task-registry.sqlite3`. Both skills must pass this exact path with `--db`; do not rely on a different current working directory.
3. Generate a stable dedupe key from the normalized project root, normalized output/deliverable target, and normalized task intent. Use the same key when resuming the same active task. Do not use a random key for the same task.
4. Register or reuse the task before starting expensive work. A duplicate active key means reuse/inspect the existing task; do not start another copy.
5. Start one watcher with a 60-second interval and 180-second stale-heartbeat threshold. The SQLite watcher lease prevents the two skills from starting competing watchers for the same project database.
6. Send heartbeats at workflow boundaries and after long tool calls. Record failures with the `fail` command and a concise error. The watcher can only report errors that the agent/process records in the registry; it does not read every application's private log automatically.
7. When a process is reported as possibly stale, inspect actual process state, logs, output growth, and checkpoints. Never kill or restart a live render/build just because its heartbeat is old.

## Launch examples

From a POSIX shell, after verifying Python 3 and the absolute paths:

```sh
mkdir -p "$PROJECT_ROOT/.ryu"
nohup python3 "$SKILL_DIR/scripts/ryu_task_watchdog.py" \
  --db "$PROJECT_ROOT/.ryu/task-registry.sqlite3" \
  watch --interval 60 --stale-after 180 \
  > "$PROJECT_ROOT/.ryu/watchdog.log" 2>&1 </dev/null &
```

From Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$ProjectRoot\.ryu" | Out-Null
$watcher = Join-Path $SkillDir 'scripts\ryu_task_watchdog.py'
Start-Process -FilePath 'py' -WindowStyle Hidden `
  -ArgumentList @($watcher, '--db', "$ProjectRoot\.ryu\task-registry.sqlite3", 'watch', '--interval', '60', '--stale-after', '180') `
  -RedirectStandardOutput "$ProjectRoot\.ryu\watchdog.log" `
  -RedirectStandardError "$ProjectRoot\.ryu\watchdog-error.log"
```

These are launch patterns, not guarantees that every host permits detached processes. After launch, run `status` against the same DB and confirm that the watcher lease is fresh and its process is alive. If a second watcher reports `already_running`, verify the existing lease with `status` rather than starting another process.

## Host-specific notes

- **Codex:** the skill is invoked through Codex's skill mechanism (`$skill-id` or the skill picker). A Codex scheduled task is a separate scheduled run, not proof that this local watcher is active. Prefer the bundled local watcher when the execution environment allows it.
- **Claude Code:** the custom command alias expands to a prompt; it does not create a scheduler. Hooks can be configured separately, but this skill does not edit `settings.json` or install hooks without explicit permission.
- **Antigravity:** native skills are discovered from `.agents/skills/`. The App/CLI may expose local hooks, but the skill does not create `.agents/hooks.json` or alter Restricted Mode/trust settings. `/skills` is a management/listing command; invoke the skill by its ID.
- **OpenCode:** `.opencode/commands/` aliases are prompt templates. A background subagent is not a durable one-minute watchdog. Start the local watcher only when the terminal/process can persist.

If detached execution, Python, filesystem write access, or process inspection is unavailable, report that 60-second monitoring is unavailable in this runtime. Continue with registry status checks and heartbeats at each available workflow boundary; do not display the active-watchdog confirmation.
