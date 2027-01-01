# Engine and Application Selection — v1.4.0

Only the existing `/RyuAnimation` and `/RyuGames3D` entry points are used.

## General decision order

1. Inspect the current project first. If it already contains a valid project for an identifiable engine or DCC, keep using that project and version unless the user asks to migrate.
2. If this is a new project and the engine/application is unspecified, show the appropriate compact choice list below, including **Other**. Do not silently choose a browser stack.
3. If the user selects **Other**, ask for or accept the exact engine/application name, then inspect its documentation, project files, version, export path, and available tools. Do not assume it is compatible until verified.
4. If the selected engine cannot perform a required feature, explain the limitation and propose the closest supported workflow or a deliberate migration. Do not silently switch engines.

## `/RyuAnimation` — animation application / renderer

- Blender — recommended general-purpose 3D DCC, animation, simulation, lighting, compositing, and rendering path.
- Unreal Engine — Sequencer and real-time cinematic workflow.
- Unity — Timeline and real-time cinematic workflow.
- Other — user-specified DCC, renderer, or production application (for example Maya, Houdini, Cinema 4D, or another supported tool).

The deliverable is an editable animation/scene project and, when requested and render tools are available, a video or image sequence. Do not create a web page as the default output.

## `/RyuGames3D` — game engine

- Unreal Engine — high-fidelity real-time 3D and larger-scale production when suitable.
- Unity — broad platform support and configurable rendering pipelines.
- Godot — open-source engine and lightweight-to-mid-scale 3D projects.
- Other — user-specified engine or runtime, including a custom engine.

The deliverable is a runnable game project or a clearly labelled playable prototype. Browser/WebGL/Three.js is a target only when the user specifically requests a browser game or the inspected existing project already uses that stack.

## Compact selector examples

For a new animation project with no existing application:

`Pilih aplikasi produksi: Blender / Unreal Engine / Unity / Other (sebutkan).`

For a new 3D game with no existing engine:

`Pilih game engine: Unreal Engine / Unity / Godot / Other (sebutkan).`

Do not show a selector when the project already identifies its engine or the user has already made the choice.
