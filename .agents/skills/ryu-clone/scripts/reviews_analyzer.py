#!/usr/bin/env python3
"""Evidence-weighted analysis of manually collected, publicly linked reviews.

Never scrapes reviews or fabricates quotations. Each accepted example retains
its original text and source URL; weak or single-source samples are flagged.
"""
from __future__ import annotations
import argparse, csv, datetime as dt, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

def _valid_url(value: str) -> bool:
    try:
        parts = urlsplit(value.strip())
        return parts.scheme in {"http", "https"} and bool(parts.netloc) and " " not in value
    except ValueError:
        return False

def _parse_date(value: str):
    if not value:
        return None
    try:
        return dt.date.fromisoformat(value.strip()[:10])
    except (ValueError, TypeError):
        return None

def _normal_rating(value: str):
    try:
        rating = float(value)
        if 1 <= rating <= 5:
            return rating
    except (ValueError, TypeError):
        pass
    return None

def _rating_weight(rating):
    if rating is None:
        return 0.6
    # 1-star reviews carry more signal about friction than 5-star praise.
    return {1: 1.0, 2: 0.8, 3: 0.6, 4: 0.4, 5: 0.2}[int(round(rating))]

def _theme_rules(themes):
    result = {}
    for name, definition in themes.items():
        if name == "requests":
            continue
        if isinstance(definition, dict):
            patterns = definition.get("patterns", definition.get("keywords", []))
        else:
            patterns = definition
        if isinstance(patterns, str):
            patterns = [patterns]
        result[name] = [str(x) for x in (patterns or [])]
    return result

def analyze(rows, themes, today=None, months=18):
    today = today or dt.date.today()
    rules = _theme_rules(themes)
    counts = Counter(); weighted = Counter(); sources = defaultdict(set)
    examples = defaultdict(list); unmatched = []; requests = defaultdict(list)
    accepted = []; rejected = Counter(); seen = set(); total_weight = Counter()
    for row in rows:
        text = str(row.get("text") or "").strip()
        url = str(row.get("url") or "").strip()
        if not text:
            rejected["missing_text"] += 1; continue
        if not _valid_url(url):
            rejected["missing_or_invalid_http_url"] += 1; continue
        normalized = re.sub(r"\s+", " ", text).casefold()
        dedupe_key = (url.rstrip("/").casefold(), normalized)
        if dedupe_key in seen:
            rejected["duplicate"] += 1; continue
        seen.add(dedupe_key)
        source = str(row.get("source") or "unknown").strip() or "unknown"
        rating = _normal_rating(str(row.get("rating") or ""))
        review_date = _parse_date(str(row.get("date") or ""))
        weight = _rating_weight(rating)
        if review_date and (today - review_date).days > int(months * 30.4375):
            weight *= 0.5
        normalized_text = text.casefold()
        explicit = str(row.get("theme") or "").strip()
        hits = [explicit] if explicit else []
        if not hits:
            for name, patterns in rules.items():
                for pattern in patterns:
                    try:
                        matched = re.search(pattern, text, flags=re.IGNORECASE) is not None
                    except re.error:
                        matched = pattern.casefold() in normalized_text
                    if matched:
                        hits.append(name); break
        accepted_row = {**row, "source": source, "url": url, "text": text,
                        "rating_value": rating, "weight": round(weight, 3),
                        "parsed_date": review_date.isoformat() if review_date else None}
        accepted.append(accepted_row)
        request_patterns = themes.get("requests", []) if isinstance(themes, dict) else []
        for pattern in request_patterns if isinstance(request_patterns, list) else []:
            try: matched = re.search(str(pattern), text, re.IGNORECASE) is not None
            except re.error: matched = str(pattern).casefold() in normalized_text
            if matched: requests[str(pattern)].append(accepted_row)
        if not hits:
            unmatched.append(accepted_row)
            continue
        for theme in dict.fromkeys(hits):
            counts[theme] += 1; weighted[theme] += weight; total_weight[theme] += weight
            sources[theme].add(source)
            if len(examples[theme]) < 6:
                examples[theme].append(accepted_row)
    themes_out = {}
    for theme in counts:
        source_count = len(sources[theme]); count = counts[theme]
        themes_out[theme] = {
            "count": count, "weighted_score": round(weighted[theme], 3),
            "sources": sorted(sources[theme]), "source_count": source_count,
            "thin_evidence": count < 3 or source_count < 2,
            "examples": examples[theme],
        }
    return {"accepted_rows": accepted, "total_accepted": len(accepted), "total_valid": len(accepted),
            "theme_counts": counts, "weighted_theme_scores": weighted,
            "sources": sources, "examples": examples, "themes": themes_out,
            "unmatched": unmatched, "requests": requests,
            "rejected": rejected, "thin_evidence_threshold": "fewer than 3 linked reviews or fewer than 2 independent sources",
            "weighting": {"rating": "1-star=1.0, 2-star=0.8, 3-star=0.6, 4-star=0.4, 5-star=0.2, unrated=0.6", "age": f"reviews older than {months} months receive half weight"}}

def render_report(result, months=18):
    lines = ["# Public feedback analysis", "",
             f"Accepted unique linked reviews: {result['total_accepted']}",
             f"Rejected rows: {sum(result['rejected'].values())}",
             "", "## Rejected row counts", ""]
    lines += [f"- {key}: {value}" for key, value in result["rejected"].items()] or ["- None"]
    lines += ["", "## Themes", ""]
    for name, data in sorted(result["themes"].items(), key=lambda item: item[1]["weighted_score"], reverse=True):
        thin = " [THIN EVIDENCE]" if data["thin_evidence"] else ""
        lines += [f"### {name} — {data['count']} reviews; weighted signal {data['weighted_score']:.2f}{thin}",
                  f"Sources ({data['source_count']}): {', '.join(data['sources'])}", ""]
        for row in data["examples"]:
            # Quote is preserved verbatim from the supplied row; it is not generated.
            lines.append(f"- {row.get('date','')} · {row.get('rating','')}★ · [{row['source']}]({row['url']}) — {row['text']}")
        lines.append("")
    lines += ["## User-request patterns", ""]
    for pattern, rows in result["requests"].items(): lines.append(f"- `{pattern}`: {len(rows)} evidence rows")
    if not result["requests"]: lines.append("- No request patterns matched.")
    lines += ["", "## Unmatched linked reviews", "", f"{len(result['unmatched'])} rows need manual categorization.",
              "", "Evidence and sampling limits", "",
              "This report summarizes only the supplied CSV. It does not scrape or independently authenticate reviews, establish representativeness, or prove causation. Thin evidence must not be presented as a market-wide conclusion.",
              f"Age-weighting window: {months} months; older rows receive half weight."]
    return "\n".join(lines) + "\n"

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file",type=Path); p.add_argument("--themes",type=Path,required=True)
    p.add_argument("--out",type=Path); p.add_argument("--json",action="store_true")
    p.add_argument("--months",type=int,default=18,help="age-weighting window (default: 18 months)")
    args=p.parse_args(argv)
    try:
        if args.months < 1: raise ValueError("--months must be at least 1")
        themes=json.loads(args.themes.read_text(encoding="utf-8"))
        with args.csv_file.open(newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
        result=analyze(rows,themes,months=args.months)
        report=render_report(result,args.months)
        if args.json:
            serial={"total_accepted":result["total_accepted"], "themes":result["themes"],
                    "rejected":dict(result["rejected"]), "unmatched_count":len(result["unmatched"]),
                    "weighting":result["weighting"]}
            output=json.dumps(serial,indent=2,ensure_ascii=False)+"\n"
        else: output=report
        if args.out: args.out.parent.mkdir(parents=True,exist_ok=True); args.out.write_text(output,encoding="utf-8")
        else: print(output,end="")
        return 0
    except (OSError,json.JSONDecodeError,csv.Error,TypeError,ValueError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
