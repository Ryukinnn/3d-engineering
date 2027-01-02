#!/usr/bin/env python3
"""Validate the v1.5.0 four-skill package and its 38-technique/VFX/clone additions."""
from __future__ import annotations
import re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/'.agents'/'skills'
EXPECTED={
 'ryu-animation':'RyuAnimation',
 'ryu-games-3d':'RyuGames3D',
 'ryu-design-blender':'RyuDesignBlender',
 'ryu-clone':'RyuClone',
}
CORE=['Idle motion','Camera orbit','Reaction beat','Camera shake','Lightning flicker','Shot variation','PBR material','Reflection','Volumetric light','Particle system','Procedural geometry','PBR textures','Atmospheric scattering','Volumetric clouds','GPU particles','Motion blur','Easing','Spring','Squash & Stretch','Follow-through','Stagger','Floating','Sprite','Motion trail','Procedural instancing','Planar reflections','Emissive bloom','Color grading']
EXTRA=['Procedural Noise','Softbox Key Light','Bump Mapping','Instance Scattering','Roughness Variation','Water Refraction','Practical Lights','Volumetric Steam','Depth of Field','Bloom + Color Grade']
def fail(message): print(f'FAIL: {message}',file=sys.stderr); raise SystemExit(1)
def frontmatter(path):
 text=path.read_text(encoding='utf-8')
 if not text.startswith('---\n'): fail(f'no frontmatter: {path.relative_to(ROOT)}')
 end=text.find('\n---\n',4)
 if end<0: fail(f'unclosed frontmatter: {path.relative_to(ROOT)}')
 block=text[4:end]
 fields={}
 for line in block.splitlines():
  if ':' in line:
   k,v=line.split(':',1)
   key=k.strip()
   if key == 'version' or not line.startswith(' '):
    fields[key]=v.strip().strip('\"\'')
 return fields,text
def main():
 if not SKILLS.is_dir(): fail('missing .agents/skills')
 actual={p.name for p in SKILLS.iterdir() if p.is_dir()}
 if actual!=set(EXPECTED): fail(f'expected four skill folders {sorted(EXPECTED)}, found {sorted(actual)}')
 for slug,display in EXPECTED.items():
  skill=SKILLS/slug/'SKILL.md'
  if not skill.is_file(): fail(f'missing {skill.relative_to(ROOT)}')
  fm,body=frontmatter(skill)
  if fm.get('name')!=slug: fail(f'{slug}: invalid frontmatter name {fm.get("name")}')
  if fm.get('version') not in ('1.5.0','1.6.0','1.7.0'): fail(f'{slug}: expected compatible version 1.5.0, 1.6.0 or 1.7.0')
  if not fm.get('description') or len(fm['description'])>1024: fail(f'{slug}: description missing/too long')
  refs=SKILLS/slug/'references'
  if not refs.is_dir() or not list(refs.glob('*.md')): fail(f'{slug}: references missing')
  if slug in ('ryu-animation','ryu-games-3d','ryu-design-blender'):
   required=['technique-auto-application-v1.5.md','vfx-production-v1.5.md']
   if slug in ('ryu-animation','ryu-games-3d'): required += ['technique-expansion-v1.5.md']
   if slug=='ryu-design-blender': required += ['modeling-standard-v1.5.md','rigging-and-export-v1.5.md','vfx-asset-authoring-v1.5.md','technique-catalog-v1.5.md']
   for filename in required:
    if not (refs/filename).is_file(): fail(f'{slug}: missing reference {filename}')
   combined='\n'.join(p.read_text(encoding='utf-8') for p in refs.glob('*.md'))
   missing=[x for x in CORE+EXTRA if x.casefold() not in combined.casefold()]
   if missing: fail(f'{slug}: catalog/reference missing technique(s): {missing}')
  else:
   required=['eleven-phase-method-v1.5.md','clean-room-and-evidence-v1.5.md','parity-and-research-v1.5.md','brand-launch-deploy-v1.5.md']
   for filename in required:
    if not (refs/filename).is_file(): fail(f'ryu-clone: missing {filename}')
   for script in ['parity.py','contrast.py','brand_sweep.py','reviews_analyzer.py','listing_lint.py','screenshot_diff.py','imgdiff.py','reviews.py','sweep.py','listing.py']:
    if not (SKILLS/slug/'scripts'/script).is_file(): fail(f'ryu-clone: missing script {script}')
   tool_specs={'parity.py':['--fail-under','80% weighted feature score + 20% visual layout score','original'], 'contrast.py':['WCAG 2.2','flatten_tokens'], 'brand_sweep.py':['--include-replica','--max-size'], 'reviews_analyzer.py':['thin_evidence','_rating_weight','missing_or_invalid_http_url'], 'listing_lint.py':['grapheme_len','RANKING','PRICE'], 'screenshot_diff.py':['--pixel-tolerance','--normalize-width','bit_depth']}
   for script,markers in tool_specs.items():
    source=(SKILLS/slug/'scripts'/script).read_text(encoding='utf-8')
    for marker in markers:
     if marker not in source: fail(f'ryu-clone: {script} missing expected capability marker {marker!r}')
 # All four Claude/OpenCode aliases must exist and resolve to matching Agent Skill IDs.
 for host in ('.claude/commands','.opencode/commands'):
  for alias,slug in [('RyuAnimation','ryu-animation'),('RyuGames3D','ryu-games-3d'),('RyuDesignBlender','ryu-design-blender'),('RyuClone','ryu-clone')]:
   path=ROOT/host/(alias+'.md')
   if not path.is_file() or slug not in path.read_text(encoding='utf-8'):
    fail(f'missing or invalid alias {host}/{alias}.md')
 # Installers must include all four skill IDs and safely handle prior installations.
 bash_installer=ROOT/'scripts/install.sh'
 ps_installer=ROOT/'scripts/install.ps1'
 bash_text=bash_installer.read_text(encoding='utf-8')
 ps_text=ps_installer.read_text(encoding='utf-8')
 for path,text in ((bash_installer,bash_text),(ps_installer,ps_text)):
  for slug in EXPECTED:
   if slug not in text: fail(f'{path.relative_to(ROOT)} does not install {slug}')
 if 'Backed up previous skill to:' not in bash_text or 'Already current:' not in bash_text:
  fail('Bash installer must back up changed skills and skip identical ones')
 if 'Refusing to overwrite existing directory:' in bash_text:
  fail('Bash installer still aborts on an existing skill directory')
 if 'function Test-SameDirectory' not in ps_text or 'Get-UniqueBackupPath' not in ps_text:
  fail('PowerShell installer lacks idempotent directory comparison/backup helpers')
 if 'Backed up previous skill to:' not in ps_text or 'Command already current:' not in ps_text:
  fail('PowerShell installer must back up changed skills/aliases and skip identical ones')
 if 'Refusing to overwrite existing directory:' in ps_text:
  fail('PowerShell installer still aborts on an existing skill directory')
 # Check all original and supplemental techniques in matrix and v1.5 expansion.
 docs=(ROOT/'docs/TECHNIQUE-EXPANSION-v1.5.md').read_text(encoding='utf-8')
 matrix=(ROOT/'docs/TECHNIQUE-MATRIX.md').read_text(encoding='utf-8')
 for name in CORE+EXTRA:
  if name.casefold() not in docs.casefold() and name.casefold() not in matrix.casefold(): fail(f'missing technique in docs: {name}')
 if 'replica-skill' not in (ROOT/'THIRD-PARTY-NOTICES.md').read_text(encoding='utf-8').casefold(): fail('missing replica-skill acknowledgement')
 # One shared monitoring protocol and one canonical implementation serve all four skills.
 for slug in EXPECTED:
  refs=SKILLS/slug/'references'
  for name in ('watchdog-protocol-v1.5.md','runtime-adapters-v1.5.md'):
   if not (refs/name).is_file(): fail(f'{slug}: missing monitoring/runtime reference {name}')
 canonical=SKILLS/'ryu-animation'/'scripts'/'ryu_task_watchdog.py'
 if not canonical.is_file(): fail('missing canonical RyuAnimation watchdog implementation')
 canonical_text=canonical.read_text(encoding='utf-8')
 for marker in ('sqlite3.connect','watcher_leases','lease'):
  if marker not in canonical_text: fail(f'canonical watchdog implementation missing {marker}')
 for slug in ('ryu-games-3d','ryu-design-blender','ryu-clone'):
  wrapper=SKILLS/slug/'scripts'/'ryu_task_watchdog.py'
  if not wrapper.is_file(): fail(f'{slug}: missing shared watchdog delegate')
  source=wrapper.read_text(encoding='utf-8')
  if 'ryu-animation' not in source or 'subprocess.run' not in source: fail(f'{slug}: wrapper does not delegate to the canonical watcher')
 protocol=(ROOT/'docs/TASK-MONITORING-v1.5.md').read_text(encoding='utf-8')
 adapters=(ROOT/'docs/RUNTIME-ADAPTERS-v1.5.md').read_text(encoding='utf-8')
 for phrase in ('task-registry.sqlite3','60 seconds','180 seconds','initial registry scan','lease'):
  if phrase.casefold() not in protocol.casefold(): fail(f'task monitoring protocol missing {phrase}')
 for host in ('Codex','Claude Code','Antigravity','OpenCode'):
  if host not in adapters: fail(f'runtime adapter docs missing {host}')
 if not (ROOT/'licenses/REPLICA-SKILL-MIT-LICENSE.txt').is_file(): fail('missing upstream MIT license notice')
 # Remote-first install contract: all public users can install from GitHub without cloning this repo.
 install_doc=ROOT/'docs/INSTALL-FROM-GITHUB.md'
 if not install_doc.is_file(): fail('missing direct-from-GitHub installation guide')
 install_text=install_doc.read_text(encoding='utf-8')
 agents_doc=ROOT/'AGENTS.md'
 if not agents_doc.is_file(): fail('missing repository-level agent install guidance')
 agents_text=agents_doc.read_text(encoding='utf-8')
 for marker in ('gh skill install Ryukinnn/3d-engineering','v2.91.0','--all','--allow-hidden-dirs','--agent codex','--agent claude-code','--agent antigravity','--agent opencode','--scope user','--scope project','Codex native fallback','@skill-id'):
  if marker not in install_text: fail(f'remote install guide missing {marker}')
 for marker in ('Do not ask the user to clone/download','--all --allow-hidden-dirs','Never bypass sandbox policy','$skill-installer','@skill-id'):
  if marker not in agents_text: fail(f'AGENTS.md missing installation policy: {marker}')
 readme=(ROOT/'README.md').read_text(encoding='utf-8')
 if 'docs/INSTALL-FROM-GITHUB.md' not in readme: fail('README does not link the remote install guide')
 print('PASS: four skills, 38 techniques, VFX, RyuClone, aliases, auto-backup installers, remote GitHub install guidance, and third-party notice')
 return 0
if __name__=='__main__': raise SystemExit(main())
