# Clean-room, rights, security and evidence rules

## Allowed observation

- Public marketing pages, public help centres, pricing pages, changelogs, store listings, public walkthroughs, release notes and openly published documentation.
- Normal user-level observation within an account owned/controlled by the user, provided the relevant terms permit the intended activity.
- Screenshots the user owns or is authorized to use as temporary layout/flow references.
- Official public APIs documented for developer use, under the user's own account and credentials.

## Do not do

- Do not copy/modify proprietary source code, minified bundles, binary resources, private endpoints, private schemas, proprietary data, secrets, account databases, original artwork, brand marks, photos, illustrations, soundtracks, proprietary typefaces, or exact marketing copy.
- Do not scrape, crawl, bulk-download, fuzz, load-test, or repeatedly automate the original app. Do not bypass rate limits, paywalls, access controls, geofencing, or login gates.
- Do not clone a third-party network, catalogue, marketplace inventory, user-generated content, paid media library, or other non-transferable asset pool.
- Do not call private undocumented APIs. Do not re-use the original OAuth client, tokens, cookies, certificates, or app-store identity.
- Do not infer a missing feature and present it as observed. Tag it `inferred` and explain the evidence.

## Clean-room practice

1. Record sources and observations in `replica/sources.md` and `replica/recon.md`.
2. Keep source screenshots in `replica/screens/` only for comparison and exclude them from the distributable build.
3. Build from behaviour specifications and newly written code, not copied source.
4. Write new labels, helper text, emails, empty states, error messages and help content.
5. Create or source assets with clear licences. Use original logos, icons, fonts, photos and illustrations.
6. Choose a distinct brand expression before launch; compare side by side to catch confusing similarity.
7. Use synthetic test data. Never import real user data without explicit lawful authority and secure handling.

## Security baseline

- Secrets belong in the user's secret manager or environment variables, never committed files.
- `.env.example` contains variable names and safe placeholders only.
- Apply least privilege, server-side authorization, ownership checks, input validation, CSRF protections where relevant, safe session cookies, rate controls, audit logs, backups and account deletion where applicable.
- Payment webhooks must verify signatures, store event IDs, and be idempotent. Do not trust client-supplied payment state.
- Use test keys/modes until production preflight is approved.
- Production deploy requires user approval, user-owned provider accounts and an explicit preflight report.

## Evidence honesty

Every statement must be classed as `OBSERVED`, `INFERRED`, `IMPLEMENTED`, `TESTED`, or `NOT_VERIFIED` where ambiguity could mislead. Quotes must be exact and linked. Prices and platform rules must include source URL and date checked. State the number of reviews/sources actually read. Do not treat a small sample as market consensus.
