# HyperFrames video-production bridge

Use HyperFrames as an optional video-editing and deterministic HTML-to-video stage when the deliverable benefits from editable typography, captions, motion graphics, data-driven visuals, footage edits, or reusable video templates. It complements Blender; it does not replace a 3D DCC, character rig, simulation system, or game engine.

## Choose the correct production path

| Requirement | Preferred path |
|---|---|
| 3D modeling, rigging, character acting, procedural geometry, simulation, volumetrics | Blender or the target 3D engine |
| Cinematic 3D camera, lighting, reflection, render-quality VFX | Blender/offline renderer, or engine cinematic tools |
| Titles, lower thirds, captions, 2D/HTML motion graphics, charts, transitions, footage assembly | HyperFrames when available |
| Full authored video with both 3D and graphic layers | Blender render passes + HyperFrames edit/composite + final encode |
| Real-time playable scene or interactive game | RyuGames3D and the target runtime engine; not HyperFrames |

## Hybrid pipeline

1. Lock the video brief: frame rate, resolution, aspect ratio, duration, timecode/frame convention, color intent, audio, and delivery codec.
2. Create and animate 3D in Blender. Render image sequences or passes with consistent frame numbering. Prefer PNG/EXR sequences when alpha, high dynamic range, or interruption recovery matters.
3. Validate the image sequence before editing: expected frame count, no missing/duplicate frames, correct dimensions, consistent alpha, and stable exposure/color transform.
4. Use HyperFrames for the edit layer: footage, captions, typography, logos, HTML/CSS/JavaScript graphics, transitions, data visualization, and audio arrangement. Keep timing tied to integer frame positions or an explicit timeline timebase.
5. Make all animations seekable/deterministic. Timeline evaluation must produce the same frame when requested out of order; avoid wall-clock timers and unseeded randomness.
6. Render to a temporary output, inspect representative frames and audio sync, then publish the final output only after verification.

## Agent operating rules

- Detect whether the HyperFrames CLI/runtime or Studio workflow is actually available before selecting it. The upstream project describes a framework that turns HTML, CSS, JavaScript, media, and seekable animations into deterministic MP4 video.
- Check the installed version and follow that version's documentation. Do not assume a package command, project schema, render option, API, or media codec based on an older example.
- If HyperFrames is unavailable, continue with Blender's Video Sequencer, FFmpeg, or the already configured editor. Do not block a Blender-only deliverable on an optional dependency.
- Never copy assets, scripts, templates, or footage from a reference video without checking ownership and license.
- Return the editable project and source media references, not only a flattened MP4, when the user requests an editable result.

## Verification checklist

- Source frame rate and timeline frame rate agree; frame-to-time conversion is explicit.
- 3D plates and overlays align on exact frames; no one-frame gaps or unintended rounding drift.
- Alpha edges, premultiplication, color profile, and exposure are consistent.
- Captions and titles remain inside safe areas and are readable at target playback size.
- Audio sample timing and duration match the picture; no clipping or unexpected silence.
- Final MP4 opens and decodes; check duration, resolution, frame rate, audio streams, and representative playback frames.

## Example request

“Build the 3D scene and motion in Blender, render a transparent image sequence, then use HyperFrames for the title cards, kinetic captions, logo reveal, sound bed, and final MP4. Keep the timeline frame-accurate and deliver the editable Blender and HyperFrames project plus the verified export.”
