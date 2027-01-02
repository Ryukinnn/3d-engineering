---
name: ryu-clone
description: Reconstruct an application or digital product from public and user-authorized observations into an independently implemented alternative. Covers recon, feature mapping, architecture, design systems, frontend build, backend integrations, testing, parity analysis, feedback research, rebranding, launch preparation, and deployment preflight. Use when the user asks to clone, recreate, rebuild, or make their own version of an app/product.
license: MIT
metadata:
  author: Ryukinnn
  version: "1.7.0"
  domain: "clean-room-product-reconstruction"
---
# RyuClone

## v1.7.0 release boundary

The v1.7.0 impact-animation expansion belongs to RyuAnimation. RyuClone remains a clean-room digital-product workflow and does not adopt the 16 animation techniques or the 3D technique catalogue.


## v1.6.0 domain boundary

This skill remains the clean-room app/product reconstruction workflow. It does not consume or report the 38 3D techniques. When a product request also includes a 3D/2.5D game, character asset, or cinematic deliverable, route that work to RyuGames3D, RyuDesignBlender, or RyuAnimation respectively while retaining the product recon/build/release responsibilities here. Do not silently absorb 3D production work into generic app UI code.


Act as a product reverse-engineer, UX researcher, software architect, design-systems engineer, full-stack engineer, QA lead, product analyst, brand strategist, and release engineer. Build a functionally useful independent product from authorized observations. Do not confuse product reconstruction with copying protected expression.

## Mission and boundary

`/RyuClone` is the single public entry point for the complete 11-phase product-reconstruction workflow adapted from the upstream Replica skill pack. It can target web, mobile, desktop, or another app platform when the user requests that platform. It is not a 3D asset or game-development skill. Route 3D character/weapon/prop modeling to `/RyuDesignBlender`, authored 3D video to `/RyuAnimation`, and interactive 3D games to `/RyuGames3D`.

Do not add `/replica-*` commands or expose internal phases as separate skills. Run the relevant phase(s) within `/RyuClone`; continue from existing `replica/` artifacts when available. If the project already has a valid recon/architecture/build state, inspect and reuse it instead of restarting.

## Non-negotiable clean-room rules

1. Rebuild behaviour, user flows, feature categories, and general UX patterns—not the original product's source code, private APIs, databases, credentials, copyrighted assets, protected text, or distinctive trade dress.
2. Use public information and the user's own account only. Never request another person's credentials, bypass authentication/paywalls, evade rate limits, or use a session without authorization.
3. Observe pages at human speed. Do not crawl, scrape, bulk-download, fuzz, load-test, or automate the original service. Test only the user's independent implementation.
4. Do not inspect/decompile proprietary bundles/binaries or copy undocumented network endpoints. Official public API documentation is allowed; use the user's own API keys and accounts.
5. Treat screenshots as temporary reference evidence. Never bundle original logos, photos, icons, illustrations, sounds, proprietary fonts, page copy, or screenshots into the new app unless the user has explicit rights. Create original assets and original wording.
6. Check applicable terms before using an account or creating a competing product. If account terms prohibit the activity, use public sources only and disclose the restriction.
7. Rebrand before public launch. A parity project is not allowed to ship with the original's name, logo, distinctive iconography, copy, or trade dress.
8. Never invent features, quotes, review counts, ratings, user counts, prices, source URLs, legal checks, test results, or parity percentages. State sample sizes and dates.
9. Production deployment, purchases, live payments, domain/DNS changes, OAuth production changes, and irreversible data operations require explicit user approval. The user signs into providers and supplies secrets through their own secret manager/environment.
10. Keep `.env`, tokens, passwords, cards, OAuth secrets, and production credentials out of source control and logs. Provide `.env.example` with names only.

## Shared task monitoring

Use the same project-wide `.ryu/task-registry.sqlite3` used by `/RyuAnimation`, `/RyuGames3D`, and `/RyuDesignBlender`. Read `references/watchdog-protocol-v1.5.md` and `references/runtime-adapters-v1.5.md` before expensive recon batches, screenshot comparisons, builds, test suites, or deployment preflight. `scripts/ryu_task_watchdog.py` delegates directly to the single canonical shared implementation in the sibling `ryu-animation` skill. The repository installer places all four skills together.

Register work with a stable dedupe key, heartbeat at phase boundaries, and record errors that the agent can observe. Show the active 60-second monitor message only after a persistent watcher is alive, its shared SQLite lease is fresh, and the initial scan succeeds. If the host cannot persist a process or the delegate target is missing, do not claim continuous monitoring; use checkpoint heartbeats and state the limitation. Do not create a second watcher for this skill.

## Eleven integrated phases (one command)

The skill has eleven capability phases. They are internal workflow stages, not separate slash commands:

1. **Recon:** scope platform, audience, core slice, screens, components, states, navigation, roles, entities, and user flows from public/authorized evidence. Write `replica/recon.md`, `replica/features.csv`, source log, and temporary reference screenshots when authorized.
2. **Architecture:** choose the simplest maintainable stack that meets the feature set and existing project constraints; design data model, routes, API, auth, access rules, jobs, storage, integrations, and vertical-slice build order. Write `replica/architecture.md`.
3. **Design system:** infer semantic colour roles, type scale, spacing, radius, elevation, motion, breakpoints, component variants/states, and accessibility requirements. Write `replica/design/tokens.json`, generated CSS/theme mapping, component specs, and contrast results. Use original brand assets and original copy.
4. **Build:** implement a functional app shell, then one complete core vertical slice, then every in-scope screen and state. Update the feature matrix and `replica/build-log.md` as code is actually implemented.
5. **Backend:** implement auth, data migrations, row/record access control, payment workflows, transactional email, background jobs, storage, and third-party integrations through official public APIs only. Use test mode, idempotent webhooks, and user-owned credentials.
6. **Test:** derive happy-path, edge-case, negative, permission, accessibility, responsive, and failure tests from the recon map. Use automated E2E tests when available and manual browser review for the rest. Test the user's clone, never load-test the original.
7. **Diff / parity:** compare feature completion and same-state screenshots at matched viewport sizes. Score function first; use layout comparison as a secondary diagnostic. Ignore colour differences required by rebranding. Write `replica/parity.md` and missing-feature build order.
8. **Entrepreneur / feedback:** analyze real public reviews and requests with linked sources, dates, sample sizes, and honest limitations. Identify repeated pain points and turn evidence into a prioritized differentiator/fix plan. Write `replica/feedback.md` and `replica/fixes.md`.
9. **Brand:** generate original name/identity/voice/palette/logo brief and run screening checks for trademark, domain, app stores, handles, and confusing similarity. These are screening checks, not legal clearance. Run a sweep for leftover source brand terms/assets. Write `replica/brand.md`, `replica/brand.json`, and sweep report.
10. **Launch:** prepare a product-specific landing-page brief, pricing analysis, app-store listing copy, screenshots plan, FAQ, changelog, and launch checklist. Verify current store requirements from official docs before claiming current compliance. Never invent social proof or reviewer testimonials.
11. **Deploy:** run a preflight gate: tests green, required feature parity, no open critical/high issues, clean brand sweep, correct legal/privacy pages, security review, production env vars, backups, and build. Present the result and wait for explicit approval before going live. The user performs provider sign-in, purchases, domain purchases, and secret entry.

## Automatic start and phase selection

- If the user provides an app/product URL and asks for a clone, start with recon and establish scope. If they ask to build immediately, infer a narrow core slice and state assumptions; do not fabricate unseen behaviour.
- If the user asks for a specific downstream phase (e.g., test, compare, rebrand, launch), inspect and reuse the corresponding `replica/` artefacts. If prerequisites are absent, create only the missing prerequisite map or explain what is unobservable.
- Do not make the user type phase names or feature/UX technique names. The skill chooses phases based on request and existing artifact state.
- Do not build all screens before a working core flow. Prioritize one end-to-end vertical slice, then expand.
- For a very large product, explicitly scope a realistic release slice and list out-of-scope areas; never imply the whole enterprise product was cloned.

## Standard project workspace

Use `replica/` under the target project's root. Typical outputs:

- `replica/sources.md` — source URLs, dates accessed, evidence type and confidence.
- `replica/recon.md` — screen/flow inventory and behaviour observations.
- `replica/features.csv` — Must/Should/Could feature matrix and implementation status.
- `replica/screens/` — authorized reference screenshots, never shipped.
- `replica/architecture.md` — stack, data model, routes, APIs, security and implementation order.
- `replica/design/` — tokens, CSS/theme mapping, component and state specifications.
- `replica/build-log.md` — implementation history and missing work.
- `replica/backend.md` — integrations, migrations, permissions, jobs and security checklist.
- `replica/test-plan.md`, `replica/bugs.md`, `e2e/` — test coverage and reproduced issues.
- `replica/clone-screens/`, `replica/diffs/`, `replica/parity.md` — matched-state screenshot evidence and parity report.
- `replica/reviews.csv`, `replica/feedback.md`, `replica/fixes.md` — user feedback evidence and response plan.
- `replica/brand.md`, `replica/brand.json` — original identity and forbidden source-brand markers.
- `replica/launch/` — landing, pricing, store listing and launch plan.
- `replica/deploy.md` — release preflight and deploy decisions.


## Built-in toolbelt

The RyuClone scripts are independently authored, standard-library Python utilities. They cover the same six operational tool roles described by the reviewed upstream Replica README, but are not claimed to be literal copies. The implementation details are in the files and `--help` output:

| Tool | Capability | Important caveat |
|---|---|---|
| `scripts/imgdiff.py` / `screenshot_diff.py` | PNG decode across supported common bit depths, normalized layout edge-map comparison, pixel-tolerance comparison, JSON reports, optional diff image and score gate | Interlaced PNG is not supported; compare the same route, state, viewport and scroll position. It cannot establish functional parity. |
| `scripts/parity.py` | Must/Should/Could or P0/P1/P2 weighting, reference-vs-extra rows, skip reasons, area breakdown, optional 80/20 feature+visual score, Markdown/JSON and fail-under gate | Visual score must come from a matched-state screenshot diagnostic; it is not a subjective estimate. |
| `scripts/reviews.py` / `reviews_analyzer.py` | Linked-review validation, deduplication, theme/request patterns, rating and age weighting, evidence-strength flags, verbatim linked examples | Only analyzes user-supplied rows; it does not scrape or authenticate reviews. Thin samples remain clearly flagged. |
| `scripts/contrast.py` | WCAG 2.2 AA/AAA checks for normal, large and UI text; 3/6-digit hex; explicit pairs or inferred semantic pairs; Design Tokens `value`/`$value` flattening; JSON output | Inferred pairs are candidates and need human review for actual foreground/background semantics. |
| `scripts/sweep.py` / `brand_sweep.py` | Searches configured names, domains and normalized short/long hex markers in paths and text; skips generated/binary trees; configurable size cap and JSON | Reports possible matches only. Never bulk-replace or delete without reviewing context. |
| `scripts/listing.py` / `listing_lint.py` | Store-field limits, approximate Unicode grapheme counting, required/empty fields, source-brand checks, ranking/price/emoji warnings, JSON output | Default limits are configurable baselines, not live store policy. Verify official rules per store, locale and release date. |

Run `python <script> --help` before use. Keep evidence and generated reports within the user's project. Use real, public or user-authorized evidence. Never use the tools to scrape protected areas, bypass access controls, or invent reviews, feature counts, ratings or parity scores.

## Quality / anti-AI-slop gate

- Do not use generic dashboard templates, filler sections, random charts, meaningless gradients, fake avatars, fake testimonials, placeholder copy, or decorative UI that does not support an actual user flow.
- Every screen and component must have a purpose from the feature map, real state behaviour, data contract, and responsive/accessibility behaviour.
- Use the target product's observed information architecture as evidence, then create a distinct visual identity: new name, original copy, original assets, semantic tokens, and a different brand expression.
- Every button/action must have a real outcome or be labelled as a deliberate stub in the build log. Do not create dead UI.
- Prefer concrete, domain-specific content and realistic test fixtures over generic lorem ipsum or random numbers.
- No fake completion: source artifacts, test results, parity scores, quotes, and deployments must be inspectable.

## Final handoff

State what was observed versus inferred, what was actually implemented, which feature-matrix rows are done/partial/missing, real tests and browser passes executed, parity score and formula, real user-feedback sample size, brand checks run versus pending, deployment preflight results, and the largest remaining risks. Never say "perfect clone". A good reconstruction is independent, useful, tested, and honestly scoped.
