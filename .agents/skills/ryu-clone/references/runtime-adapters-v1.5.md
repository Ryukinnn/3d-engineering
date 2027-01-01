# Runtime adapters — v1.5.0

The project targets exactly four agent hosts: Codex, Claude Code, Antigravity, and OpenCode. The four lowercase Agent Skill IDs are the portable source of truth. Uppercase aliases are retained only where the host supports repository custom commands.

| Host | Portable invocation | Project aliases | Monitoring reality |
|---|---|---|---|
| Codex | `$ryu-animation`, `$ryu-games-3d`, `$ryu-design-blender`, `$ryu-clone`; `/skills` opens the picker | No project-specific uppercase slash aliases | A Codex scheduled task is not proof of a local watchdog. Launch the bundled local process only when shell/background persistence and filesystem access are available. |
| Claude Code | Native lowercase skill IDs where skill discovery is configured | `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, `/RyuClone` custom command prompts | Command aliases load instructions; they do not create a scheduler. Hooks/settings are not installed or modified automatically. |
| Antigravity | `/<lowercase-skill-id>` from `.agents/skills/`; CLI may use `/skills reload` after updates | No uppercase project alias assumed | Availability of background shell/hook behavior depends on surface/version and user trust settings. Do not change Restricted Mode, trust, hooks, or settings automatically. |
| OpenCode | Lowercase native skill IDs from supported skill directories | Four uppercase custom command prompts | Prompt aliases/background subagents are not durable one-minute watchdogs. Use the local process only if terminal/process persistence is available. |

## Shared watcher launch

All four skills must use `<project-root>/.ryu/task-registry.sqlite3`, a single canonical watchdog implementation, and its SQLite lease. `/RyuAnimation` owns the only implementation at `.agents/skills/ryu-animation/scripts/ryu_task_watchdog.py`. `/RyuGames3D`, `/RyuDesignBlender`, and `/RyuClone` each call a thin delegate at their own `scripts/ryu_task_watchdog.py`, which invokes the sibling `ryu-animation` implementation directly. The project installer copies all four skill folders together; manual single-skill installation may not have the delegate target.

POSIX launch example (only after checking Python 3 and absolute paths):

```sh
mkdir -p "$PROJECT_ROOT/.ryu"
nohup python3 "$SKILL_DIR/scripts/ryu_task_watchdog.py" \
  --db "$PROJECT_ROOT/.ryu/task-registry.sqlite3" \
  watch --interval 60 --stale-after 180 \
  > "$PROJECT_ROOT/.ryu/watchdog.log" 2>&1 </dev/null &
```

PowerShell launch example (only when `py` and detached processes are available):

```powershell
New-Item -ItemType Directory -Force "$ProjectRoot\.ryu" | Out-Null
$watcher = Join-Path $SkillDir 'scripts\ryu_task_watchdog.py'
Start-Process -FilePath 'py' -WindowStyle Hidden `
  -ArgumentList @($watcher, '--db', "$ProjectRoot\.ryu\task-registry.sqlite3", 'watch', '--interval', '60', '--stale-after', '180') `
  -RedirectStandardOutput "$ProjectRoot\.ryu\watchdog.log" `
  -RedirectStandardError "$ProjectRoot\.ryu\watchdog-error.log"
```

After launch, call `status` with the same absolute database path. Confirm the PID is alive, the lease is fresh, and the initial scan succeeds before sending the active-watcher confirmation. If an existing watcher reports `already_running`, reuse it only after verifying its lease. Do not launch an additional watcher per skill.

## Host and permission boundaries

- A SKILL.md, slash-command prompt, or Agent Skill itself cannot guarantee a persistent timer. A scheduler must be provided by the host or a permitted local process.
- Do not edit user-level host settings, install hooks, alter MCP configuration, lower sandbox restrictions, or bypass approval/trust modes automatically. Ask permission before configuration changes.
- If local shell execution, Python, background persistence, process inspection, or writable project storage is absent, disclose that continuous 60-second monitoring is unavailable. Continue with status/checkpoint heartbeats at each available workflow boundary, and do not show the active-watcher message.
- Watcher telemetry is limited to task registry records. It does not silently read private logs from Blender, renderers, engines, or other applications.
