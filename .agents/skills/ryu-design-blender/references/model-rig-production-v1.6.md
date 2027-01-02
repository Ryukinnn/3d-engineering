# Blender modeling, rigging and asset production — v1.6.0

Blender is the primary DCC. Other tools may help only if installed and authorized; their outputs must be inspected in Blender or the destination pipeline. Meshy/Sculta are optional. Generated geometry is not production-ready by default.

## Asset brief
Record role, camera/distance, silhouette, measured or approximate dimensions, scale, material, deformation, animation, attachments, export target, budgets and reference ownership. Separate visible evidence from hidden construction. If dimensions are not measured/supplied, label them approximate; never invent exact measurements.

## Modeling sequence
1. Gather authorized references; create proportion/orthographic views where useful.
2. Block silhouette and major masses.
3. Confirm proportions, balance, function and camera read.
4. Build primary forms and construction logic.
5. Add secondary parts only where object construction supports them.
6. Refine bevels, shading, normals and material boundaries.
7. Add tertiary details only after primary forms are approved.
8. Build retopo/LOD/collision variants only for real downstream needs.
9. Run mesh, transform, naming and visual QA before polish/export.

## Character and creature
Use landmarks and reference views for the intended species/style. Avoid generic human proportions on non-human subjects. Plan loops for shoulders, elbows, wrists, hips, knees, ankles, fingers, mouth, eyes and deformation zones. Use quads where subdivision/deformation benefits; static planar areas may use inspected triangles/ngons. Retopologize to silhouette, deformation and platform density. Test neutral and extreme pose silhouettes before trusting the model.

## UV, texture and shading
Choose unique UV, atlas, trim, tileable or UDIM by destination. Check texel density, padding, seams, orientation, tangent basis, mirroring and overlap. Set correct image color space and packed channels. Distinguish shader setup, texture inputs, bump, tangent normal and geometry displacement. Test neutral, key/rim and grazing light plus destination renderer. Avoid noise overuse, uniform roughness, generic metal trim and random scratches.

## Rigging and skinning
Choose Rigify, custom armature, production rig or mechanical constraints only after checking availability/suitability. Plan root, deform chains, controls, IK targets, pole vectors, attachments and face controls. Set rest pose, bone roll, naming, parent hierarchy, local axes, constraints and limits. Weight paint/normalize and inspect influence count and stray groups. Test bend/twist/crouch/reach/grip/foot plant/facial extremes and shoulder/hip/elbow/knee/wrist/neck volume. Add corrective shapes/secondary bones where defects justify. Confirm root motion, sockets, grip points, action names and export compatibility.

## Export and round trip
Choose FBX, glTF/GLB or other format for the receiver and supported data. Record axes, units, scale, transforms, pivots, armature, weights, materials, texture paths, clips and compression. Import to the destination or a clean test project and inspect. An export file alone does not prove successful delivery.
