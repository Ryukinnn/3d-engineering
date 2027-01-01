# Stitch-assisted game UI design bridge

Use Google Stitch as an optional UI design/prototyping assistant for game menus, HUDs, inventory, dialogue, maps, settings, onboarding, and responsive companion interfaces. Stitch is not a game engine and its MCP connection is not required to use `/RyuGames3D`.

## When to use it

Use Stitch when a project needs fast exploration of screen layouts, visual styles, components, or UI variations before the chosen engine's UI is implemented. Skip it for a small debug overlay, an already established UI design system, or a task where direct engine-native UI is faster.

## Design-to-runtime workflow

1. Inventory screens and states: title/menu, gameplay HUD, pause, inventory, dialogue, map, settings, loading, failure, success, and accessibility states as applicable.
2. Define design tokens: typography, color roles, spacing scale, corner radius, elevation, icon rules, focus/hover/pressed/disabled states, and motion/reduced-motion policy.
3. Specify layout constraints for target aspect ratios, safe areas, ultrawide/mobile layouts, localization expansion, controller focus navigation, keyboard, mouse, and touch.
4. Use Stitch only when the Stitch MCP server is configured and authorized. Keep API keys in a user-level secret store or environment variable; never write credentials to the repository, logs, prompts, or generated config committed to source control.
5. Review generated screens for visual consistency, hierarchy, legibility, contrast, touch target size, localization, and accessibility. Treat generated HTML/code as a design reference until reviewed.
6. Translate approved design into the target engine's native UI system (for example, Unity UI Toolkit/uGUI, Unreal UMG, Godot Control nodes, or a web stack for a browser game).
7. Implement real interaction states and connect them to actual game state, input, save data, settings, and accessibility options. A static screenshot or exported prototype is not a functional game UI.
8. Test at target resolutions, input devices, aspect ratios, language lengths, and safe areas. Capture screenshots or automated UI tests when supported.

## Tool and secret policy

- First detect whether the Stitch MCP server is connected in the current agent environment. The upstream repository requires the Stitch MCP service and an API key or supported OAuth/Google Cloud authentication.
- If unavailable, continue with a written design spec, wireframe, existing component library, or engine-native UI. Do not claim Stitch generated a screen when it was not invoked.
- Do not add a committed `mcpServers` configuration containing a real API key. If a project-local config is necessary, reference an environment variable and ensure the secret file is ignored by Git.
- Use Stitch as an optional visual-design aid only. Gameplay logic, input, navigation, accessibility, and save behavior must remain implemented and tested in the target runtime.

## Example request

“Use `/RyuGames3D` to design a consistent game UI. If Stitch MCP is connected, explore a title screen, gameplay HUD, pause menu, and inventory using one token system. Then implement the approved screens in the current engine, wire real game state and controller navigation, and test 16:9, ultrawide, and 16:10 layouts. Do not add another skill command.”
