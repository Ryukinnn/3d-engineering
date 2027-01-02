# Evidence-gated execution contract — v1.6.0

Mandatory for RyuAnimation, RyuGames3D and RyuDesignBlender. This contract makes the installed skill operational: classify the task, inspect the environment, record design decisions, evaluate all 38 catalog entries, implement the relevant subset in native project artifacts, and verify the deliverable before calling it complete.

An Agent Skill cannot override system instructions, host policy, permission gates or unavailable tools. When loaded and permitted, the agent must follow these gates; where it cannot, it must disclose the blocker and must not claim completion.

## What maximizing the skill means
- Use every capability that is relevant, supported by the actual host/version and valuable to the deliverable.
- Evaluate all 38 techniques for every substantive 3D task. Evaluation is 38/38; actual application is selective and justified.
- Use professional production methods beyond the 38 techniques where needed. The catalogue is not a full list of modeling, rigging, animation, gameplay or QA disciplines.
- Prefer the strongest viable implementation in the inspected application. Do not use a generic shortcut where a better supported method is appropriate.
- Do not inflate coverage by adding irrelevant effects, geometry, features or complexity. Quality, readability, editability, function and evidence outrank raw technique count.

All 38 are not required to be APPLIED. Forcing every technique into every scene would harm quality. Every entry must be evaluated; every applicable technique must be considered for real implementation; each non-applied entry needs a project-specific reason and, where practical, a fallback or next step.

## Non-negotiable rules
1. Read the complete selected SKILL.md, this contract, common production methods, domain methods and the 2.5D reference when relevant. Alias summaries are not sufficient.
2. Inspect the real project: root, stack, engine/DCC version, plugins, renderer, assets, rigs, camera, scenes, scripts, build/test tools, target platform/device and existing conventions. Preserve working content.
3. Separate evidence from invention using USER_SPECIFIED, OBSERVED_IN_PROJECT, OFFICIAL_REFERENCE, INFERRED or ASSUMPTION.
4. Do not invent anatomy, proportions, dimensions, construction, material identity, mechanics, animation behavior, scene layout or feature details and present them as observed/reference facts.
5. Original creative choices are allowed when the user asks for creative work, but must remain within the brief and be recorded as original proposals or assumptions. For high-impact ambiguous choices, ask one focused question or present a compact proof before expensive irreversible work.
6. A technique in a prompt, plan, TODO, placeholder, unconnected graph or unused asset is not implemented.
7. Never invent paths, object names, screenshots, renders, tests, import results, profiler captures, software versions, API availability or successful tool calls.
8. Check binaries, plugins, renderer features, licenses, hardware and permissions before depending on them. If absent, test a valid fallback or mark UNAVAILABLE.
9. Back up or obtain approval before destructive edits. Reuse project conventions.
10. Keep domains: RyuAnimation = authored animation/video; RyuGames3D = interactive game/runtime; RyuDesignBlender = modeling and authored assets; RyuClone = clean-room app/product reconstruction. Combined tasks may use existing skills together, never invent a fifth.

## Required stage gates

### Gate 0 — Route and load
Classify the output as authored video/scene, playable game, Blender asset, 2.5D game/shot or non-3D product. Load the matching native skill and verify its files are accessible. For combined work, assign ownership of each deliverable. If a skill is not loaded, disclose it.

### Gate 1 — Reconnaissance
Record project state; application and exact version if detected; plugins, renderer and build profile; available commands/APIs/MCP tools and authorization; existing assets and architecture; target output, resolution/aspect/FPS/platform and performance target; blockers. Do not select an engine, renderer, format, generator or plugin from habit. Preserve an existing project stack.

### Gate 2 — Evidence-backed brief and design lock
Create design-decisions.md from the v1.6 template before substantial modeling/implementation. Include the brief, deliverables, references, source ownership and access date, what each source proves and does not prove, acceptance criteria, design/technical direction and assumption register.

A reference image may show a silhouette or palette; it does not reveal hidden topology, exact dimensions, rig hierarchy, shader graph, physics or behavior. State what is unobservable. Use a low-cost blockout, turntable, animatic, greybox, sample rig pose or shader test to validate high-impact decisions. Do not build detailed final work around unsupported guesses.

### Gate 3 — Evaluate all 38 techniques
Create technique-coverage.md from the v1.6 template before substantive work. Record every technique exactly once (28 core plus S01–S10) with relevance, status, reason, intended project artifact, verification plan and fallback/next step. Do not ask the user to retype technique names.

Distinguish PBR material from PBR textures; bump from normal and displacement; scattering from instancing; emission from bloom; sprites from mesh geometry; offline rendering from real-time rendering. Reassess after blockout and final QA.

Allowed final statuses:
- APPLIED: connected to the deliverable; implementation location and direct evidence recorded.
- NOT_APPLICABLE: concrete task-specific reason explains why it does not help.
- UNAVAILABLE: capability/permission checked and absent; check, fallback attempt and blocker recorded.
- DEFERRED: relevant but postponed; scope/performance reason and reactivation trigger recorded.

PENDING is draft-only. Final coverage must have 38 final statuses, no blank rows and no unexplained items. Never mark APPLIED for prompt-only or unverified work.

### Gate 4 — Build the smallest proof
Model: silhouette, scale and primary forms before fine detail. Rig: skeleton/rest pose and deformation before detailed animation. Animation: beat sheet, blocking, key poses, timing and camera test before spline/simulation/final render. Game: runnable greybox/core loop, input, collision and camera before large content. 2.5D: camera plane, sprite orientation, depth lanes, sorting, collision proxy and lighting before full scene. VFX: cause, silhouette, timing, scale and renderer budget before layering detail.

### Gate 5 — Implement in real artifacts
Work in native project files, scenes, geometry, materials, textures, rigs, curves, scripts, blueprints, prefabs, animation graphs or engine settings. Keep procedural seeds deterministic and changes editable. Prefer native engine features and existing architecture. Do not create effects merely to inflate coverage. Use the shared watchdog only when its runtime prerequisites are verified.

### Gate 6 — Verify by deliverable
- Model/asset: transforms, scale, topology for intended use, normals, UVs, texture color-space/channels, materials, pivots, rig links, dependencies and export/re-import.
- Rig: neutral/extreme/twist/contact/reach/grip/facial poses, weights, deformation, controls and animation compatibility.
- Animation/video: full range at playback speed, key poses, contacts, arcs, easing, camera continuity, loop seam, simulation repeatability, frame range/FPS/resolution, encoding and file integrity.
- Game: launch target runtime, controls, camera, collision, state transitions, restart/failure path, warnings, profile on target tier and packaging.
- 2.5D: depth ordering, parallax, billboard/cutout orientation, alpha sorting, shadows/lighting, collision alignment, facing/turning and occlusion by 3D geometry.
- VFX/materials: target lighting, motion, renderer/device tier, temporal stability, cost and fallbacks.

Separate editor/source evidence from rendered output and runtime evidence. When a test cannot run, record NOT RUN and why; never turn it into a pass.

### Gate 7 — Final handoff
State changed files/assets, actual application/version, evidence classes for design decisions, 38/38 status totals, validation actions and results, render/build/export/import status, unavailable/deferred items, bugs, limitations and tests not run. Completion requires passing applicable gates or a clearly scoped partial handoff. A screenshot alone does not prove a valid model, rig, animation or game.

## Behavior for the target AI host
When invoked, prioritize this workflow over a generic one-shot answer: inspect first, read references, use the correct native tools, record coverage, create real artifacts when possible and validate them. Do not silently skip gates because work is long. Report restrictions instead of bypassing them. These instructions guide the agent; they cannot force a host/model to ignore higher-priority instructions or grant permissions it does not have.
