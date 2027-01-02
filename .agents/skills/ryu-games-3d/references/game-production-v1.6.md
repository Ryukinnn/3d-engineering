# Game production workflow — v1.6.0

## Scope and playable proof
A game must run in the requested game engine. A cinematic render, static scene, browser mock-up or editor-only screenshot is not a playable result. For new work select an engine intentionally; for existing work preserve its stack.

## Production sequence
1. Brief: genre, player fantasy, core loop, camera, controls, target platform/input, abilities, fail/recovery and minimum playable slice.
2. Greybox: runnable level blockout, player/controller, movement, camera, collision, one interaction, feedback and reset/fail/recovery.
3. Architecture: separate input, player, camera, gameplay state, physics, interactions, animation, UI, audio and persistence using native engine patterns.
4. World: design scale, landmarks, sightlines, traversal, boundaries, spawn and encounter space. Never fill space with random scenery.
5. Character/animation: define state transitions, blend conditions, root-motion/in-place convention, IK/contact, hit reactions and animation events. Prevent visual pose from desynchronizing gameplay collision.
6. Interaction/AI: implement only features justified by the brief; define ranges, states, failure cases, navigation limits and tests.
7. Rendering/VFX: choose material/light/shadow/reflection/atmosphere/particles/post based on readability and target device; build fallback tiers.
8. UI/audio: each control needs a real state change; feedback for hits, pickups, blocked actions, failure, success and navigation.
9. QA/profile: run target runtime, play the critical path, test edge cases, record logs/warnings and profile target build. No unmeasured FPS claims.
10. Package: verify startup, input, assets, platform settings, build output, saves and dependencies.

## 2.5D games
Read 2.5d-production-v1.6.md. Choose fixed-plane sprite, billboard, flipbook, cutout rig, hybrid character or full 3D subject. Define camera plane, axes, movement depth, occlusion, sorting, collision proxies, animation facing and light response before world expansion.

## Runtime performance
Establish frame-time and memory budgets for target hardware. Profile actual target runtime, not editor alone. Inspect draw calls, shader variants, overdraw, translucent particles, shadows, post-process, mesh/texture memory, physics and streaming. Use LOD/culling/instancing/compression/scalable VFX only when supported and measured. Bound event lifecycles and verify fallback tiers.

## Playability gate
Before calling it playable, confirm launch, primary control path, collision/world bounds, game-state changes, recovery/restart, readable critical feedback and testing in the intended runtime. Explicitly mark untested platform/device combinations.
