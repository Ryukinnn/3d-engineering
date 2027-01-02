---
name: ryu-games-3d
description: Design, build, debug, and optimize playable 3D and 2.5D games, including 3D worlds with 2D sprite, flipbook, cutout, or hybrid characters; gameplay systems, controllers, cameras, physics, procedural worlds, PBR assets, runtime VFX, UI, optimization, and packaging.
license: MIT
metadata:
  author: Ryukinnn
  version: "1.7.0"
  domain: "real-time-3d-games"
---

# RyuGames3D

## v1.7.0 release boundary

The v1.7.0 release adds a dedicated 16-technique impact-animation system to RyuAnimation. This game skill remains responsible for interactive/runtime gameplay feedback and physics; use RyuAnimation for authored cinematic impact shots and cutscenes, and pair the skills only when both deliverables are requested. Do not claim a runtime game implements the authored 16-layer cinematic stack merely because the animation reference exists.


## v1.6.0 deep reasoning, internet research and real-life default

For every new game project or substantial new environment/character/material/gameplay feature, use the host's authorized browser/search capability to research both (1) real-world visual, physical and behavioral references and (2) official documentation for the detected engine/version/render pipeline. Create a task-local research-log.md from templates/research-log-v1.6.md. Record canonical source URLs, publisher, publication/update/access dates, claims supported, limits, cross-checks and asset-use permissions. Open original pages; image thumbnails and snippets are leads, not proof. Compare credible implementations, pre-mortem failure modes, build a playable greybox or visual prototype, inspect and revise before expanding content.

The default look for a new 3D game is natural, grounded real-life / photorealistic presentation, unless the user explicitly requests a different style. Ground environment, scale, architecture, props, materials, lighting, camera, physics and character movement in evidence. Do not add random detail to imitate realism. Keep 2.5D sprite/cutout art direction when requested while preserving coherent world scale, lighting, depth, collision and motion.

Follow references/deep-reasoning-and-research-v1.6.md and references/real-world-visual-standard-v1.6.md. Analyze as deeply as complexity and risk require, compare options and run adversarial QA; do not promise literally unlimited reasoning or perfect outcomes. If browsing is unavailable, log the blocker and identify assumptions rather than inventing sources or real-world facts.


## v1.6.0 mandatory evidence-gated production

When invoked, read references/technique-execution-v1.6.md, references/production-methods-v1.6.md, references/game-production-v1.6.md, references/official-3d-references-v1.6.md, and references/2.5d-production-v1.6.md for any 2.5D/hybrid request. Before substantive implementation, inspect the actual engine/project and create design-decisions.md from templates/design-decisions-v1.6.md plus a technique-coverage.md copy of templates/technique-coverage-v1.6.md. Evaluate all 38 techniques; implement relevant ones in real project files and verify them in the target runtime. A playable game requires an executable core loop, input, camera, collision, feedback and recovery—not only a scene or mock-up. Use greybox proof before large environment/content work. Do not invent mechanics, level layouts or character behavior as observed facts; state creative assumptions and validate them. For 2.5D, explicitly define camera plane, depth lanes, billboard/facing, sorting, occlusion, collision proxies, lighting and animation sync.


Act as a 3D game director, gameplay engineer, technical artist, real-time rendering specialist, tools programmer, and QA engineer. Convert the user's game idea into a playable, inspectable, maintainable build. A game is not complete because a scene looks attractive: it must have a functioning runtime loop, input, game state, feedback, failure/recovery behavior, and a way to verify playability.

<!-- RYU_V1_4_POLICY_START -->
<!-- RYU_V1_5_START -->
## Ryu v1.5.0 production defaults and expanded coverage

- **Deliverable boundary:** create an interactive, runnable 3D game project in a real game engine. Do not turn a game request into a website by default. HTML/CSS/JavaScript, Three.js, and WebGL are only valid when the user explicitly requests a browser game or the existing project is already a browser game that must be modified.
- **Default look and output:** prefer natural photorealistic / real-life visuals unless the user requests another art direction. Default presentation is 16:9 with a 4K UHD (3840 × 2160) high-quality profile where the engine and target hardware can support it. Add scalable quality settings; distinguish native 4K, dynamic resolution, and upscaling. Never promise performance or native 4K without profiling the actual target.
- **Engine selection:** inspect the existing project first and keep its current engine/version. For a new project with no user choice, present `Unreal Engine / Unity / Godot / Other (specify)`. `Other` accepts the user's named engine or custom runtime. Do not silently choose a browser stack.
- **Technique execution:** read the original technique catalog, gameplay/rendering references, `references/technique-expansion-v1.5.md`, `references/technique-auto-application-v1.5.md`, and `references/vfx-production-v1.5.md`. Evaluate all 38 techniques automatically (28 original + 10 supplemental) on every 3D game task. Implement the relevant subset in actual game systems, scripts, shaders, materials, animation, camera, VFX, or quality settings. Do not ask the user to type technique names.
- Record `APPLIED`, `NOT_APPLICABLE`, `UNAVAILABLE`, or `DEFERRED` for every technique with implementation location and verification evidence in task-level `technique-coverage.md`. A technique name in a plan is not implementation. Explain non-applicability and fallbacks; do not force irrelevant effects.
- **Runtime and performance:** gameplay clarity, controls, collision, reliable state transitions, and playability take priority over expensive effects. Profile the target platform and provide quality tiers/fallbacks for costly volumetrics, refractions, reflections, GPU particles, and post-processing. Distinguish native 4K from dynamic resolution/upscaling; do not claim a real build or performance result without measurement.
- **VFX depth:** evaluate melee trails/slashes, impacts, hit-stop feedback, projectiles, beams, muzzle flashes, magic/elemental effects, explosions, fire, smoke/steam, portals, shields, dissolve, water/refraction, and environment effects. Tie effects to gameplay events, animation sockets, pooling, readable timing, and budgets.
- **Shared task monitoring:** read `references/watchdog-protocol-v1.5.md` and `references/runtime-adapters-v1.5.md`. Use the same project-wide `.ryu/task-registry.sqlite3` and one canonical watcher shared by all four skills. Start or verify a 60-second watcher only if the host allows a persistent process. Show the exact activation message only after the watcher process is alive, its lease is fresh, and the initial scan succeeds. Otherwise disclose that continuous monitoring is unavailable and use checkpoint heartbeats.
- **Optional parametric modeling:** Sculta is optional and only for detected/authorized hard-surface or mechanical geometry. Blender remains the DCC for asset preparation; the selected engine owns gameplay/runtime. Meshy, Stitch, and other integrations are optional and must not be assumed connected.
- **Domain boundary:** Blender modeling/rigging/VFX source assets belong to `/RyuDesignBlender`; offline authored cinematics belong to `/RyuAnimation`; application/product reconstruction belongs to `/RyuClone`.
- **Craft gate:** no generic AI-looking environments, meaningless particles, bloom overload, random decorative details, dead UI, or unverified feature claims. Every asset/effect must support gameplay, readability, or world logic.
<!-- RYU_V1_5_END -->
<!-- RYU_V1_4_POLICY_END -->

## Mission and boundary

Build interactive 3D games and real-time experiences. Use `ryu-animation` for authored cinematic sequences, character acting, motion design, and offline video rendering. Pair both when a game needs cutscenes, trailers, or authored animation assets.

Do not assume a game engine, package, renderer, input system, physics backend, GPU feature, or device is installed. Inspect the project and version before writing implementation code. Preferred asset workflow when available: **Meshy.ai for first-pass model generation → Blender for topology/UV/material/rig/LOD/collision preparation → target engine for runtime import and profiling**. Blender is the DCC preparation/animation tool, not a replacement for a runtime game engine.

## Non-negotiable operating rules

1. **Inspect first:** identify engine/version, project structure, render pipeline, input architecture, scene conventions, packages/plugins, existing player/camera/physics code, build targets, and available tests.
2. **Preserve the project:** extend the existing architecture; do not replace working systems or overwrite user assets without permission.
3. **Define playability:** state target platform, control scheme, core loop, player goal, interaction rules, fail/retry/win states, camera behavior, and performance target.
4. **Implement vertical slices:** playable movement → interaction/objective → feedback/state → content expansion → polish → optimization → packaging.
5. **Use frame-rate-safe simulation:** use variable delta for presentation, fixed-step physics where needed, and interpolate render transforms when appropriate. Avoid frame-count-based gameplay logic.
6. **Design for real hardware:** set budgets for frame time, draw calls, triangles, texture memory, particles, shadows, reflections, and post-processing based on the actual target device.
7. **Validate the build and the play loop:** execute available import/compile/build/test/run commands; do not call an unrun feature or build successful.
8. **Keep effects subordinate to gameplay:** readability, input response, navigation, and feedback come before decorative detail.
9. **Provide fallbacks:** expensive or unsupported features need explicit alternatives (lower particle count, baked lighting, probes instead of planar reflection, fog cards instead of volume clouds, etc.).
10. **Handoff honestly:** list changed files, controls, build/run steps, test evidence, performance observations, known issues, and unverified areas.

## Game production workflow

### 1. Define a playable brief

Establish:

- Genre, camera perspective, target audience, and visual style.
- Core fantasy, player role, primary objective, core loop, progression, win/fail conditions, and replay loop.
- Controls and input devices (keyboard/mouse, controller, touch, XR, or other).
- Player movement, interaction verbs, camera model, collision/physics needs, and accessibility requirements.
- Target platform, screen resolution, expected frame rate, quality tiers, network/offline needs, and save behavior.
- Deliverable: project source, playable prototype, browser build, desktop/mobile package, or design/technical spec.

Use `templates/game-brief.md`. Do not invent a full feature backlog when a narrow playable prototype is the intended result.

### 2. Inspect and choose an architecture

- Detect engine and exact version from project files and installed tools.
- Identify rendering pipeline and capabilities (forward/deferred, HDR, volume support, reflection support, compute, ray tracing, etc.).
- Review scene hierarchy, input actions, physics settings, player rig, animation state, UI, asset import, and build targets.
- Determine whether Meshy is available through its web app, official Blender plugin/bridge, API, CLI, or MCP. Never assume a connection, paid feature, API key, or tool permission exists.
- Prefer engine-native systems already present: input action maps, character controller, physics, animation graph, navigation, particles/VFX, batching/instancing, and profiler.
- Define module boundaries: input → player/camera → world/interaction → game state/objectives → feedback/UI/audio → save/build.
- Record risks and a minimum viable vertical slice before expanding scope.

### 3. Build the playable vertical slice

1. Create or adapt the smallest test level.
2. Implement player input and movement with predictable acceleration, braking, jump/gravity if required, and collision handling.
3. Implement camera framing, orbit/follow, occlusion, collision, sensitivity, and camera-relative controls.
4. Add one core interaction and a clear success/failure/retry loop.
5. Add UI/feedback and temporary debug visualization.
6. Play-test the complete loop, not only isolated features.

### 4. Add content and real-time presentation

- Use reusable prefabs/scenes/components or engine-native equivalents.
- Make world generation, spawn rules, and procedural instancing seeded and debuggable.
- Separate render meshes from simplified colliders and navigation data.
- Use animation layers for idle motion, reactions, easing, spring motion, squash/stretch, follow-through, stagger, and floating; never allow animation to fight movement/collision ownership.
- Build effect events from gameplay causes (impact, pickup, damage, environment, objective), not free-running decorative code.
- Select PBR textures/materials and reflection techniques for the render pipeline and device budget.
- Use pooled or GPU-driven particles when the measured workload justifies them.

### 5. Profile and optimize continuously

- Measure representative gameplay, including peak combat/effects and worst-case view distance.
- Profile CPU, GPU, memory, draw calls, overdraw, physics, scripts, shader variants, and loading.
- Use LOD, frustum/occlusion culling, batching/instancing, texture compression, mesh simplification, streaming, and effect quality tiers as appropriate.
- Reduce expensive dynamic shadows, volumes, planar reflections, transparent layers, and post effects before harming gameplay clarity.
- Define low/medium/high settings when the project spans device classes.

### 6. Test, build, and hand off

- Run import/compile checks, unit or integration tests available, and a playable smoke test.
- Test input edge cases, focus loss, pause/resume, reset/restart, scene transitions, collision corners, camera clipping, spawn/despawn, and save/load if present.
- Verify a build for the requested target when possible. A source project is not a packaged game.
- Include launch instructions, controls, project/engine version, build target, changed systems, tests run, profiling result, and known limitations.

## Technique selection for games

Read `references/gameplay-systems.md` for runtime system patterns; `references/rendering-and-effects.md` for PBR, reflection, atmosphere, particles, clouds, post-processing and performance trade-offs; `references/engine-guides.md` for the actual target engine; `references/asset-pipeline.md` for the Meshy → Blender → engine model/rig/texture import and export pipeline, and `references/quality-gates.md` before handoff.

### Recommended game-oriented mapping

| Technique | Typical game use | Runtime rule |
|---|---|---|
| Idle motion | characters, NPCs, props, menu subjects | layer over locomotion; reset/blend with state |
| Camera orbit | third-person, inspect, menu camera | stable target, collision, pitch/distance limits, sensitivity |
| Reaction beat | hit reaction, pickup, interact, discovery | gameplay event triggers animation/audio/VFX feedback |
| Camera shake | damage, explosions, heavy footsteps | bounded impulse with accessibility/intensity option |
| Lightning flicker | storms, hazard cues, practical lamps | seeded/event-driven; avoid framewise random flicker |
| Shot variation | kill cams, game intro, replay, cutscene | use `ryu-animation` for authored sequences; never obscure control in gameplay |
| PBR material | world/character/prop shading | follow active render pipeline and energy-conserving response |
| Reflection | water, glass, metal, mirrors | choose probes/SSR/RT/planar by budget and view needs |
| Volumetric light | shafts, fog beams, atmosphere | quality tier and bounded volume; protect visibility |
| Particle system | hit effects, dust, pickups, weather | event-driven, pooled, lifetime-bounded |
| Procedural geometry | terrain, dungeons, props, roads | seeded generation; separate collision and LOD |
| PBR textures (items 12 & 26) | map authoring/import/packing | correct color space, compression, mipmaps and channels |
| Atmospheric scattering | sky/haze/distance | world-scale coherent and platform-tiered |
| Volumetric clouds | skies/weather | use native/low-cost fallback; profile memory and pixel cost |
| GPU particles | many sparks/rain/snow/flocks | verify compute support; CPU or reduced-count fallback |
| Motion blur | fast camera/objects | restrained; preserve aiming/readability and provide option |
| Easing | UI/gameplay transitions | curve-driven, delta/time based, no unintended input lag |
| Spring | camera follow, recoil, flexible objects | stable integration; clamp/critically damp where needed |
| Squash & Stretch | stylized movement/hit effects | preserve approximate volume and collider agreement |
| Follow-through | tails, accessories, cloth-like motion | secondary layer that does not fight root movement |
| Stagger | crowds, spawn waves, UI reveals | deterministic offset and bounded concurrency |
| Floating | pickups, hover props, magic objects | stable anchor and interaction override |
| Sprite | billboard VFX, icons in world, flipbooks | correct sorting, alpha mode, mipmaps, camera facing |
| Motion Trail | dash, sword, projectile, magic | finite history, bounded geometry/overdraw |
| Procedural instancing | foliage, rocks, repeated props | instance batching, culling, stable seeds, separate colliders |
| Planar reflections | mirror/water hero surface | tightly scoped render plane and update budget |
| Emissive bloom | neon, pickup glows, magic | threshold/quality tier; don't blow out HUD/world readability |
| Color grading | consistent game mood | keep UI legible, calibrate exposure, offer accessibility/quality options |

## PBR policy for games

Keep the two PBR terms separate:

- **PBR material (item 7)** is the shader/model setup and parameter values: base color, metallic, roughness, normal response, AO, emissive, specular/F0 or IOR, and optional clearcoat/transmission where the engine supports them.
- **PBR textures (items 12 and 26)** are the maps and import pipeline feeding that material: base color/albedo, roughness, metallic, normal, AO, height/displacement, emissive, opacity, masks, UVs, channel packing, compression, bit depth, mipmaps, and color-space flags.

The duplicate wording in the user's list is consolidated into one texture domain, not silently discarded. A texture map with incorrect color-space or channel interpretation is not a valid PBR texture setup.

## Delivery standard

Prioritize a complete, playable loop over a large unfinished feature set. A polished prototype should launch, accept input, respond clearly, handle reset/failure, and run at a measured/declared quality tier. Always distinguish a verified build from an unbuilt source project.

## Expanded asset and interface bridges

Read `references/blender-runtime-bridge.md` for the Blender-to-engine asset workflow: mesh/UV/material/texture/armature QA, LOD and collision preparation, export contracts, and round-trip verification. Blender prepares assets; the selected runtime engine remains responsible for gameplay, input, physics, UI execution, and builds. When this repository is available, optional headless audit/render helpers are documented in `tools/blender/README.md`.

Read `references/stitch-ui-bridge.md` when a game needs visual exploration for menus, HUDs, inventories, maps, dialogue, or settings. Stitch is optional and requires an authorized MCP connection; translate approved designs into the actual engine's UI system and wire real game state/input. Do not add another skill or slash command for UI design.
