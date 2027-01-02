# Official 3D production references — v1.6.0

Research snapshot: 2027-01-02. These are primary vendor/specification sources, not endorsements of one engine. Confirm the installed application version and use matching version-specific documentation before using an API or workflow. A reference page does not prove a feature is installed or enabled in the user's project.

## Blender
- [Armatures introduction (5.2 manual)](https://docs.blender.org/manual/en/5.2/animation/armatures/introduction.html) — skeletal bones and deformation.
- [Geometry Nodes introduction](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/introduction.html) — node-based geometry, curves, point clouds, volumes and instances.
- [UV unwrapping](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/introduction.html) — UV authoring.
- [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html) — PBR surface inputs.
- [Physics baking](https://docs.blender.org/manual/en/latest/physics/baking.html) — repeatable cached simulation.

## Unreal Engine / Epic
- [Animating with Control Rig](https://dev.epicgames.com/documentation/en-us/unreal-engine/animating-with-control-rig-in-unreal-engine) — Sequencer and procedural Animation Blueprint workflows.
- [Control Rig in Animation Blueprints](https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine) — procedural control in runtime graphs.
- [IK Rig](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine) — IK solvers/goals.
- [Animation Blueprints](https://dev.epicgames.com/documentation/unreal-engine/animation-blueprints-in-unreal-engine) — runtime animation graphs/state logic.
- [Sequencer animation](https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-animate-with-sequencer) — authored sequence workflow.
- [Paper 2D overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/2d-in-unreal-engine) — 2D and 2D/3D hybrid.
- [Paper 2D Flipbooks](https://dev.epicgames.com/documentation/unreal-engine/paper-2d-flipbooks-in-unreal-engine?lang=en-US) — frame assets and timing.
- [Niagara scalability](https://dev.epicgames.com/documentation/unreal-engine/scalability-and-best-practices-for-niagara) — system count, culling and per-platform budgets.

## Unity
- [Animation Rigging package (Unity 6.0)](https://docs.unity3d.com/6000.0/Documentation/Manual/com.unity.animation.rigging.html) — package overview; confirm package version in Package Manager.
- [Sprite Renderer component (Unity 6.0)](https://docs.unity3d.com/6000.0/Documentation/Manual/class-SpriteRenderer.html) — sprite rendering in scenes, including 3D projects.
- [Unity 6.0 manual](https://docs.unity3d.com/6000.0/Documentation/Manual/index.html) — use matching docs for cameras, lighting, physics, animation, rendering and optimization.

## Godot
- [2D in 3D](https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html) — fixed-camera hybrid scene with Sprite3D/AnimatedSprite3D.
- [Sprite3D](https://docs.godotengine.org/en/stable/classes/class_sprite3d.html) — texture/atlas in 3D.
- [AnimatedSprite3D](https://docs.godotengine.org/en/stable/classes/class_animatedsprite3d.html) — SpriteFrames animation in 3D.
- [AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html) — blending/transitions for 2D and 3D.
- [GPUParticles3D](https://docs.godotengine.org/en/stable/classes/class_gpuparticles3d.html) — 3D particle emitter.
- [Physics introduction](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html) — collision response and determinism caveats.

## Interchange standard
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — metallic-roughness PBR, texture semantics, skins and animation data. Format features do not guarantee identical renderer output.

## Use this index responsibly
1. Inspect installed version first; select official docs for that version.
2. Prefer stable/LTS/release docs over development or preview docs.
3. Record the exact page/section in design-decisions.md or technique-coverage.md.
4. Separate official feature capability from project availability (plugin, renderer, license, platform and permissions).
5. Recheck official docs when a page moves or an API may have changed; do not silently rely on deprecated examples.


## Real-world plausibility and physical reference research

- [Unreal Engine — Physical Lighting Units](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-physical-lighting-units-in-unreal-engine) — measurable units such as lux, candela, lumen, EV100 and nits. Use measured values only when scene context and project support are known.
- [Unreal Engine — Light a Scene](https://dev.epicgames.com/documentation/en-us/unreal-engine/artist-02-light-a-scene) — environment and localized sources such as sun/sky, bulbs, flashlights and area lights.
- [Khronos — Physically Based Rendering in glTF](https://www.khronos.org/gltf/pbr) — base color, metallic, roughness and normal-map concepts.
- [Khronos — glTF 2.0 Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — normative material model, texture semantics and color-space rules.
- [Godot — Sprite3D](https://docs.godotengine.org/en/stable/classes/class_sprite3d.html) and [AnimatedSprite3D](https://docs.godotengine.org/en/stable/classes/class_animatedsprite3d.html) — official 2D texture and frame-animation nodes in 3D.
- [Godot — 2D in 3D](https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html) — fixed-camera hybrid scenes, parallax, lighting and shadows.
- [Unreal Engine 5.9 — IK Rig](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-ik-rig) — solvers, pose adjustment and retargeting.
- [Unreal Engine 5.9 — Control Rig](https://dev.epicgames.com/documentation/unreal-engine/control-rig-in-unreal-engine) — in-engine rig authoring and animation workflows.

These are technical sources, not substitutes for subject-specific visual references. Research the exact object, creature, location, material or motion and record the original source and access date.


## Impact animation sources (v1.7.0)

See impact-animation-sources-v1.7.md for the dedicated official-source index covering Blender rigid bodies/fluids/cache, Unreal Chaos fracture/fields, Sequencer camera shakes and Niagara Fluids, Unity rigid-body forces/collision, and Godot rigid bodies/particles. Check project version and plugin state before depending on any feature.
