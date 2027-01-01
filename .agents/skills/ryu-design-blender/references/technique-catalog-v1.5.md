# RyuDesignBlender — 38-technique catalog

This skill automatically evaluates the 28 original techniques plus all 10 supplemental techniques. Detailed general explanations are in `docs/TECHNIQUE-EXPANSION-v1.5.md`; the original 28 are preserved in the RyuAnimation/RyuGames3D catalogs and the project matrix. The 38 entries are listed here so this skill can be installed independently.

## Original 28

1. **Idle motion** — layered breathing, sway, gaze, accessories and loop continuity for asset turntables or rig tests.
2. **Camera orbit** — controlled turntable/camera rig with stable up vector and collision-aware framing.
3. **Reaction beat** — staged anticipation, contact, peak, hold and recovery for rig/effect previews.
4. **Camera shake** — bounded impact camera layer for presentation previews, not baked into reusable asset geometry.
5. **Lightning flicker** — seeded light/energy timing tied to bolt events.
6. **Shot variation** — asset showcase angles and detail inserts, while preserving a neutral QA view.
7. **PBR material** — physically coherent shader response and material IDs.
8. **Reflection** — choose ray/probe/planar or shader approximation appropriate to preview/export.
9. **Volumetric light** — atmosphere for effect preview when it improves scale; profile render cost.
10. **Particle system** — reusable event particles with lifecycle, emission and cleanup.
11. **Procedural geometry** — parameterized mesh/curve/Geometry Nodes with stable topology and seeds.
12. **PBR textures** — UV-driven base colour, roughness, metallic, normal, AO, height, emission and masks; validate colour-space/channel packing.
13. **Atmospheric scattering** — scene-scale haze/light depth in showcase/effect previews.
14. **Volumetric clouds** — cloud volume or layered fallback for environment assets.
15. **GPU particles** — use only when supported and useful; otherwise cache or instance/flipbook.
16. **Motion blur** — preview/render setting for fast movement; check trails and silhouette.
17. **Easing** — designed interpolation for rig/effect state transitions.
18. **Spring** — damped secondary response on accessories, chains, antennae or stylized controls.
19. **Squash & Stretch** — stylized deformation with volume and topology safeguards.
20. **Follow-through** — delayed secondary parts following primary motion.
21. **Stagger** — deterministic delayed waves across bones, panels, particles or tentacles.
22. **Floating** — bounded hover/drift for levitating assets and magic effects.
23. **Sprite** — billboard/flipbook texture output with alpha and pivot metadata.
24. **Motion trail** — finite history ribbon/geometry trail, not an unbounded particle leak.
25. **Procedural instancing** — efficient repeated geometry with stable seeds and culling awareness.
26. **Planar reflections** — selected mirror/water preview with awareness of extra render cost.
27. **Emissive bloom** — emissive shader plus a separate post-process bloom response.
28. **Color grading** — controlled display transform and colour balance for previews/compositing.

## Ten supplemental techniques (IDs S01–S10)

S01. **Procedural Noise** — layered, seeded noise for masks, surface variation, displacement and effect modulation; avoid tiling and unstable frame noise.
S02. **Softbox Key Light** — broad area-light key/fill/rim for form readability, with source size/distance/angle and highlight control.
S03. **Bump Mapping** — height-driven shading-normal perturbation; distinguish bump, normal maps and true displacement.
S04. **Instance Scattering** — density-/mask-driven placement of repeated assets with stable seed, orientation, scale and overlap checks; distinct from efficient instancing.
S05. **Roughness Variation** — layered scale-appropriate roughness masks that preserve material identity rather than random speckle.
S06. **Water Refraction** — transmission, IOR, Fresnel, absorption/depth and renderer-appropriate refraction/caustic approximations.
S07. **Practical Lights** — visible fixtures paired with matching light contribution; keep emissive mesh and light source connected.
S08. **Volumetric Steam** — localized volume density, buoyancy/advection, turbulence, lighting, cache and low-cost flipbook fallback.
S09. **Depth of Field** — lens/focus/aperture control for asset showcases; do not conceal model defects.
S10. **Bloom + Color Grade** — coordinated but separate bloom threshold and shot-level exposure/tonemapping/grade pass.

## Selection rule

Every task evaluates all 38; only relevant techniques are applied. Model/rig tasks may use camera/lighting/post effects only for previews, while the actual asset requirements remain topology, UVs, materials, rigging, deformation, and export. Effect tasks should use the VFX asset guide. Record status/evidence for every entry in `technique-coverage.md`.
