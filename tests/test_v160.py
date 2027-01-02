import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/'.agents'/'skills'
TECHNIQUES=[
'Idle motion','Camera orbit','Reaction beat','Camera shake','Lightning flicker','Shot variation',
'PBR material','Reflection','Volumetric light','Particle system','Procedural geometry','PBR textures',
'Atmospheric scattering','Volumetric clouds','GPU particles','Motion blur','Easing','Spring','Squash & Stretch',
'Follow-through','Stagger','Floating','Sprite','Motion trail','Procedural instancing','Planar reflections',
'Emissive bloom','Color grading','Procedural Noise','Softbox Key Light','Bump Mapping','Instance Scattering',
'Roughness Variation','Water Refraction','Practical Lights','Volumetric Steam','Depth of Field','Bloom + Color Grade']

class V160ProductionContractTests(unittest.TestCase):
    def test_all_four_skills_are_v160(self):
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender','ryu-clone'):
            body=(SKILLS/slug/'SKILL.md').read_text(encoding='utf-8')
            self.assertRegex(body,r'(?m)^[ \t]*version:\s*"1\.(?:6|7)\.0"$',slug)
    def test_three_3d_skills_have_common_refs_and_templates(self):
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender'):
            base=SKILLS/slug
            for name in ('technique-execution-v1.6.md','production-methods-v1.6.md',
                         '2.5d-production-v1.6.md','official-3d-references-v1.6.md'):
                self.assertTrue((base/'references'/name).is_file(),f'{slug}/{name}')
            self.assertTrue((base/'templates/design-decisions-v1.6.md').is_file())
    def test_each_coverage_template_contains_exact_38_named_rows(self):
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender'):
            content=(SKILLS/slug/'templates/technique-coverage-v1.6.md').read_text(encoding='utf-8')
            self.assertEqual(sum(1 for name in TECHNIQUES if name.casefold() in content.casefold()),38)
            rows=[line for line in content.splitlines() if line.startswith('| ') and line.count('|')>=7]
            self.assertEqual(len(rows),39)
    def test_gate_contract_blocks_prompt_only_and_fake_evidence(self):
        content=(ROOT/'docs/TECHNIQUE-EXECUTION-v1.6.md').read_text(encoding='utf-8')
        for phrase in ('A technique in a prompt','Never invent paths','Gate 3','Gate 6','Final coverage'):
            self.assertIn(phrase,content)
    def test_2_5d_workflow_covers_engine_patterns(self):
        content=(ROOT/'docs/2.5D-PRODUCTION-v1.6.md').read_text(encoding='utf-8')
        for phrase in ('Sprite3D','AnimatedSprite3D','Paper2D','Flipbook','SpriteRenderer','cutout rig','depth lanes'):
            self.assertIn(phrase,content)
    def test_clone_stays_outside_38_3d_techniques(self):
        clone=(SKILLS/'ryu-clone'/'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('does not consume or report the 38 3D techniques',clone)


    def test_deep_reasoning_and_realism_docs_and_templates_exist(self):
        for name in ('DEEP-REASONING-AND-RESEARCH-v1.6.md','REAL-WORLD-VISUAL-STANDARD-v1.6.md'):
            self.assertTrue((ROOT/'docs'/name).is_file(),name)
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender'):
            base=SKILLS/slug
            for name in ('references/deep-reasoning-and-research-v1.6.md',
                         'references/real-world-visual-standard-v1.6.md',
                         'templates/research-log-v1.6.md'):
                self.assertTrue((base/name).is_file(),f'{slug}/{name}')
    def test_all_three_3d_skills_require_research_and_real_life_default(self):
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender'):
            body=(SKILLS/slug/'SKILL.md').read_text(encoding='utf-8').casefold()
            for marker in ('deep reasoning','authorized browser/search','research-log-v1.6.md',
                           'real-life / photorealistic','real-world-visual-standard-v1.6.md'):
                self.assertIn(marker,body,f'{slug}: {marker}')
    def test_reasoning_protocol_avoids_unlimited_reasoning_claim(self):
        body=(ROOT/'docs/DEEP-REASONING-AND-RESEARCH-v1.6.md').read_text(encoding='utf-8')
        for marker in ('does not promise literally unlimited reasoning','publication/update/access dates',
                       'image thumbnails are discovery leads','Stop when acceptance criteria pass',
                       'Never invent citations'):
            self.assertIn(marker,body)
    def test_realism_standard_preserves_user_style_and_2_5d(self):
        body=(ROOT/'docs/REAL-WORLD-VISUAL-STANDARD-v1.6.md').read_text(encoding='utf-8').casefold()
        for marker in ('grounded real-life','unless the user explicitly asks','2.5d',
                       'realism is not a filter','dimensions approximate'):
            self.assertIn(marker,body)
    def test_research_log_tracks_source_provenance(self):
        body=(SKILLS/'ryu-animation'/'templates/research-log-v1.6.md').read_text(encoding='utf-8')
        for marker in ('Canonical URL','Publication date','Updated date','Access date',
                       'What it does not prove','License / usage notes','Conflicting evidence'):
            self.assertIn(marker,body)

if __name__=='__main__':
    unittest.main()
