# Example — optional Stitch-assisted game UI brief

Use `/RyuGames3D` to design and implement the interface for a third-person exploration prototype. Stitch is optional; if its MCP service is not connected, continue with a written spec and the engine's native UI tools.

## Screen inventory

- Title screen: Play, Settings, Credits, Quit.
- Gameplay HUD: objective, interaction hint, minimal status indicator, pause hint.
- Pause screen: Resume, Settings, Restart, Quit to title.
- Settings: master/music/SFX volume, sensitivity, subtitles, camera shake, graphics quality.
- Objective complete: clear success message and continue/replay action.

## Design constraints

- Keep one type scale, spacing scale, color-role system, icon language, and motion duration system.
- Support 16:9, 16:10, ultrawide, safe-area margins, keyboard/mouse, and controller focus navigation.
- Include focus, hover, pressed, disabled, loading, error, and reduced-motion states.
- Preserve gameplay readability; avoid placing large UI blocks over the reticle or important world cues.

## Implementation acceptance

- Translate approved visual designs into native engine UI.
- Connect all buttons, settings, objective updates, pause/resume, and input navigation to real game state.
- Verify keyboard, controller, aspect-ratio, localization-expansion, contrast, and safe-area behavior.
- A static Stitch screen or web mockup is a design reference, not an implemented game UI.
