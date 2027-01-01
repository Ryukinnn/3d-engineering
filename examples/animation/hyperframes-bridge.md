# Example — Blender 3D + HyperFrames video finish

Use `/RyuAnimation` for a short 3D product reveal with a clean 3D render and editable video graphics.

## Production brief

- Create a 10-second product reveal in Blender at 24 fps, 1920×1080.
- Deliver the editable `.blend`, a transparent PNG sequence for the hero object, a background render, and a finished MP4.
- Use a 3D camera move, restrained reflection, controlled emissive accents, and one readable hero-lighting setup.
- Keep all event timing deterministic so any frame can be rendered independently.

## Handoff plan

1. Blender: model/prepare the product, animate the camera and object, render the clean background and RGBA hero sequence.
2. Validate: check frame count, dimensions, alpha, first/last frames, and the fastest camera move.
3. HyperFrames (only if installed and authorized): build editable title cards, typography, logo reveal, captions, and sound bed against the same 24 fps timeline.
4. Encode: render the final MP4 and check duration, frame rate, resolution, audio stream, playback, and representative frames.
5. Handoff: `.blend`, source assets, timeline project, image sequences, final MP4, and a short verification note.

Do not claim a HyperFrames project or MP4 exists until the actual tool has run and the generated files have been inspected.
