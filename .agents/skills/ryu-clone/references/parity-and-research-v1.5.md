# Parity scoring, screenshot comparison and feedback research

## Feature parity

Parity means the independent product allows the user to complete the same in-scope job, not that it copies the original's pixels or code. Recommended weights: `must`/`P0 = 3`, `should`/`P1 = 2`, `could`/`P2 = 1`. Completion values: `yes`/`done = 1.0`, `partial = 0.5`, `no`/`todo = 0`, and `skip` is excluded only with a written reason. Rows with `original=no` describe clone-only extras and are reported separately, not counted as reference parity.

The feature score is `sum(weight × completion) / sum(weight for non-skipped reference rows) × 100`. When a matched-state visual score is explicitly supplied, overall score is `80% feature score + 20% visual layout score`. Without a visual input, report feature parity only; never invent a visual score. Report Must/P0 completion separately. A missing Must feature blocks a shippable verdict even if the aggregate score is high.

The `features.csv` template includes `id, area, feature, priority, original, clone, source_url, original_observation, evidence, notes`. The utility accepts the older `clone_status` column too. A `yes` row needs a source path or reproducible test evidence; an inferred feature is labelled inferred and is not described as directly observed.

## Screenshot comparison

Capture the original and independent implementation in the same route, content/state, scroll position, account role and viewport. `imgdiff.py` offers normalized-width layout/edge comparison and grayscale pixel-tolerance mode, optional diff-image output, JSON results and a fail-under gate. Normalization uses nearest-neighbour resizing and a shared-height centre crop; this is a diagnostic to compare structure at different screenshot sizes, not a perfect registration algorithm. Interlaced PNG is unsupported. Validate the output dimensions and inspect the difference image before interpreting the score.

Do not chase pixel identity; colours, typography, copy and brand assets should become original. A screenshot score is not a substitute for behavioural flow testing or accessibility review. If screenshots do not represent the same state, do not compare or report parity.

## Public feedback research

- Collect only public reviews/feature requests available within the source's terms. Prefer recent evidence and retain each URL/date/source.
- `reviews.py` validates HTTP(S) links, removes duplicate linked rows, groups configured keyword/regex themes and feature requests, uses rating/age weights, and marks a theme as thin when fewer than three linked reviews or fewer than two sources support it.
- The default rating signal weights are 1-star=1.0, 2-star=0.8, 3-star=0.6, 4-star=0.4, 5-star=0.2, unrated=0.6; reviews older than the configured age window are halved. These weights are prioritization heuristics, not sentiment science or a representative sample estimate.
- Keep quotations exactly as provided and linked to source; never fabricate, translate as a direct quote, or present reviewer words as testimonials.
- Read positive and mixed reviews as well as negative ones; do not cherry-pick. Check changelog/release notes to see if a reported problem has already been fixed.
- State the rows and independent sources actually analyzed, collection date, duplicate/invalid row counts, weighting, and sampling limitations.
