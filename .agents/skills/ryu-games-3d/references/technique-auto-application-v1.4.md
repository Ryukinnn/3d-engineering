# Automatic Application of the 28 Unique Techniques — v1.4.0

The source brief contains 29 numbered entries but 28 unique techniques because PBR Textures appears twice (original items 12 and 26). Track and implement PBR Textures once while retaining the original duplicate note in documentation.

## Required behavior for every substantive task

1. Read this policy and the skill's own technique catalogue before implementation. The animation skill reads `references/technique-catalog.md`; the game skill reads `references/technique-catalog-v1.4.md` plus its gameplay/rendering references. Do not depend on repository-root docs being installed alongside a portable skill.
2. Inspect the actual scene/gameplay, project, engine/DCC version, target platform, and available tools.
3. Evaluate all 28 unique techniques automatically. Do not ask the user to type technique names or choose from the technique list.
4. Implement every technique that materially improves the requested deliverable and is technically appropriate. A user should see useful techniques already built into the project, not only named in the plan.
5. Do not force irrelevant effects into a project. `NOT_APPLICABLE` must include a task-specific reason. If an engine feature is unavailable, test a practical fallback before using `UNAVAILABLE`. `DEFERRED` is allowed only because of a real scope, performance, or user constraint and must be disclosed.
6. A technique is `APPLIED` only if it changes a real scene, script, shader, material, camera, animation, asset, timeline, or engine setting. Mentioning it in prose or a TODO is not implementation.
7. Verify every `APPLIED` technique with a preview, frame inspection, playtest, import check, build, render, or automated test appropriate to the effect.
8. Create or update a task-level `technique-coverage.md` from `templates/technique-coverage.md` (or equivalent structured report). Include status, exact implementation location, and concrete verification evidence for every technique.
9. Before final handoff, inspect the coverage report. Continue implementation for applicable techniques accidentally left unapplied. Do not mark the task complete while required applicable techniques remain only in the plan.

## 28 unique techniques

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
12. PBR textures (covers original items 12 and 26)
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

## Skill-specific application

### Animation

Apply cinematic/acting and look-development techniques according to the shot: idle motion, camera orbit, reaction beats, camera shake, lightning timing, motivated shot variation, easing/spring, squash & stretch, follow-through, stagger, floating, trails, and appropriate rendering techniques. Use PBR materials and PBR texture maps as distinct but connected operations. Use volumetrics, clouds, GPU particles, reflections, motion blur, bloom, and grading only when they improve the story and remain stable through the frame range.

### Games

Apply techniques to actual runtime gameplay, camera, world systems, event feedback, assets, or quality tiers. Prioritize readability and performance. Use cinematic-only techniques in cutscenes/replays rather than disrupting control. If expensive features exceed the device budget, implement the best lower-cost fallback rather than silently omitting the visual intent.

## PBR distinction

- **PBR material:** shader/material response values and model (base color, metallic, roughness, normal response, AO, specular/F0 or IOR, emissive, supported clearcoat/transmission).
- **PBR textures:** actual maps and import/packing pipeline (base color, roughness, metallic, normal, AO, height, emissive, opacity/masks, UVs, color space, channel packing, bit depth, compression, mipmaps).

Do not merge the two into a single vague “PBR done” item. Correct shader setup with incorrect texture channel/color-space mapping is not complete, and correct maps wired to the wrong shader inputs are not complete.
