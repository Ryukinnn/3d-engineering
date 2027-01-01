# Blender-to-game-engine asset bridge

Use Blender as the digital content creation (DCC) and asset-preparation stage. Use Unity, Unreal, Godot, Three.js/WebGPU, or the project's actual runtime for gameplay, physics, input, UI execution, navigation, networking, and packaging. Blender is not the game runtime.

## Production responsibilities

- Inspect and prepare meshes, pivots, transforms, normals, UVs, materials, texture maps, armatures, weights, animation clips, and root motion.
- Create LODs and collision proxies, validate modular seams, prepare lightmap UVs if the engine requires them, and separate render geometry from physics geometry.
- Use Geometry Nodes or procedural instancing for authoring repeated assets, but export an engine-supported representation and check instance realization/instancing behavior.
- Bake high-frequency detail into normal/AO/curvature/ID maps where appropriate; validate the result in the target shader.
- Prepare game-ready animation clips with explicit naming, frame ranges, loop flags, root-motion policy, and export settings.

## Export contract

Before export, record:

1. Target engine and exact version; interchange format and exporter version.
2. Unit scale, forward/up axes, root/pivot convention, transforms, and collection/object inclusion rules.
3. Mesh count, vertex/triangle budget, LOD levels, material slots, texture resolution/compression, color-space flags, and channel packing.
4. Skeleton hierarchy, bone naming, bind/rest pose, weights, clip ranges, sample rate, root motion, and retargeting assumptions.
5. Collision mesh naming and generation policy; keep collision simplified and independent from visual detail.
6. Required shader features and explicit fallbacks for unsupported transmission, clearcoat, anisotropy, parallax, planar reflections, or volume effects.

Export one representative asset first. Re-import it and inspect orientation, scale, pivots, normals, UVs, material slots, texture paths, skeleton, weights, and animation playback. A successful export command is not proof that the engine import is correct.

## Performance-oriented modeling

- Set budgets from the target device, camera distance, and visible asset count—not from a universal polygon target.
- Use LODs, impostors, occlusion/frustum culling, instancing, texture atlases/arrays, mesh simplification, and streamed assets where appropriate.
- Avoid applying expensive subdivision, booleans, displacement, or heavy simulation to every runtime object.
- Profile actual imported content; Blender scene complexity is not a reliable substitute for runtime draw-call, memory, shader, or GPU measurements.
- Keep source meshes and editable `.blend` files separate from optimized runtime exports.

## Included headless Blender tools

When this repository is present, `scripts/blender/run.py` can run the included scene report, asset QA, and preview renderer in Blender background mode. These helpers are intentionally small and do not replace target-engine import tests. Use `--require-pass` only when the report's warnings should block the pipeline. See `tools/blender/README.md`.

## Animation and gameplay boundary

Use `/RyuAnimation` for authored cinematic performances, trailers, and offline video. Use `/RyuGames3D` for runtime animation state, locomotion, input response, physics ownership, hit reactions, and gameplay feedback. Share prepared assets and animation clips, but do not let a cinematic root-motion system override a runtime controller without an explicit handoff design.
