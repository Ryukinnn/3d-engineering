import unittest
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

class V170ImpactAnimationTests(unittest.TestCase):
    def test_all_four_skills_are_v170(self):
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender','ryu-clone'):
            body=(SKILLS/slug/'SKILL.md').read_text(encoding='utf-8')
            self.assertIn('version: "1.7.0"',body,slug)

    def test_all_sixteen_techniques_have_dedicated_implementation_guidance(self):
        guide=(ROOT/'docs/IMPACT-ANIMATION-v1.7.md').read_text(encoding='utf-8')
        reference=(SKILLS/'ryu-animation/references/impact-animation-v1.7.md').read_text(encoding='utf-8')
        for name in IMPACT:
            with self.subTest(technique=name):
                self.assertIn(name.casefold(),guide.casefold())
                self.assertIn(name.casefold(),reference.casefold())

    def test_coverage_template_has_exactly_sixteen_rows(self):
        content=(SKILLS/'ryu-animation/templates/impact-sequence-coverage-v1.7.md').read_text(encoding='utf-8')
        rows=[line for line in content.splitlines() if line.startswith('| ') and line.count('|')>=8]
        self.assertEqual(len(rows),17)
        for name in IMPACT:
            self.assertIn(name.casefold(),content.casefold())

    def test_animation_entrypoint_requires_full_impact_stack_for_impact_tasks(self):
        skill=(SKILLS/'ryu-animation'/'SKILL.md').read_text(encoding='utf-8').casefold()
        for phrase in ('evaluate all 16','complete 16-layer impact stack','impact-sequence-coverage-v1.7.md',
                       'deterministic authored/procedural fallbacks'):
            self.assertIn(phrase,skill)

    def test_distinct_layers_are_not_collapsed(self):
        guide=(ROOT/'docs/IMPACT-ANIMATION-v1.7.md').read_text(encoding='utf-8').casefold()
        for phrase in ('pressure-wave distortion','breakup of the parent object','debris simulation',
                       'secondary impact effect'):
            self.assertIn(phrase,guide)

    def test_dcc_and_engine_adapters_are_documented(self):
        guide=(ROOT/'docs/IMPACT-ANIMATION-v1.7.md').read_text(encoding='utf-8')
        for name in ('Blender','Unreal Engine','Unity','Godot'):
            self.assertIn(name,guide)
        source=(SKILLS/'ryu-animation/references/impact-animation-sources-v1.7.md').read_text(encoding='utf-8')
        for domain in ('docs.blender.org','dev.epicgames.com','docs.unity3d.com','docs.godotengine.org'):
            self.assertIn(domain,source)

    def test_impact_brief_and_sources_exist(self):
        for path in ('templates/impact-sequence-brief-v1.7.md',
                     'references/impact-animation-sources-v1.7.md'):
            self.assertTrue((SKILLS/'ryu-animation'/path).is_file(),path)

    def test_non_impact_work_does_not_force_destructive_effects(self):
        guide=(ROOT/'docs/IMPACT-ANIMATION-v1.7.md').read_text(encoding='utf-8').casefold()
        self.assertIn('do not inject a destructive event into an unrelated animation',guide)
        self.assertIn('non-impact task',guide)

if __name__=='__main__':
    unittest.main()
