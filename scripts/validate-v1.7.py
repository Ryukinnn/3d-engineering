#!/usr/bin/env python3
"""Validate the v1.7.0 RyuAnimation impact technique extension."""
from __future__ import annotations
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/'.agents'/'skills'
IMPACT=[
'Impact Animation','Impact Reaction','Hit Reaction','Anticipation & Follow-Through',
'Force & Weight Animation','Secondary Motion','Camera Shake','Shockwave Effect',
'Environmental Interaction','Debris Simulation','Dust Explosion','Ground Cracking',
'Pressure Wave Distortion','Object Displacement','Destruction Simulation',
'Secondary Impact Effect'
]

def fail(message: str) -> None:
    print('FAIL: '+message, file=sys.stderr)
    raise SystemExit(1)

def read(path: Path) -> str:
    return path.read_text(encoding='utf-8')

def skill_version(path: Path) -> str:
    for line in read(path).splitlines():
        if line.strip().startswith('version:'):
            return line.split(':',1)[1].strip().strip('"').strip("'")
    return ''

def main() -> int:
    for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender','ryu-clone'):
        path=SKILLS/slug/'SKILL.md'
        if not path.is_file(): fail(f'missing {slug}/SKILL.md')
        if skill_version(path)!='1.7.0': fail(f'{slug} metadata version must be 1.7.0')
    doc=ROOT/'docs/IMPACT-ANIMATION-v1.7.md'
    ref=SKILLS/'ryu-animation/references/impact-animation-v1.7.md'
    sources=SKILLS/'ryu-animation/references/impact-animation-sources-v1.7.md'
    brief=SKILLS/'ryu-animation/templates/impact-sequence-brief-v1.7.md'
    coverage=SKILLS/'ryu-animation/templates/impact-sequence-coverage-v1.7.md'
    for path in (doc,ref,sources,brief,coverage):
        if not path.is_file(): fail(f'missing v1.7 impact file: {path.relative_to(ROOT)}')
    guide=read(doc)
    reference=read(ref)
    skill=read(SKILLS/'ryu-animation'/'SKILL.md')
    template=read(coverage)
    for name in IMPACT:
        if name.casefold() not in guide.casefold(): fail(f'impact guide missing definition: {name}')
        if name.casefold() not in reference.casefold(): fail(f'portable reference missing definition: {name}')
        if name.casefold() not in template.casefold(): fail(f'coverage template missing row: {name}')
        if name.casefold() not in skill.casefold(): fail(f'RyuAnimation entrypoint does not declare: {name}')
    rows=[line for line in template.splitlines() if line.startswith('| ') and line.count('|')>=8]
    if len(rows)!=17: fail(f'impact coverage template must have header plus 16 rows, found {len(rows)}')
    for marker in ('shared event record','Secondary Impact Effect','Pressure Wave Distortion',
                   'Destruction Simulation','Debris Simulation','deterministic'):
        if marker.casefold() not in guide.casefold(): fail(f'impact guide missing production contract marker: {marker}')
    for marker in ('evaluate all 16','complete 16-layer impact stack','impact-sequence-coverage-v1.7.md',
                   'deterministic authored/procedural fallbacks'):
        if marker.casefold() not in skill.casefold(): fail(f'RyuAnimation entrypoint missing mandatory behavior: {marker}')
    for marker in ('Blender','Unreal Engine','Unity','Godot'):
        if marker.casefold() not in guide.casefold(): fail(f'impact adapters missing: {marker}')
    for marker in ('docs.blender.org','dev.epicgames.com','docs.unity3d.com','docs.godotengine.org'):
        if marker not in read(sources): fail(f'official impact source index missing: {marker}')
    readme=read(ROOT/'README.md')
    if '**Versi:** 1.7.0' not in readme or '**3D Engineering v1.7.0**' not in readme:
        fail('README version/header/footer must be 1.7.0')
    if '## 1.7.0 — impact animation system' not in read(ROOT/'CHANGELOG.md'):
        fail('CHANGELOG missing v1.7.0 release')
    matrix=read(ROOT/'docs/TECHNIQUE-MATRIX.md')
    for name in IMPACT:
        if name.casefold() not in matrix.casefold(): fail(f'technique matrix missing: {name}')
    if 'Impact animation production (v1.7.0)' not in read(ROOT/'AGENTS.md'):
        fail('AGENTS.md missing v1.7 instructions')
    for host in ('.claude/commands/RyuAnimation.md','.opencode/commands/RyuAnimation.md'):
        if 'impact-animation-v1.7.md' not in read(ROOT/host): fail(f'{host} missing v1.7 impact routing')
    if 'python scripts/validate-v1.7.py' not in read(ROOT/'.github/workflows/validate.yml'):
        fail('CI workflow does not run v1.7 validator')
    print('PASS: v1.7.0 metadata, all 16 impact techniques, coordinated event workflow, coverage templates, engine adapters, and source index')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
