# Product architecture

- Existing stack/project constraints:
- Proposed stack and rationale:
- Platforms / browsers / device targets:
- Deployment environments:

## Routes and flows
| Route / screen | Flow IDs | Auth / role | Data dependencies | States |
|---|---|---|---|---|

## Domain model
| Entity | Fields | Relations | Ownership / access | Indexes / constraints |
|---|---|---|---|---|

## API / service contracts
| Operation | Input | Output | Authorization | Error behaviour | Idempotency |
|---|---|---|---|---|---|

## Security / privacy
- Authentication:
- Authorization / row-level access:
- Secrets:
- Retention / export / deletion:
- Rate limits / abuse controls:
- Backups / audit:

## Vertical slice build order
1. Shell and test data.
2. End-to-end primary flow.
3. Remaining Must features.
4. Should features.
5. Could features.
6. QA, security and performance.

## Risks and decisions
| Decision | Rationale | Alternatives | Risk / revisit trigger |
|---|---|---|---|
