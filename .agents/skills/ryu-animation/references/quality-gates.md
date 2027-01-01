# RyuAnimation — quality gates

Mark each applicable item **PASS**, **FAIL**, or **NOT RUN**. Never mark a check as passed without inspecting its evidence.

## Performance and motion

- [ ] Main action reads clearly in silhouette at delivery resolution.
- [ ] Anticipation, contact/action, peak, hold, and recovery are clear where relevant.
- [ ] Primary motion has intentional arcs, spacing, timing, acceleration, and weight.
- [ ] Foot plants, hand grips, prop contacts, and constraints do not slide unintentionally.
- [ ] Secondary motion supports the main action and settles appropriately.
- [ ] Easing/spring behavior has no velocity discontinuity, instability, or frame-rate dependence.
- [ ] Requested loop matches pose and velocity at the seam.

## Camera and edit

- [ ] Composition, focal subject, safe crop, and negative space are intentional.
- [ ] Camera orbit does not flip, drift, clip, or penetrate obstacles.
- [ ] Camera shake remains bounded and returns to the clean transform.
- [ ] Shot variation adds information and preserves geography/screen direction.
- [ ] No unintended cut, exposure, or framing discontinuity.

## Materials, light, and effects

- [ ] PBR shader values and texture maps are connected to the intended channels.
- [ ] Texture color spaces, UVs, tangent basis, normal orientation, and channel packing are correct.
- [ ] Reflections do not visibly pop, leak, or omit critical reflected content.
- [ ] Volumetrics/clouds/atmosphere are stable across adjacent frames and free of severe banding/noise.
- [ ] Particles/sprites/trails have correct event timing, lifetime, sorting, and bounded count.
- [ ] Bloom preserves highlight detail; motion blur does not erase action; grading preserves shadow/highlight information.

## Technical and delivery

- [ ] Project opens in the declared engine/tool version; linked assets resolve.
- [ ] Preview/playblast or render was actually executed and inspected.
- [ ] FPS, frame range, resolution, aspect ratio, color pipeline, and output format are correct or documented assumptions.
- [ ] Export duration/frame count and file decode are verified.
- [ ] Representative first/last/fastest/brightest/darkest/contact/cut frames inspected.
- [ ] Performance and memory are measured or limitations explicitly recorded.
- [ ] Source path, final output path, commands, provenance, and known limitations are included in handoff.
