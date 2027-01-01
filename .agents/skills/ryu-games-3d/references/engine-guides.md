# RyuGames3D — engine adaptation

Inspect the actual engine and version. These notes are patterns, not a claim of installed dependencies.

## Unity

- Check `ProjectSettings/ProjectVersion.txt`, package manifest, render pipeline asset, active input package, and build target.
- Respect Built-in/URP/HDRP differences. Verify Cinemachine, Input System, Timeline, VFX Graph, Shader Graph, and other packages exist before referencing them.
- Prefer a single clear ownership model for player movement (CharacterController, Rigidbody, or custom motor). Do not mix transform teleportation with physics movement casually.
- Use Profiler/Frame Debugger/Memory Profiler where available. Pool frequent effects and validate IL2CPP/platform build when requested.

## Unreal Engine

- Inspect `.uproject`, engine version, modules, plugins, target configuration, and renderer settings.
- Use Enhanced Input, CharacterMovement, Gameplay Framework, Animation Blueprint/Control Rig, Niagara, materials, and Sequencer where compatible and enabled.
- Use Lumen, Nanite, Virtual Shadow Maps, hardware ray tracing, and Movie Render Queue only with target support and measured cost.
- Compile after reflected C++/module changes; inspect logs and run an actual packaged build where possible.

## Godot

- Inspect `project.godot`, engine version, renderer, autoloads, scene/node conventions, and input actions.
- Use CharacterBody3D/RigidBody3D according to movement/physics needs; avoid mixing ownership. Use AnimationTree/AnimationPlayer, GPUParticles3D, MultiMeshInstance3D, and navigation features only where supported by the version/renderer.
- Test Forward+, Mobile, or Compatibility renderer limitations explicitly.

## Three.js / web game

- Inspect package manifest, lockfile, exact Three.js version, bundler, and browser target.
- Use a fixed or semi-fixed simulation timestep for physics/gameplay as needed and interpolate rendering; use delta time for non-physics motion.
- Use instancing, LOD, frustum culling, texture compression, and careful resource disposal. Confirm WebGL/WebGPU support; keep fallback behavior when WebGPU is unavailable.
- A Three.js scene is not automatically a complete game: implement input, state, interactions, UI, persistence as needed, and build/run scripts.

## Blender Game assets / cinematic bridge

Blender is a DCC tool, not by itself a typical runtime game engine. Use it to author models, rigs, textures, animation clips, procedural assets, and cinematic output; export/import to the chosen runtime engine and validate scale, axes, materials, skeleton, collision, and animation retargeting.

## Selection rule

Prefer the active project stack. For a new project, choose based on target (browser, mobile, console, desktop), developer constraints, desired visual fidelity, and install availability. Do not make the user maintain multiple engines unless explicitly requested.
