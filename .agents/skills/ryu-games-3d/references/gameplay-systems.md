# RyuGames3D — gameplay systems

## Player and input architecture

- Prefer the engine's action/input mapping system over raw key polling scattered across scripts.
- Separate input intent (move, aim, interact, jump) from movement implementation.
- For character movement, distinguish desired velocity, acceleration, braking, gravity, jump impulse, external forces, and collision resolution.
- Make the controller state explicit: grounded, airborne, climbing, stunned, interacting, dead, etc. Define transitions and interrupt rules.
- Use camera-relative movement only when it matches the design; normalize diagonal input and test changing camera orientation.
- Handle device disconnect/focus loss, remapping, dead zones, sensitivity, and pause input.

## Camera orbit and follow

A reusable third-person orbit camera typically stores a target anchor, yaw, pitch, desired distance, actual damped distance, and obstruction state. Apply input to yaw/pitch, clamp pitch and distance, solve collision/occlusion, then smooth the camera position. Do not let collision smoothing tunnel through walls. Reset or blend camera state on teleport, scene transition, or respawn.

Separate camera responsibilities:

1. Player-facing aim/rotation.
2. Camera orbit/follow solution.
3. Occlusion and collision correction.
4. Camera shake/recoil impulse.
5. Cinematic override.

A cutscene override should restore player camera/control state predictably. Camera shake is a bounded additive layer, not a mutation of yaw/pitch state.

## Animation and state coordination

- Use animation graphs/state machines for locomotion and actions; use additive layers for aim, hit reactions, breathing, and secondary motion where possible.
- Define ownership: gameplay root motion vs animation root motion vs physics. Never let multiple systems write the same transform without explicit composition.
- Idle motion should blend out during locomotion and blend back after a settling window.
- Reaction beat should be triggered by a gameplay event with an explicit severity/type parameter.
- Squash/stretch should agree with the collider and physics proxy; visual scale should not unexpectedly change gameplay collision.
- Spring/follow-through systems need stable integration and clear reset behavior on despawn, teleport, and state changes.

## Gameplay feedback and reaction beat

For each meaningful event (hit, pickup, interact, objective update, death, victory), define feedback channels: animation, particles, audio, camera impulse, UI, and color/lighting accent. Use an event or signal so systems do not hard-code references to every other system. Respect user settings for camera shake, flashing lights, motion blur, and other potentially uncomfortable effects.

A readable reaction generally needs: event cause → anticipation/recognition → peak response → short hold → recovery. Keep feedback intensity proportional to the gameplay event; avoid stacking large camera shakes and bloom on every minor interaction.

## Particle and effect lifecycle

- Prefer pooled objects for frequent CPU/native effects; reset transform, timer, material parameters, and trails on reuse.
- For GPU systems, keep parameters/data compact and cap total particles. Decide whether simulation must be deterministic, network synchronized, or purely cosmetic.
- Use event payloads (position, normal, magnitude, color/type, seed) so one reusable effect supports multiple actions.
- Use LOD/distance and platform quality settings. Do not allocate large arrays or instantiate many objects in the hot update loop.

## Procedural generation and world streaming

- Seed world generation and expose the seed for bug reproduction.
- Separate generation stages: layout → geometry → materials → collision → navigation → gameplay placement.
- Keep critical gameplay spaces authored or validated; never allow procedural blockers to create unwinnable routes unless intentional.
- Generate collision meshes at lower complexity than render meshes. Avoid changing colliders every frame for static procedural scenery.
- For large worlds, partition into chunks, stream by player/camera proximity, and define deterministic boundaries so adjacent chunks align.

## Procedural instancing

Use instancing for repeated static or low-variation meshes. Group by mesh/material/render state, cull by spatial cell, and use per-instance data rather than duplicating full objects. Keep gameplay interactions/collision sparse and intentional; not every visual instance needs a collider. Use a seeded distribution and a debug view for density/culling.

## UI, sprites, and motion trails

- Keep HUD/UI in screen space except intentional world-space indicators. Preserve readability under grading, bloom, blur, and exposure.
- World sprites should choose a stable billboard mode (camera-facing, axis-locked, velocity-aligned) and explicit alpha/sorting behavior.
- Motion trails need finite lifetime/history, pooled buffers, capped geometry, and clear depth behavior; clear stale trails on teleport or respawn.
- Staggered UI or spawn reveals should be deterministic and should not delay access to critical controls or gameplay information.

## Networking and determinism (when relevant)

- Distinguish authoritative simulation from cosmetic client-side effects.
- Do not assume GPU particles, random animation, or camera shake must be network-synchronized; send event parameters only when remote players need the effect.
- Use deterministic seeds for reproducible procedural content. State where deterministic lockstep is required vs merely repeatable visual placement.
- Never place secrets, credentials, or trusted game authority in client-only code.
