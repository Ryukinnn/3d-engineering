# 3D production methods — v1.6.0

Select professional methods by asset, shot, game, renderer, project maturity and platform. The 38-technique catalogue supplements these disciplines; it does not replace them.

## 1. Reference-led art direction
Translate the brief into purpose, audience, style, function, scale, target view/distance, animation, platform budget and acceptance criteria. Build a board from user-provided or authorized references. Record source, rights/owner, access date and the exact observation. Separate visible evidence from hidden technical facts: an image does not reveal topology, rig, shader, collision or behavior. Establish silhouette, proportion, shape language, material families, palette and detail hierarchy before decorative detail. Label original creative interpretation and use thumbnails, greyboxes, clay renders, animatics and pose tests to expose errors early.

## 2. Modeling and sculpting
Choose a method deliberately:
- Polygon/subdivision modeling for edge flow and forms requiring smooth subdivision or deformation.
- Hard-surface/non-destructive modeling with bevels, booleans, weighted normals, thickness and modifier stacks; inspect transitions before applying modifiers.
- Sculpting for organic volume, anatomy, surface rhythm and shape exploration; never use high-frequency detail to hide weak primary forms.
- Retopology only when deformation, UVs, shading, sculpt handoff or runtime budgets require it. Quads where deformation/subdivision benefits; inspect triangles/ngons on static planar areas.
- Geometry Nodes/procedural geometry with meaningful parameters, units, coordinate spaces, deterministic seeds and bounded counts.
- CAD/parametric tools only when exact dimensions or mechanical construction justify them; preserve Blender as the DCC handoff where required.

Set units, scale, origins, pivots, axes and names before detail/export. Validate silhouette at thumbnail and target camera. Every screw, seam, greeble, scratch, glow strip or label needs functional, construction, material or storytelling reason. Inspect normals, bevels, intersections, non-manifold edges, thickness and shading. Separate render mesh, deform topology, collision proxy and low-poly runtime mesh when useful. Do not blindly triangulate, remesh, decimate or apply modifiers.

## 3. UV, PBR, texture and bake
Choose unique UVs, trim sheets, atlases, UDIMs, tileables or procedural mapping by asset and destination. Inspect seams, distortion, padding, overlap policy, texel density, tangent basis and mip behavior. Tag color versus non-color data correctly; confirm actual importer rules. Keep PBR material setup (shader response/parameters) distinct from PBR texture authoring (per-pixel inputs/channel packing). Author only maps used by target shader. Distinguish bump (shading perturbation), normal map and true displacement. Bake only with suitable cages, ray distances and UVs; inspect skew, gradients, seams and artifacts. Test under neutral and grazing light; avoid uniform plastic gloss and noisy procedural texture.

## 4. Character and creature rigging
Record skeleton type, rest pose, scale, root, axes, actions, deformation zones, facial needs, attachments and target format. Check license/topology/compatibility before choosing autorig tools. Define root/body/deform/control/IK target/pole-vector/attachment hierarchy; consistent bone names, roll, parenting and local axes. Use FK for authored joint rotation and IK for end-effector/contact tasks; IK/FK blending only if useful. Set constraints, limits, drivers, space switching and stretch deliberately. Face controls may use shape keys/blendshapes, bones or a hybrid if supported. Species-specific rigs must fit quadrupeds, wings, tails, tentacles and mechanical forms; do not force a human skeleton onto them.

Normalize weights by target rules; remove stray groups and test influence count. Exercise joint extremes, twists, crouch, reach, grips, foot plants, shoulders/hips, elbows/knees, wrists/ankles, neck/jaw/eyes and required poses. Use corrective shapes or secondary bones when defects justify them. Verify root motion, foot contacts, sockets and attachment transforms. A skeleton in the scene is not a working rig; validate the action and exported result.

## 5. Animation
Plan acting intent, beats and readable silhouette. Block key poses and timing; review spacing, arcs, weight, anticipation, overlap, follow-through, contacts, holds and recovery. Refine interpolation only after blocking reads. Separate body, face, gaze, hands, props, root, camera and effects where useful. Explicitly choose root-motion or in-place convention. Test foot sliding, ground contacts, hand/prop constraints and transitions. Use animation layers, state machines, blend spaces, additive animation, constraints, IK and retargeting according to the host. Confirm mapping, retarget pose and target skeleton; bone names alone do not guarantee quality. Use mocap only with authorized source and cleanup/retarget tools. Cache/bake simulations for repeatable frame seeking. For loops, compare first/last pose, velocity, rotation, contacts, camera and simulation state.

## 6. Real-time game production
Define player fantasy, core loop, states, movement, camera, world scale, input and hardware. Start with executable greybox: launch, movement, camera, collision, one interaction, feedback and reset/fail/recovery. Separate input, player, camera, state, physics, interactions, animation, UI, audio and save data using engine-native patterns. Use appropriate fixed physics updates; validate collision shapes, slopes, steps, ground checks, triggers, interaction range and moving platforms. Keep gameplay collision distinct from visual skeletal pose. Define nav bounds, agent size, avoidance, reachability and failure fallback. Profile CPU, GPU, memory, draw calls, overdraw, streaming, shader variants, physics and frame pacing on target tier. Use LOD, culling, instancing, compression and scalable VFX only where supported and measured. A source project is not a playable build until launched and critical path tested.

## 7. Lighting, camera and render
Set camera/lens/FOV, framing, clipping, focus and motion for the deliverable. Game cameras must preserve play readability; cinematic cameras must respect action geography and motivation. Establish exposure/color management before final material tuning. Match practical lights to visible sources; separate emissive surfaces, illumination and bloom. Select reflections by surface and budget (probes/environment, planar, screen-space, ray tracing or documented approximation). Use volumetrics, clouds, motion blur, DOF and grade only when useful and supported. Preview at target size/playback speed/hardware; still images conceal flicker, aliasing, temporal instability and frame spikes.

## 8. VFX and simulation
Specify cause, required read, silhouette, timing, scale, palette/material language, medium, target and budget. Layer only what the event needs. Prefer event-driven lifecycle and bounded/poolable systems in games; cache simulations for deterministic offline rendering. Preserve reproducible seeds and settings.

## 9. Interchange and handoff
Choose FBX, glTF/GLB or another format for the receiver. Check axis, units, scale, names, pivots, skeleton, weights, materials, texture paths, clips, frame rate, compression and shader support. glTF has defined PBR/skin/animation capabilities; formats have limits. Re-import to the destination or clean test scene and report lost data, shader substitution and limitations. Keep editable source and provenance/licensing records.
