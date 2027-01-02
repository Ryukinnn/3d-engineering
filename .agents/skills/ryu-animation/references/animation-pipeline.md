# RyuAnimation — production pipeline

## 1. Define delivery before making assets

Confirm whether the user needs an editable scene, rendered video, loop, sprite/flipbook, image sequence, or all of these. Define duration, FPS, resolution, aspect ratio, frame range, color management, codec/container, audio, target platform, and source project format. Treat unspecified details as assumptions and label them.

## 2. Story and shot planning

Write one sentence for the visual premise and one for the emotional change. Break the action into beats. For each beat, record the subject action, camera intention, focus, light/effect cue, and expected duration. Use the template `templates/shot-plan.md`.

A shot should answer one visual question. Establish spatial geography before using close-ups. Keep the action axis, eyelines, screen direction, and prop continuity consistent unless an intentional transition changes them.

## 3. Blocking and timing

Start with proxy geometry and stepped key poses. Check silhouette, line of action, weight, contacts, and screen composition. Set the action timing at target FPS before adding micro-detail. Distinguish a held pose from a slow drift. Review at actual playback speed.

## 4. Motion layers

A useful conceptual ordering is root/locomotion → torso → head/gaze → limbs/hands → face → accessories/secondary motion → particles/effects → camera. Follow the rig's existing control structure; do not invent duplicate bones or parallel controllers without reason. Define pivots and contact constraints intentionally.

## 5. Camera and editing

Record lens/FOV, target, height, angle, movement, and shot duration. Choose a motivated shot variation. Cut on a clear action, pose, or audio beat. Use camera shake as a downstream impulse layer. Test camera orbit and collision on complex geometry.

## 6. Look development order

1. Scene scale, color management, and exposure.
2. Light hierarchy, contrast, shadows, and subject separation.
3. PBR material response under neutral light.
4. PBR texture correctness, UVs, channel packing, and color spaces.
5. Reflection strategy and planar mirror requirements.
6. Atmosphere, volumetric light, clouds, and atmospheric scattering.
7. Particles, GPU particles, sprites, and motion trails.
8. Motion blur, emissive bloom, and color grading.

Do not tune a material while exposure/view transform is still changing. Do not use bloom to compensate for an underlit emissive source. Keep reflection and volumetric quality appropriate to the camera distance and output resolution.

## 7. Preview and final rendering

Use lower samples, resolution, volume steps, particle count, and reflection update frequency for previews. Cache/bake simulations when final render must be reproducible. For long jobs, render image sequences to allow restart and frame-level inspection; encode only after frame sequence integrity is verified.

Inspect: first/last frames, brightest/darkest frames, fast motion, contact, shot transitions, volumes, particle bursts, alpha edges, and loop seam. Verify final duration from frame count and FPS. Open/decode the output and inspect representative frames; do not rely only on process exit code.

## Impact-sequence extension (v1.7.0)

When any shot contains a strike, hit, collision, fall, landing, blast, knockback, break, collapse or destructive contact, use references/impact-animation-v1.7.md as a required production stage. Build one shared impact event, stage the anticipation/contact/reaction/propagation/break/secondary-contact/settle phases, and track all 16 techniques in impact-sequence-coverage.md. Do not collapse distinct layers into one generic explosion. Verify contact, force/weight, character acting, receiver response, debris, dust, fracture, shockwave, optical distortion, displaced props, camera return and causally triggered secondary impacts.

## 8. Handoff

Provide the source scene/project, final export, settings, render command, asset provenance, validation summary, and known limitations. A clear “not run” is better than a false pass.
