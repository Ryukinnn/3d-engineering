# Ryu 3D Engineering — 38-technique expansion (v1.5.0)

This release preserves all 28 unique techniques from the original matrix and adds the 10 techniques supplied in the user's reference image. The count is **28 core + 10 supplemental = 38 catalog entries**. Related entries remain separately documented when they solve different authoring problems.

## A. Original 28 techniques — preserved

1. Idle motion
2. Camera orbit
3. Reaction beat
4. Camera shake
5. Lightning flicker
6. Shot variation
7. PBR material
8. Reflection
9. Volumetric light
10. Particle system
11. Procedural geometry
12. PBR textures
13. Atmospheric scattering
14. Volumetric clouds
15. GPU particles
16. Motion blur
17. Easing
18. Spring
19. Squash & Stretch
20. Follow-through
21. Stagger
22. Floating
23. Sprite
24. Motion trail
25. Procedural instancing
26. Planar reflections
27. Emissive bloom
28. Color grading

The historical source list contained 29 numbered items because PBR Textures appeared twice. It remains one authoring domain, distinct from PBR Material.

## B. Ten supplemental techniques from the supplied image

### S01 — Procedural Noise
- **Purpose:** create controlled, repeatable surface, density, displacement, mask, and motion variation without hand-painting every detail.
- **Methods:** Blender Noise/Voronoi/Musgrave-equivalent node workflows, layered fractal noise, domain warping, object/generated/UV coordinates, seeded sampling, animated coordinates or time parameters.
- **Controls:** scale/frequency, detail/octaves, roughness, lacunarity, distortion, seed, coordinate space, remap curve, animation speed, blend mode.
- **Quality checks:** no obvious tiling, no unstable frame-to-frame noise, no scale mismatch, no noise used to hide weak geometry or poor art direction. Bake or use stable object-space coordinates where needed.
- **Runtime notes:** prefer baked maps or inexpensive shader noise on constrained platforms; measure shader cost.

### S02 — Softbox Key Light
- **Purpose:** produce broad, controllable studio illumination and readable form on characters, props, product models, and hero assets.
- **Methods:** large area lights or engine equivalents; control apparent source size, distance, angle, orientation, and falloff. Build a deliberate key/fill/rim relationship rather than adding many arbitrary lights.
- **Controls:** emitter dimensions, intensity/exposure, colour temperature, angle, distance, fill ratio, rim separation, light linking where supported, flags/negative fill.
- **Quality checks:** readable silhouette, intentional specular shape, preserved highlight detail, no flat front-lighting, no unexplained shadow direction. Match lighting to the intended environment.

### S03 — Bump Mapping
- **Purpose:** add fine surface relief by perturbing shading normals without changing the base mesh silhouette.
- **Methods:** height-to-bump node/shader, correct distance/strength, midlevel, scale, and channel interpretation. Keep bump separate from tangent-space normal maps and true displacement.
- **Controls:** height source, distance, strength, midlevel, frequency, UV/object coordinates, mask, blend order.
- **Quality checks:** inspect grazing light, seams, scale, mirrored UVs, normal-map tangent conventions, and shadow silhouette. Use real displacement or geometry when silhouette/parallax requires it.

### S04 — Instance Scattering
- **Purpose:** distribute repeated assets across surfaces or volumes with intentional density, orientation, scale, and exclusion rules.
- **Methods:** point distribution / scatter, density masks, instance-on-points, surface-normal alignment, collection/library instances, seeded randomization, biome or zone masks, collision/overlap avoidance where required.
- **Controls:** density, spacing, seed, rotation range, scale range, slope limits, altitude, mask, orientation mode, exclusion radius, culling distance.
- **Quality checks:** no visible clumps unless art-directed, no floating/embedded assets, no identical repeated silhouettes, stable deterministic results, sensible draw calls and memory. Do not confuse the distribution system with the rendering optimization of Procedural Instancing.

### S05 — Roughness Variation
- **Purpose:** prevent physically plausible surfaces from looking uniformly synthetic by introducing scale-appropriate micro and macro roughness changes.
- **Methods:** layered roughness maps, procedural masks, curvature/AO-informed variation used carefully, object-space noise, hand-authored masks, packed texture channels.
- **Controls:** variation amplitude, frequency, mask contrast, map resolution, blend weights, material region masks.
- **Quality checks:** preserve material identity; avoid random speckle, excessive contrast, or roughness variation that contradicts wear, polish, coating, or wetness. Inspect under neutral and grazing light.

### S06 — Water Refraction
- **Purpose:** create believable transparent water, glass-like liquid, wet surfaces, and submerged views.
- **Methods:** transmission/refraction shader, plausible IOR (water is approximately 1.333 under ordinary visible-light conditions), Fresnel response, absorption/tint by thickness, surface normals, depth, screen-space refraction or ray-traced refraction when available, and restrained caustic approximation where true caustics are unavailable.
- **Controls:** IOR, transmission, roughness, absorption colour/distance, normal scale, depth, refraction quality, caustic intensity, screen-space fallback.
- **Quality checks:** inspect edge/Fresnel behaviour, object distortion, thickness, view angle, sorting, temporal stability, and target renderer support. Never claim physically exact refraction if the render pipeline uses a screen-space approximation.

### S07 — Practical Lights
- **Purpose:** visible light-emitting fixtures or sources that also contribute to scene illumination, grounding the lighting in the scene's objects.
- **Methods:** pair emissive geometry/materials with actual light emitters or engine-native area/point/spot lights. Match location, direction, intensity, colour, attenuation, and shadow behaviour. Keep emission and bloom conceptually separate.
- **Controls:** source geometry, emitter size, lumens/lux or engine exposure units, colour temperature, attenuation, flicker envelope, shadow quality, light linking.
- **Quality checks:** a visible lamp should plausibly illuminate nearby surfaces; avoid a glowing bulb with no light contribution or an invisible light with no motivated source.

### S08 — Volumetric Steam
- **Purpose:** create localized steam, mist, hot breath, vents, atmospheric plumes, and condensation cues.
- **Methods:** volume domains or volume shaders, procedural density, velocity/advection, turbulence, buoyancy/temperature cues, collision/obstacle interaction, light scattering, shadowing, cached simulation, or layered cards when real volumes are too expensive.
- **Controls:** density, anisotropy/phase, temperature/buoyancy, velocity, turbulence scale, lifetime, dissipation, emitter shape, light interaction, sample/step count.
- **Quality checks:** correct scale and motion, no opaque cotton-ball look, stable temporal noise, adequate contrast against background, no excessive volume sampling. Use a card/flipbook fallback where real-time volume cost is too high.

### S09 — Depth of Field
- **Purpose:** guide visual attention and create lens-consistent depth separation.
- **Methods:** camera focus distance, focal length, aperture/f-stop, sensor and bokeh settings in the offline renderer; depth-of-field/post-process settings in real-time engines.
- **Controls:** focus target/distance, focal length/FOV, aperture, sensor size, bokeh shape, near/far limits, transition speed for focus pulls.
- **Quality checks:** focus the subject at the action's important beat; avoid accidental focus hunting, unreadable gameplay, clipped silhouettes, or blur used to conceal low-quality assets. Provide gameplay accessibility/off settings where applicable.

### S10 — Bloom + Color Grade
- **Purpose:** a coordinated final look-development pass that controls highlight glow and shot-level colour relationships.
- **Methods:** keep emissive energy, bloom/glare threshold, exposure, display transform/tonemapping, contrast, saturation, white balance, and shot matching as distinct controllable stages. Use the renderer's supported view transform (for example AgX where configured), not a presumed universal transform.
- **Controls:** bloom threshold/knee/radius/intensity, exposure, white balance, lift/gamma/gain or equivalent, contrast, saturation, hue, vignette only when motivated.
- **Quality checks:** preserve highlight detail, neutral references, skin/material hue, UI readability, and shot continuity. Bloom must not replace illumination and colour grading must not hide incorrect material values.

## C. Relationship to the original catalog

- **Instance Scattering** and **Procedural Instancing** are related but not interchangeable: scattering determines where and how instances are distributed; procedural instancing determines how repeated geometry is represented/updated efficiently.
- **Bloom + Color Grade** is a combined look-development pass. It supplements, but does not replace, original **Emissive Bloom** and **Color Grading** entries.
- **Bump Mapping** is not the same as a tangent-space normal map or true displacement.
- **Procedural Noise** is a source pattern; it is not by itself a finished material, particle simulation, or VFX.
- **Softbox Key Light** and **Practical Lights** are distinct lighting approaches: controlled studio source versus motivated scene source.

## D. Usage across skills

| Skill | How the catalog is used |
|---|---|
| RyuAnimation | Evaluate all 38 entries for authored shots, look development, motion, lighting, atmosphere, simulation, and final render. |
| RyuGames3D | Evaluate all 38 for runtime relevance, gameplay readability, engine support, GPU/CPU cost, accessibility, and scalability. |
| RyuDesignBlender | Evaluate all 38 for modeling, surface authoring, rigging/animation-ready assets, procedural scenes, weapon/effect assets, and renderable previews. |
| RyuClone | Not applicable: this skill is for app/product reconstruction, not a 3D scene workflow. It uses its own feature/parity matrix. |

Do not force every technique into every project. Every item must be evaluated and assigned a reasoned status. A decorative technique added only to increase coverage is a quality failure.
