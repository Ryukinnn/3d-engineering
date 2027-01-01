# RyuGames3D — 28-technique implementation catalogue (v1.4.0)

The source list contains 29 numbered entries but 28 unique techniques because PBR Textures appears twice (original items 12 and 26). This catalogue is shipped inside the game skill so an installed skill does not depend on the repository-root `docs/` folder.

For each task, inspect the actual engine, renderer, target platform, and requested gameplay/cinematic scope. Apply the techniques that improve the playable result. Do not add expensive effects merely to increase a technique count.

| Technique | Runtime/game implementation | Verify / fallback |
|---|---|---|
| Idle motion | Layered idle animation for characters/NPCs/props/menu subjects; blend with locomotion and state. | Check root/foot stability; omit when no animated subject exists. |
| Camera orbit | Target-yaw-pitch-distance controller with delta-time damping, pitch/radius limits, collision/occlusion. | Test moving target, walls, poles, multiple frame rates; use engine-native camera rig. |
| Reaction beat | Event-driven hit/pickup/discovery reaction with setup, peak, hold, recovery. | Trigger in play mode; fallback to concise animation/audio/UI feedback. |
| Camera shake | Bounded impulse from damage/impact/explosion with decay and accessibility intensity control. | Verify return to baseline; offer reduced/off option. |
| Lightning flicker | Seeded/event-driven storm or lamp flashes; coordinate light and shadow response. | Confirm deterministic timing; use baked/low-frequency light cues on constrained devices. |
| Shot variation | Reserved for intro, cutscene, replay, kill-cam, or menu presentation; authored cinematics may use `/RyuAnimation`. | Keep player control readable; mark not applicable to ordinary gameplay when appropriate. |
| PBR material | Configure engine shader/material response: base color, metallic, roughness, normal, AO, emissive, supported IOR/F0. | Inspect under neutral and gameplay lighting; use pipeline-native materials. |
| Reflection | Use probes, SSR, ray tracing, or selected planar reflection according to surface and budget. | Test off-screen content and shimmer; fallback to probes/cubemaps. |
| Volumetric light | Bounded fog/light shafts for scene depth or mood. | Profile GPU cost and visibility; fallback to depth fog/cards. |
| Particle system | Event-driven impacts, pickups, dust, weather, smoke; finite lifetime and pooling. | Trigger event and inspect cleanup/overdraw; fallback to reduced sprites. |
| Procedural geometry | Seeded, parameterized terrain/props/roads/dungeons; separate render mesh, LOD, and collision. | Rebuild same seed and inspect topology/UVs; fallback to authored meshes. |
| PBR textures | Create/import/pack base color, roughness, metallic, normal, AO, height, emissive, masks; set color space, UVs, compression, mipmaps. | Inspect channels and runtime import; use lower-resolution or baked maps if needed. |
| Atmospheric scattering | Sky/haze/distance attenuation coherent with world scale and sun direction. | Check horizon/depth and platform cost; fallback to engine fog/sky model. |
| Volumetric clouds | Native volumetric cloud system or layered 2.5D cloud fields with stable world-space motion. | Profile memory/pixel cost; fallback to sky textures/cards. |
| GPU particles | Compute/GPU particles for large workloads only when supported and beneficial. | Benchmark peak load; fallback to CPU particles or fewer instances. |
| Motion blur | Restrained camera/object blur for high-speed movement or optional cinematic mode. | Keep aiming and UI readable; provide toggle/quality setting. |
| Easing | Curve-based UI, camera, interaction, and gameplay transitions. | Check responsiveness and no input lag; use engine tween/curve system. |
| Spring | Damped spring for camera follow, recoil, flexible props, or responsive UI. | Test stable timestep/overshoot; use critically damped interpolation if unstable. |
| Squash & Stretch | Stylized animation/hit feedback only where art direction supports it; keep collider separate. | Check volume/readability/collision; mark not applicable for rigid photorealistic objects. |
| Follow-through | Secondary motion on hair, tails, accessories, cloth-like elements. | Check it does not fight root movement or clipping; reduce/disable if needed. |
| Stagger | Deterministic offsets for spawn waves, crowd reactions, or UI reveals. | Verify repeatable timing and bounded concurrency; use simple sequential delays. |
| Floating | Stable idle bob for pickups/hovering objects with interaction override. | Verify no anchor drift and interaction still snaps correctly. |
| Sprite | Billboard, flipbook, or sprite-based UI/world VFX with correct alpha/sorting. | Test camera angle and mip/sorting; fallback to simple meshes. |
| Motion trail | Finite history ribbon/trail for dash, sword, projectile, or magic effects. | Check lifetime, width, and overdraw; disable when it harms readability. |
| Procedural instancing | Repeated foliage/rocks/props through engine instancing, batching, stable seeds, and culling. | Profile draw calls and culling; fallback to grouped meshes/LOD. |
| Planar reflections | Dedicated reflection plane for a small number of hero mirrors/water surfaces. | Measure extra render pass; fallback to probes/SSR. |
| Emissive bloom | HDR emissive materials with controlled bloom threshold for neon/objectives/magic. | Protect HUD contrast and highlight detail; fallback to emissive without bloom. |
| Color grading | Consistent gameplay mood and exposure, preserving UI/readability and accessibility. | Compare representative gameplay scenes; provide a neutral/low-intensity option. |

## Domain boundary

- Gameplay clarity, input response, navigation, collision, and feedback outrank decorative effects.
- Effects must be caused by gameplay events or deliberate world systems, not uncontrolled free-running scripts.
- Cinematic camera/shot techniques belong in cutscenes/replays when they would interfere with player control.
- Mark a technique `NOT_APPLICABLE` only with a task-specific reason. If the selected engine lacks a capability, test a practical fallback before marking it `UNAVAILABLE`.
- Every `APPLIED` technique must point to a real scene/script/material/setting and a verification result in the task's `technique-coverage.md`.
