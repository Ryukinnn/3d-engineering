# Sculta Integration — v1.4.0

Sculta is an optional parametric / CAD-oriented geometry backend. It complements rather than replaces Blender or a runtime game engine.

## Appropriate use

Use Sculta for parametric hard-surface and mechanical parts such as gears, brackets, enclosures, flanges, fixtures, and dimension-driven components when its CLI/MCP and required operations are actually available.

Keep Blender as the central DCC for organic modeling, sculpting, retopology, UVs, PBR look development, rigging, facial animation, cloth/hair, general animation, lighting, compositing, and final video rendering.

For games, Sculta may produce a source mechanical asset; Blender should perform asset inspection, UV/material preparation, LOD and collision-proxy work, and export checks before the asset enters Unreal, Unity, Godot, or another selected runtime. Sculta does not implement gameplay or replace the game engine.

## Operating rules

- Treat Sculta as optional. Never require it or claim it is installed without checking.
- Inspect the installed Sculta CLI/MCP version and its actual command schema before use. Do not invent command arguments or assume MCP connection/permissions.
- Use project-root sandboxing where the installed version supports it. Keep generated assets inside the user's project or an explicitly chosen output directory.
- Preserve source files and record the parameters used to generate each model.
- Validate manifold/watertight requirements when relevant to the intended fabrication/export. These checks do not replace visual review or game-asset QA.
- Verify every export by reopening or inspecting it in the intended downstream tool.
- Coordinate convention: Sculta uses a Z-up, meter-based modeling convention. GLB export converts to glTF's Y-up convention and meter units. Inspect the exported asset's orientation and scale before applying any additional rotation or scale; do not double-convert.
- Preserve upstream licensing and attribution requirements in `THIRD-PARTY-NOTICES.md` when packaging or redistributing Sculta-derived material.

## Upstream

Sculta project: https://github.com/wrong-nebula/sculta

This 3D Engineering upgrade contains workflow guidance only; it does not bundle Sculta source code, binaries, or third-party assets. Check the upstream repository's current license and notices before redistributing Sculta itself or derived artifacts.
