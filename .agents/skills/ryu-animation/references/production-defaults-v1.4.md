# Ryu Production Defaults — v1.4.0

This policy is shared by the two existing skills. It does not create another skill or slash command.

## Target selection

- `/RyuAnimation` creates an authored 3D animation project and, when requested and tools permit, a rendered video. It is not a website generator by default.
- `/RyuGames3D` creates an interactive, runnable 3D game project in a selected game engine. It is not a website generator by default.
- Do not silently convert an animation or game request into HTML, CSS, JavaScript, Three.js, WebGL, or a browser-hosted experience. Use a browser target only when the user explicitly requests a web/browser game, web-based presentation, or browser delivery, or when the existing project is demonstrably a browser game and the user asks to modify it.
- HyperFrames may be used as an optional video finishing tool for titles, captions, overlays, and timeline assembly. It does not turn the primary 3D animation deliverable into a website.

## Default visual target

Unless the user specifies a different style, aspect ratio, platform, or technical constraint:

- Prefer a natural, physically plausible, photorealistic / real-life visual direction. Respect explicit stylized, cartoon, low-poly, or artistic art direction instead.
- Animation master target: 3840 × 2160 (4K UHD), 16:9. Use 24 fps for cinematic work unless the task or delivery standard calls for another frame rate.
- Game presentation target: 16:9 with a 3840 × 2160 high-quality output profile where the target hardware and engine can support it. Provide scalable quality settings and do not promise native 4K rendering on hardware that cannot sustain it. Clearly distinguish native resolution, dynamic resolution, and upscaling.
- User-requested portrait, square, ultrawide, VR, mobile, or other delivery settings override these defaults.
- Quality is a target, not a claim of completed work. Never say a render, build, native-4K mode, ray tracing, simulation, or export exists until it has actually been created and verified.

## Quality-first production

Use the available software and tools to implement the visual target. Inspect the local project, installed applications, versions, renderer, hardware limits, and connected services before choosing an implementation. Do not assume paid services, plugins, MCP connections, GPUs, or external model generators are available.

Prefer complete project artifacts over prompt-only advice when the user requested creation and the workspace permits it. Use previews and quality gates before final export. Scale quality to the target device without silently dropping the visual direction.
