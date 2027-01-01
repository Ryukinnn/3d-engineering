# RyuAnimation — engine/tool adaptation

These are decision patterns, not claims that tools are installed. Inspect project markers and versions before generating API-specific code.

## Blender

- Detect `.blend`, Blender executable, project Python scripts, and add-ons. Query the installed version before using version-sensitive APIs.
- Use Python data API for repeatable object/material/camera/animation creation; prefer Actions/NLA or the existing animation architecture.
- Use Geometry Nodes for repeatable procedural geometry/scattering/instancing when suitable.
- Inspect render engine, device, color management, active camera, frame range, linked libraries, output path, and texture paths. Render a test still and short range before full output.
- Save a new version before large destructive modifications.

## Three.js / WebGL / WebGPU

- Inspect `package.json`, lockfile, exact Three.js version, build scripts, and browser target. Never invent package APIs.
- Use delta time for runtime animation; use absolute time for seekable timeline clips. Prefer animation tracks/mixers for authored clips and separate controllers for procedural camera/effects.
- Confirm renderer color space, tone mapping, shadows, transparency, postprocessing, and GPU capabilities. WebGPU must not be assumed; provide WebGL or lower-cost fallback if relevant.
- Dispose geometries, materials, textures, render targets, and event listeners on teardown. Avoid allocations inside hot loops.

## Unity

- Inspect editor version, render pipeline (Built-in/URP/HDRP), packages, input system, and animation architecture.
- Use Animator/Timeline/Cinemachine/Particle System/VFX Graph only when available and compatible with the project's pipeline/version.
- Check shader variants, post stack, reflection probes, planar/reflection camera costs, volume support, and mobile fallbacks.
- Use delta time or fixed time appropriately; pool repeated transient effects.

## Unreal Engine

- Inspect engine version, renderer, project modules, and enabled plugins. Use Sequencer for cinematic timing, Control Rig for rig logic, Niagara for effects, and material instances for tunable PBR where present.
- Treat Lumen, Nanite, Virtual Shadow Maps, Movie Render Queue, and hardware ray tracing as capability-dependent rather than defaults. Provide a lower-cost fallback.
- Compile after changing reflected C++ types/modules; validate Blueprint references and render settings.

## Godot

- Inspect version, renderer (Forward+, Mobile, Compatibility), input architecture, and scene conventions.
- Use AnimationPlayer/AnimationTree for authored clips, Skeleton3D for rigs, GPUParticles3D for compatible particle workloads, and MultiMeshInstance3D for repeated meshes where supported.
- Validate shader/volume/reflection differences across renderers and mobile constraints.

## Engine selection

- Editable character/cinematic scene: choose an available DCC/render pipeline.
- Browser-based 3D animation: choose the existing web stack or a small Three.js setup.
- Installable interactive game: route to `ryu-games-3d` and use an actual game engine or browser runtime.
- Do not generate unrelated parallel implementations unless requested.
