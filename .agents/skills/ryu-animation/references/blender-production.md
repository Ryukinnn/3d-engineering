# Blender production workflow

Use this reference when Blender is the available DCC for modeling, scene assembly, rigging, animation, simulations, look development, rendering, or video editing. Blender is a production application, not a guarantee that a task can be executed: detect the installed binary, version, enabled extensions, render devices, and project state first.

## 1. Inspect the environment and protect the source

1. Locate Blender from `BLENDER_EXE` or `PATH`; record the version with `blender --version`.
2. Confirm whether the task targets a saved `.blend` file or a live session with unsaved changes. A background process opens the saved file and cannot see unsaved UI edits.
3. Inspect the scene, active view layer, collections, object transforms, unit scale, cameras, render engine, frame range, output settings, asset libraries, linked data, external images, and add-ons/extensions.
4. Save a versioned working copy before operations that modify the scene. Do not overwrite the source file or silently apply transforms, modifiers, or destructive topology changes.
5. Check the installed Blender version before using version-specific APIs. The upstream Blender Skills project currently documents Blender 5.2 LTS and 5.3 workflows; this repository's helper scripts intentionally use a smaller, version-conscious subset of the Python API.

When this repository is available, use `scripts/blender/run.py` to discover Blender and execute the included headless audit/render tools. See `tools/blender/README.md`. If Blender is not installed or cannot be launched, provide the Python script or precise manual steps and mark execution as not run.

## 2. Modeling and scene construction

Choose the representation before modeling: deforming character, rigid prop, hard-surface assembly, environment kit, terrain, foliage, or procedural set dressing. Build the silhouette first, then primary forms, then secondary and micro detail. Use bevel/weighted-normal/boolean workflows for suitable hard surfaces; use sculpting and multiresolution where organic forms justify them. Avoid dense geometry when normal maps, displacement, or instancing would be more efficient.

Keep scene organization editable: meaningful collection names, object names, origins, units, parent relationships, and reusable linked assets. Keep procedural parameters exposed. For Geometry Nodes and procedural instancing, seed random placement, expose density/scale/variation controls, separate render instances from collision geometry, and make generation reproducible.

## 3. Retopology, UVs, textures, and baking

- Select topology for deformation, silhouette, or shading requirements; do not optimize only for polygon count.
- Check non-manifold edges, normals, degenerate faces, intersections, thin features, and deformation edge flow.
- Unwrap with deliberate seams and consistent texel density; preserve intentional overlaps and document them.
- Separate color textures from data maps. Base Color is color-managed; roughness, metallic, normal, AO, masks, and most packed data are non-color data.
- Verify normal-map tangent convention and bit depth. Confirm channel packing against the target shader/importer; never assume every engine uses the same ORM layout.
- Bake only after high/low correspondence, cage, ray distance, object transforms, and color-space settings are validated. Inspect bake artifacts before exporting.
- Record texture dimensions, formats, compression, mipmap expectations, and missing external files.

## 4. Materials and look development

Use Principled BSDF or the target physically based shader as the baseline unless the art direction requires another model. Keep shader parameters and source texture maps distinct. Establish neutral lighting and exposure before judging roughness, metalness, or normal strength. Add decals, wear, layered shaders, transmission, clearcoat, or stylized NPR treatment only when required by the visual brief and the target renderer supports it.

For a cinematic, build the lighting hierarchy from key/fill/rim and practical sources; then environment, atmosphere, volume, reflection, and compositing. Use the correct view transform and display settings for the delivery target. Save the look-development setup as editable nodes and record the renderer and version.

## 5. Character, rigging, and facial performance

Audit the source skeleton, rest pose, axes, bone roll, naming, constraints, root-motion convention, and current animation actions before changing a rig. Prefer the existing control rig. If Rigify or another rigging add-on is used, verify that the add-on is present and the generated rig is compatible with the project version.

Test skin weights and deformation at shoulders, hips, elbows, knees, wrists, ankles, jaw, and extreme poses. Use corrective shape keys where needed. Keep facial shape keys, visemes, and corrective shapes named and testable. Check clothing/hair penetration across representative poses. Do not report a rig as ready based only on a successful armature creation.

## 6. Animation and motion

Use key poses and blocking before spline polish. Refine spacing, arcs, anticipation, contact, weight, overlap, and secondary motion in the Graph Editor/F-curves and NLA where appropriate. Keep root motion, in-place locomotion, body acting, face, accessories, camera, and effects separable. Check loop boundaries, action frame ranges, interpolation, subframe evaluation, and exported clip timing.

Use Blender simulation for rigid bodies, cloth, fluid, particles, and hair only when the simulation is controllable and the cache can be reproduced. Cache/bake before final rendering when deterministic frame seeking is required. Record cache location and invalidation assumptions.

## 7. Camera, rendering, compositing, and editing

Audit focal length/FOV, sensor fit, clipping, depth of field, safe areas, camera path, frame range, frame rate, color management, and output path. Render low-resolution previews before final quality. Use frame sequences for long or fragile jobs so interrupted work can resume and individual frames can be checked.

For final review, inspect first/last frames, key poses, brightest/darkest frames, motion extremes, contact frames, transitions, alpha edges, simulation caches, and representative frames throughout the sequence. Validate output dimensions, frame count, frame rate, codec/container, audio synchronization, and decode/playback. A completed Blender render is not automatically an edited or encoded final video.

## 8. Export and round-trip verification

Choose GLB/glTF, FBX, USD, or another interchange format based on the target engine and the features that must survive. Before batch export, export one representative asset and re-import it into a clean scene or the actual target engine. Compare scale, axes, pivot, mesh count, triangle count, normals, UVs, material slots, texture paths, skeleton, weights, root motion, action ranges, and animation playback. Keep source `.blend` files and runtime exports separate.

## 9. Capability map adapted from Blender Skills

Keep these work domains inside the existing `/RyuAnimation` workflow rather than creating additional slash commands:

- scene inspection, units, collections, links, and libraries;
- hard-surface modeling, sculpting, retopology, and UV layout;
- PBR materials, texture baking, decals, and surface wear;
- Geometry Nodes, procedural environments, terrain, and instancing;
- character rigging, facial shape keys, animation retargeting, clothing, hair, and secondary simulation;
- camera framing, lighting/look development, EEVEE/Cycles rendering, compositing, stylized NPR, weather, and video editing;
- asset QA, game optimization, export pipelines, and pipeline automation.

The upstream project documents a broader set of specialized Blender skills and headless tools. This repository incorporates the workflow patterns relevant to its two domains; it does not bundle or claim to reproduce the upstream project's complete 28-skill/45-tool implementation.
