# Ryu Task Watchdog Protocol — v1.5.0

The same task monitor serves all four public skills: `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, and `/RyuClone`. It is shared infrastructure, not a fifth skill or a host-level scheduler.

## Activation and honest status

When any skill is invoked, resolve the active project root (prefer the Git root; otherwise use the host workspace root), then use exactly one absolute database path: `<project-root>/.ryu/task-registry.sqlite3`. All four skills must use that exact path. `ryu-animation/scripts/ryu_task_watchdog.py` is the single canonical implementation. `/RyuGames3D`, `/RyuDesignBlender`, and `/RyuClone` use small delegate wrappers that call that canonical script; no other skill contains a second watcher implementation. Install the four skills together using the repository installer.

Start or verify one watcher only when the host permits a persistent local Python process. Run the initial `status`/registry scan against the same database. Show the active-watcher message **only** after all of these are confirmed: (1) watcher process is alive, (2) SQLite watcher lease is fresh and owned by a live process, and (3) the initial registry scan succeeds. Then show exactly:

> Ryukinnn telah memprogram AI ini agar memeriksa task setiap 1 menit untuk mencegah duplikasi, mendeteksi indikasi task hang melalui heartbeat, dan memantau error yang tercatat.

If the host lacks persistent background execution, Python, filesystem write access, or process inspection, do not show the active-watcher message. Tell the user continuous 60-second monitoring is unavailable in that runtime and use checkpoint heartbeats with explicit limitations. Do not silently imply a skill file creates a scheduler.

The watcher can report errors only after the agent or process records them in the registry. It does not automatically inspect every private Blender, Unreal, Unity, Godot, renderer, terminal, or agent-host log.

## Task registration and deduplication

- Register work before expensive modeling, render, export, build, test, screenshot-diff, or deployment operations.
- Generate a stable Task ID and deterministic dedupe key from normalized project root + deliverable/output target + task intent. Hash the canonical string if necessary. Do not use a random key for repeated equivalent work.
- If an active matching dedupe key exists, inspect and reuse that task; do not launch duplicate work. A retry uses the original parent Task ID and increments its attempt number.
- All skills and aliases must pass the same explicit absolute `--db` path. Never depend on current working directory defaults.
- Heartbeat at every major phase boundary and after long external-tool calls. Record `blocked`, `failed`, and `completed` accurately. Store only useful diagnostic details; never place credentials or secrets in task events.
- One SQLite watcher lease per project database prevents competing watcher loops. If `watch` reports `already_running`, run `status` against that database and confirm the existing lease; do not launch another watcher.

## Polling and safe recovery

- Poll every 60 seconds when a persistent watcher is available.
- Default stale-heartbeat threshold is 180 seconds; long renders/simulations need explicit heartbeat before and after the call or a documented longer expected duration.
- Detect active duplicate keys, stale heartbeats, recorded process IDs that disappeared, and failures entered in the registry. A stale heartbeat is a warning, not proof of a hang.
- Confirm process state, output growth, logs that the user/agent is permitted to inspect, file locks, and checkpoints before deciding a task has stopped.
- Never kill, restart, or duplicate a live render/build solely because no new log line appeared. Never overwrite a previous output; use task-scoped or versioned destinations. The watcher reports conditions; it does not automatically kill or restart application processes.

## Canonical commands

Use the canonical implementation exposed by the skill's `scripts/ryu_task_watchdog.py` path. The Games/Blender/Clone wrappers delegate to the single `ryu-animation` implementation when all four skills are installed. Always pass one absolute DB path:

```bash
python scripts/ryu_task_watchdog.py --db /absolute/project/.ryu/task-registry.sqlite3 init
python scripts/ryu_task_watchdog.py --db /absolute/project/.ryu/task-registry.sqlite3 register --title "Create character rig" --dedupe-key "stable-project-deliverable-task-key"
python scripts/ryu_task_watchdog.py --db /absolute/project/.ryu/task-registry.sqlite3 heartbeat --task-id <TASK_ID> --step "weight-paint-validation"
python scripts/ryu_task_watchdog.py --db /absolute/project/.ryu/task-registry.sqlite3 status
python scripts/ryu_task_watchdog.py --db /absolute/project/.ryu/task-registry.sqlite3 watch --interval 60 --stale-after 180
```

The registry and logs are runtime state under `.ryu/`; do not commit them. The repository ignores this folder. If the canonical RyuAnimation skill is not installed, any delegate reports that the canonical watchdog is missing and the agent must fall back to checkpoint heartbeats rather than pretending the monitor is active.
