#!/usr/bin/env python3
"""WCAG 2.2 contrast audit for flat or nested design-token JSON.

Accepts explicit `pairs`, or infers foreground/background pairs from token
names containing text/fg/on versus bg/background/surface. Supports Design
Tokens-style `value` and `$value` fields and 3/6 digit hexadecimal colours.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

HEX = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
FG_HINTS = ("text", "foreground", "fg", "on-")
BG_HINTS = ("background", "bg", "surface", "canvas", "base")

def expand_hex(value):
    match = HEX.fullmatch(str(value).strip())
    if not match: raise ValueError(f"invalid 3- or 6-digit hex colour: {value!r}")
    raw = match.group(1)
    if len(raw) == 3: raw = "".join(ch * 2 for ch in raw)
    return "#" + raw.upper()

def luminance(value):
    raw = expand_hex(value)[1:]
    rgb = [int(raw[i:i+2], 16) / 255 for i in (0,2,4)]
    channels = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]

def ratio(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)

def flatten_tokens(node, prefix=""):
    out = {}
    if isinstance(node, dict):
        value = node.get("$value", node.get("value"))
        if isinstance(value, str) and HEX.fullmatch(value.strip()):
            out[prefix or str(node.get("$name") or node.get("name") or "token")] = value
        else:
            for key, child in node.items():
                if key in {"$type", "type", "description", "$description", "$extensions"}: continue
                path = f"{prefix}.{key}" if prefix else str(key)
                out.update(flatten_tokens(child, path))
    elif isinstance(node, list):
        for i, child in enumerate(node): out.update(flatten_tokens(child, f"{prefix}[{i}]"))
    return out

def _level_threshold(level, text_size):
    level = level.upper(); text_size = text_size.lower()
    if text_size in {"ui", "non-text", "icon", "component"}:
        return 3.0 if level == "AA" else 4.5
    if text_size in {"large", "large-text"}:
        return 3.0 if level == "AA" else 4.5
    return 4.5 if level == "AA" else 7.0

def build_pairs(data):
    pairs = data.get("pairs", []) if isinstance(data, dict) else []
    if pairs:
        return pairs
    source = data.get("tokens", data) if isinstance(data, dict) else data
    tokens = flatten_tokens(source)
    foregrounds = {k:v for k,v in tokens.items() if any(h in k.casefold() for h in FG_HINTS)}
    backgrounds = {k:v for k,v in tokens.items() if any(h in k.casefold() for h in BG_HINTS)}
    inferred=[]
    for fg_name, fg_value in foregrounds.items():
        for bg_name, bg_value in backgrounds.items():
            if fg_name == bg_name: continue
            # Keep the inference intentionally conservative and auditable.
            inferred.append({"name":f"{fg_name} on {bg_name}","foreground":fg_value,"background":bg_value,
                             "text_size":"normal","level":"AA","inferred":True})
    return inferred

def audit(data):
    pairs=build_pairs(data)
    if not pairs: raise ValueError("provide explicit 'pairs' or inferable foreground/background colour tokens")
    results=[]
    default_level=str(data.get("level","AA")) if isinstance(data,dict) else "AA"
    for index,pair in enumerate(pairs,1):
        name=pair.get("name",f"pair {index}")
        level=str(pair.get("level",default_level)).upper()
        if level not in {"AA","AAA"}: raise ValueError(f"{name}: level must be AA or AAA")
        size=str(pair.get("text_size",pair.get("size","normal"))).lower()
        minimum=float(pair.get("minimum",_level_threshold(level,size)))
        value=ratio(pair["foreground"],pair["background"])
        results.append({"name":name,"foreground":expand_hex(pair["foreground"]),
                        "background":expand_hex(pair["background"]),"ratio":round(value,3),
                        "minimum":minimum,"level":level,"text_size":size,
                        "pass":value>=minimum,"inferred":bool(pair.get("inferred",False))})
    return {"results":results,"pairs":len(results),"passed":sum(1 for x in results if x["pass"]),
            "failed":sum(1 for x in results if not x["pass"]),"source":"explicit pairs or inferred semantic tokens"}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("tokens",type=Path)
    p.add_argument("--json",action="store_true"); p.add_argument("--level",choices=["AA","AAA"],default=None)
    args=p.parse_args(argv)
    try:
        data=json.loads(args.tokens.read_text(encoding="utf-8"))
        if args.level: data["level"]=args.level
        result=audit(data)
        if args.json: print(json.dumps(result,indent=2,ensure_ascii=False))
        else:
            for row in result["results"]:
                label="PASS" if row["pass"] else "FAIL"
                inferred=" [inferred]" if row["inferred"] else ""
                print(f"{label} {row['name']}{inferred}: {row['ratio']:.2f}:1 (WCAG {row['level']} {row['text_size']}; minimum {row['minimum']:.1f}:1)")
            print(f"Summary: {result['passed']} passed, {result['failed']} failed")
        return 1 if result["failed"] else 0
    except (OSError,json.JSONDecodeError,KeyError,TypeError,ValueError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
