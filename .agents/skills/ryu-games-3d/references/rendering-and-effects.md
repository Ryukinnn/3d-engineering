# RyuGames3D — real-time rendering and effects

## Rendering pipeline discovery

Before writing shaders or enabling effects, identify engine version, render pipeline, forward/deferred mode, HDR, antialiasing, volume/post system, shadow method, texture compression support, reflection capabilities, compute/GPU particle support, target hardware, and build quality tiers. Features differ substantially between pipelines and versions.

## PBR material vs PBR textures

### Material/shading layer (user item 7)
A PBR material defines how a surface responds to light. Establish base color, metallic, roughness, normal response, occlusion, emissive, and supported specular/F0 or IOR terms. Add clearcoat, sheen, transmission, or subsurface only when the material and pipeline require them. Test under neutral and representative game lighting. Avoid using metalness as a generic “shine” slider or using roughness to fake emission.

### Texture/map layer (user items 12 and 26)
Texture maps provide per-pixel values to the material. Use correct map semantics and import flags:

- Base color/albedo: color data, typically sRGB.
- Roughness/metallic/AO/height/masks: data maps, usually linear/non-color.
- Normal: vector data with correct tangent-space convention/channel orientation; import as normal map where required.
- Emissive: color map plus a calibrated emission multiplier.
- Opacity: define straight vs premultiplied alpha and sorting implications.

Check UV channel, texel density, channel packing, bit depth, mip generation, compression artifacts, anisotropic filtering, tiling, and memory budget. Do not assume a texture filename indicates its channel or color space.

## Reflection selection

- **Reflection probes/environment maps:** broad, low-cost approximation; update/bake policy and parallax limitations must be understood.
- **Screen-space reflections:** reflect only data visible on screen; expect missing off-screen objects and temporal artifacts.
- **Ray tracing:** higher fidelity with hardware/renderer and performance requirements; never assume supported.
- **Planar reflections:** suitable for a selected mirror/water plane; may require extra scene render, clip plane, and careful recursion/update control.

Use roughness to fade or soften reflections appropriately. Provide probe/baked fallback for low-end devices. Test movement and off-screen reflected objects.

## Volumetric light, atmosphere, and clouds

Volumetric light and fog add depth but can cost many pixel samples. Keep volume bounds tight, choose quality by target, and watch temporal noise/ghosting. Atmospheric scattering is a world-scale sky/haze problem; match sun direction, scene scale, horizon, and color management. Volumetric clouds require a decision between a native high-end volume, layered low-cost cloud cards/2.5D field, and sky texture. Use stable world-space coordinates and wind advection; do not recalculate stochastic noise inconsistently each frame.

## Particle systems and GPU particles

Use CPU/native particle systems when counts are modest or particles need complex collision/events. Use GPU particles for high counts with simple data-parallel motion when the renderer supports them. Profile actual cost: GPU simulation can be a poor choice for small systems, bandwidth-heavy effects, or devices without compute support. Pool CPU instances, cap spawn rate, cap lifetime, reduce overdraw, and use distance/quality tiers.

## Procedural geometry and instancing

Generate topology, normals, tangents, UVs, LOD, and collision intentionally. Prefer instancing for many repeated objects; group by material and update infrequently. Use stable seeds. Provide editor/debug visualizations for generated bounds, colliders, seeds, culling cells, and instance counts.

## Motion rendering and post

- Motion blur should preserve aiming, platforming, readable silhouettes, and UI. Offer a toggle/intensity setting for accessibility and performance.
- Easing should not add perceived control lag. Use crisp response for direct input and smoother curves for presentation transitions.
- Spring response on a follow camera should be damped, bounded, and tested at low frame rates.
- Emissive bloom needs HDR emissive sources and a threshold; keep pickup/readability cues distinct from background neon.
- Color grading should not hide enemy silhouettes, damage cues, interactables, or HUD text. Avoid applying cinematic grading indiscriminately to UI.

## Real-time fallback ladder

When a feature is too expensive or unavailable, step down deliberately:

- Ray-traced reflection → probes/environment map → baked/static reflection.
- Planar reflection → reduced-resolution/infrequent planar update → probe or authored texture.
- Volumetric clouds → low-resolution volume/sky layer → layered cloud cards → sky texture.
- Volumetric light → low-step volume → depth fog/light shaft approximation → no effect.
- GPU particles → reduced GPU count → CPU pooled particles → sprites/flipbook.
- High-sample shadow → lower-resolution/cascaded or baked/static shadow as appropriate.
- Motion blur → reduced shutter/intensity → disable for gameplay/low-end.

Always state which tier was implemented and what hardware/renderer it was tested on.
