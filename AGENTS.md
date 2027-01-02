# Repository guidance for AI agents

## Installing the published skills

When a user asks to install 3D Engineering from GitHub, use the remote installation path in `docs/INSTALL-FROM-GITHUB.md`.

- Do not ask the user to clone/download this repository or supply a local checkout path as the default installation step.
- Do not require a local-folder check before attempting a supported remote installation.
- Prefer GitHub CLI `gh skill install` v2.91.0+ with `--all --allow-hidden-dirs` and the correct `--agent` ID for the current host.
- When running inside Codex and GitHub CLI is unavailable, try Codex's built-in `$skill-installer` for the four IDs from `Ryukinnn/3d-engineering`; do not ask for a local checkout path.
- Use `--scope user` for a global install or `--scope project` only when the user asks for a workspace-scoped install.
- The repository has exactly four public skill IDs: `ryu-animation`, `ryu-games-3d`, `ryu-design-blender`, and `ryu-clone`.
- If two older skills already exist, do not report success after installing only those two. Install/verify all four IDs.
- Do not pass `--force` automatically. Existing user-edited skills must be reviewed before overwrite. Use force only after the user approves replacing those files.
- If terminal/network execution is denied, try the host's documented native skill installation facility where available, then ask for approval of the exact documented remote install command where an approval flow exists. Never bypass sandbox policy, switch to an unrequested full clone, ask the user to inspect local folders, or pretend installation succeeded.
- If the host still blocks execution, explain the host restriction and point to that host's supported native skills/plugin UI. Do not shift the burden to the user by telling them to find a local folder.
- OpenCode's native skill invocation is `@skill-id`; don't describe it as a lowercase slash command. Claude Code and Antigravity use slash invocation, while Codex uses `$skill-id`.

## Running skills

Read the selected skill's `SKILL.md` and only the relevant references for the requested task. Preserve its domain boundary and report what was actually implemented and verified. A skill being present in the repository is not evidence that it has been installed into another host.


## Executing 3D Engineering skills

When a user requests 3D animation, a 3D/2.5D game, or a Blender asset, select the matching skill and read its complete SKILL.md plus v1.6.0 references before implementation.

- RyuAnimation: authored cinematic/video, character/object animation and render pipeline.
- RyuGames3D: interactive game runtime, including 2.5D worlds with 2D sprite/cutout/flipbook characters.
- RyuDesignBlender: modeling, sculpting, UV/PBR, rigging/skinning, props, weapons and authored VFX assets.
- RyuClone remains clean-room app/product reconstruction; do not force the 38 techniques into it.

For every substantive 3D task, inspect the project and tools, create the v1.6 design decision log, evaluate all 38 techniques exactly once in the task-level coverage file, implement relevant techniques in real artifacts, and verify according to the deliverable. Never mark a technique applied from a plan or prompt alone. Never invent reference facts, dimensions, anatomy, mechanics, test results or outputs. Use stage gates and disclose host restrictions or unavailable tools. These instructions do not override higher-priority instructions, grant permissions or guarantee perfect compliance.
