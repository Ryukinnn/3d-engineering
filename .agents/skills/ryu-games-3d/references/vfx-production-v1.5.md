# Ryu VFX production system — v1.5.0

This document expands the 3D Engineering VFX capability beyond one-off particle effects. It covers art direction, authoring, lifecycle, simulation, compositing, real-time integration, and verification. Use the relevant sections in RyuAnimation, RyuGames3D, or RyuDesignBlender; do not treat this document as a requirement to add VFX to every task.

## 1. VFX design brief

Before building an effect, record:

- **Cause:** what event creates it (weapon swing, impact, spell cast, damage, weather, engine state, environment, story beat).
- **Read:** the gameplay/story information the effect must communicate.
- **Silhouette:** shape and direction readable at intended camera distance and motion speed.
- **Timing:** anticipation/charge, activation, peak, sustain, decay, residue/cooldown.
- **Scale:** character/world-relative dimensions, velocity, energy, and camera distance.
- **Colour/material language:** which hue/value/material properties identify energy type, faction, damage, element, or state.
- **Medium:** geometry, curve/ribbon, particles, volume, flipbook/sprite, shader, simulation, compositing layer, or hybrid.
- **Target:** offline renderer or exact real-time engine, hardware, frame budget, transparency/overdraw budget, and quality tier.

A VFX brief is incomplete if it only says "epic", "cinematic", or "realistic" without describing the causal event, shape, timing, and readability.

## 2. Core effect families

### Weapon and melee effects

- Arc/slash trails: sample weapon transform history at stable intervals, build a tapered ribbon/mesh, control width, UV flow, opacity, and lifetime. Use a short anticipation wind-up, crisp activation, peak, and decay.
- Hit/impact: separate contact flash, energy ring, sparks, debris, dust/smoke, and secondary camera/audio feedback. Each layer has a distinct purpose and lifetime.
- Weapon charge/overheat: staged emissive build-up, local heat distortion, vents, sparks, and controlled discharge. Avoid free-running effects that do not follow weapon state.
- Muzzle flash/projectile: use an authored silhouette and direction, source transform, deterministic lifetime, and correct spawn orientation. Avoid one generic sphere for every weapon.

### Magic and elemental effects

- Fire: layered emissive core, turbulent boundary, smoke/embers, heat distortion, and lighting contribution. Distinguish stylized flame tongues from physically simulated combustion.
- Lightning: branching curves/bolts, seeded branch paths, brief high-contrast exposure, secondary arcs, and motivated light flicker. Avoid frame-random flicker that cannot be scrubbed or reproduced.
- Ice/frost: crystalline growth, sharp silhouette, translucent/rough layered material, frost propagation masks, shards, and controlled breakup.
- Arcane/energy: rings, runes or glyph-like geometry authored for the project's own visual language, layered energy ribbons, particles, field distortion, and collapse. Do not use copied protected symbols or franchise marks.
- Water: droplets, sheets, splash crowns, ripples, foam, spray, and refraction/absorption chosen for the rendering pipeline and scale.

### Explosions and environmental effects

- Explosion: ignition flash, expanding fireball/shock front, smoke body, debris, sparks/embers, pressure cue, and aftermath. Keep the order and scale coherent; not every explosion needs every layer.
- Smoke/steam: volume or flipbook, buoyancy/advection, turbulence, dissipation, occlusion, light interaction, and scale-appropriate detail.
- Portal/rift: boundary silhouette, depth cue, inner field, distortion, particles, interaction lighting, and state transition. A portal should have a readable aperture and direction, not just a glowing ring.
- Shield/force field: impact ripple, Fresnel boundary, deformation/energy transfer, and state-linked opacity. Do not hide characters or hazards.
- Dissolve/disintegration: stable object-space mask, edge emission/debris, deterministic progression parameter, and clean end-state/cleanup.
- Hologram/glitch: scanline/noise/interference with limited amplitude, stable timing, and clear material identity. Avoid illegible full-frame noise.
- Rain/wind/leaves/dust: environment-scale distribution, directional response, collisions/ground interaction where meaningful, and density control by camera distance.

## 3. Authoring methods

### Blender/offline

- Geometry: curves, ribbons, meshes, Geometry Nodes, instancing, procedural meshes, animated topology only when safe.
- Particles/simulation: emitters, rigid bodies, cloth/soft body, fluid/gas where supported, volume domains, caches, and seeded procedural motion.
- Shading: procedural noise, masks, ramp/remap, bump/normal/displacement, emission, transmission/refraction, roughness variation, layered materials, and coordinate-space discipline.
- Rendering: volume steps, shadow sampling, light linking, motion blur, depth of field, bloom/glare, colour management, render layers/passes, compositing, and denoising trade-offs.
- Delivery: retain editable `.blend`, cache required simulations, pack/relative-link dependencies when appropriate, and validate on a clean reopen.

### Unreal Engine

- Prefer the project's existing Niagara / material / sequencer pipeline. Build reusable emitters/modules, event-driven spawning, user parameters, scalable bounds, LOD/significance, and pooled systems where appropriate.
- Use Niagara GPU simulation only when the effect and hardware justify it. Test bounds, culling, collision cost, translucent overdraw, and scalability settings.
- For gameplay, effects are driven by authoritative gameplay events; do not make a visual system the source of truth for damage or state.

### Unity

- Use VFX Graph for GPU-driven large particle workloads when render pipeline and target support it; use Particle System for appropriate CPU/standard effects. Materials and Shader Graph must match the project's render pipeline.
- Validate bounds, output context, sorting, camera depth, strip trails, event attributes, sub-emitters, pooling, and build-time shader variants.

### Godot

- Use GPUParticles3D / CPUParticles3D, Mesh/Quad/Trail render paths, shaders, and scene composition according to the target version and renderer. Verify particle process material, lifetime, draw pass, visibility AABB, collision support, and mobile limitations.

### Other/custom engines

- Inspect actual renderer, particle system, material graph, scripting interface, and build pipeline before choosing methods. Do not assume feature parity with Unreal, Unity, or Blender.

## 4. Technical quality rules

- Use deterministic seeds or event-sourced parameters when reproducibility matters.
- Keep effect origin, orientation, scale, and lifetime attached to the causal object/event.
- Separate gameplay-critical collision/damage from visual particles and trails.
- Avoid one huge translucent volume for every effect. Layer with clear depth order and budgets.
- Use pooled objects or GPU simulation when profiling proves it beneficial; pooling is not automatically better for every small effect.
- Limit overdraw, transparent layers, screen-space refraction, shadow-casting particles, and volumetric samples on real-time targets.
- Provide Low/Medium/High quality tiers and a graceful fallback for unsupported features.
- Cache offline simulations for repeatable rendering; document cache invalidation when upstream settings change.
- Maintain colour-space consistency and premultiplied/straight alpha expectations across export and compositing.
- Ensure no temporal popping, non-deterministic noise, trails that persist forever, particles that leak after scene changes, or VFX that obscure critical UI/targets.

## 5. Anti-generic / anti-AI-slop craft gate

- Every effect must have a cause, a readable silhouette, a timing profile, and a visual role.
- Avoid stock-looking random particle clouds, excessive glow, rainbow gradients, generic runes, repetitive debris, and meaningless decorative microdetail.
- Use project-specific reference boards, palette rules, material logic, and scale. Do not imitate a known franchise's signature effect, logo, or distinctive asset without permission.
- Build one hero effect to final quality before multiplying variants.
- Review at intended camera distance and speed; a beautiful close-up that is unreadable in actual gameplay/shot fails.
- Report which visual choices are original direction, measured reference observations, or technical approximations.

## 6. Verification

For each shipped effect, verify its trigger, orientation, origin, timing, silhouette, alpha/transparency, cleanup, and performance. Record a viewport/preview image or video, relevant scene/node/script location, test event, and measured profile if available. If a runtime engine is involved, run the effect in the actual target engine and build; Blender preview alone is not runtime proof.
