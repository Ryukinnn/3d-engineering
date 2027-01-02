# Animation and cinematic methods — v1.6.0

## Directing and motion design
- Translate the brief into action, emotional intent, subject focus, duration, beats and continuity.
- Plan setup/anticipation, action, contact/peak, reaction/hold, recovery and transition as needed.
- Establish screen direction, eyelines, action axis, staging, negative space and focal hierarchy.
- Shot variation must reveal new narrative information, not merely change camera angle.
- Review motion at playback speed; stills alone cannot establish motion quality.

## Character animation
- Establish key poses, line of action and readable silhouette in flat shading.
- Refine timing, spacing, arcs, weight, anticipation, overlap, follow-through, contacts, holds and settle.
- Separate body, gaze, face, hands, root, props, camera and effects into layers/controls where useful.
- Test hand-prop and foot-ground relationships through the complete motion.
- Keep squash/stretch consistent with style and volume; never use it to conceal poor deformation.
- Retarget only after skeleton mapping, retarget pose, root-motion convention and target rig are confirmed. Inspect sliding and joint deformation.
- Lip sync requires appropriate face controls, mapping and review; a static mouth pose is not lip sync.

## Scene and look development
- Block environment/camera before dressing; maintain scale, horizon, light motivation and shot continuity.
- Establish exposure and view transform before materials. Use the transform configured in the project; do not assume AgX is universal.
- Check reflections, volumes, DOF, motion blur, bloom, scattering and clouds against actual renderer support and target budget.
- Use seeded or cached randomness so scrubbing does not change authored results unexpectedly.

## Offline delivery
Keep the native scene as editable source. Render low-cost previews and review full playback before final quality. Verify frame range, FPS, aspect, resolution, color management, alpha, audio sync, codec, container and output path. Re-open/probe output for dimensions, duration, frame count and encoding. Rendered 3D-to-sprite output must follow the 2.5D camera/frame/pivot/padding/alpha contract.
