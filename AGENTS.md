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

When a user requests 3D animation, a 3D/2.5D game, or a Blender asset, select the matching skill and read its complete SKILL.md plus the v1.6 references before implementation; for authored impact animation, also load the v1.7 impact reference and templates.

- RyuAnimation: authored cinematic/video, character/object animation and render pipeline.
- RyuGames3D: interactive game runtime, including 2.5D worlds with 2D sprite/cutout/flipbook characters.
- RyuDesignBlender: modeling, sculpting, UV/PBR, rigging/skinning, props, weapons and authored VFX assets.
- RyuClone remains clean-room app/product reconstruction; do not force the 38 techniques into it.

For every substantive 3D task, inspect the project and tools, create the v1.6 design decision log, evaluate all 38 techniques exactly once in the task-level coverage file, implement relevant techniques in real artifacts, and verify according to the deliverable. Never mark a technique applied from a plan or prompt alone. Never invent reference facts, dimensions, anatomy, mechanics, test results or outputs. Use stage gates and disclose host restrictions or unavailable tools. These instructions do not override higher-priority instructions, grant permissions or guarantee perfect compliance.


## Deep reasoning, internet research and real-life 3D defaults (v1.6.0)

For every new 3D project or substantial new feature handled by RyuAnimation, RyuGames3D or RyuDesignBlender:
- Read the v1.6 reasoning/research and real-world visual-standard references shipped with the selected skill.
- When authorized browser/search is available, research both real-world visual/behavior references and official technical documentation matching the detected application/engine version. Keep task-local research-log.md with source URLs, publisher, publication/update/access dates, supported claims, limitations, cross-checks and asset-use rights.
- Open source pages. Search snippets, thumbnails and reposts are discovery leads only. Never invent citations, dates, dimensions, technical features or reference details.
- Default new 3D visual direction to grounded natural real-life / photorealistic presentation unless the user requests another style. Do not equate realism with random noise, greebles or scratches.
- Decompose, inspect, research, compare viable approaches, check failure modes, prototype, revise and run adversarial QA. Give concise evidence-backed decision summaries, not private scratch work or claims of literally unlimited reasoning.
- If internet access is unavailable/prohibited, log the restriction, use supplied/local evidence, label assumptions and do not pretend research occurred.

## Impact animation production (v1.7.0)

For every animation request routed to RyuAnimation, read references/impact-animation-v1.7.md and evaluate all 16 impact techniques. If the requested animation contains a hit, strike, collision, fall, landing, blast, knockback, break, collapse or other forceful contact, build the full coordinated 16-layer impact stack by default and create the v1.7 impact brief/coverage files alongside the general v1.6 design and 38-technique coverage records. Each technique must connect to an actual scene object, rig, timeline track, simulation, particle system, material or camera layer and have inspectable evidence. Do not count a prompt mention or one generic explosion as multiple implementations. Use deterministic authored/procedural fallbacks when native solvers are unavailable, and disclose what was not actually simulated or rendered. For genuinely non-impact animation, evaluate all 16 and document why they are not activated rather than adding unrelated destruction. Explicit user constraints remain authoritative.

RyuGames3D remains responsible for interactive runtime game effects; RyuDesignBlender may create the supporting breakable surfaces, fragments, collision proxies and rigs; RyuAnimation owns authored impact/cinematic timing and rendered shots. RyuClone remains outside this system.

These rules apply to 3D production. RyuClone remains grounded in current, verified product behaviour but does not need photorealistic UI.
