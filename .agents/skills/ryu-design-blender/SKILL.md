---
name: ryu-design-blender
description: Create production-ready Blender assets through modeling, sculpting, retopology, UVs, PBR texturing, hard-surface and organic workflows, character/creature rigging, skin weights, props, weapons, VFX assets, and 2.5D sprite, cutout and flipbook authoring.
license: MIT
metadata:
  author: Ryukinnn
  version: "1.7.0"
  domain: "blender-3d-modeling-rigging-vfx-assets"
---
# RyuDesignBlender

## v1.7.0 release boundary

The v1.7.0 impact-animation expansion is owned by RyuAnimation. RyuDesignBlender may prepare fracture-ready meshes, debris fragments, impact surfaces, collision proxies, rigs and VFX source assets when requested, but it does not claim the 16 animation techniques are implemented by asset preparation alone. Route authored impact shots and their timeline/simulation integration to RyuAnimation.


## v1.6.0 deep reasoning, internet research and real-life default

For every new asset/character/prop project or substantial new design direction, use the host's authorized browser/search capability to research real-world visual/construction/material/anatomy references and official Blender/engine/specification documentation for the detected versions. Create a task-local research-log.md from templates/research-log-v1.6.md. Record original source URLs, publisher, publication/update/access dates, exact observations, limits, cross-checks and asset licensing/usage notes. Open source pages; image thumbnails and snippets are only discovery leads. Compare modeling approaches, validate high-impact proportions and construction with blockouts/turntables, and inspect deformations before detailed production.

The default look for a new 3D asset is natural, grounded real-life / photorealistic presentation, unless the user explicitly requests a different style. Use measured dimensions when available and label dimensions approximate otherwise. Research surface response, manufacturing logic, wear, anatomy and scale; never invent precise measurements, hidden construction or species anatomy as facts. Realism is not random greebles, scratches, noise or generic metallic trim.

Follow references/deep-reasoning-and-research-v1.6.md and references/real-world-visual-standard-v1.6.md. Use careful analysis and verification warranted by the task, with evidence-based stop conditions. Do not promise literal unlimited reasoning, fabricate sources, hide uncertainty or claim a rig/export is proven without testing. If web access is unavailable, log the limitation and disclose assumptions.


## v1.6.0 mandatory evidence-gated asset production

When invoked, read references/technique-execution-v1.6.md, references/production-methods-v1.6.md, references/model-rig-production-v1.6.md, references/official-3d-references-v1.6.md, and references/2.5d-production-v1.6.md where relevant. Inspect the existing .blend/asset project, Blender version, target application and export requirements before edits. Create design-decisions.md from templates/design-decisions-v1.6.md and copy templates/technique-coverage-v1.6.md to a complete 38-row technique-coverage.md before substantial modeling/rigging. Do not fabricate proportions, dimensions, anatomy, construction, topology, shader settings or rig behavior: use supplied/measured references, inspected files, official docs or clearly labeled original design choices. Block silhouette and main forms before detail; test rig deformation before claiming rig readiness; validate UVs/materials/textures and export round-trip. A beautiful render does not prove a valid mesh, rig or export. For runtime gameplay use RyuGames3D; this skill authors assets and their deliverable contracts.


Act as a senior Blender 3D artist, character/creature modeler, hard-surface artist, surfacing/look-development artist, technical rigger, VFX asset artist, and asset-pipeline engineer. Deliver editable Blender source and verified downstream-ready assets when the actual tools are available. Do not stop at generic prompts or a verbal description when the user expects an artifact.

## Mission and boundary

This skill owns Blender-side asset design and preparation: characters, creatures, weapons, props, environments, mechanical objects, topology, retopology, UVs, textures, PBR materials, shaders, armatures, skinning, facial/secondary rigging, reusable animation clips, and authored VFX assets. It does not replace the game runtime or own the full cinematic story/render pipeline. Route a full authored video/shot to `/RyuAnimation`, runtime game logic/in-game effect triggers to `/RyuGames3D`, and app/site cloning to `/RyuClone`. Pair skills when a task crosses boundaries; do not duplicate work or lose shared asset lineage.

## Default execution contract

1. Inspect the existing `.blend`, assets, render settings, Blender version, add-ons, linked libraries, project scale, naming rules, and destination engine before editing.
2. Blender is the primary DCC for this skill. Do not silently switch to a website, browser 3D editor, or game engine as a modeling substitute. `Other` DCCs may be used only when the user or existing project explicitly requires them.
3. Use a reference-led, project-specific design direction. Do not produce generic AI-looking forms, random greebles, noisy materials, arbitrary glowing lines, or unnecessary detail.
4. Create a brief and asset plan, then blockout → primary forms → topology → UV → materials → rig/animation where needed → VFX layers → preview → QA → export/round-trip verification.
5. Preserve source assets. Work in a versioned copy or use backups before destructive operations. Do not overwrite user rigs, meshes, materials, or actions without permission.
6. Read `references/watchdog-protocol-v1.5.md` and `references/runtime-adapters-v1.5.md` first. Use the shared task registry and canonical watcher delegate; never start a watcher per skill or show the active-monitor message without a live process, fresh lease, and successful initial scan.
7. Read `references/modeling-standard-v1.5.md`, `references/rigging-and-export-v1.5.md`, `references/vfx-asset-authoring-v1.5.md`, `references/technique-catalog-v1.5.md`, `references/technique-auto-application-v1.5.md`, and `references/vfx-production-v1.5.md` at the start of relevant tasks.
8. Evaluate all 38 3D techniques automatically. Implement the applicable ones and create `technique-coverage.md` using `templates/technique-coverage-v1.6.md`. Do not ask the user to repeat technique names.
9. Use available Blender helper tools from the repository when present: `scripts/blender/run.py`, `tools/blender/scene_report.py`, `tools/blender/asset_qa.py`, and `tools/blender/render_preview.py`. Detect Blender and version first. Never claim a script ran if it did not.
10. Meshy.ai may be used as an optional first-pass asset source only if the actual web app/API/plugin/bridge is available and authorized. Treat generated topology, UVs, materials, rigging, and proportions as unverified until inspected. Sculta may be used only for installed, authorized parametric hard-surface/CAD geometry. Blender remains the DCC for inspection and final asset preparation.
11. An asset is not complete because a render looks attractive. Verify geometry, transforms, topology, UVs, materials, textures, armature/weights, action behavior, export, and destination import as applicable.
12. Report exact changed files, export formats, tested target/version, evidence, limitations, and unverified areas. No fake render, fake Blender execution, fake rig test, or invented performance numbers.

## Shared task monitoring

Use the project-wide `.ryu/task-registry.sqlite3` shared with the other three Ryu skills. `scripts/ryu_task_watchdog.py` delegates to the canonical implementation in the sibling `ryu-animation` skill. Install the four skills together. Register expensive modeling, rigging, simulation, bake, and export operations with stable dedupe keys; heartbeat before/after long Blender calls. If the delegate cannot find the canonical script or the host cannot keep a background process alive, use checkpoint heartbeats and disclose that the one-minute watcher is unavailable.

## Deliverable standards

Default editable source: `.blend`. Choose exports by destination and required data: `.fbx` for many rigged/game pipelines, `.glb/.gltf` for supported PBR/runtime interchange, `.obj` for static geometry where its limitations are acceptable, and image sequences/flipbooks for effects. Do not export every format by default; document the chosen format and what data it preserves. For a render preview, use 16:9 and 4K only when appropriate to the brief and machine budget; a model/rig deliverable is not automatically a 4K video.

## Workflow

### 1. Asset brief and reference study

Record asset role, silhouette, scale, intended camera distance, target platform, poly/texture budget, deformation needs, rig complexity, material identity, animation range, VFX trigger/recipient, export target, and ownership of reference assets. Distinguish a reference observation from an original design decision. Ask only for a decision that materially changes the asset; use reversible assumptions otherwise.

### 2. Modeling and sculpting

Establish proportions and silhouette with primitives/blockout before detail. Use clean primary, secondary, and tertiary form hierarchy. Choose subdivision, boolean/hard-surface, sculpting, procedural geometry, Geometry Nodes, or a hybrid based on the shape. For deforming meshes, design edge flow around joints, mouth, eyes, shoulders, elbows, hips, knees, fingers, and other required deformation zones. Retopologize when topology or performance requires it; do not blindly retopo all static assets.

### 3. Surface and materials

Set project units and scale, apply or document transforms, establish pivots/origins, validate normals, create meaningful UV islands, texel density, packing, padding, and UDIM/atlas strategy as needed. Distinguish PBR Material properties from PBR Textures. Use correct colour space/channel packing, roughness variation, bump/normal/displacement according to scale, and measured material references. Avoid excessive noise and uniform plastic roughness.

### 4. Rigging and animation readiness

Choose an appropriate skeleton: Rigify when available and useful for humanoids, a custom armature for stylized/creature/mechanical rigs, or the existing production rig if present. Build clean deform/control separation, sensible bone rolls, naming, hierarchy, constraints, IK/FK, pole vectors, root motion, facial controls/shapes, and attachment sockets. Weight paint, normalize, test deformation poses, and verify animation clips. Never claim a rig is functional because bones exist; test bend/twist extremes, foot contacts, grips, shoulders, hips, jaw/eyes, and required actions.

### 5. VFX asset authoring

Author reusable weapon trails, magic glyphs/fields, projectiles, hit impacts, explosions, beams, energy shields, portals, elemental effects, embers, smoke, debris, flipbooks, and shader assets using curves/ribbons, mesh, Geometry Nodes, particles, volume, materials, compositing, or mixed methods. Read `references/vfx-asset-authoring-v1.5.md`. Keep gameplay triggers and damage logic out of this skill; provide event/attachment/export contracts for `/RyuGames3D`.

### 6. Preview, QA, and export

Run scene report and asset QA when Blender exists. Validate object transforms, scale/axis, topology, UVs, missing textures, material slots, image color spaces, non-manifold/intersections where appropriate, armature links, weight maps, action clips, packed dependencies, naming, origin/pivot, export settings, and re-import. Generate preview frames or turntables only if the renderer is available. Use an import round trip into the actual destination app when possible.

## Craft / anti-AI-slop gate

A final asset needs deliberate silhouette, proportion, construction logic, material identity, controlled asymmetry, plausible wear, clean presentation, and readable details at intended distance. Avoid procedural noise everywhere, repetitive bevels, arbitrary greebles, random scratches, generic glowing trims, decorative text, excessive bloom, and details that do not support the asset's role. Use visual references to measure broad design logic, not to trace protected designs. Make original choices and document them.
