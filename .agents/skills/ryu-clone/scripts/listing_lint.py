#!/usr/bin/env python3
"""Conservative store-listing linter with Unicode grapheme-aware counting.

Configured baseline limits are not a promise of current store policy. Recheck
official store rules for the selected locale and release date before launch.
"""
from __future__ import annotations
import argparse, json, re, sys, unicodedata
from pathlib import Path

LIMITS={"app_store":{"name":30,"subtitle":30,"promotional_text":170,"keywords":100,"description":4000},
        "google_play":{"title":30,"short_description":80,"full_description":4000}}
REQUIRED={"app_store":["name","subtitle","description"],"google_play":["title","short_description","full_description"]}
RANKING=re.compile(r"(?i)(?:#\s*1|number\s+one|no\.\s*1|อันดับ\s*1|best\s+in\s+class|top\s+\d+|top-rated|highest[- ]rated|award[- ]winning|terbaik|nomor\s+satu)")
PRICE=re.compile(r"(?i)(?:\$\s?\d|\b(?:free|gratis|harga|price|pricing|subscription|per month|\/month|rp\.?\s?\d|idr\s?\d)\b)")

def grapheme_len(text):
    """Approximate Unicode extended grapheme clusters (combining/ZWJ/flags).

    Uses stdlib Unicode categories; test against platform/store counters for
    scripts whose segmentation rules need locale-specific tailoring.
    """
    count=0; join_next=False; regional_pending=False
    for ch in text:
        cp=ord(ch); category=unicodedata.category(ch)
        combining=bool(unicodedata.combining(ch)) or category in {"Mn","Mc","Me"}
        variation=0xFE00<=cp<=0xFE0F or 0xE0100<=cp<=0xE01EF
        modifier=0x1F3FB<=cp<=0x1F3FF
        regional=0x1F1E6<=cp<=0x1F1FF
        if ch=="\u200d":
            join_next=True; continue
        if combining or variation or modifier or join_next:
            join_next=False; continue
        if regional:
            if not regional_pending: count+=1
            regional_pending=not regional_pending
            continue
        regional_pending=False
        count+=1
    return count

def contains_emoji_or_pictograph(text):
    for ch in text:
        cp=ord(ch)
        if 0x1F000<=cp<=0x1FAFF or 0x2600<=cp<=0x27BF or 0x2300<=cp<=0x23FF or 0x2B00<=cp<=0x2BFF:
            return True
    return False

def lint_listing(data, limits=None):
    limits=limits or LIMITS
    required=data.get("required",REQUIRED)
    avoid=[str(x).casefold() for x in data.get("avoid_names",[]) if str(x).strip()]
    issues=[]; checked=[]
    for store,fields in limits.items():
        payload=data.get(store,{})
        req=set(required.get(store,[])) if isinstance(required,dict) else set()
        if not isinstance(payload,dict):
            issues.append({"severity":"error","field":store,"message":"store listing section must be an object"}); continue
        for key,limit in fields.items():
            raw=payload.get(key)
            if raw is None:
                if key in req: issues.append({"severity":"error","field":f"{store}.{key}","message":"required field is missing"})
                continue
            value=str(raw); length=grapheme_len(value); field=f"{store}.{key}"
            checked.append({"field":field,"graphemes":length,"limit":int(limit)})
            if not value.strip() and key in req:
                issues.append({"severity":"error","field":field,"message":"required field is empty"})
            if length>int(limit):
                issues.append({"severity":"error","field":field,"message":f"{length}/{limit} grapheme clusters; exceeds configured limit"})
            for name in avoid:
                if name and name in value.casefold():
                    issues.append({"severity":"error","field":field,"message":f"contains avoided source name {name!r}"})
            if RANKING.search(value):
                issues.append({"severity":"warning","field":field,"message":"ranking/superlative claim detected; verify evidence and store policy"})
            if PRICE.search(value):
                issues.append({"severity":"warning","field":field,"message":"price/free/subscription claim detected; verify regional accuracy and disclosure requirements"})
            if key in {"name","title","subtitle","short_description","promotional_text"} and contains_emoji_or_pictograph(value):
                issues.append({"severity":"warning","field":field,"message":"emoji or supplementary Unicode symbol in a short field; verify store rendering and policy"})
    return {"checked":checked,"issues":issues,
            "errors":sum(1 for x in issues if x["severity"]=="error"),
            "warnings":sum(1 for x in issues if x["severity"]=="warning"),
            "notice":"Configured limits are baselines only. This tool does not guarantee store approval or verify current store policy."}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("listing",type=Path)
    p.add_argument("--limits",type=Path,help="optional JSON override for current official limits")
    p.add_argument("--json",action="store_true"); p.add_argument("--strict-warnings",action="store_true")
    args=p.parse_args(argv)
    try:
        data=json.loads(args.listing.read_text(encoding="utf-8")); limits=json.loads(args.limits.read_text(encoding="utf-8")) if args.limits else LIMITS
        result=lint_listing(data,limits)
        if args.json: print(json.dumps(result,indent=2,ensure_ascii=False))
        else:
            for item in result["issues"]:
                print(f"{item['severity'].upper()} {item['field']}: {item['message']}")
            for item in result["checked"]:
                print(f"CHECK {item['field']}: {item['graphemes']}/{item['limit']} grapheme clusters")
            print(f"Summary: {result['errors']} errors, {result['warnings']} warnings. {result['notice']}")
        if result["errors"] or (args.strict_warnings and result["warnings"]): return 1
        return 0
    except (OSError,json.JSONDecodeError,TypeError,ValueError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
