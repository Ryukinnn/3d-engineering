# Modeling standard — RyuDesignBlender v1.5

## Form and topology

- Define silhouette, proportion, anatomy/function, and camera scale before detail.
- Separate primary, secondary, and tertiary forms. The main read must survive a flat silhouette and a small thumbnail.
- Use quads where deformation/subdivision benefits; triangles/ngons may be acceptable on flat, static, non-deforming areas after inspection. Do not state that every model must be all-quads.
- Use support loops/bevels with consistent physical widths; weighted normals/custom normals only after bevel and shading structure are clean.
- Boolean workflows should remain non-destructive until topology and bevel transitions are checked. Apply modifiers only when the downstream pipeline requires it.
- For sculpted characters/creatures, preserve anatomy landmarks and deformation volume; retopo around joints and facial loops where animation requires it.
- For hard-surface props/weapons, establish construction logic: separate materials/parts, fasteners, seams, thickness, assembly direction, and plausible edge treatment. Avoid arbitrary greebles.

## Transform, scale, origin, and naming

- Set scene units, forward/up axes, asset scale, object origins/pivots, and naming before export.
- Separate mesh origin from armature root where needed. Place weapon grip, muzzle, blade origin, pivot, and attachment points deliberately.
- Apply rotation/scale only when consistent with rig/animation conventions. Record unapplied transforms if they are intentional.
- Name objects, collections, materials, images, armatures, actions, bones, and sockets predictably. Avoid relying on default names like Cube.001 in final assets.

## UV and texturing

- Choose UV layout by asset use: unique UV, trim sheet, atlas, UDIM, tileable, or procedural material.
- Check texel density, padding, seams, distortion, mirroring, and tangent basis. Use non-overlapping UVs where baked unique maps require it; allow intentional overlaps only when maps and engine pipeline support them.
- Tag colour data versus non-colour data correctly. Normal/roughness/metallic/AO/height masks are generally non-colour data; verify importer settings.
- Distinguish bump (shading normal perturbation), tangent/object-space normal maps, and true displacement.

## Character-specific checks

- Test neutral, extreme, twist, crouch, reach, grip, foot plant, facial extremes, and required locomotion poses.
- Inspect shoulder/hip volume, elbows/knees, wrist/ankle twist, fingers, neck, jaw, eyelids, and deformation at camera distance.
- Do not hide poor weighting with a render pose. Correct topology/weights or use corrective shapes/pose-space deformation where required.

## Static prop and weapon checks

- Inspect silhouette, bevel consistency, material separation, mechanical plausibility, grip/handle dimensions, attachment sockets, and collision proxy needs.
- Keep render mesh and collision mesh separate where useful. Include LOD/collision only when downstream needs them.

## Anti-generic detail

Use reference boards, a project-specific material palette, hierarchy, and function. Every seam, greeble, scratch, emissive stripe, or label must have a design/functional reason. Do not solve weak forms by adding noise or decorative detail.
