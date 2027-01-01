#!/usr/bin/env python3
"""Find source-brand markers in paths and text assets before release.

The scanner reports candidates only; inspect context before changing anything.
It does not alter files and skips common generated, dependency and binary trees.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

SKIP_DIRS={".git","node_modules","dist","build",".venv","venv","__pycache__",
           ".next","coverage","vendor","target",".idea",".pytest_cache"}
SKIP_SUFFIXES={".png",".jpg",".jpeg",".webp",".gif",".ico",".pdf",".zip",".gz",".woff",".woff2",".ttf",".otf",".mp4",".mov",".blend",".sqlite",".db"}
TEXT_SUFFIXES={".md",".txt",".html",".htm",".css",".scss",".sass",".js",".jsx",".ts",".tsx",".json",".yaml",".yml",".toml",".xml",".svg",".py",".sh",".ps1",".env",".ini",".properties",".java",".kt",".swift",".go",".rs",".php",".vue",".svelte",".sql",".csv"}

def load_config(path): return json.loads(path.read_text(encoding="utf-8"))
def _flex_name_pattern(value):
    parts=[re.escape(x) for x in re.split(r"[\s._-]+",str(value).strip()) if x]
    return r"(?i)(?<![\w])" + r"[\s._-]*".join(parts) + r"(?![\w])" if parts else r"(?!)"
def _hex_variants(value):
    raw=str(value).strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}",raw):
        expanded="".join(c*2 for c in raw)
        return {raw.casefold(),expanded.casefold()}
    if re.fullmatch(r"[0-9a-fA-F]{6}",raw):
        short="".join(raw[i] for i in (0,2,4)) if raw[0]==raw[1] and raw[2]==raw[3] and raw[4]==raw[5] else None
        return {raw.casefold(), *([short.casefold()] if short else [])}
    return {raw.casefold()}
def _iter_files(root,include_replica,max_size):
    for path in root.rglob("*"):
        try: relative=path.relative_to(root)
        except ValueError: continue
        parts=set(relative.parts)
        if not path.is_file() or parts & SKIP_DIRS: continue
        if not include_replica and relative.parts and relative.parts[0] in {"replica","clone-screens","screenshots-original"}: continue
        if path.suffix.lower() in SKIP_SUFFIXES: continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"Dockerfile","Makefile","Procfile",".gitignore",".npmrc"}: continue
        try:
            if path.stat().st_size>max_size: continue
        except OSError: continue
        yield path,relative

def scan(root,names=(),domains=(),colours=(),include_replica=False,max_size=2_000_000):
    root=Path(root).resolve()
    needles=[]
    for kind,values in (("name",names),("domain",domains),("colour",colours)):
        for value in values:
            if not str(value).strip(): continue
            if kind=="name": needles.append((kind,str(value),re.compile(_flex_name_pattern(value))))
            elif kind=="domain": needles.append((kind,str(value),re.compile(r"(?i)(?<![\w.-])"+re.escape(str(value).strip())+r"(?![\w.-])")))
            else:
                variants=_hex_variants(value)
                patt=r"(?i)(?<![0-9a-f])#?(?:"+"|".join(re.escape(v) for v in sorted(variants,key=len,reverse=True))+r")(?![0-9a-f])"
                needles.append((kind,str(value),re.compile(patt)))
    findings=[]
    for path,relative in _iter_files(root,include_replica,max_size):
        rel_name=relative.as_posix()
        for kind,needle,pattern in needles:
            if pattern.search(rel_name): findings.append((rel_name,0,kind,needle,"[path/name match]"))
        try: content=path.read_text(encoding="utf-8")
        except (UnicodeDecodeError,OSError): continue
        for line_no,line in enumerate(content.splitlines(),1):
            for kind,needle,pattern in needles:
                if pattern.search(line): findings.append((rel_name,line_no,kind,needle,line.strip()[:220]))
    return findings

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("root",type=Path)
    p.add_argument("--config",type=Path); p.add_argument("--avoid",default=""); p.add_argument("--domains",default="")
    p.add_argument("--colours","--colors",dest="colours",default=""); p.add_argument("--include-replica",action="store_true")
    p.add_argument("--max-size",type=int,default=2_000_000); p.add_argument("--json",action="store_true")
    args=p.parse_args(argv)
    try:
        if args.max_size<1: raise ValueError("--max-size must be positive")
        names=[x.strip() for x in args.avoid.split(",") if x.strip()]
        domains=[x.strip() for x in args.domains.split(",") if x.strip()]
        colours=[x.strip() for x in args.colours.split(",") if x.strip()]
        if args.config:
            cfg=load_config(args.config); names+=cfg.get("avoid_names",[]); domains+=cfg.get("avoid_domains",[]); colours+=cfg.get("avoid_colours",[])
        if not (names or domains or colours): raise ValueError("provide --avoid/--domains/--colours or --config")
        findings=scan(args.root,names,domains,colours,args.include_replica,args.max_size)
        if args.json:
            print(json.dumps([{"path":x[0],"line":x[1],"kind":x[2],"marker":x[3],"context":x[4]} for x in findings],indent=2,ensure_ascii=False))
        else:
            for item in findings: print(f"FOUND {item[0]}:{item[1]} [{item[2]}:{item[3]}] {item[4]}")
            print(f"{len(findings)} potential source-brand markers found; inspect each context before editing.")
        return 1 if findings else 0
    except (OSError,json.JSONDecodeError,ValueError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
