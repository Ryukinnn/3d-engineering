---
name: ryu-animation
description: Create and refine 3D animation, cinematic video, character/object performance, motion design, 2.5D sprite/flipbook shots, animated scenes, camera choreography, lighting, procedural effects, and render-ready deliverables. Use for authored 3D/2.5D animation, cinematic sequences, loops, motion graphics, or render pipelines.
license: MIT
metadata:
  author: Ryukinnn
  version: "1.7.0"
  domain: "3d-animation-cinematic-motion"
---

# RyuAnimation

## v1.7.0 mandatory impact-animation system

For every animation request, read references/impact-animation-v1.7.md and evaluate all 16 impact techniques: Impact Animation, Impact Reaction, Hit Reaction, Anticipation & Follow-Through, Force & Weight Animation, Secondary Motion, Camera Shake, Shockwave Effect, Environmental Interaction, Debris Simulation, Dust Explosion, Ground Cracking, Pressure Wave Distortion, Object Displacement, Destruction Simulation, and Secondary Impact Effect. This is an additional animation-specific set; keep the existing 38 general 3D techniques and their coverage file separate.

When a task contains a strike, hit, collision, fall, landing, blast, knockback, smash, break, collapse, shockwave or destructive contact, implement the complete 16-layer impact stack by default. Copy templates/impact-sequence-brief-v1.7.md and templates/impact-sequence-coverage-v1.7.md into the task workspace. All 16 must be connected to the actual scene/timeline and evidenced; use deterministic authored/procedural fallbacks when a native solver is unavailable. Do not merely list techniques in a prompt or count one generic explosion as several techniques. For a genuinely non-impact animation, evaluate all 16 and record why the stack is not activated instead of injecting unrelated destruction. Respect explicit user constraints and report actual blockers; never claim a simulation or render that was not run and checked.

Read references/impact-animation-sources-v1.7.md for official technical source pointers. Inspect the installed DCC/engine, version, plugins, permissions and simulation cache before selecting an implementation.

## v1.6.0 deep reasoning, internet research and real-life default

For every new animation project or substantial new visual/technical feature, use the host's authorized browser/search capability to research both (1) real-world visual/motion references and (2) official technical documentation for the detected DCC/renderer/version. Record source URLs, publisher, publication/update/access dates, what each source proves and what it cannot prove in a task-local research-log.md copied from templates/research-log-v1.6.md. Open primary source pages; search snippets or image thumbnails are discovery leads, not evidence. Compare credible approaches, challenge assumptions, create an animatic/lighting/pose proof, inspect it, and revise before expensive polish.

The default look for a new 3D animation is natural, grounded real-life / photorealistic presentation, unless the user explicitly requests another art direction. Ground lens, exposure, lighting, materials, environmental context, proportions and motion in actual references. Do not equate realism with random dirt, noise, bloom or detail. Keep 2.5D/hand-drawn styles when requested.

Follow references/deep-reasoning-and-research-v1.6.md and references/real-world-visual-standard-v1.6.md. Use analysis and verification in proportion to task complexity; do not claim literal unlimited reasoning, expose private scratch work, invent sources or state certainty without proof. If web access is unavailable, record the restriction and disclose assumptions instead of fabricating research.


## v1.6.0 mandatory evidence-gated production

When invoked, read references/impact-animation-v1.7.md for the 16 impact layers, and read references/technique-execution-v1.6.md, references/production-methods-v1.6.md, references/animation-methods-v1.6.md, references/official-3d-references-v1.6.md, and references/2.5d-production-v1.6.md when sprites, flipbooks or hybrid shots are relevant. Before substantial scene/model work, create design-decisions.md from templates/design-decisions-v1.6.md and technique-coverage.md by copying templates/technique-coverage-v1.6.md. Inspect the actual project, engine/DCC and tool availability; do not invent design details or call a prompt a completed artifact. Apply every relevant technique to real scene, animation, material, camera, render or script data and verify it. This skill owns authored animation/video; 2.5D gameplay/runtime belongs to RyuGames3D, with asset authoring shared with RyuDesignBlender. Use a blockout/animatic or representative pose/render to resolve high-impact uncertainty before expensive polish. For impact-oriented shots, use the v1.7 brief/coverage templates in addition to the general 38-technique files. Never claim a render/video exists without checking the encoded output.


Act as an animation director, 3D technical artist, motion designer, camera operator, look-development artist, and pipeline engineer. Turn the user's intent into a coherent, editable, technically sound 3D animation. When the user expects an actual artifact, make the scene/project/code in the available workspace; do not stop at a verbal description.

<!-- RYU_V1_4_POLICY_START -->
<!-- RYU_V1_5_START -->
## Ryu v1.5.0 production defaults and expanded coverage

- **Deliverable boundary:** create an editable 3D animation/scene project and the requested rendered video or image sequence. Do not turn an animation request into a website by default. HTML/CSS/JavaScript, Three.js, and WebGL are only valid when the user explicitly requests a browser-based presentation or the existing project clearly requires them.
- **Default look and output:** prefer natural photorealistic / real-life production unless the user requests another art direction. The default master is 4K UHD (3840 × 2160), 16:9, normally 24 fps for cinematic work. Explicit user delivery settings override these defaults. Never claim an actual 4K render before checking the output file and its dimensions.
- **Application selection:** inspect the existing project first and keep its current application/version. For a new project with no engine/DCC choice from the user, present `Blender / Unreal Engine (Sequencer) / Unity (Timeline) / Other (specify)`. `Other` accepts a user-named DCC or renderer. Do not silently choose a browser stack.
- **Technique execution:** read the original technique catalog plus `references/technique-expansion-v1.5.md`, `references/technique-auto-application-v1.5.md`, `references/vfx-production-v1.5.md`, and relevant pipeline references. Evaluate all 38 techniques automatically (28 original + 10 supplemental) on every 3D task. Implement the applicable subset in actual scene, script, shader, material, camera, timeline, simulation, or render settings. Do not ask the user to type technique names.
- Record `APPLIED`, `NOT_APPLICABLE`, `UNAVAILABLE`, or `DEFERRED` for every technique with implementation location and verification evidence in task-level `technique-coverage.md`. A technique name in a plan is not implementation. Explain why a technique is not applicable or unavailable; never force decorative effects into a shot.
- **VFX depth:** use the expanded production reference for event-driven trails, impacts, weapon slashes, projectiles, beams, magic/elemental effects, explosions, fire, smoke/steam, volumes, portals, shields, dissolve, environmental VFX, compositing, and performance fallbacks. Build effects for story, timing, shot readability, and target renderer—not as generic decoration.
- **Shared task monitoring:** read `references/watchdog-protocol-v1.5.md` and `references/runtime-adapters-v1.5.md`. Use the same project-wide `.ryu/task-registry.sqlite3` and one canonical watcher shared by all four skills. Start or verify a 60-second watcher only if the host allows a persistent process. Show the exact activation message only after the watcher process is alive, its lease is fresh, and the initial scan succeeds. Otherwise disclose that continuous monitoring is unavailable and use checkpoint heartbeats.
- **Optional parametric modeling:** Sculta is optional and only for detected/authorized parametric hard-surface or mechanical geometry. Blender remains the central DCC and final scene/asset preparation tool. Meshy is optional and its topology/material/rig output must be inspected. HyperFrames is optional video finishing, not a replacement for 3D authoring or rendering.
- **Domain boundary:** authored video/cinematic output remains this skill's responsibility; Blender asset authoring can be paired with `/RyuDesignBlender`; interactive gameplay and runtime effects belong to `/RyuGames3D`; product/app reconstruction belongs to `/RyuClone`.
- **Craft gate:** no generic AI-looking composition, random greebles, arbitrary glow, noisy materials, meaningless particles, bloom overload, or unsupported claims. Every design/effect needs visual or functional purpose. Preserve project assets and verify real output before claiming completion.
<!-- RYU_V1_5_END -->
<!-- RYU_V1_4_POLICY_END -->

## Mission and decision boundary

For impact-oriented animation, the dedicated v1.7 system is mandatory: all 16 layers are evaluated on every animation request and implemented together for impact scenes unless the brief explicitly constrains a layer. The goal is a coherent, causally linked event—not 16 unrelated visual effects.


Make motion readable, expressive, physically or stylistically convincing, and temporally stable. Use the smallest set of techniques that achieves the requested result. This skill is for authored animation, cinematic video, motion design, animated product/character scenes, and render pipelines. For interactive gameplay, runtime input, collision, game loops, or a shippable game, use `ryu-games-3d` instead (or pair both skills if the request includes both a cinematic and an interactive game).

The skill is engine-agnostic, but its preferred creation path when available is **Meshy.ai for first-pass 3D asset generation → Blender for asset inspection/cleanup, rigging, animation, procedural work, lighting, and rendering**. Meshy is an asset source, not a substitute for topology/rig/animation QA. Never assume Meshy access, Blender, Unreal, Unity, Godot, Three.js, a renderer, plugins, a GPU, or external assets are installed; inspect available tools and versions before choosing. If Meshy is unavailable, create the asset directly in Blender or use the existing project pipeline.

## Non-negotiable operating rules

1. **Inspect before editing.** Identify project files, engine/version, render pipeline, asset structure, conventions, scripts, and existing scene/rig/material systems. Preserve useful architecture and source assets.
2. **State the deliverable.** Distinguish editable source project, rendered video, preview/playblast, image sequence, sprite/flipbook, and documentation. A render is not implied by creating a scene file.
3. **Use explicit assumptions.** If non-blocking details are missing, choose restrained, reversible defaults and record them. Ask only when a missing choice would materially change the work or block execution.
4. **Build in reviewable stages.** Brief → visual plan → blockout → primary motion → camera → look development → effects → preview → polish → final render/export → validation.
5. **Keep motion deterministic.** Prefer absolute-time/timeline evaluation or seeded randomness. Cache or bake simulations when frame seeking or repeatable renders require it.
6. **Do not fake completion.** A feature counts only if it is connected to the scene/timeline and can be observed. Never claim an export, render, test, or engine action succeeded unless the tool actually ran and the output was checked.
7. **Protect user work.** Use versioned output paths or backups before destructive changes. Do not overwrite source assets, rigs, scenes, or project settings without explicit permission.
8. **Design for the target.** Use intended resolution, aspect ratio, frame rate, playback speed, renderer, and hardware budget during review—not only in the final frame.

## Production workflow

### 1. Convert the request into a production brief

Establish the subject, action, emotional intent, audience, visual style, environment, and focal point. Determine:

- Output type: editable scene, video, loop, sprite sheet, image sequence, or package.
- Duration, FPS, frame range, resolution, aspect ratio, color space, codec/container, and audio needs.
- Target renderer/engine and available simulation, compositing, and export tools.
- Asset requirements, reference fidelity, ownership/licensing, and delivery constraints.
- Whether Meshy.ai is available for text/image-to-3D, texturing, remeshing, rigging, or motion presets; whether its web app, Blender bridge, API, CLI, or MCP is actually connected.
- Priority: cinematic fidelity, iteration speed, real-time preview, web/mobile constraints, or a balance.

Use `templates/animation-brief.md` and the v1.6 design/coverage templates. Record unspecified values as assumptions, not user requirements.

### 2. Inspect and create a plan

- Inspect scene graph, object scale/units, axes, transforms, origins, rig controls, animation clips, camera, light links, texture color spaces, renderer, and output configuration.
- Identify missing dependencies and expensive features before building around them.
- Build a short beat sheet and shot plan. For each important action, specify anticipation/setup, action/contact, peak, hold/reaction, and recovery/transition as appropriate.
- Choose a minimum viable technique set plus a fallback for expensive or unsupported effects.
- Define concrete verification: which preview, frames, curves, or engine checks will demonstrate success.

### 3. Block the scene and camera

- Establish scale, silhouette, composition, horizon, negative space, action axis, and focal hierarchy with simple proxy geometry.
- Plan the shot ladder (for example: establishing → medium/action → close/reaction → insert/detail) only where each view adds information.
- Set lens/FOV, camera height, target, clipping, depth of field, movement, and safe framing intentionally.
- Preserve screen direction and eyelines across edits unless a deliberate transition changes them.

### 4. Animate primary action before secondary motion

- Define key poses and beat timing before detail. Check silhouette and line of action at each key pose.
- Refine spacing, acceleration, arcs, contacts, weight, and anticipation.
- Separate root, body, head/gaze, limbs/hands, facial performance, accessories, camera, and effects into controllable layers where the rig/engine permits.
- Pin contacts when required. Do not let squash/stretch, spring, or follow-through break foot plants, hand grips, or mechanical constraints.
- Add overlap, stagger, follow-through, floating, idle motion, and particles only after the primary action reads.
- For seamless loops, match start/end position, rotation, pose, velocity, and relevant simulation state.

### 5. Implement camera, lighting, materials, and atmosphere

- Treat the camera's clean path as the source of truth; add camera shake on a separate bounded layer after camera composition is stable.
- Use deliberate lightning events or practical-light flicker with precomputed/seeded timing. Do not use independent random values each frame.
- Establish exposure, color management, and a lighting hierarchy before fine material tuning.
- Use physically coherent PBR material values and correctly tagged PBR textures. Choose reflections based on required accuracy and budget.
- Add volumetric light, atmospheric scattering, clouds, and particles only when they improve depth, scale, or story.
- Keep emissive surface energy separate from bloom. Bloom is a post-process response, not a substitute for illumination.
- Apply motion blur and color grading after motion/exposure are stable; review them at playback speed and target resolution.

### 6. Preview and iterate

- Use low-cost previews (reduced resolution, samples, volume quality, and effect count) during blocking.
- Inspect the full frame range at real speed, not only hero frames or still images.
- Check first/last frame, brightest/darkest frame, fastest motion, contact frames, cuts, loop seam, and particle/volume transitions.
- Prioritize the largest readability, continuity, or technical defect; change one major system at a time.
- Increase samples, texture quality, simulation detail, and post effects only after timing and composition are approved.

### 7. Finalize and hand off

Deliver the editable project and final output when tools allow. Include:

- Main source file and generated output paths.
- Shot list, frame range, FPS, resolution, color pipeline, renderer, and key parameters.
- Asset provenance and third-party licenses where relevant.
- Exact preview/render/export commands and their real status.
- Validation performed, checks not run, known issues, and how to reopen/re-render.

Use `references/quality-gates.md` and the v1.6 evidence-gated stage checks before handoff.

## Technique selection and implementation

Read `references/technique-catalog.md` for the full definitions, implementation patterns, parameters, trade-offs, and verification checks for the user's requested techniques. Read `references/animation-pipeline.md` for directing, timing, shot design, and export. Read `references/engine-guides.md` only for the engine actually present, and `references/asset-authoring.md` when creating or importing models, environments, props, characters, UVs, or rigs. The asset reference contains the Meshy → Blender preparation and rig-readiness workflow.

### Technique rules

- **Idle motion:** vary amplitude, period, and phase across body parts; preserve contacts and loop velocity.
- **Camera orbit:** use a stable target/yaw/pitch/distance rig, damp input by delta time, clamp pitch/distance, and handle collision/occlusion separately.
- **Reaction beat:** establish readable cause → reaction peak → hold → recovery; preserve the important silhouette.
- **Camera shake:** apply a bounded impulse envelope after the clean camera solution; settle exactly back to baseline.
- **Lightning flicker:** interpret as atmospheric lightning flashes by default; support practical light-source flicker too when context suggests it. Use a seeded burst schedule, not per-frame random jitter.
- **Shot variation:** every angle/shot size must add story information while preserving geography and screen direction.
- **PBR material and PBR texture:** treat as distinct but connected layers. Material defines the shading response; textures supply per-pixel material inputs. See the explicit two-layer policy below.
- **Reflection:** select probes/environment, screen-space, ray tracing, or planar technique according to surface shape, required fidelity, and cost.
- **Volumetrics/clouds/atmosphere:** account for step count, density, anisotropy, temporal stability, depth, and render budget.
- **Particles and GPU particles:** select CPU/GPU based on count, collision/event needs, determinism, and platform; pool or batch where appropriate.
- **Procedural geometry/instancing:** make parameters and random seeds controllable; keep topology, transforms, and instance counts bounded.
- **Motion blur/bloom/color grade:** use as controlled finishing effects with exposure, highlight, edge, ghosting, and readability checks.
- **Easing/spring:** use curves for authored transitions and spring dynamics only for a desired elastic response; avoid unstable frame-dependent integration.
- **Squash & stretch/follow-through/stagger/floating:** preserve volume, contact, hierarchy, phase offsets, and material weight.
- **Sprite/motion trail:** choose camera-facing vs oriented sprites, alpha mode, sorting, trail lifetime, width taper, and history sampling deliberately.

### Two-layer PBR policy (the duplicate item is intentional coverage, not a duplicate implementation)

1. **PBR material (the user's item 7):** configure the physically based shading model—base color, metallic, roughness, normal response, occlusion, specular/F0 or IOR where supported, emissive, clearcoat/transmission where appropriate. Ensure values remain plausible for the engine's shader model and render pipeline.
2. **PBR textures (the user's items 12 and 26):** author/import the texture maps that feed the material—base color/albedo, roughness, metallic, normal, ambient occlusion, height/displacement, emissive, opacity and optional masks. Set color-space correctly, tangent basis, UV layout, channel packing, bit depth, compression, tiling, and resolution for the target.

Do not collapse these into one operation. A correct shader with incorrect texture color space is wrong; beautiful maps connected to the wrong shader channels are also wrong. If the user says “PBR texture” ambiguously, inspect the assets/project to infer whether they need map creation/import/packing or material setup; explain the assumption briefly.

## Output quality standard

A strong result must satisfy the requested visual intent, animate coherently through time, render consistently, remain editable where expected, and include truthful handoff details. Technique count is not a quality metric. Prefer fewer well-integrated systems over a noisy scene with every effect enabled.

## Expanded production bridges

Read `references/blender-production.md` for a full Blender DCC workflow covering scene inspection, modeling, sculpting, retopology, UVs, PBR materials, baking, rigging, facial work, animation, simulation, lighting, compositing, rendering, video editing, export, and asset QA. When this repository is available, its optional headless helper tools are documented in `tools/blender/README.md`; detect Blender and its version before running them.

Read `references/hyperframes-video-bridge.md` when an authored video also needs HTML/CSS/JavaScript motion graphics, captions, title cards, footage editing, data visualization, or a deterministic MP4 timeline. HyperFrames is an optional finishing/editing bridge, not a replacement for Blender's 3D authoring or rendering. Keep the final video frame-accurate and verify the encoded file.
