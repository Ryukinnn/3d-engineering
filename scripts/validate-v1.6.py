#!/usr/bin/env python3
"""Validate the v1.6.0 evidence-gated 3D production contract."""
from __future__ import annotations
import re, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/'.agents'/'skills'
THREE=('ryu-animation','ryu-games-3d','ryu-design-blender')
ALL=THREE+('ryu-clone',)
TECHNIQUES=[
'Idle motion','Camera orbit','Reaction beat','Camera shake','Lightning flicker','Shot variation',
'PBR material','Reflection','Volumetric light','Particle system','Procedural geometry','PBR textures',
'Atmospheric scattering','Volumetric clouds','GPU particles','Motion blur','Easing','Spring','Squash & Stretch',
'Follow-through','Stagger','Floating','Sprite','Motion trail','Procedural instancing','Planar reflections',
'Emissive bloom','Color grading','Procedural Noise','Softbox Key Light','Bump Mapping','Instance Scattering',
'Roughness Variation','Water Refraction','Practical Lights','Volumetric Steam','Depth of Field','Bloom + Color Grade']

def fail(message: str) -> None:
    print('FAIL: '+message, file=sys.stderr)
    raise SystemExit(1)

def read(path: Path) -> str:
    return path.read_text(encoding='utf-8')

def version(path: Path) -> str:
    match=re.search(r'^[ \t]*version:\s*["\']?([0-9.]+)',read(path),re.M)
    return match.group(1) if match else ''

def main() -> int:
    for slug in ALL:
        path=SKILLS/slug/'SKILL.md'
        if not path.is_file(): fail(f'missing skill {slug}')
        if version(path) not in ('1.6.0','1.7.0'): fail(f'{slug} metadata version must be 1.6.0 or 1.7.0')
    for name in ('TECHNIQUE-EXECUTION-v1.6.md','3D-PRODUCTION-METHODS-v1.6.md','2.5D-PRODUCTION-v1.6.md','OFFICIAL-3D-REFERENCES-v1.6.md','DEEP-REASONING-AND-RESEARCH-v1.6.md','REAL-WORLD-VISUAL-STANDARD-v1.6.md'):
        if not (ROOT/'docs'/name).is_file(): fail(f'missing docs/{name}')
    contract=read(ROOT/'docs/TECHNIQUE-EXECUTION-v1.6.md')
    for marker in ('Gate 0','Gate 1','Gate 2','Gate 3','Gate 4','Gate 5','Gate 6','Gate 7',
                   'APPLIED','NOT_APPLICABLE','UNAVAILABLE','DEFERRED','ASSUMPTION','forcing every technique'):
        if marker.casefold() not in contract.casefold(): fail(f'execution contract missing {marker}')
    for slug in THREE:
        base=SKILLS/slug
        required=('references/technique-execution-v1.6.md','references/production-methods-v1.6.md',
                  'references/2.5d-production-v1.6.md','references/official-3d-references-v1.6.md',
                  'templates/technique-coverage-v1.6.md','templates/design-decisions-v1.6.md',
                  'templates/research-log-v1.6.md','references/deep-reasoning-and-research-v1.6.md',
                  'references/real-world-visual-standard-v1.6.md')
        for name in required:
            if not (base/name).is_file(): fail(f'{slug}: missing {name}')
        coverage=read(base/'templates/technique-coverage-v1.6.md')
        missing=[name for name in TECHNIQUES if name.casefold() not in coverage.casefold()]
        if missing: fail(f'{slug}: coverage template missing {missing}')
        rows=[line for line in coverage.splitlines() if line.startswith('| ') and line.count('|')>=7]
        if len(rows)!=39: fail(f'{slug}: expected header plus 38 technique rows, found {len(rows)}')
        skill=read(base/'SKILL.md')
        for marker in ('technique-execution-v1.6.md','design-decisions-v1.6.md','technique-coverage','2.5d-production-v1.6.md','deep-reasoning-and-research-v1.6.md',
                       'real-world-visual-standard-v1.6.md','research-log-v1.6.md','real-life','38'):
            if marker.casefold() not in skill.casefold(): fail(f'{slug}: SKILL.md missing {marker}')
    twod=read(ROOT/'docs/2.5D-PRODUCTION-v1.6.md')
    for marker in ('Sprite3D','AnimatedSprite3D','Paper2D','Flipbook','SpriteRenderer','depth','collision','sorting','billboard'):
        if marker.casefold() not in twod.casefold(): fail(f'2.5D guide missing {marker}')
    official=read(ROOT/'docs/OFFICIAL-3D-REFERENCES-v1.6.md')
    for domain in ('docs.blender.org','dev.epicgames.com','docs.unity3d.com','docs.godotengine.org','registry.khronos.org'):
        if domain not in official: fail(f'official reference index missing {domain}')
    matrix=read(ROOT/'docs/TECHNIQUE-MATRIX.md')
    if 'v1.6.0 evidence-gated implementation contract' not in matrix: fail('technique matrix not upgraded')
    readme=read(ROOT/'README.md')
    if '**Versi:** 1.7.0' not in readme or 'docs/2.5D-PRODUCTION-v1.6.md' not in readme:
        fail('README version or 2.5D link missing')
    agents=read(ROOT/'AGENTS.md')
    if 'Executing 3D Engineering skills' not in agents: fail('AGENTS.md missing v1.6 execution guidance')
    print('PASS: v1.6.0+ compatible skill versions, 38 techniques, evidence gates, real-life defaults, web research and 2.5D workflow')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
