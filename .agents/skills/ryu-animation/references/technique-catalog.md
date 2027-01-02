# RyuAnimation — 3D technique catalog

This catalog defines the 28 unique capabilities represented by the user's 29 list entries. The user's item 12 (“PBR textures”) and item 26 (“PBR texture”) are intentionally one texture-authoring domain, while item 7 (“PBR material”) remains a distinct shader/material domain. The numbering below follows the user's latest list.

For every technique, define a purpose, controls, implementation approach, verification, and fallback. A technique is not complete merely because its name appears in a prompt or code file: it must be wired into the visible scene and validated.

## Motion, acting, and camera

### 1. Idle motion
**Use:** keep a subject alive while it is waiting, hovering, observing, or standing.
**Build:** layered low-amplitude motion (breath, torso sway, head/gaze drift, hand/finger micro-action, cloth/hair lag); use distinct periods and phase offsets. Blend by body-part mask and preserve root/foot contacts.
**Controls:** amplitude, period, phase, axis, layer weight, loop length, noise bandwidth, mask.
**Verify:** watch at target playback speed; no metronomic synchrony, root drift, contact sliding, or loop velocity pop. For a loop, match both pose and derivative at seam.

### 2. Camera orbit
**Use:** subject showcase, inspection, menu camera, turntable, reveal, or controlled gameplay-style orbit in a cinematic shot.
**Build:** target + yaw + pitch + radius rig (or equivalent quaternion-based rig). Use delta-time-aware damping; clamp pitch/radius; keep a stable up vector; solve collision/occlusion as a separate constraint. Add camera shake only downstream of the clean orbit result.
**Controls:** target, yaw, pitch, radius, damping, speed, pitch/radius limits, collision radius, input sensitivity.
**Verify:** test a full orbit, near poles, against obstacles, at different frame rates, and with a moving target. Check clipping, upside-down flips, target drift, and camera penetration.

### 3. Reaction beat
**Use:** make impacts, surprise, discovery, fear, pain, or an interaction readable.
**Build:** setup/anticipation → cause/contact → reaction peak → readable hold → recovery/follow-up. The sequence may omit a phase when story timing calls for it, but cause and effect must remain clear.
**Controls:** anticipation, trigger frame, peak amplitude, hold, recovery, gaze target, per-part delay, camera hold/cut.
**Verify:** mute audio and scrub the key frames. The event should read from silhouette, pose, gaze, and timing alone.

### 4. Camera shake
**Use:** communicate impact, scale, instability, engine rumble, or environmental force.
**Build:** add a transient impulse with fast attack and controlled decay; combine low-frequency translation and restrained rotation. Aggregate event “trauma” if impacts overlap. Apply as a separate camera-space layer with bounded offsets.
**Controls:** amplitude, frequency bands, decay, duration, translation/rotation ratio, axis weights, maximum displacement, trauma curve.
**Verify:** compare on/off, inspect edges and horizon, and ensure exact return to the unshaken camera transform. It must not obscure action or cause discomfort.

### 5. Lightning flicker
**Use:** storm flashes and dramatic illumination. If the actual request concerns a practical lamp/neon flickering, use the same event-control principles with different cadence and intensity range.
**Build:** author sparse bursts with very fast attack, short hold, and decay; allow occasional clusters and variation in tint. Coordinate key, fill, rim, world contribution, shadow behavior, and reflection response. Precompute events or use a seeded schedule for timeline determinism.
**Controls:** event times, burst count, duration, peak intensity, tint, decay, cluster spacing, affected lights, shadow update policy.
**Verify:** inspect sequential frames; no accidental one-frame blackouts, unsynchronized lighting, overexposure, or non-repeatable flicker after scrubbing.

### 6. Shot variation
**Use:** provide geography, action clarity, emotional emphasis, scale, and edit rhythm.
**Build:** create a motivated shot ladder such as establishing/wide → medium/action → close/reaction → insert/detail. Vary shot size, height, angle, lens/FOV, and motion with a reason. Preserve axis, eyelines, screen direction, subject scale continuity, and action coverage.
**Controls:** shot size, focal length/FOV, height, angle, duration, movement, focus target, cut frame, safe margins.
**Verify:** watch the edit uninterrupted. Every change must add new information or emphasis; the audience should understand where the subject is and where it is moving.

## Materials, light, and rendering

### 7. PBR material (shader response)
**Use:** produce consistent surface response under changing illumination.
**Build:** use the engine's metallic-roughness or specified PBR model. Separate base color, metallic, roughness, normal, occlusion, emissive, and optional clearcoat/transmission/sheens. Keep physical parameters plausible; use dielectric vs conductor logic correctly. Calibrate under neutral lighting before artistic lighting.
**Controls:** base tint, metallic, roughness, normal strength, specular/F0 or IOR where supported, occlusion strength, emissive intensity, clearcoat/transmission parameters.
**Verify:** inspect neutral sphere swatches and real assets under neutral, warm, cool, and high-contrast light. Check energy balance, highlights, roughness variation, and no unexplained black/white response.

### 8. Reflection (general strategy)
**Use:** show reflected environment and nearby objects on glossy or mirror-like surfaces.
**Build:** choose the least expensive method that meets visual requirements: environment cubemap/probe for broad environment response; screen-space reflections for visible on-screen data; ray tracing/path tracing for higher fidelity where supported; planar reflection for a selected plane. Blend/fallback when one method cannot see off-screen content.
**Controls:** roughness cutoff, probe resolution/update rate, screen trace distance/thickness, ray count, temporal filtering, fade distance, layer mask.
**Verify:** move the camera and a reflected object; check off-screen disappearance, probe staleness, temporal shimmer, leaks, self-reflection, and cost.

### 9. Volumetric light
**Use:** visible light shafts, haze, god rays, shafts through windows, and depth cues.
**Build:** use participating media or engine-supported volumetric scattering; align source direction, medium density, anisotropy, phase function, and shadow contribution. Use light cookies/gobos only when they correspond to the scene. Offer a cheaper depth/fog or screen-space approximation for constrained hardware.
**Controls:** density, anisotropy, scattering color, step count, shadow quality, temporal accumulation, volume bounds.
**Verify:** check banding, noise, temporal ghosting, silhouette loss, light leaks, and frame time. Keep atmosphere subordinate to the focal subject.

### 13. Atmospheric scattering
**Use:** distance haze, sky color, horizon falloff, and large-scale aerial perspective.
**Build:** use physically based sky/atmosphere models where available; account for sun angle, turbidity/aerosol, altitude, Rayleigh/Mie balance, and exposure. In a simplified scene, use distance fog whose tint and density match the key light and sky.
**Controls:** planet/scene scale as supported, altitude, sun direction, turbidity, aerosol density, Rayleigh/Mie parameters, exposure, fog range.
**Verify:** horizon continuity, plausible sun transitions, distance contrast/color falloff, and no abrupt depth discontinuities.

### 14. Volumetric clouds
**Use:** cloud layers, storm formations, fog banks, and atmospheric depth.
**Build:** choose procedural 3D density/noise volumes, layered 2D/2.5D cloud fields, or a native volumetric cloud system depending on shot distance and target. Combine low-frequency shape with high-frequency detail; use stable world-space coordinates and temporal evolution. Add wind advection without changing shape unpredictably frame-to-frame.
**Controls:** coverage, density, base/detail scale, erosion, altitude, wind vector/speed, lighting/scattering, step count, shadowing, temporal quality.
**Verify:** inspect camera movement, horizon, sun transitions, animation continuity, cloud popping, aliasing, memory, and render cost.

### 15. GPU particles
**Use:** large particle counts for sparks, dust, embers, rain, snow, magic, debris, or swarms.
**Build:** use GPU simulation/compute or engine-native GPU systems where supported. Keep particle state compact; update positions/velocities/lifetimes in buffers; render as points, camera-facing sprites, oriented quads, or meshes. Provide CPU/low-count fallback when target hardware requires it.
**Controls:** spawn rate, lifetime, emitter shape, velocity/gravity/forces, seed, max count, blend mode, size curve, collision approximation, LOD.
**Verify:** test peak burst, long-run memory, GPU cost, deterministic replay where needed, and mobile/unsupported fallback. Do not assume GPU particles are automatically faster for tiny counts.

### 10. Particle system (general CPU/native system)
**Use:** controllable secondary events, impact effects, environmental debris, smoke puffs, and stylized VFX.
**Build:** define emitter, spawn condition, lifetime, velocity, acceleration, size/color/opacity curves, simulation space, collision/event policy, and pooling. Use deterministic seeds or baked caches for authored shots. Keep particles connected to events/animation triggers.
**Controls:** rate/burst, lifetime, shape, velocity cone, gravity, drag, size/color curves, simulation space, collision, max count, seed.
**Verify:** trigger at intended beat, check lifetime cleanup, overdraw, sort order, loops, deterministic rendering, and pooled-object reset.

### 11. Procedural geometry
**Use:** generate repeatable environment, props, structures, terrain, cables, foliage, or stylized forms.
**Build:** parameterize the generator; define coordinate system, dimensions, topology, UV strategy, normals/tangents, material IDs, and seed. Prefer stable mesh topology when animation or morphing is needed. Generate LOD/collision separately from hero geometry.
**Controls:** dimensions, segment count, profile, noise amplitude/frequency, seed, bevel, thickness, UV scale, LOD thresholds.
**Verify:** mesh manifold/normal issues as applicable, UV stretching, intersections, object scale, topology budget, and reproducibility at the same seed.

### 12 and 26. PBR textures (texture authoring/import/packing)
**Use:** feed correct spatial surface variation into a PBR material. These two entries are treated as one domain because the user listed the same term twice.
**Build:** identify/create base color, roughness, metallic, tangent-space normal, ambient occlusion, height/displacement, emissive, opacity, and masks as needed. Set color-space by data type (color maps generally sRGB; scalar/vector data maps generally linear/non-color). Confirm tangent basis, UV layout, channel packing, bit depth, mipmaps, compression, tiling, and texture resolution.
**Controls:** resolution, bit depth, UV set, tiling, color space, channel packing, compression, tangent convention, normal strength, displacement scale.
**Verify:** inspect channels individually; connect maps to intended shader inputs; test under neutral and grazing light; verify normal orientation, seams, mip shimmer, compression artifacts, and correct import settings.

### 27. Planar reflections
**Use:** accurate reflected content on a mirror, polished floor, water plane, portal, or selected planar surface.
**Build:** render a mirrored camera across the plane, clip geometry on the wrong side, and manage recursion/render layers. Use lower update frequency/resolution and roughness fade when acceptable. It is a targeted solution, not a universal replacement for reflection probes.
**Controls:** plane transform, clip bias, resolution, update frequency, recursion depth, roughness fade, layer mask, reflection intensity.
**Verify:** camera/plane movement, clipping, self-reflection, objects above/below plane, performance, and temporal stability.

### 28. Emissive bloom
**Use:** glow around bright sources, neon, magic, highlights, and strong emissive materials.
**Build:** give emissive materials actual HDR intensity and use a bloom extraction threshold/knee, scatter/radius, and intensity in post. Preserve the core highlight and prevent glow from overwhelming edge contrast. Consider lens dirt only when artistically appropriate.
**Controls:** emissive color/intensity, threshold, knee, radius/scatter, intensity, clamp, temporal stability.
**Verify:** compare on/off, inspect highlight clipping, halos over faces/text, banding, alpha edges, and consistency across exposure changes.

### 29. Color grading
**Use:** unify tone, mood, contrast, saturation, and shot continuity.
**Build:** first establish a correct scene-linear/exposure/view-transform workflow; then apply restrained look transforms (curves, lift/gamma/gain, hue/sat, LUT or color-space transform). Keep display transform and output encoding explicit. Match shots before stylizing each separately.
**Controls:** exposure, contrast, white balance, lift/gamma/gain, curves, saturation, selective hue, LUT strength, gamut mapping.
**Verify:** check skin/material color, shadow detail, highlight rolloff, neutral grays, clipping, legal/output range, and consistency across adjacent shots.

## Motion finishing and secondary animation

### 16. Motion blur
**Use:** communicate exposure and integrate fast movement at playback speed.
**Build:** prefer renderer-native camera/object/deformation vectors. For real-time, use the engine's velocity buffer, temporal, or targeted approximation only when supported. Set shutter duration/angle as an exposure choice. Evaluate alpha edges, particles, deformation, and camera blur separately.
**Controls:** shutter angle/duration, camera/object contribution, velocity scale, sample count, clamp, per-object override.
**Verify:** inspect at full speed and target resolution; no excessive smear, double blur, ghosting, or loss of contact readability.

### 17. Easing
**Use:** shape acceleration and deceleration for authored transitions.
**Build:** use normalized progress and an explicit curve: linear for constant speed, ease-in for acceleration, ease-out for settling, custom Bezier for authored intent. Use position/velocity continuity where motion segments join.
**Controls:** duration, curve/tangents, endpoint velocities, hold duration, overshoot policy.
**Verify:** inspect position and velocity curves; avoid unintended spikes, dead stops, and applying ease-in-out to every motion by habit.

### 18. Spring
**Use:** elastic response, secondary motion, suspension, recoil, and soft settling.
**Build:** choose critically damped for fast settle or underdamped for visible oscillation. Specify frequency/damping or mass/stiffness/damping. Integrate with stable fixed substeps or use analytic/cached response for timeline seeking. Reset velocity intentionally when targets change.
**Controls:** natural frequency, damping ratio, mass, stiffness, damping, initial velocity, target, max displacement, substeps/cache.
**Verify:** test varying frame rates and arbitrary timeline scrubs; response converges and does not explode or drift.

### 19. Squash & Stretch
**Use:** exaggerate acceleration, impact, elasticity, or stylized weight.
**Build:** deform along motion/contact axis and compensate perpendicular scales to preserve approximate volume. Use the correct pivot and separate body deformation from root/rig constraints.
**Controls:** axis, squash/stretch ratio, volume compensation, anticipation/impact timing, recovery, material stiffness, contact locks.
**Verify:** silhouette reads, volume remains coherent, limbs/contacts do not slide, and deformation matches the material. Avoid cartoon scaling on rigid heavy objects unless stylized.

### 20. Follow-through
**Use:** show inertia in hair, cloth, tails, ears, accessories, loose clothing, and flexible appendages.
**Build:** delay secondary parts according to mass, stiffness, length, and attachment. Use layered keyframe offsets, constraints, springs, or simulation. Secondary motion follows the primary action rather than competing with it.
**Controls:** delay, damping, stiffness, mass, limit angle, blend weight, bake/cache settings.
**Verify:** parts settle, do not pass through the body, remain attached, and do not continue moving after the main subject is still unless desired.

### 21. Stagger
**Use:** organic group motion, UI-like sequences, limb phasing, procedural reveals, and repeated event timing.
**Build:** offset start times by deterministic order, spatial distance, hierarchy, or index. Vary amplitude/timing slightly but preserve a coherent rhythm.
**Controls:** delay per index, direction, distribution (linear/radial/random seeded), jitter amount, duration, per-group multiplier.
**Verify:** the intended wave/order is obvious; repeated elements do not move in lockstep or become unintentionally chaotic.

### 22. Floating
**Use:** hovering characters/props, buoyant objects, magical objects, or idle environmental elements.
**Build:** combine slow vertical drift, small tilt/rotation, and secondary sway with low-frequency noise or layered curves. Use a stable anchor and bounded offset; do not accumulate transform drift. If the object is physically buoyant, use simulation forces instead.
**Controls:** amplitude, period, phase, tilt, horizontal drift, anchor, noise bandwidth, collision clearance.
**Verify:** no abrupt phase changes, floor penetration, motion sickness, or visible loop seam. Check that interaction can temporarily override the float.

### 23. Sprite
**Use:** stylized VFX, billboard particles, 2D elements in 3D, impostors, and flipbook effects.
**Build:** select camera-facing billboard, velocity-aligned, axis-locked, or view-independent orientation. Define texture atlas/flipbook frame sequence, alpha mode, pivot, facing behavior, and lighting response. Use impostors only at appropriate distance/angle.
**Controls:** orientation mode, size, pivot, frame rate, atlas rows/columns, blend mode, soft particle depth, light response.
**Verify:** inspect camera movement, sorting, alpha fringes, mipmaps, atlas bleeding, perspective, and frame playback.

### 24. Motion trail
**Use:** make fast movement, sword swings, magic streaks, projectile paths, or stylized speed readable.
**Build:** sample a transform/shape history over time or generate a ribbon mesh; taper width/opacity along age; use camera-facing or oriented ribbon according to motion. Bound history length and use appropriate transparency/depth behavior.
**Controls:** duration, sample interval, width curve, opacity curve, color, smoothing, geometry mode, blend mode, depth test.
**Verify:** no gaps, spikes, self-intersection, excessive overdraw, stale pooled trails, or mismatch between trail and current transform.

### 25. Procedural instancing
**Use:** repeat many copies of meshes (foliage, rocks, buildings, props, crowds, particles) efficiently.
**Build:** use GPU/engine instancing, batching, Geometry Nodes, MultiMesh, or equivalent. Store per-instance transform and only necessary variation data; use stable seeded placement and spatial partitioning. Separate collision and LOD from render instances.
**Controls:** count, seed, distribution, scale/rotation variation, culling distance, LOD, material variation, update frequency.
**Verify:** visual density, overlap, distribution reproducibility, culling correctness, draw calls, memory, and interaction/collision strategy.

## Cross-cutting implementation checklist

- Determine whether the technique is authored/offline, runtime, or shared.
- Expose a small parameter set that a designer can tune without editing core code.
- Make randomness seeded and timeline evaluation deterministic where required.
- Keep a cheaper fallback for unsupported features or target hardware.
- Measure performance after representative peak events, not only an empty scene.
- Record whether each technique is implemented, partially supported, simulated, baked, or not run.


## v1.7.0 impact animation extension

The general catalog above retains the 38 shared 3D techniques. For any authored impact sequence, also load impact-animation-v1.7.md and apply its separate 16-technique impact stack. Keep its dedicated coverage sheet separate from the general technique-coverage report. The impact extension defines implementation, timing, fallbacks and proof for each technique.
