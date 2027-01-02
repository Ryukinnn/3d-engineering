# Ryu 3D Skills — technique coverage matrix

There are 29 numbered list entries in the user's latest brief. Items 12 and 26 both say PBR texture and are represented as one shared map-authoring capability. This yields 28 unique techniques.

| User item | Technique | RyuAnimation | RyuGames3D | Main consideration |
|---:|---|:---:|:---:|---|
| 1 | Idle motion | Primary | Support | Layered secondary movement, loop continuity |
| 2 | Camera orbit | Primary | Primary | Target/yaw/pitch/distance, damping, collision |
| 3 | Reaction beat | Primary | Primary | Readable trigger, peak, hold, recovery |
| 4 | Camera shake | Primary | Support | Bounded event impulse, accessibility |
| 5 | Lightning flicker | Primary | Support | Seeded burst schedule; support practical lamp flicker too |
| 6 | Shot variation | Primary | Cutscene/replay | Motivated framing, continuity, axis |
| 7 | PBR material | Primary | Primary | Shader response and energy consistency |
| 8 | Reflection | Primary | Primary | Probe / SSR / ray trace / planar tradeoff |
| 9 | Volumetric light | Primary | Optional | Scattering, step count, depth, cost |
| 10 | Particle system | Primary | Primary | Emitter/lifetime/event lifecycle/pooling |
| 11 | Procedural geometry | Primary | Primary | Parameterized topology, UV, normals, seeds |
| 12 | PBR textures | Primary | Primary | Texture maps and import pipeline |
| 13 | Atmospheric scattering | Primary | Optional | Sky/haze and scene scale |
| 14 | Volumetric clouds | Primary | Optional | Cloud density, advection, volume/2.5D fallback |
| 15 | GPU particles | Primary | Optional | Compute support, high counts, fallback |
| 16 | Motion blur | Primary | Optional | Shutter/exposure, keep controls readable |
| 17 | Easing | Primary | Primary | Curves and timing without input lag |
| 18 | Spring | Primary | Primary | Damping, stable timestep, camera/object response |
| 19 | Squash & Stretch | Primary | Stylized only | Volume preservation and collider separation |
| 20 | Follow-through | Primary | Support | Secondary inertia and hierarchy |
| 21 | Stagger | Primary | Support | Deterministic offsets / waves |
| 22 | Floating | Primary | Support | Stable anchor and bounded drift |
| 23 | Sprite | Primary | Primary | Billboard, flipbook, alpha/sorting |
| 24 | Motion trail | Primary | Primary | Finite history, ribbon, lifetime, overdraw |
| 25 | Procedural instancing | Primary | Primary | Batching, stable placement, culling |
| 26 | PBR texture (duplicate) | Same as #12 | Same as #12 | Consolidated duplicate entry |
| 27 | Planar reflections | Primary | Optional | Selected mirror/water plane, extra render cost |
| 28 | Emissive bloom | Primary | Optional | HDR emissive + threshold, preserve readability |
| 29 | Color grading | Primary | Primary | Display transform, shot continuity, UI legibility |

## Domain distinction

- **RyuAnimation** uses techniques to serve authored motion, story beats, cinematic framing, temporal stability, and video/render quality.
- **RyuGames3D** uses techniques to serve player feedback, runtime camera/input, world systems, readability, platform performance, and packaging. It avoids costly cinematic effects unless they improve the playable experience.
- Both share the PBR material and PBR textures standards, but game workflows add compression, mipmaps, streaming/memory, shader variants, and quality tiers.

## PBR resolution

`PBR material` = how the surface responds to light.  
`PBR textures` = maps that provide per-pixel values to the material.

Keep authoring/import and shader configuration distinct. Validate the texture's color-space, channel, UV, tangent convention, compression, and mip behavior in the actual target engine.


## Integrated production capabilities

The original 29-item list remains intact (28 unique techniques after consolidating duplicate PBR texture entries). This integration adds deeper production and handoff capabilities without creating more skill entry points:

| Capability | RyuAnimation | RyuGames3D | Source of implementation guidance |
|---|---|---|---|
| Blender scene inspection and structured reports | Primary | Support | `tools/blender/scene_report.py` |
| Mesh/UV/material/texture/armature asset QA | Primary | Primary | `tools/blender/asset_qa.py` |
| Still and image-sequence preview rendering | Primary | Support | `tools/blender/render_preview.py` |
| Modeling, sculpting, retopology, UVs, baking, Geometry Nodes | Primary | Asset preparation | `references/blender-production.md` and `references/blender-runtime-bridge.md` |
| Rigging, facial shapes, clothing/hair, animation, simulation | Primary | Animation asset preparation | `references/blender-production.md` |
| LOD, collision proxy, export and round-trip checks | Asset handoff | Primary | `references/blender-runtime-bridge.md` |
| HTML/CSS/JS titles, captions, video edits, timeline finishing | Optional video finishing | Not a gameplay system | `references/hyperframes-video-bridge.md` |
| Menu/HUD/inventory visual exploration and design-to-engine handoff | Not primary | Optional UI design | `references/stitch-ui-bridge.md` |

HyperFrames and Stitch are optional integrations. Their absence must not block the core 3D animation or game-development workflows. Blender helper scripts are available when this repository is present and Blender itself is installed.

<!-- RYU_V1_4_MATRIX_START -->
## v1.6.0 evidence-gated implementation contract
Every 3D task evaluates all 38 techniques automatically: the original 28 unique techniques plus the 10 supplemental techniques below. The agent implements the applicable subset in project files and records `APPLIED`, `NOT_APPLICABLE`, `UNAVAILABLE`, or `DEFERRED` for every entry in a task-level `technique-coverage.md`, including implementation location, verification evidence, and reason/fallback. Users do not need to re-enter technique names. Irrelevant techniques are not forced, but must be explicitly evaluated and given a reason. `/RyuClone` uses a product feature/evidence matrix rather than the 3D technique catalogue. See `TECHNIQUE-EXECUTION-v1.6.md`, `3D-PRODUCTION-METHODS-v1.6.md`, `2.5D-PRODUCTION-v1.6.md`, and `OFFICIAL-3D-REFERENCES-v1.6.md` for stage gates, evidence, production methods and 2.5D workflows. The v1.5 files remain as historical expansion notes.
<!-- RYU_V1_4_MATRIX_END -->

<!-- RYU_V1_5_TECHNIQUE_EXPANSION_START -->

## v1.5.0 supplemental techniques — 10 additional entries

All original 28 unique techniques above remain intact. These ten entries are added from the user's supplied reference image. Their stable supplemental IDs are S01–S10 so they do not collide with the historical source matrix row 29 (Color grading). The total catalogue is 38 unique techniques. Similar-sounding techniques remain separately documented when they solve different authoring problems.

See [`TECHNIQUE-EXPANSION-v1.5.md`](TECHNIQUE-EXPANSION-v1.5.md) for purpose, controls, implementation, validation and fallback details.

| Supplemental ID | Technique | Domain | Primary use |
|---|---|---|---|
| S01 | Procedural Noise | Shading / procedural patterns | Stable masks, surface variation, displacement and effect modulation |
| S02 | Softbox Key Light | Lighting | Broad studio key/fill/rim and controlled specular form |
| S03 | Bump Mapping | Shading | Height-driven normal perturbation; distinct from normal maps and displacement |
| S04 | Instance Scattering | Procedural environment | Density/mask-driven distribution of repeated assets |
| S05 | Roughness Variation | PBR surfacing | Scale-appropriate micro/macro surface response variation |
| S06 | Water Refraction | Materials / optics | Transmission, IOR, Fresnel, absorption and renderer-specific refraction |
| S07 | Practical Lights | Lighting | Visible source geometry paired with motivated scene illumination |
| S08 | Volumetric Steam | Simulation / atmosphere | Localized buoyant steam, mist and vent plumes |
| S09 | Depth of Field | Camera / post | Lens-aware focal separation and attention control |
| S10 | Bloom + Color Grade | Post / look development | Separate bloom and shot-level colour/exposure finishing |

<!-- RYU_V1_5_TECHNIQUE_EXPANSION_END -->


## v1.7.0 — RyuAnimation impact-specific technique extension

The original 38 general 3D techniques remain unchanged. The following 16 techniques are an additional animation-specific set owned by RyuAnimation. They are evaluated for every authored animation task; impact-oriented scenes use all 16 as a coordinated stack by default. They are not globally forced into unrelated 3D assets, runtime games or product reconstruction.

| ID | Technique | Primary purpose | Key implementation/evidence |
|---:|---|---|---|
| I01 | Impact Animation | Main source-to-receiver contact event | Trajectory, contact point/normal, approach and recoil keys |
| I02 | Impact Reaction | Macro response of the struck receiver/structure | Local compression/flex, recoil, vibration and settle |
| I03 | Hit Reaction | Direct character/creature response | Rig poses, balance, gaze, support-foot and recovery |
| I04 | Anticipation & Follow-Through | Preload and post-contact inertia | Wind-up, weight shift, overshoot and delayed finish |
| I05 | Force & Weight Animation | Mass, momentum, leverage and braking | Mass/scale assumptions, impulse, torque and damping |
| I06 | Secondary Motion | Delayed connected-part movement | Rig/spring/simulation layers with collision limits |
| I07 | Camera Shake | Bounded camera response | Event-driven camera layer and return-to-baseline proof |
| I08 | Shockwave Effect | Visible spatially expanding front | Shell/ring/particle front with origin and propagation |
| I09 | Environmental Interaction | Contact with surrounding set/environment | Event-linked response, collision and surface interaction |
| I10 | Debris Simulation | Motion of released fragments | Rigid-body/keyframed fragments, collisions and settling |
| I11 | Dust Explosion | Airborne dust generated by impact/breakage | Gas/particle burst with scale, direction and dissipation |
| I12 | Ground Cracking | Fracture propagation through the receiving surface | Surface mesh/decal/displacement/animated crack evidence |
| I13 | Pressure Wave Distortion | Transient optical refraction/warp | Separate radial distortion material or screen-space layer |
| I14 | Object Displacement | Impulse-driven movement of loose props | Affected-object set, force/attenuation, collision and rest |
| I15 | Destruction Simulation | Structural breakup of the parent object | Fracture/constraints/strain and structural separation |
| I16 | Secondary Impact Effect | Effects caused by later fragment/prop contacts | Child event linked to an actual collision/landing |

See [Impact Animation v1.7.0](IMPACT-ANIMATION-v1.7.md) and the dedicated RyuAnimation templates. Keep the 38-technique coverage file and 16-technique impact coverage file separate.
