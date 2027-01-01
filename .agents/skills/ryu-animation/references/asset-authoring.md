# RyuAnimation — 3D asset authoring and rig readiness

Use this reference when the request includes creating or modifying a 3D model, environment, prop, character, material, UVs, or rig in addition to animation. The default preferred path is Meshy.ai for asset generation and Blender for inspection, cleanup, rigging, animation preparation, and rendering when those tools are accessible.


## Meshy.ai generation → Blender preparation

Use Meshy as an optional asset generator, not as an automatic quality guarantee. First decide whether the asset is a deforming character, rigid prop, environment piece, foliage/instance, or hero cinematic model. Generate with the intended style, silhouette, camera distance, scale cues, material intent, and downstream use stated explicitly. For characters, request a neutral, symmetrical A-pose or T-pose with clear limb separation when compatible with the design; avoid extreme pose, intersecting limbs, hidden joints, and loose accessories fused into the body when auto-rigging is expected.

When using Meshy, choose the available workflow that fits the job: text/image-to-3D for initial geometry, texturing for surface maps, remesh for topology/face-count adjustment, and rigging/animation only when the asset type and structure are supported. Humanoid and common quadruped rigs are more predictable than unusual creatures or props; treat generated rigs and preset motions as first-pass results that must be checked. Use a manual Blender rig for facial controls, tails, extra limbs, mechanical constraints, custom deformation, or hero performance that needs precise control.

Export a suitable interchange format for the next stage (commonly FBX for skeletal interchange, GLB/glTF for a compact material-aware exchange, or BLEND when opening directly in Blender is supported). Preserve textures and source files. Do not assume all formats preserve every material feature, rig control, animation layer, or procedural node.

In Blender, create a new version/copy and validate:

1. Units, scale, forward/up axes, origin/pivot, object transforms, and naming.
2. Mesh topology, normals, smoothing, non-manifold areas, intersections, hidden geometry, and deformation edge flow.
3. UV seams, texel density, material slots, texture paths, color spaces, channel packing, and normal-map convention.
4. Armature hierarchy, rest pose, bone axes/roll, weights, joint deformation, root motion, and clip frame ranges.
5. Whether the asset is still editable and whether the required animation can be authored without destructive repairs.

If Meshy cannot be accessed by the agent, do not pretend to have generated a model. Write a ready-to-use Meshy prompt and exact expected export/validation instructions, or build a procedural/modeling blockout in Blender if that better serves the request. Never expose, request the user to paste, or commit Meshy API credentials; use an approved secret manager/environment variable when automation is explicitly configured.

## Asset brief and reference integrity

- Identify silhouette, dimensions, material identity, style, level of detail, intended camera distance, and animation needs.
- Inspect supplied references and existing assets. Do not replace recognizable design details without permission.
- Track source, license, attribution requirements, and whether an asset may be redistributed.

## Modeling and topology

- Block primary silhouette and proportions before bevels, surface noise, or high-frequency detail.
- Choose topology for deformation and shading needs. Deforming characters need clean edge flow around joints and facial features; rigid props can use simpler topology.
- Apply or preserve scale/rotation according to the target DCC/engine conventions. Set origins and pivots at meaningful points (hinges, centers of mass, grip/contact points).
- Check normals, smoothing groups/custom normals, non-manifold edges where relevant, intersections, and shading artifacts.
- Build LODs or simplified render meshes when camera distance/runtime requires them.

## UV and texture readiness

- Plan UV seams for visibility and deformation; avoid accidental overlap unless intentionally using mirrored/reused UVs.
- Keep texel density consistent across assets of similar importance.
- Identify whether each map is color or data; record color-space, bit depth, channel packing, compression, and normal-map convention.
- Test maps on the actual target material/shader, not only in a texture viewer.

## Character rig and deformation

- Inspect skeleton hierarchy, naming, rest pose, bone roll/orientation, root-motion convention, and scale before adding animation.
- Use the existing rig controls where possible. Avoid a parallel rig unless the old one is unusable and a migration plan exists.
- Test extreme poses: shoulder/hip twist, elbow/knee bend, wrist/ankle rotation, jaw/eyes, and deformation extremes.
- Set deformation priorities: skinning/weights, corrective shapes, constraints, facial controls, and secondary simulations.
- Separate root motion from in-place motion and document which system owns locomotion.

## Export and interchange

- Confirm axis orientation, unit scale, skeleton naming, animation clip range, frame rate, root motion, material slots, texture paths, and embedded/external asset policy.
- Export a small round-trip test before batch export. Re-import and inspect scale, pivots, normals, material assignments, rig hierarchy, animation timing, and texture links.
- Keep source DCC files separate from exported runtime/render assets.


## Blender animation and render handoff

- Use Blender as the primary DCC for keyframe animation, rig controls, Graph Editor/F-curves, NLA layering, constraints, Geometry Nodes, particle/volume setup, lighting, compositing, and rendering when those features match the brief.
- Use keyframes and F-curves for authored timing; use constraints/rig controls for maintainable character motion; use procedural or simulated secondary motion only where it remains controllable and cacheable.
- Save an editable `.blend` source, keep external textures/assets in a predictable relative directory where practical, and deliver an exported video/image sequence separately. A `.blend` file alone is not a rendered video.
- For repeatable renders, make randomness seeded, bake/cache simulations when timeline scrubbing or farm rendering needs deterministic evaluation, and test representative frame ranges before final rendering.

## Verification

- Open the asset in the target application or engine.
- Inspect silhouette, pivot/origin, UVs, material slots, texture color space, deformation, and render at intended camera distance.
- State any untested import/export path clearly.
