# Automatic technique application contract — v1.5.0

## Scope

This policy applies to `/RyuAnimation`, `/RyuGames3D`, and `/RyuDesignBlender`. It preserves the original 28 unique techniques and adds the 10 supplemental techniques in `TECHNIQUE-EXPANSION-v1.5.md`. Each 3D task evaluates all 38 entries without asking the user to repeat technique names.

`/RyuClone` uses a separate feature matrix and must not be forced to apply 3D techniques.

## Required sequence

1. Inspect the actual project, target application/engine and version, render pipeline, target device, available tools, existing assets, and constraints.
2. Read the skill's original 28-technique catalog, this v1.5 expansion, and relevant domain-specific references (animation, gameplay, Blender modeling/rigging, or VFX).
3. Create a task-specific coverage record before substantial implementation. Evaluate every one of the 38 entries against the user's requested result.
4. Implement the relevant techniques in real source files, scenes, materials, geometry nodes, rigs, scripts, engine graphs, or render settings. A mention in the plan or a prompt is not an implementation.
5. Validate each applied technique using the strongest available evidence: opened scene, Blender background report, render/frame, shader/material inspection, engine play test, profiling capture, import test, or automated test.
6. Re-evaluate coverage after implementation. Record any technique that changed status and explain why.

## Status model

- `APPLIED`: implementation is present in the project and evidence confirms it is connected to the deliverable.
- `NOT_APPLICABLE`: the technique does not serve this deliverable. Give a concrete reason.
- `UNAVAILABLE`: the technique is relevant but the needed application, plugin, renderer feature, hardware, tool, or permission is absent. State the missing dependency and the best available fallback.
- `DEFERRED`: it is relevant but intentionally postponed for scope, performance, or dependency reasons. State the trigger/next step.

Never use `APPLIED` for planned-only, prompt-only, placeholder, or unverified work. Do not hide an unavailable capability. Do not fabricate evidence paths, renders, tool execution, or profiling results.

## Maximizing potential without damaging the result

- Choose a high-value subset, not all effects at once. More effects do not equal better art direction.
- Use the strongest implementation the actual host and target pipeline can support. Do not artificially downgrade or omit a feature merely because a generic template is easier.
- When the preferred method is unavailable, present a technically valid fallback and mark the preferred method `UNAVAILABLE` or `DEFERRED`.
- Optimize after visual/functional correctness, but continuously watch budgets for real-time targets.
- Distinguish offline render capability from real-time engine capability; do not imply the same effect quality or cost.
- Respect user overrides for style, resolution, aspect ratio, FPS, target device, and engine.

## Evidence report

Create `technique-coverage.md` at the project root or the task's agreed output folder. Include:

- project and task ID;
- application/engine and exact version if detected;
- target output/device and relevant settings;
- all 38 techniques with status, implementation location, verification evidence, and reason/fallback;
- tests/render/import/profile checks actually executed;
- known issues and unverified areas.

Use `templates/technique-coverage-v1.5.md`. For game tasks, separate editor evidence from runtime evidence. For animation, separate scene/project evidence from rendered output evidence. For Blender asset tasks, separate source `.blend` evidence from exported asset round-trip evidence.
