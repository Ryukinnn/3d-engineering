# RyuGames3D — 3D asset pipeline

Use when building or importing meshes, characters, environments, props, textures, rigs, or animation into a real-time game. Preferred path when available: Meshy.ai for initial asset generation → Blender for cleanup/authoring/animation preparation → the actual game engine for import validation, collision, LOD, and profiling.


## Meshy.ai → Blender → game engine workflow

### 1. Generate for the runtime target in Meshy

Before generating, define asset role (hero character, NPC, modular prop, environment, foliage, weapon, vehicle), target platform, camera distance, style, expected interaction/deformation, triangle/texture budget, material count, and whether the asset must be animated. Prefer clean silhouettes and a deliberate output scope over vague prompts such as “make a detailed game character.” For auto-rigging, use a neutral A-pose/T-pose with visible gaps between limbs and torso when appropriate.

Use Meshy text/image-to-3D to establish the first mesh, texturing to establish material maps, and remesh/topology adjustment when the initial mesh is unsuitable. Use generated rigging/motion presets as a starting point only. Confirm that the current Meshy workflow supports the asset class and plan/permissions before using a feature. Do not claim direct Meshy operations unless a web app, plugin, API, CLI, or MCP connection was actually used. If no connection exists, produce a precise Meshy generation prompt and manual handoff specification.

### 2. Prepare the asset in Blender

- Keep an untouched source export and work on a duplicate/versioned copy.
- Normalize units, forward/up orientation, scale, object origins/pivots, and naming.
- Inspect polygon count, topology, normals, tangents, UV overlap/stretch, material slots, texture references, and mesh intersections.
- Create a clean runtime mesh or LOD set where needed; do not blindly decimate a deforming character or silhouette-critical hero mesh.
- Build simple collision proxies separately from render meshes.
- For characters, inspect skeleton hierarchy, rest pose, weights, root-motion ownership, and extreme deformations. Add custom Blender rigging or corrective shapes if auto-rig output is not sufficient.
- Create a short test animation (idle, walk/turn, key interaction) and check deformation before exporting the full set.

### 3. Export and validate in the target engine

Choose a format based on the engine and required features (commonly FBX for skeletal/runtime pipelines, GLB/glTF for interoperable PBR asset exchange, or another format proven by the project). Verify axis/scale, pivots, material conversion, texture paths, skeleton mapping, animation clips, root motion, collision, LOD, and import settings. Test at the actual gameplay camera distance and on the target renderer/platform. Do not assume export format equivalence: confirm the features the project needs survived the round trip.

### 4. Protect credentials and provenance

Never put Meshy API keys/tokens in source files, logs, prompts, screenshots, or Git. Use approved environment variables or secret storage when a user has configured automation. Record source, generation method, license/plan constraints, and whether the asset may be redistributed commercially.

## Asset contract

Every runtime asset should have a documented scale, pivot, axis convention, collision strategy, material/texture requirements, LOD behavior, and ownership/license. Keep a predictable directory/naming convention and avoid silently changing source assets.

## Meshes and LOD

- Use high-detail source meshes only where silhouette, gameplay interaction, or camera distance justifies them.
- Create render LODs and collision meshes separately. Collision proxies should be simple and stable; avoid using dense render geometry as collider by default.
- Use correct normals/tangents, UVs, material slots, and mesh compression. Remove hidden/internal geometry where safe.
- Use static batching/instancing for repeated static objects; keep dynamic objects separate where transform updates or interactions require it.
- Validate pivot/origin for doors, weapons, pickup items, platforms, and movable props.

## Character and animation import

- Inspect skeleton hierarchy, bone names, rest pose, scale, root motion, animation clip ranges, and retarget profile.
- Confirm whether locomotion is root motion, in-place, or code-driven. Do not let controller and animation both translate the character root without an explicit blend strategy.
- Use animation states/blends for idle, locomotion, jump/fall, attack, hit reaction, interaction, and death where relevant.
- Validate hit reaction, follow-through, spring, squash/stretch, and idle motion without changing gameplay collider behavior accidentally.

## Texture and PBR import

- Keep PBR material setup separate from texture creation/import.
- Set texture color spaces and map types correctly; normal maps must use the target tangent convention.
- Choose compression, mipmaps, filtering, anisotropy, streaming, and resolution for platform memory and bandwidth.
- Use channel packing when supported by the engine and pipeline, but document packed channels.
- Inspect shader variants and platform fallbacks for material features.

## Procedural world content

- Generate with stable seeds and expose seed/debug controls.
- Separate visual generation, collision, navigation, and gameplay placement.
- Partition large worlds into chunks and use LOD/culling/streaming at boundaries.
- Limit colliders and interactive objects among repeated instances; visual density should not imply thousands of physics bodies.


## Blender animation clips for runtime

- Author/review character actions in Blender when that is the selected DCC, but design them around the target engine's retargeting/animation system.
- Separate in-place clips from root-motion clips and name them explicitly.
- Define consistent skeleton rest pose, frame rate, clip start/end, loop flags, action naming, and additive/base-layer expectations.
- Avoid Blender-only procedural setups that will not export (for example, unsupported Geometry Nodes, constraints, or modifiers) without baking or rebuilding them for the runtime.
- Bake only the data necessary for interchange; preserve the editable `.blend` source and the exported runtime asset separately.

## Import validation

- Confirm scale, forward/up axes, pivot, collision, materials, texture links, animation clips, root motion, LODs, and platform shader support.
- Re-import a test asset after changing export settings.
- Include provenance/license metadata for external asset packs and generated assets where applicable.
