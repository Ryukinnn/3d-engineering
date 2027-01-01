# Rigging, deformation, animation and export — v1.5

## Rig planning

Record target skeleton, bone naming, root/pelvis convention, required motions, retargeting needs, facial requirements, attachment points, scale/axes, and destination engine before rigging. Preserve the rig already used by the project unless change is necessary and authorized.

## Rig construction

- Use Rigify for suitable humanoid rigs only when the add-on is installed and the project benefits from its metarig/control setup. Do not require it or assume it exists.
- For creatures, stylized characters, or mechanical objects, build/customize a skeleton to the intended deformation and motion, not a generic human rig.
- Separate control bones from deform bones when the rig needs animator controls. Set correct bone rolls, parent/constraint spaces, IK/FK switching, pole targets, stretch limits, and root motion.
- Establish weights with automatic weights only as a starting point; normalize, smooth and hand-correct. Inspect deformation at joint extremes.
- Add corrective shape keys or pose-space corrections when the base skinning cannot preserve volume/shape.
- Facial rigs may use shape keys, bones, drivers, or a hybrid. Verify eye aim, eyelids, jaw, lip corners, brows, and expression range if requested.
- Keep sockets/attachment bones for weapons, props, and VFX anchors. Name them and record their local axes.

## Animation readiness

- Create named Actions/NLA tracks for each clip; define frame rate, frame range, root-motion policy, loop behaviour, and additive/override intent.
- Check foot/hand contacts, root drift, trajectory, pose readability, interpolation, and clip start/end. A rigged character is not animation-ready until at least the requested test motion is evaluated.
- Use deterministic seeded procedural motion where procedural noise is involved. Do not create frame-random transforms that cannot be reproduced.

## Export matrix

| Format | Typical use | Common caveat |
|---|---|---|
| `.blend` | Editable master, rig controls, modifiers, node graphs, simulation source | Requires Blender; external assets/caches may need packing or relative paths |
| `.fbx` | Many DCC/game skeleton and animation pipelines | Axis, units, bone roll, leaf bones, action selection, smoothing/tangents, and material support vary by exporter/importer |
| `.glb/.gltf` | PBR static/rigged assets and animation where supported | Not all Blender nodes, constraints, simulations, or procedural systems translate; bake/convert before export |
| `.obj` | Static geometry interchange | No native armature animation; limited material and scene semantics |
| Flipbook/sequence | Runtime VFX or compositing | Requires alpha/color-space/frame-order/pivot metadata and destination material setup |

## Round-trip QA

1. Save the `.blend` master and list dependencies.
2. Export only required objects/actions/materials; document axis/unit/animation settings.
3. Re-import into a clean test file or target app.
4. Compare scale, orientation, pivot, mesh normals, UVs, materials, armature, bone names, animation clips, root motion, sockets, and alpha where applicable.
5. Record exporter/importer version and evidence in `asset-qa.md`.
