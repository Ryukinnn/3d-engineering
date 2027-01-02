# RyuAnimation Impact Animation System — v1.7.0

## Scope and mandatory behavior

This is the authored-animation system for strikes, hits, collisions, falls, heavy landings, blasts, knockback, breakage, collapse and other forceful contact. It extends (and does not replace) the 38 general 3D techniques.

RyuAnimation must read this reference and evaluate all 16 techniques for every animation task. When an impact event is in scope, the 16 techniques are one coordinated production stack, not an optional menu: implement all of them in actual scene/timeline artifacts by default. A prompt, storyboard label, TODO, unused asset or generic explosion is not implementation.

For genuinely non-impact tasks (quiet dialogue, idle loop, product turntable, etc.), evaluate all 16 and document why the stack is not activated. Do not inject a destructive event into an unrelated animation. Explicit user constraints remain authoritative.

For each impact task:
1. Copy the impact-sequence-brief-v1.7.md and impact-sequence-coverage-v1.7.md templates into the task workspace. Keep the general 38-technique technique-coverage.md separate.
2. Define one shared event: ID, contact frame/time, world-space origin, receiver normal, force direction, source, receiver, scene scale, known/estimated masses and materials, and stable seed. Label estimates; never invent measured physics.
3. Implement all 16 layers and connect them to this shared event. Use native simulations when available; otherwise use deterministic keyframed, procedural, mesh, shader or composited equivalents that are actually visible and wired into the shot.
4. Record scene object, rig, timeline track, simulation/system, frame range, key parameters and verification evidence for each row. The default impact-task target is 16/16 APPLIED. If the brief explicitly forbids a layer or a required receiver cannot reasonably exist, record a specific exception and attempted alternative.
5. Stagger the layers according to the event's propagation and material response. Do not make all effects peak on one frame or use one layer as a false substitute for another.
6. Inspect the full shot at playback speed; scrub contact, propagation, break, secondary contact and settle frames; verify cache/replay stability and visible evidence.

Agent Skills do not install a physics engine, enable plugins, grant permissions, or guarantee that a host can run a DCC. Inspect the actual environment and disclose blocked/unrun work.

## 16 techniques — purpose, implementation and verification

### 01. Impact Animation
**Purpose:** the main cause-to-contact event.
**Implement:** block source trajectory and receiver; define approach, contact point/normal, pivot, contact timing, penetration limit, recoil and follow-through. Use authored key poses for character action and actual force/impulse APIs for physics-driven objects.
**Verify:** source reaches receiver, contact reads in silhouette, no unexplained gap, interpenetration, foot slide or frame-rate-dependent timing.

### 02. Impact Reaction
**Purpose:** macro response of the struck receiver/structure, distinct from a character's hit acting.
**Implement:** event-linked local compression/flex, recoil, vibration, structural motion and settling. Use shape keys, deformers, constraints, rigid bodies, material masks or layered keys appropriate to the material.
**Verify:** response begins at contact, is strongest near the contact region and attenuates coherently; rigid materials do not deform without justification.

### 03. Hit Reaction
**Purpose:** direct character/creature performance after being struck.
**Implement:** animate the struck body part, then distribute recoil through torso, head/gaze, limbs, support foot, balance and recovery. Respect force side/direction, rig limits and contact constraints.
**Verify:** pose reads without audio, the body does not move as one rigid block by accident, center of mass/support make sense, and recovery is continuous.

### 04. Anticipation & Follow-Through
**Purpose:** prepare the viewer before contact and preserve momentum afterward.
**Implement:** preload, compression, counter-rotation, weight shift or wind-up; after contact, allow the source and loose parts to overshoot/recoil and settle. Keep anticipation story-motivated and follow-through compatible with contact.
**Verify:** buildup and aftermath are readable; no part snaps to rest or violates a planted contact without cause.

### 05. Force & Weight Animation
**Purpose:** communicate mass, momentum, leverage and braking.
**Implement:** use scene scale, estimated/known mass, center of mass, contact point, torque arm, acceleration, friction, restitution and damping. Distinguish applied force/impulse from direct velocity assignment; label artistic approximations.
**Verify:** heavy/light objects respond differently, direction/rotation follow contact geometry, and no object gains unexplained energy.

### 06. Secondary Motion
**Purpose:** delayed motion of connected parts.
**Implement:** layer head, hair, cloth, straps, armor, tails, fingers, weapon attachments, cables and loose panels after primary motion. Use rig controls, damped springs, simulation or deterministic curves with plausible stiffness and phase delay.
**Verify:** secondary motion follows rather than leads the main action, respects collision and settles without jitter/perpetual oscillation.

### 07. Camera Shake
**Purpose:** communicate impact magnitude without obscuring action.
**Implement:** keep the clean camera separate; add a bounded event impulse with fast attack and controlled decay. Weight translation/rotation by event direction and camera distance; blend exactly back to the clean transform.
**Verify:** framing/horizon remain readable, no camera penetration occurs, overlaps are controlled, and the unshaken transform is restored.

### 08. Shockwave Effect
**Purpose:** visible expanding spatial front from the contact.
**Implement:** create a ring, shell, mesh band, particle front or volume boundary oriented to the receiver normal; animate radius, thickness, opacity and falloff.
**Verify:** correct origin and scale, plausible intersection with geometry, no fade pop. This visible shell is separate from pressure-wave distortion.

### 09. Environmental Interaction
**Purpose:** show the surrounding set responding to the event.
**Implement:** connect the event to floor dust, foliage, hanging objects, cloth, cables, surface particles, lights, props, contact marks or local illumination using collision/force triggers, masks, constraints or keys.
**Verify:** elements react when the front/contact reaches them; unaffected areas remain stable; particles respect obstacles/ground where required.

### 10. Debris Simulation
**Purpose:** motion of fragments after something has broken.
**Implement:** create controlled fragments with varied size, mass, pivot and collision proxies; simulate gravity, collision, friction, spin and settling, then cache/bake. Deterministic keyed trajectories are acceptable when they retain collision/landing logic.
**Verify:** fragments originate at the break, do not tunnel or visibly overlap, collide with surfaces and settle. This is post-break motion, not the structural break itself.

### 11. Dust Explosion
**Purpose:** airborne dust from impact, friction or breakage.
**Implement:** use gas simulation, GPU/CPU particles, sprite/volume cards or a deterministic hybrid. Build a dense contact puff, broader slower cloud and fine suspended particles only when scale/camera justify them; inherit event direction then respond to gravity, buoyancy, airflow and collision.
**Verify:** starts at contact, matches material/scale and visibility, and does not read as an unrelated spherical cloud. Mineral dust is not fire/smoke without a combustion cause.

### 12. Ground Cracking
**Purpose:** fracture propagation through the receiving ground/surface.
**Implement:** prepare a breakable patch or pre-fractured surface; reveal cracks from the contact point using mesh seams, geometry, decals, displacement or a shader mask. Add displaced plates only when material/energy justify it. If there is no ground, adapt the fracture to the actual receiver (wall, platform, ice, glass, etc.).
**Verify:** cracks originate at contact, stay attached, avoid z-fighting/floating and match material construction. Do not use arbitrary decorative spokes.

### 13. Pressure Wave Distortion
**Purpose:** transient optical warp as a pressure front passes the view.
**Implement:** use a refraction/distortion material, screen-space UV offset, heat-haze vector field or transparent mesh driven by the shared event and a moving radial mask.
**Verify:** background bends only while the front passes; no permanent offset, rectangular edge, excessive aberration or unrelated warping. It is an optical cue unless a validated fluid/acoustic solver exists.

### 14. Object Displacement
**Purpose:** impulse-driven movement of nearby loose props.
**Implement:** select eligible movable objects by layers, distance and event radius; apply direction-aware impulses at meaningful points so torque can occur. Scale by known mass/distance where supported. Keep static architecture fixed unless structural failure is intended.
**Verify:** only eligible props move, mass response is coherent, objects collide/settle, and duplicate event triggers do not apply the impulse twice.

### 15. Destruction Simulation
**Purpose:** structural separation/breakup of the parent object.
**Implement:** prepare fracture-ready geometry, interior faces/materials, clusters/constraints, break thresholds/strain and event trigger. Use native fracture tools (such as Chaos Geometry Collections) or pre-fractured meshes plus rigid-body constraints in another tool.
**Verify:** the structure breaks at the intended region/order, pieces release from connected structure, interior faces render correctly and simulation is stable/repeatable.

### 16. Secondary Impact Effect
**Purpose:** smaller events caused when debris, the target or displaced props hit another surface after the main event.
**Implement:** derive a child event from an actual collision or authored landing marker. Trigger a scaled contact flash, dust, sparks, fragments, sound (when available) or micro camera impulse according to material and speed. Link child event to parent and cap recursion.
**Verify:** each effect has a visible cause/contact, occurs after impact, is properly scaled and does not duplicate during scrubbing/replay.

## Shared event and choreography

Keep character keys, rigid bodies, particles, cracks, distortion and camera tied to one event record:

    impact_event:
      id: impact_01
      time_or_frame: <contact time>
      origin: <world-space contact point>
      normal: <receiver surface normal>
      force_direction: <approach / impulse direction>
      source: <striker or falling object>
      receiver: <character / prop / structure / surface>
      scene_scale: <measured or clearly approximate>
      mass_and_material_notes: <known values or labeled estimates>
      deterministic_seed: <stable seed>

| Phase | Required coordination |
|---|---|
| Preload | Impact Animation, Hit Reaction, Anticipation & Follow-Through, Force & Weight Animation, Secondary Motion, Camera Shake |
| Contact | Impact Animation, Impact Reaction, Hit Reaction, Environmental Interaction, Ground Cracking, Destruction Simulation |
| Propagation | Camera Shake, Shockwave Effect, Environmental Interaction, Dust Explosion, Pressure Wave Distortion, Object Displacement |
| Break and travel | Anticipation & Follow-Through, Force & Weight Animation, Secondary Motion, Environmental Interaction, Debris Simulation, Dust Explosion, Object Displacement, Destruction Simulation |
| Secondary contacts | Impact Reaction, Shockwave Effect, Environmental Interaction, Debris Simulation, Dust Explosion, Object Displacement, Secondary Impact Effect |
| Settle | Anticipation & Follow-Through, Force & Weight Animation, Secondary Motion, Camera Shake, Debris Simulation, Dust Explosion, Object Displacement, Secondary Impact Effect |

These are phases, not instructions to peak every effect simultaneously. Timing depends on scale, mass, material, camera distance and style.

## Tool adapters

### Blender
Use armatures/actions/NLA, constraints and shape keys for authored motion/reaction; Rigid Body World for props/fragments; particles, Geometry Nodes and/or gas domains for debris/dust. Rigid bodies move/rotate objects but do not deform meshes, so cracking and structural fracture need separate geometry/deformation authoring. Use separate materials for the shockwave shell and refraction. Bake/cache required simulations and verify after save/reopen.

### Unreal Engine
Use Control Rig/Sequencer for authored performance and timing; Chaos Geometry Collections and Physics Fields for supported fracture/strain/force behavior; Niagara for debris/impact particles and Niagara Fluids for supported gas simulation; Camera Shake assets/sequence shakes as a separate camera layer. Verify engine version, plugins, collision, mass, field setup and cached sequence.

### Unity
Use the project's animation/timeline stack for hit acting; Rigidbody, collision contacts and force/impulse APIs for movable props; pre-fractured meshes/constraints or an installed destruction tool for breakup; particle systems or Visual Effect Graph for debris/dust; separate material/shader layer for shockwave/refraction. Do not assume Cinemachine or VFX Graph is installed.

### Godot
Use AnimationPlayer/AnimationTree for authored motion; RigidBody3D and impulses for movable fragments/props; pre-fractured meshes and explicit collision shapes for destruction; GPUParticles3D or CPU particles for dust/debris; separate camera and shader layers for shake/distortion. Do not assume a built-in destruction solver.

## Physics, determinism and acceptance

Inspect scene scale/units before force, collision thickness, particle size or shake choices. Prefer simple collision proxies, stable seeds, fixed event times and baked caches. Do not describe direct velocity assignment as mass-accurate force. Keep counts within the actual render/runtime budget. Do not count one generic explosion system as shockwave, dust, debris, cracks, displacement and destruction.

A final impact coverage sheet must have 16 final statuses, no PENDING rows, and object/track/system plus evidence for every APPLIED technique. Inspect the full shot, contact and settling frames, collision/tunneling, particle grounding, camera return, fracture timing, secondary-collision causality and playback/cache repeatability.
