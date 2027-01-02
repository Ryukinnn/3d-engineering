---
description: Invoke RyuDesignBlender for Blender modeling, rigging, material, asset QA and VFX asset authoring.
---
Before execution, read `references/watchdog-protocol-v1.5.md` and `references/runtime-adapters-v1.5.md`; the four skills share one project registry and one canonical watcher. Only announce continuous monitoring after process, lease, and initial scan verification. Otherwise use checkpoint heartbeats and disclose the limitation.
Locate the portable Agent Skill `ryu-design-blender` in the host's configured skill directories. Read its `SKILL.md`, then read `references/modeling-standard-v1.5.md`, `references/rigging-and-export-v1.5.md`, `references/vfx-asset-authoring-v1.5.md`, `references/technique-catalog-v1.5.md`, `references/technique-auto-application-v1.5.md`, and `references/vfx-production-v1.5.md` for the task. Create editable Blender assets and verify geometry, UVs, materials, rig/weights, animation, export and round-trip as appropriate. Do not claim Blender ran or an asset exists unless verified. For runtime gameplay logic route to RyuGames3D; for authored video route to RyuAnimation.

Evaluate all 38 3D techniques automatically and record implementation evidence in `technique-coverage.md`. Avoid generic AI-looking detail and apply only techniques that serve the asset.



## v1.6.0 execution requirement
Before substantial 3D work, read the portable skill's complete SKILL.md, references/technique-execution-v1.6.md, references/production-methods-v1.6.md, references/official-3d-references-v1.6.md and its domain method. Use references/2.5d-production-v1.6.md for any 2.5D/hybrid task. Create task-local copies of templates/design-decisions-v1.6.md and templates/technique-coverage-v1.6.md. Evaluate all 38 techniques, implement relevant ones in actual project artifacts and verify each APPLIED entry. Do not invent design/reference facts or claim unrun render, playtest, export or tests. Do not force irrelevant techniques.

User request:
$ARGUMENTS
