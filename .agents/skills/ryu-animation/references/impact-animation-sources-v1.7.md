# Impact animation — official technical sources (v1.7.0)

Research snapshot: 2027-01-02. These are official application/vendor documentation. They describe capabilities and constraints; they do not prove a plugin, package, version or feature is installed/enabled in a user's project. Inspect the actual project and select matching version documentation.

## Blender
- [Rigid Body introduction — Blender 5.2](https://docs.blender.org/manual/en/5.2/physics/rigid_body/introduction.html) — rigid bodies simulate solid-object translation and rotation; they do not deform the mesh.
- [Rigid Body World — Blender 5.2](https://docs.blender.org/manual/en/5.2/physics/rigid_body/world.html) — active/passive bodies, substeps, solver iterations and cache/bake controls.
- [Physics baking](https://docs.blender.org/manual/en/latest/physics/baking.html) — caching calculated physics for repeatable playback/rendering.
- [Fluid domain settings — Blender 5.2](https://docs.blender.org/manual/en/5.2/physics/fluid/type/domain/settings.html) and [fluid cache](https://docs.blender.org/manual/en/5.2/physics/fluid/type/domain/cache.html) — gas/liquid domains, bounds and simulation caching.
- [Particle system introduction — Blender 5.2](https://docs.blender.org/manual/en/5.2/physics/particles/introduction.html) — velocity, gravity, force fields and collision interaction.

## Unreal Engine
- [Geometry Collections User Guide — UE 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/geometry-collections-user-guide?application_version=5.9) — fracture-ready Geometry Collection authoring.
- [Chaos Fields User Guide — UE 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/chaos-fields-user-guide-in-unreal-engine?application_version=5.9) — anchor, strain/force and sleep/disable fields.
- [Destruction Overview — UE 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/destruction-overview?application_version=5.9) — fracture constraints, clustering and environmental interactions.
- [Camera Shakes — UE 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/camera-shakes-in-unreal-engine?application_version=5.9) — CameraShakeBase, sequence/composite patterns and Sequencer.
- [Niagara Fluids — UE 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/niagara-fluids-in-unreal-engine?application_version=5.9) — real-time fire/smoke/gas and 2D/3D templates.

## Unity
- [Rigidbody — Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Rigidbody.html) — rigid-body movement and force APIs.
- [Rigidbody.AddExplosionForce — Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Rigidbody.AddExplosionForce.html) — radial force on active rigid bodies.
- [Collision — Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Collision.html) — contact points, relative velocity and collision impulse.
- [Cinemachine package — Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/Manual/com.unity.cinemachine.html) — package/version overview; check installed package and matching impulse docs.

## Godot
- [RigidBody3D — stable docs](https://docs.godotengine.org/en/stable/classes/class_rigidbody3d.html) — bodies moved by physics simulation and forces/impulses.
- [GPUParticles3D — stable docs](https://docs.godotengine.org/en/stable/classes/class_gpuparticles3d.html) — GPU particle emitter and process material.

## Cautions
- Native fracture, rigid-body, particle and camera systems have different semantics. Do not describe direct velocity assignment as mass-accurate force.
- Rigid-body simulation does not automatically create structural fracture or mesh deformation.
- A visible shockwave shell, pressure-wave material distortion, dust cloud and debris fragments are separate production layers.
- Cache requirements and deterministic behavior depend on the DCC/engine version and project configuration. Search snippets are discovery leads only; open the original source and record the exact section, version and access date in the task research log.
