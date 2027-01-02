# Changelog

## 1.7.0 — impact animation system

- Added a dedicated 16-technique impact-animation system to RyuAnimation: Impact Animation, Impact Reaction, Hit Reaction, Anticipation & Follow-Through, Force & Weight Animation, Secondary Motion, Camera Shake, Shockwave Effect, Environmental Interaction, Debris Simulation, Dust Explosion, Ground Cracking, Pressure Wave Distortion, Object Displacement, Destruction Simulation, and Secondary Impact Effect.
- Defined the techniques as separate, testable scene/timeline layers, with clear distinctions between hit acting and receiver response, visible shockwave geometry and optical pressure-wave distortion, structural destruction and post-break debris motion, and primary versus secondary impacts.
- Added a synchronized impact-event contract, staged event choreography, DCC/engine implementation adapters, deterministic fallback approaches, performance guidance, simulation-cache checks, acceptance criteria, and source documentation.
- Required RyuAnimation to evaluate all 16 techniques for every animation task and implement the complete stack by default for impact-oriented animation. Non-impact tasks must record why the stack is not activated; explicit user constraints and real tool limitations remain authoritative.
- Added an impact-sequence brief and 16-row evidence template. All techniques must be connected to actual scene/timeline artifacts; prompt-only mentions do not count as implementation.
- Kept the existing 38 general 3D techniques separate. RyuGames3D retains runtime game responsibilities, RyuDesignBlender may prepare supporting assets, and RyuClone remains outside the 3D/impact technique catalog.
- Updated the unified four-skill package metadata, README, agent guidance, legacy validators and CI for v1.7.0.

## 1.6.0 — evidence-gated 3D production, official methods and 2.5D

### v1.6.0 extended reasoning and research update
- Added a deep-reasoning protocol with task decomposition, project inspection, evidence gathering, approach comparison, pre-mortem, proof-stage iteration, adversarial QA and evidence-based stopping conditions. No claim of literal unlimited reasoning or perfect correctness is made.
- Made authorized internet research the expected step for every new 3D project or substantial new feature when browsing is available: real-world visual/physical references plus official technical documentation matching the detected application/version.
- Added source registers for canonical URLs, publisher, publication/update/access dates, claims supported, limitations, cross-checks and asset-use permissions. Search snippets/thumbnails are discovery leads, not evidence.
- Reinforced natural real-life / photorealistic visual direction as the default for new 3D projects, while explicit user art direction (including 2.5D/stylized work) remains authoritative.
- Added plausibility checks for proportion, scale, construction, materials, lighting, optics, physics, anatomy, environment and motion. Random detail is not a substitute for evidence.
- Documented no-internet behavior: disclose restrictions, use local/user evidence, identify assumptions and never fabricate research.

- Added mandatory staged execution for RyuAnimation, RyuGames3D and RyuDesignBlender: environment inspection, reference-backed design decisions, complete 38-technique evaluation, blockout/proof, implementation, deliverable-specific verification and truthful handoff.
- Added consistent v1.6.0 coverage and design-decision templates. Every final technique row needs implementation evidence or a specific non-application, unavailability or deferral reason. The catalogue is evaluated 38/38, not blindly forced to APPLIED 38/38.
- Added professional methods for modeling, sculpting, topology, UV/PBR, baking, rigging, skinning, animation, gameplay runtime, VFX, profiling, export and round-trip tests.
- Added a dedicated 2.5D workflow for sprite/flipbook-in-3D, fixed-plane gameplay, billboards, cutout rigs, hybrid characters and 3D-to-sprite delivery, with camera/depth/collision/sorting/lighting/animation checks.
- Added official documentation references for Blender, Unreal Engine, Unity, Godot and Khronos glTF. Version-sensitive APIs must be checked against the installed version and project configuration.
- Updated all four skill metadata versions and target-host instructions without claiming skills can bypass host policy or guarantee 100% compliance. RyuClone remains outside the 3D technique catalogue.


## 1.5.1 — remote installation and agent-discovery reliability
- Added a remote-first GitHub installation path using `gh skill install`, including explicit discovery of the hidden `.agents/skills/` directory and all four agent targets.
- Added repository-level AI-agent guidance that forbids asking normal users to clone/download the repository or locate a local folder as the default installation remedy.
- Clarified host permission handling: request approval for the exact install command when available; never bypass terminal policy or claim unverified installation.
- Updated platform support and README guidance to distinguish native skill installs from optional uppercase Claude Code/OpenCode command aliases; corrected OpenCode's native `@skill-id` invocation and documented Codex's `$skill-installer` fallback.
- Kept Bash and PowerShell local-maintainer installers as optional source-tree workflows and documented their automatic backup behavior.


## 1.5.0 — 2027-01-02
- Added `/RyuDesignBlender` for Blender-centric modeling, sculpting, retopology, UV/PBR, character rigging/skinning, weapon/prop asset creation, authored VFX assets, and export/round-trip QA.
- Preserved all 28 original unique techniques and added the 10 image-derived techniques as a separate supplemental layer (38 total), with automatic per-task evaluation, implementation evidence, and deeper VFX production guidance.
- Added `/RyuClone` as one clean-room skill consolidating the eleven internal workflow phases reviewed from the MIT-licensed `replica-skill` repository. The integration is not a literal git clone or wholesale source redistribution; the upstream license notice is preserved.
- Extended installer, alias, validator, CI, README, integration-map, and regression-test coverage to four skills across Codex, Claude Code, Antigravity, and OpenCode. Installers safely skip identical skill content and automatically back up changed managed folders/aliases before updating.
- Preserved domain boundaries: Blender remains a DCC; animation owns authored video/cinematics; game engines own gameplay/runtime; HyperFrames, Stitch, and Sculta remain optional integrations.


## 1.4.0 — 2027-01-01
- Added default real-life / photorealistic production targets: 4K UHD and 16:9, with truthful capability and hardware checks.
- Added explicit application/engine selection for both skills, including `Other`, and removed website/browser output as an implicit default.
- Upgraded the 28 unique techniques from passive reference material to automatic per-task evaluation, implementation, and evidence-based coverage reporting.
- Added a shared task registry and single-instance 60-second watchdog with deterministic dedupe keys, heartbeat monitoring, recorded-error alerts, safe recovery guidance, and truthful host-runtime compatibility checks.
- Added optional Sculta parametric-modeling guidance while preserving Blender's DCC role and the target game engine's runtime role.
- Preserved exactly two skills and the existing host-native invocation forms: `/RyuAnimation` and `/RyuGames3D` on Claude Code/OpenCode, `$ryu-animation` and `$ryu-games-3d` on Codex, and `/<skill-id>` on Antigravity.


## 1.2.0 — 2026-12-31

- Extended the existing `/RyuAnimation` workflow with Blender production guidance for modeling, retopology, UVs, PBR, baking, rigging, facial work, animation, simulation, compositing, rendering, and export QA.
- Added an optional HyperFrames bridge for frame-accurate HTML/CSS/JavaScript video graphics, footage editing, and MP4 finishing.
- Extended `/RyuGames3D` with a Blender-to-engine asset contract covering LOD, collision proxies, export, and round-trip verification.
- Added an optional Stitch UI design bridge for game menus, HUDs, inventory, and design-to-engine handoff; no API key or MCP dependency is bundled.
- Added bundled headless Blender helpers for scene reports, mesh/texture QA, and preview image-sequence rendering.
- Added integration map, third-party acknowledgements, examples, and expanded validation tests.
- Kept the two existing Agent Skills and the `/RyuAnimation` / `/RyuGames3D` aliases; no new slash command was introduced.
- Includes the Meshy.ai → Blender → render/game-engine workflows, Meshy generation limits, rig-readiness checks, import/export QA, credential safety, and asset provenance guidance from the prior release.
- Includes the initial `ryu-animation` and `ryu-games-3d` Agent Skills, detailed technique catalog, PBR material vs PBR texture distinction, workflows, engine adaptation references, quality gates, briefs, examples, installers for Codex/Claude Code/Antigravity/OpenCode, package validation, and unit tests from the prior release.
