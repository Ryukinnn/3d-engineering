# RyuClone — integrated eleven-phase method

This workflow consolidates the capability map of the public `replica-skill` project into one Ryu entry point. Phases can be resumed individually from the artifacts; they are not separate slash commands.

| Phase | Main input | Output | Completion evidence |
|---|---|---|---|
| Recon | URLs, public docs, user-owned account observations, screenshots | `sources.md`, `recon.md`, `features.csv`, `screens/` | Every source has URL/date; screens and flows have IDs; unknowns are marked |
| Architecture | Recon and feature matrix | `architecture.md`, schema/API plan | Stack rationale, route map, entity model, security/access rules, vertical slice |
| Design | Recon components and screenshot observations | `design/tokens.json`, tokens CSS/theme, `components.md` | Semantic roles, responsive states, contrast validation, original assets/copy |
| Build | Architecture, tokens, feature matrix | Source code, `build-log.md`, updated CSV | Working shell and one complete core flow; screens and states accounted for |
| Backend | Architecture and user's own provider configuration | Migrations, service/API code, `backend.md`, `.env.example` | Access-control tests, idempotent webhook tests, no secrets committed |
| Test | Recon flow inventory and implementation | `test-plan.md`, `bugs.md`, E2E tests | Reproduced results, severity, steps, evidence, coverage |
| Diff | Feature matrix and matched screenshots | `parity.md`, diff images/JSON | Formula, missing Must list, same viewport/state, colour-independent layout review |
| Entrepreneur | Public review pages, feedback boards, changelogs | `reviews.csv`, `feedback.md`, `fixes.md` | Every quote/claim linked; counts and sample limits stated |
| Brand | Differentiation and original assets | `brand.md`, `brand.json`, sweep | Original name/voice/palette; checks dated or marked pending; sweep clean |
| Launch | Fixes, brand, public price/requirements data | `launch/landing.md`, `pricing.md`, `listing.json`, `launch-plan.md` | No fake proof; current store limits confirmed from official source |
| Deploy | All previous artifacts | `deploy.md`, production release | Preflight passes and user explicitly approves live action |

## Feature matrix convention

Recommended CSV columns: `id,area,feature,priority,original,clone,source_url,original_observation,evidence,notes`. The parity utility also accepts the legacy `clone_status` column.

- `priority`: `must`/`P0`, `should`/`P1`, or `could`/`P2`.
- `original`: `yes` for an observed reference feature or `no` for a clone-only extra (extras are excluded from reference parity).
- `clone`: `yes`/`done`, `partial`, `no`/`todo`, or `skip` (skip requires a reason).
- A `yes` row needs a file path or reproducible test evidence.
- An inferred feature is labelled inferred and must not be described as directly observed.
- An out-of-scope feature is not silently marked complete.

## Build order

Build the smallest end-to-end core flow first. For each screen, account for empty, loading, filled, error, permission denied, long content, narrow viewport, keyboard focus, and relevant navigation states. Only implement states that make sense for the app, but explicitly account for each in the flow map.

## Testing severity

- `S1`: data loss, serious security/privacy breach, incorrect payment, or core flow blocked.
- `S2`: a major feature broken with no acceptable workaround.
- `S3`: issue with a workaround or important visible defect.
- `S4`: cosmetic or low-impact issue.

Only log a reproduced issue as confirmed. Keep speculation in a separate `to-check` list.
