# Deep reasoning, research and self-review protocol — v1.6.0

Mandatory for substantial 3D work in RyuAnimation, RyuGames3D and RyuDesignBlender. This protocol improves reasoning through decomposition, verified research, approach comparison, failure analysis, iteration and QA. It does not promise literally unlimited reasoning, infinite compute, perfect correctness or permission to override host policies.

## Maximum useful reasoning
Use analysis effort proportional to complexity and risk. Do not stop at the first plausible idea or the first attractive preview. Do not invent details to fill gaps.

For every new project or substantial feature:
1. Decompose deliverables, constraints, dependencies and acceptance criteria.
2. Inspect the actual project, assets, application/engine version, plugins, renderer and tools.
3. Identify unknowns and rank them by impact and uncertainty.
4. Research real-world visual/physical references and official technical documentation online when authorized browsing is available.
5. Compare viable approaches against evidence fit, quality, version support, editability, performance, risk and reversibility.
6. Challenge assumptions with counterexamples, edge cases and a pre-mortem.
7. Build a low-cost proof, inspect it, revise, then expand production.
8. Perform adversarial QA and re-check the evidence behind important claims.

Do not manufacture alternatives just to satisfy a count. Explain the selected approach and its main trade-off in the decision log.

## Required reasoning passes

### A — Parse and decompose
Write a task model containing requested outputs, user-stated visual/functional intent, existing-project constraints, target platform/runtime, acceptance criteria and exclusions. Reuse known conversation/project constraints; do not ask the user to repeat them.

### B — Inspect
Inspect project files, scenes, assets, engine/DCC version, plugins, renderer, scripts, dependencies, import settings, build/test paths and existing conventions. Preserve working decisions unless evidence supports a change.

### C — Research and verify
For each new project or substantial new visual/technical feature, research:
- Real-world visual and functional references: appearance, construction, material, scale, environment, movement and behavior.
- Official technical references: manuals, APIs, specifications, standards, supported formats, version notes and workflow constraints.

Create a task-local research-log.md using the v1.6 template. Record source URL, publisher, title, publication/update/access dates, claim supported, limitations, confidence, cross-check and license/usage notes. Open original source pages. Search snippets and image thumbnails are discovery leads, not evidence. Never invent citations, source titles, dates, URLs or claims.

For high-impact facts (dimensions, materials, anatomy, mechanics, physics or APIs), cross-check with an independent reliable source where possible. If one authoritative source is all that exists, say so. Prefer official documentation matching the installed version; do not assume a “latest” page matches the user's project.

### D — Compare approaches
For decisions with meaningful cost or quality impact, compare available approaches against:
- Evidence and real-world plausibility.
- Visual/function quality.
- Support in the detected version.
- Editability and maintainability.
- Runtime/render cost and platform.
- Risk and reversibility.

Record why alternatives were rejected. Choose the best-supported method, not the most fashionable or complex one.

### E — Pre-mortem
Before expensive work, challenge the design:
- What assumptions must be true?
- Which dimensions, material properties, anatomy, mechanical behaviors or API details are unproven?
- What can fail in silhouette, deformation, motion, lighting, sorting, collision, import or runtime?
- What looks good in a still but fails at playback speed, another view or target device?
- Do selected techniques conflict or exceed the target budget?
- Is there a simpler method with equal or better quality?

Turn important risks into proof-stage tests or logged assumptions.

### F — Prototype, inspect and revise
Build the smallest useful proof: blockout, greybox, clay render, turntable, animatic, test pose, material swatch, lighting test, sprite-in-3D test, shader test or playable slice. Inspect it against evidence and acceptance criteria. Fix a wrong direction before adding detail.

### G — Adversarial QA
Review as a skeptical artist, animator, rigger, gameplay tester and viewer. Test relevant extremes, not only the happy path. Verify geometry, shading, topology, skin weights, timing, contact, camera, sorting, collision, imports, runtime, performance and output integrity as appropriate.

### H — Final evidence audit
Every important claim must be backed by a project file, test output, official source, measurement or direct observation. Downgrade unsupported claims to inference/assumption or remove them. Report failed and unrun checks.

## Source priority
1. Standards/specifications, manufacturer drawings/datasheets, official software documentation, public government/scientific datasets and first-party technical documentation.
2. Peer-reviewed research, universities, museums, professional institutions and credible engineering publications.
3. Original photographs, documented field references, licensed libraries and specialist photographic sources for appearance.
4. Reputable secondary articles and community discussion only as supplementary context.

Pinterest, reposts, AI-generated images, social posts and generic search thumbnails may help discover a subject but are not sole authority for measurements, physical properties, anatomy, mechanics or APIs. Trace important references to identifiable origin pages.

Do not treat marketing copy as proof that a feature is enabled in the target project. Check version, plugin, renderer, license, hardware and settings. Respect terms, paywalls, authentication and rate limits. Do not bulk-scrape sites or download assets without suitable rights.

## No-internet behavior
If browsing is unavailable, blocked, disallowed or returns no reliable sources:
- Record the limitation in research-log.md.
- Use user-provided references, inspected project files and locally available official docs.
- Mark unverified facts as INFERRED or ASSUMPTION.
- Do not fabricate citations, reference images, dates or technical support.
- Ask one focused question only if a missing fact materially changes the result and cannot be handled as a reversible assumption.
- Continue with a clearly scoped proof/partial implementation where useful.

## Useful reasoning summary
Do not expose private scratch work or produce pages of speculative monologue. Hand off concise, inspectable reasoning: decision and why, supporting evidence, main alternative and why rejected, assumptions/confidence, remaining risks and tests.

## 38 techniques
Use deep analysis to choose effective combinations, expose conflicts and justify non-application. All 38 still require evaluation, but not all are required to be APPLIED. The technique catalogue does not guarantee realism.

## Stopping condition
Do not promise literal unlimited reasoning or run an infinite loop. Stop when acceptance criteria pass and no material defects remain in the available test scope; when new research no longer changes the decision; or when a real blocker prevents progress. State which condition applies, what passed, what failed and what was not tested. Never call an incomplete project finished just because work is long.
