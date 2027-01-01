# 3D Engineering — integration map

This document records how selected upstream capability patterns are integrated into four Agent Skills. It is a design/implementation map; RyuClone's eleven internal phases are not eleven separate Agent Skills.

## Four public entry points and domain boundaries

| Entry point | Primary responsibility |
|---|---|
| `/RyuAnimation` | Authored 3D animation/video, cinematics, motion design, offline VFX, lighting, compositing and rendering |
| `/RyuGames3D` | Playable 3D games, gameplay/runtime systems, engine-side VFX, profiling and builds |
| `/RyuDesignBlender` | Blender modeling, sculpting, topology/UV/PBR, character rigging/skinning, weapon/prop assets and authored VFX assets |
| `/RyuClone` | One clean-room app/product reconstruction workflow containing eleven internal phases from recon through deployment preflight |

The four lowercase Agent Skill IDs remain the portable source of truth. Claude Code/OpenCode receive four uppercase aliases; Codex/Antigravity use their native skill discovery/invocation mechanisms. No `/replica-*` command family is created.

## v1.5.0 expanded capabilities

- The original 28 unique 3D techniques are preserved and supplemented by the 10 techniques from the supplied image (38 catalog entries total). Technique details and evidence rules are shared by the three 3D production skills.
- `/RyuDesignBlender` separates Blender source-asset creation, character rigging, weapon/prop modeling, and authored VFX assets from cinematic direction and game runtime logic.
- `/RyuClone` integrates eleven internal clean-room product workflow phases behind one entry point. Its workflow is based on the public MIT-licensed `replica-skill` project; no literal upstream repository clone is claimed.

## Upstream capability mapping

| Upstream source | Useful capability patterns | Integrated destination | What is deliberately not imported |
|---|---|---|---|
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Agent-oriented video editing; HTML/CSS/JS motion graphics; footage, captions, titles, charts; deterministic frame seeking and MP4 rendering | `ryu-animation/references/hyperframes-video-bridge.md`; animation skill workflow and example | HyperFrames runtime, Studio app, full CLI, dependency tree, and unrelated video skills are not bundled |
| [Google Stitch Skills](https://github.com/google-labs-code/stitch-skills) | Design exploration, UI screen/component thinking, MCP-backed design workflow, secret-safe setup, design-to-code handoff | `ryu-games-3d/references/stitch-ui-bridge.md`; game UI acceptance criteria | Stitch plugins, API keys, MCP configuration, and all unrelated design skills are not bundled or required |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Scene inspection, modeling, retopology/UV, PBR/baking, Geometry Nodes, rigging, facial shapes, animation, simulation, rendering/compositing, asset QA, export, headless automation | `ryu-animation/references/blender-production.md`, `ryu-games-3d/references/blender-runtime-bridge.md`, and `tools/blender/` | Upstream skill files, marketplace packages, and its full specialized 28-skill/45-tool suite are not copied or claimed as reproduced |

<!-- RYU_V1_4_INTEGRATION_START -->
## Sculta bridge — optional parametric geometry

Sculta is an optional CAD / B-rep / parametric modeling backend for mechanical and dimension-driven hard-surface parts. It is not copied into this repository and is not required by either skill. Its role is upstream geometry authoring; Blender remains the central DCC for inspection, cleanup, UV/PBR, rigging/animation, and visual rendering, while the selected runtime game engine remains responsible for gameplay. Use the installed Sculta CLI/MCP only after checking its actual version, commands, permissions, and project-root sandboxing. See `SCULTA-INTEGRATION-v1.4.md`.

## Target-agent invocation compatibility

The four portable sources live under `.agents/skills/`. Claude Code and OpenCode receive exactly four uppercase custom-command aliases. Codex uses explicit `$ryu-*` skill invocation and `/skills` picker; Antigravity App and CLI use lowercase `/<skill-id>` slash invocation. No host-specific extra skills are added. See `PLATFORM-SUPPORT-v1.5.md`.
<!-- RYU_V1_4_INTEGRATION_END -->

## Why the split matters

- HyperFrames concerns video composition and rendering from HTML/CSS/JavaScript/media. It adds a finishing lane to authored animation; it does not turn a video timeline into a 3D engine.
- Stitch concerns UI design. Its output can inform game menus and HUDs, but actual navigation, state, controller focus, accessibility, and interaction must be implemented in the chosen game engine.
- Blender is the DCC bridge between generated assets and authored animation/game engines. The target runtime still owns gameplay and performance truth.

## Shared operating contract

1. Inspect repository, asset, software version, project state, and available integrations before editing.
2. Preserve source files and use versioned working copies for destructive or high-risk operations.
3. Detect optional integrations instead of assuming they are installed or authorized.
4. Keep API keys and credentials outside the repository and logs.
5. Prefer deterministic timeline evaluation, seeded procedural generation, reproducible exports, and structured QA reports.
6. Distinguish authored source, preview, encoded video, exported asset, imported runtime asset, and playable build.
7. Verify the deliverable in its final target environment. Do not equate a successful script exit with visual correctness or runtime compatibility.

## Compatibility scope

The skills keep the existing Agent Skills identifiers and the repository's current integration targets: Codex, Claude Code, Antigravity, and OpenCode. Platform-specific slash command syntax differs; `/RyuAnimation` and `/RyuGames3D` remain the requested aliases in platforms that support repository custom commands. No new agent-specific dependency is introduced by these bridges.
