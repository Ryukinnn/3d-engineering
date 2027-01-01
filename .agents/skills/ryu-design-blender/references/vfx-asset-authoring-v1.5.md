# Blender VFX asset authoring — v1.5

This is the Blender-side VFX asset creation guide. Full shot direction/rendering belongs to `/RyuAnimation`; runtime gameplay effect triggers, collision, pooling, and profiling belong to `/RyuGames3D`.

## Effect asset anatomy

Define the effect's cause, scale, local origin, orientation, timing, silhouette, palette, material, target renderer, and delivery format. Split complex effects into meaningful layers instead of one opaque object:

1. anticipation/charge;
2. activation/flash;
3. body/trail/volume;
4. peak/contact/shock;
5. debris/embers/secondary motion;
6. decay/dissipation/residue.

Each layer should have a clear role and controllable parameters. Use a named collection and reusable node groups or actions where practical.

## Weapon effects

### Slash / swing trail

- Capture weapon tip/base transform samples at a controlled temporal rate or use a designed curve/ribbon.
- Generate a tapered ribbon/mesh with stable UVs and width profile; orient it from the weapon swing arc, not a generic straight streak.
- Animate opacity, width, emission, distortion, and fade with a predictable lifetime.
- Provide attachment origin and orientation metadata for runtime integration.
- Verify fast and slow swings, left/right handedness, frame rate, camera distance, and no permanent trail residue.

### Magic weapon / charged blade

- Separate base metal, emissive edge/core, particles, energy arcs, and charge state.
- Use distinct effect states: idle, charge, ready, attack, impact, cooldown/off.
- Keep the emissive design tied to the weapon's material logic and fantasy/technology language.

### Impact / explosion

- Layer contact flash, shockwave/ring, sparks, debris, smoke/volume, embers, and residual dust only where the effect needs them.
- Use scale-appropriate velocity and lifetime. Provide low-cost flipbook/card versions if the destination engine needs them.

## Magic and elemental effects

- **Fire:** emissive body, turbulent edge, sparks/embers, smoke and heat distortion; make the source and airflow legible.
- **Lightning:** branched curve/mesh arcs, seeded branches, brief high-contrast timing, secondary arcs, and motivated illumination.
- **Ice:** sharp/crystalline silhouette, layered transmission/roughness, frost masks, shards, and breakup.
- **Arcane/energy:** authored original graphic language, ribbons, rings, runic-like geometry only if original, field distortion and controlled particle motion.
- **Water:** droplets, splash mesh, ripple, foam, spray and refraction/absorption appropriate to target renderer.
- **Portal/shield:** readable boundary, depth cue, energy flow, state-linked fade, and optional impact response.

## Blender implementation options

- Curves and ribbon meshes for trails/bolts/beams.
- Geometry Nodes for deterministic procedural shapes, instancing, scattering, and effect variation.
- Shader nodes for procedural noise, bump, roughness, emission, transmission, Fresnel, transparency, distortion masks, and animated parameters.
- Particle systems or simulation domains for smoke, steam, sparks, debris, droplets, and energy particles.
- Volume shader/domain for smoke/steam/fog; cache when stable scrubbing/re-rendering matters.
- Sprite/flipbook baking for complex real-time effects where a simulation would be too expensive.
- Compositing for final camera-space finishing; preserve source passes when iteration is expected.

## Export and handoff to runtime

Provide effect mesh/flipbook/textures, pivot/origin, local axes, scale, duration/FPS, looping flag, alpha mode, colour-space/channel notes, material parameters, event names, attachment socket, and intended engine mapping. Do not claim a Blender shader node graph will transfer intact to a game engine. Rebuild/material-map the effect with `/RyuGames3D` in the actual engine's VFX system.

## Verification

Preview on dark, neutral, and bright backgrounds; inspect silhouette at intended distance; verify alpha edges, texture padding, normal direction, blend mode, lifetime, determinism, and cleanup. Export and re-import the delivered format. For runtime use, run in the target engine and document any approximation.
