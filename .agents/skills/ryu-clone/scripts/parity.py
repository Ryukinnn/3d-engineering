#!/usr/bin/env python3
"""Feature and visual parity scoring for RyuClone (standard library only).

CSV columns: feature, area, priority, original, clone, notes. Compatibility
columns clone_status/id are also accepted. Rows where original=no are extras
and excluded from the reference-parity denominator; clone=skip requires notes.
"""
from __future__ import annotations
import argparse, csv, json, sys
from pathlib import Path

WEIGHTS = {"must": 3, "should": 2, "could": 1, "p0": 3, "p1": 2, "p2": 1}
STATUSES = {"yes": 1.0, "done": 1.0, "complete": 1.0, "implemented": 1.0,
            "partial": 0.5, "in progress": 0.5, "no": 0.0, "todo": 0.0,
            "not started": 0.0, "skip": None, "n/a": None}
FALSE = {"no", "false", "0", "n", "not present", "absent"}
TRUE = {"yes", "true", "1", "y", "present"}

def _normal(value: object, default: str = "") -> str:
    return str(value if value is not None else default).strip().casefold()

def score_rows(rows):
    total = earned = 0.0
    missing_must = []
    areas = {}
    extras = []
    skipped = []
    included = 0
    for index, row in enumerate(rows, 1):
        feature = str(row.get("feature") or row.get("id") or f"row {index}").strip()
        original = _normal(row.get("original"), "yes")
        if original in FALSE:
            extras.append(feature)
            continue
        priority = _normal(row.get("priority"), "should")
        status = _normal(row.get("clone") or row.get("clone_status") or row.get("status"), "no")
        note = str(row.get("notes") or row.get("note") or "").strip()
        if priority not in WEIGHTS:
            raise ValueError(f"row {index} ({feature}): invalid priority {priority!r}; use must/should/could or P0/P1/P2")
        if status not in STATUSES:
            raise ValueError(f"row {index} ({feature}): invalid clone status {status!r}")
        if status in {"skip", "n/a"}:
            if not note:
                raise ValueError(f"row {index} ({feature}): skipped row requires a reason in notes")
            skipped.append(feature)
            continue
        if original not in TRUE and original not in {"", "reference", "original"}:
            raise ValueError(f"row {index} ({feature}): original must be yes/no when supplied")
        weight = WEIGHTS[priority]
        completion = STATUSES[status]
        total += weight
        earned += weight * completion
        included += 1
        area = str(row.get("area") or "Uncategorised").strip() or "Uncategorised"
        bucket = areas.setdefault(area, [0.0, 0.0])
        bucket[0] += weight * completion
        bucket[1] += weight
        if weight == 3 and completion < 1.0:
            missing_must.append(feature)
    if not total:
        raise ValueError("feature matrix has no scorable reference rows")
    return {"feature_score": round(earned / total * 100, 1),
            "score": round(earned / total * 100, 1), "earned": round(earned, 2),
            "total": round(total, 2), "included_features": included,
            "missing_must": missing_must, "extras": extras, "skipped": skipped,
            "areas": {k: round(v[0] / v[1] * 100, 1) for k, v in areas.items() if v[1]}}

def combine_visual(feature_result, visual):
    """Combine feature parity (80%) and layout score (20%) when supplied."""
    if visual is None:
        return {**feature_result, "visual_score": None, "overall_score": feature_result["feature_score"],
                "formula": "feature-only; visual input not supplied"}
    if isinstance(visual, (int, float)):
        layout = float(visual)
    elif isinstance(visual, dict):
        layout = visual.get("layout_similarity_percent", visual.get("layout_score", visual.get("score")))
        if layout is None:
            raise ValueError("visual JSON must contain layout_similarity_percent, layout_score, or score")
        layout = float(layout)
    else:
        raise ValueError("visual score must be a number or JSON object")
    if not 0 <= layout <= 100:
        raise ValueError("visual score must be between 0 and 100")
    overall = feature_result["feature_score"] * 0.8 + layout * 0.2
    return {**feature_result, "visual_score": round(layout, 1), "overall_score": round(overall, 1),
            "formula": "80% weighted feature score + 20% visual layout score"}

def render_markdown(result):
    visual_text = "not supplied" if result["visual_score"] is None else f"{result['visual_score']:.1f}%"
    lines = ["# Product parity report", "",
             f"**Overall parity:** {result['overall_score']:.1f}%",
             f"**Feature parity:** {result['feature_score']:.1f}%",
             f"**Visual layout:** {visual_text}",
             f"**Formula:** {result['formula']}", "",
             "| Area | Weighted completion |", "|---|---:|"]
    lines += [f"| {area} | {score:.1f}% |" for area, score in sorted(result["areas"].items())]
    lines += ["", "## Missing Must / P0 features", ""]
    lines += [f"- {x}" for x in result["missing_must"]] or ["- None"]
    lines += ["", "## Extra features (not counted as parity)", ""]
    lines += [f"- {x}" for x in result["extras"]] or ["- None"]
    lines += ["", "## Skipped features", ""]
    lines += [f"- {x}" for x in result["skipped"]] or ["- None"]
    return "\n".join(lines) + "\n"

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", type=Path)
    p.add_argument("--markdown", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--visual", type=Path, help="JSON file with layout_similarity_percent from imgdiff")
    p.add_argument("--fail-under", type=float, help="exit nonzero when overall score is below this threshold")
    p.add_argument("--require-must", action="store_true", help="exit nonzero when any Must/P0 row is incomplete")
    args = p.parse_args(argv)
    try:
        with args.csv_file.open(newline="", encoding="utf-8-sig") as f:
            base = score_rows(list(csv.DictReader(f)))
        visual = json.loads(args.visual.read_text(encoding="utf-8")) if args.visual else None
        result = combine_visual(base, visual)
    except (OSError, ValueError, csv.Error, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr); return 2
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif args.markdown:
        print(render_markdown(result), end="")
    else:
        print(f"Overall parity: {result['overall_score']:.1f}% ({result['formula']})")
        print(f"Feature parity: {result['feature_score']:.1f}%")
        if result["visual_score"] is not None: print(f"Visual layout: {result['visual_score']:.1f}%")
        for area, value in sorted(result["areas"].items(), key=lambda kv: kv[1]): print(f"  {area}: {value:.1f}%")
        print("Missing Must/P0: " + (", ".join(result["missing_must"]) or "none"))
        print("Extra features (excluded): " + (", ".join(result["extras"]) or "none"))
    if args.require_must and result["missing_must"]: return 1
    if args.fail_under is not None and result["overall_score"] < args.fail_under: return 1
    return 0
if __name__ == "__main__": raise SystemExit(main())
