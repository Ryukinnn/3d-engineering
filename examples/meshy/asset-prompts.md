# Meshy.ai prompt templates — Ryu 3D AI Skills

These are starting prompts. Replace bracketed values with the project's style, asset role, and technical target. Generated assets must still pass the Blender and target-engine checks in the relevant skill. A prompt cannot guarantee topology, polycount, clean UVs, deformation quality, or export fidelity.

## 1. Character intended for rigging

```text
Create a [style] 3D [character description] for [cinematic/game genre].
Full body, clear readable silhouette, anatomically coherent proportions, symmetrical neutral A-pose (or T-pose when required), arms separated slightly from torso, legs separated, hands and feet clearly formed, no intersecting limbs, no hidden joints, no base pedestal, no floor, no extra props fused to the body.
Design must support later skeletal rigging and animation. Keep clothing/accessories as separate logical elements when possible.
Surface: [material description]. Palette: [palette].
Intended camera distance: [close-up / medium / gameplay third-person / distant].
Target: [cinematic hero / real-time game], target platform: [platform], desired topology/triangle budget: [budget].
Deliver a clean, complete 3D asset with usable UVs and texture maps where supported.
```

**After generation:** check limb separation and joint placement; remesh/retopologize if required; inspect UVs and materials; auto-rig only if the character type is supported; test shoulder, hip, elbow, knee, wrist, and ankle deformation in Blender.

## 2. Game prop / hard-surface asset

```text
Create a [style] 3D [prop name and purpose] for a [game genre] game.
Primary silhouette: [shape]. Dimensions/proportions: [approximate scale]. Interaction: [static / pickup / hinged / animated / destructible].
Use a clean, readable silhouette and coherent hard-surface construction. Keep moving parts separate with sensible pivots/origins. Avoid hidden internal geometry, floating details, thin fragile pieces, and unnecessary micro-detail.
Materials: [metal / painted metal / rubber / glass / wood etc.], with physically plausible roughness and metallic response.
Target: [platform] at [camera distance]. Desired triangle budget: [budget], texture resolution: [resolution], material count: [count].
Provide UVs and PBR texture maps where supported.
```

**After generation:** separate/repair moving parts in Blender, set hinge/grip pivots, create collision proxies, check normals and UVs, and produce LODs when needed.

## 3. Environment piece / modular asset

```text
Create a [style] modular 3D [environment piece] for a [environment type].
The asset must fit a modular kit: dimensions [x/y/z], snap increments [value], consistent origin at [pivot convention], consistent scale, and clean boundaries on all connection faces.
Silhouette and detail level should read at [camera distance]. Avoid accidental gaps, hidden geometry, and protrusions that prevent modular alignment.
Materials: [material set], palette: [palette]. Target platform: [platform], desired triangle budget: [budget], texture resolution: [resolution].
Provide UVs and PBR maps where supported.
```

**After generation:** test kit alignment in Blender, verify real dimensions and pivots, generate collision separately, and validate adjacent modules in the game engine.

## 4. Texture / material direction

```text
Create PBR surface textures for [asset/material identity].
Material identity: [painted steel / worn leather / stone / ceramic / fabric etc.].
Surface condition: [new / lightly worn / heavily weathered]. Pattern scale: [micro / medium / large]. Avoid baked lighting, cast shadows, directional highlights, perspective, text, logos, and borders.
Provide the maps supported by the workflow: Base Color, Roughness, Metallic, Normal, Ambient Occlusion, Height/Displacement, and Emissive where needed. Keep map details physically plausible and consistent.
Target UV scale and resolution: [details]. Target renderer/engine: [target].
```

**PBR note:** Base Color is a color map; roughness, metallic, AO, height, and normal are data maps. Set the correct color space and channel mapping in Blender and again in the target engine. Do not bake shadows/highlights into Base Color unless a stylized, intentionally baked look is requested.

## 5. Rig and motion request

Use only when Meshy exposes rigging/animation for the selected asset type:

```text
Rig this [humanoid / quadruped / supported character type] using a clean, predictable skeleton suitable for [Blender / target engine]. Preserve the intended rest pose and scale. Ensure joints align with anatomy, feet/hands are correctly placed, and the skeleton is suitable for retargeting where supported.
For the motion [walk / run / idle / jump / action], keep the root-motion convention [in-place / root motion] explicit and preserve contact where possible.
```

**After generation:** inspect bone hierarchy, rest pose, scale, axes, weights, root motion, and animation range. A generated walk cycle is not a complete character performance; add authored reactions, facial motion, follow-through, and timing in Blender when required.

## Asset handoff record

For each generated asset, record:

- Asset name and role
- Source prompt and reference files
- Meshy workflow/model/task reference when available
- Export format and original file path
- Blender version and cleanup steps
- Mesh/triangle count, UV sets, material slots, texture map list
- Skeleton/root-motion details and tested animation clips
- Target-engine import settings and test result
- License/plan and redistribution/commercial-use status
- Known defects or unverified areas
