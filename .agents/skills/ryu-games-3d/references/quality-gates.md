# RyuGames3D — quality gates

Mark **PASS**, **FAIL**, or **NOT RUN** with evidence. Do not infer playability from source code alone.

## Playability

- [ ] Project launches in the declared engine/version or browser.
- [ ] Player input works and is documented; diagonal movement/sensitivity/dead zones behave as intended.
- [ ] Core loop can be completed from start to success/failure and restart.
- [ ] Interaction feedback is clear and triggered by gameplay events.
- [ ] Pause/resume, focus loss, reset, respawn, and scene transitions behave as intended.
- [ ] State changes cannot leave the player stuck or controls disabled accidentally.

## Player, camera, world

- [ ] Movement is frame-rate-safe and collision/physics ownership is consistent.
- [ ] Camera orbit/follow is stable, respects collision and limits, and does not tunnel through walls.
- [ ] Camera shake/recoil is bounded, resettable, and user-adjustable where appropriate.
- [ ] Animation blends correctly with movement and does not fight root motion or physics.
- [ ] Procedural generation is seeded/reproducible and does not break navigation or progression.
- [ ] Spawn/despawn, pooling, and scene cleanup do not leak stale objects, trails, or particles.

## Rendering and accessibility

- [ ] PBR material and PBR texture maps use correct channels, color space, normal convention, and import settings.
- [ ] Reflection strategy handles off-screen limitations and stays within budget.
- [ ] Volumetric effects, clouds, particles, and shadows have appropriate quality tiers/fallbacks.
- [ ] Transparent sprites/trails/particles sort correctly and do not create excessive overdraw.
- [ ] Bloom, blur, and grading preserve target/character/HUD readability.
- [ ] Flashing lights, camera shake, and motion blur can be reduced or disabled when the design/platform requires accessibility options.

## Performance and build

- [ ] Profiled representative gameplay, including a peak VFX/combat or world-density case.
- [ ] Frame time, memory, draw calls, particle counts, shadow/reflection cost, and loading are within declared target or documented as failing.
- [ ] Target build/import/compile was actually run when requested and available.
- [ ] No unresolved compiler errors, missing resources, broken references, or major runtime errors.
- [ ] Input, collision, pause, restart, respawn, and save/load paths tested as applicable.

## Handoff

- [ ] Main scene/project entry point and run instructions listed.
- [ ] Controls and core loop documented.
- [ ] Engine/version, target platform, quality tier, and build command documented.
- [ ] Tests/profile evidence, unrun checks, known issues, and asset provenance stated.
