import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / '.agents' / 'skills'


class PackageTests(unittest.TestCase):
    def test_expected_skills_exist(self):
        self.assertTrue((SKILLS / 'ryu-animation' / 'SKILL.md').is_file())
        self.assertTrue((SKILLS / 'ryu-games-3d' / 'SKILL.md').is_file())
        self.assertTrue((SKILLS / 'ryu-design-blender' / 'SKILL.md').is_file())
        self.assertTrue((SKILLS / 'ryu-clone' / 'SKILL.md').is_file())

    def test_agent_skill_frontmatter_names(self):
        for slug in ('ryu-animation', 'ryu-games-3d', 'ryu-design-blender', 'ryu-clone'):
            body = (SKILLS / slug / 'SKILL.md').read_text(encoding='utf-8')
            self.assertTrue(body.startswith('---\n'))
            match = re.search(r'^name:\s*(\S+)\s*$', body, re.MULTILINE)
            self.assertIsNotNone(match, slug)
            self.assertEqual(match.group(1), slug)
            self.assertRegex(match.group(1), r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
            self.assertRegex(body, re.compile(r'^description:\s*.+$', re.MULTILINE))

    def test_pbr_material_and_texture_are_distinct(self):
        animation = (SKILLS / 'ryu-animation' / 'SKILL.md').read_text(encoding='utf-8')
        games = (SKILLS / 'ryu-games-3d' / 'SKILL.md').read_text(encoding='utf-8')
        catalog = (SKILLS / 'ryu-animation' / 'references' / 'technique-catalog.md').read_text(encoding='utf-8')
        for text in (animation, games, catalog):
            self.assertIn('PBR material', text)
            self.assertIn('PBR textures', text)
        self.assertIn('12 and 26', catalog)

    def test_game_skill_is_not_animation_copy(self):
        animation = (SKILLS / 'ryu-animation' / 'SKILL.md').read_text(encoding='utf-8')
        games = (SKILLS / 'ryu-games-3d' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertNotEqual(animation, games)
        self.assertIn('playable', games.lower())
        self.assertIn('render', animation.lower())

    def test_required_references_exist(self):
        required = {
            'ryu-animation': ['technique-catalog.md', 'animation-pipeline.md', 'engine-guides.md', 'quality-gates.md', 'asset-authoring.md'],
            'ryu-games-3d': ['gameplay-systems.md', 'rendering-and-effects.md', 'engine-guides.md', 'quality-gates.md', 'asset-pipeline.md'],
        }
        for skill, files in required.items():
            for filename in files:
                self.assertTrue((SKILLS / skill / 'references' / filename).is_file(), f'{skill}/{filename}')


    def test_uppercase_command_aliases_exist(self):
        for path in (ROOT / '.claude/commands/RyuAnimation.md', ROOT / '.claude/commands/RyuGames3D.md', ROOT / '.claude/commands/RyuDesignBlender.md', ROOT / '.claude/commands/RyuClone.md', ROOT / '.opencode/commands/RyuAnimation.md', ROOT / '.opencode/commands/RyuGames3D.md', ROOT / '.opencode/commands/RyuDesignBlender.md', ROOT / '.opencode/commands/RyuClone.md'):
            self.assertTrue(path.is_file(), str(path))
            self.assertIn('ryu-', path.read_text(encoding='utf-8'))

    def test_meshy_blender_pipeline_is_documented(self):
        animation_assets = (SKILLS / 'ryu-animation' / 'references' / 'asset-authoring.md').read_text(encoding='utf-8')
        game_assets = (SKILLS / 'ryu-games-3d' / 'references' / 'asset-pipeline.md').read_text(encoding='utf-8')
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        for text in (animation_assets, game_assets, readme):
            self.assertIn('Meshy', text)
            self.assertIn('Blender', text)
        self.assertIn('root motion', game_assets.lower())
        self.assertIn('A-pose', animation_assets)
        self.assertTrue((ROOT / 'examples/meshy/asset-prompts.md').is_file())

    def test_install_script_preserves_unrelated_command_files(self):
        installer = (ROOT / 'scripts/install.sh').read_text(encoding='utf-8')
        self.assertIn('install_command_files()', installer)
        self.assertIn('command files are backed up individually', installer.lower()) if 'command files are backed up individually' in installer.lower() else self.assertIn('Backed up previous command', installer)


    def test_four_primary_skills_and_commands_remain(self):
        folders = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        self.assertEqual(folders, {'ryu-animation', 'ryu-games-3d', 'ryu-design-blender', 'ryu-clone'})
        self.assertEqual(
            {p.stem for p in (ROOT / '.claude/commands').glob('*.md')},
            {'RyuAnimation', 'RyuGames3D', 'RyuDesignBlender', 'RyuClone'},
        )
        self.assertEqual(
            {p.stem for p in (ROOT / '.opencode/commands').glob('*.md')},
            {'RyuAnimation', 'RyuGames3D', 'RyuDesignBlender', 'RyuClone'},
        )

    def test_v150_skill_domains_and_replica_phases(self):
        design = (SKILLS / 'ryu-design-blender' / 'SKILL.md').read_text(encoding='utf-8')
        clone = (SKILLS / 'ryu-clone' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('rig', design.lower())
        self.assertIn('weapon', design.lower())
        self.assertIn('clean-room', clone.lower())
        for phase in ('Recon', 'Architecture', 'Design system', 'Build', 'Backend', 'Test', 'Diff', 'Entrepreneur', 'Brand', 'Launch', 'Deploy'):
            self.assertIn(phase.lower(), clone.lower())
        self.assertNotIn('/replica-recon', clone)

    def test_integrations_are_routed_through_existing_skills(self):
        animation = (SKILLS / 'ryu-animation' / 'SKILL.md').read_text(encoding='utf-8')
        games = (SKILLS / 'ryu-games-3d' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('hyperframes-video-bridge.md', animation)
        self.assertIn('blender-production.md', animation)
        self.assertIn('stitch-ui-bridge.md', games)
        self.assertIn('blender-runtime-bridge.md', games)

    def test_blender_helpers_compile_and_list_without_blender(self):
        import subprocess
        import sys
        helper_files = [
            ROOT / 'scripts/blender/run.py',
            ROOT / 'tools/blender/scene_report.py',
            ROOT / 'tools/blender/asset_qa.py',
            ROOT / 'tools/blender/render_preview.py',
        ]
        for path in helper_files:
            compile(path.read_text(encoding='utf-8'), str(path), 'exec')
        completed = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/blender/run.py'), '--list'],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn('scene_report', completed.stdout)
        self.assertIn('asset_qa', completed.stdout)
        self.assertIn('render_preview', completed.stdout)

    def test_integration_docs_and_notices_exist(self):
        for path in [
            ROOT / 'docs/INTEGRATION-MAP.md',
            ROOT / 'THIRD-PARTY-NOTICES.md',
            ROOT / 'tools/blender/README.md',
            ROOT / 'examples/animation/hyperframes-bridge.md',
            ROOT / 'examples/games/stitch-ui-brief.md',
        ]:
            self.assertTrue(path.is_file(), str(path))

    def test_creator_is_credited(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('Ryukinnn', readme)
        self.assertIn('Ryukinnn', (SKILLS / 'ryu-animation' / 'SKILL.md').read_text(encoding='utf-8'))
        self.assertIn('Ryukinnn', (SKILLS / 'ryu-games-3d' / 'SKILL.md').read_text(encoding='utf-8'))



    def test_remote_github_install_guide_covers_all_four_agents(self):
        guide = (ROOT / 'docs/INSTALL-FROM-GITHUB.md').read_text(encoding='utf-8')
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        for marker in (
            'gh skill install Ryukinnn/3d-engineering',
            'v2.91.0',
            'Codex native fallback',
            '@skill-id',
            '--all',
            '--allow-hidden-dirs',
            '--agent codex',
            '--agent claude-code',
            '--agent antigravity',
            '--agent opencode',
            '--scope user',
            '--scope project',
        ):
            self.assertIn(marker, guide)
        self.assertIn('docs/INSTALL-FROM-GITHUB.md', readme)
        self.assertIn('Do not ask the user to clone/download', agents)
        self.assertIn('Never bypass sandbox policy', agents)
        self.assertIn('$skill-installer', agents)
        self.assertIn('@skill-id', agents)

    def test_auto_installer_backup_and_remote_install_docs_are_consistent(self):
        bash = (ROOT / 'scripts/install.sh').read_text(encoding='utf-8')
        ps = (ROOT / 'scripts/install.ps1').read_text(encoding='utf-8')
        platform = (ROOT / 'docs/PLATFORM-SUPPORT-v1.5.md').read_text(encoding='utf-8')
        self.assertIn('changed managed folders are still backed up', bash)
        self.assertIn('changed managed folders are still backed up', ps)
        self.assertIn('remote installation', platform.lower())
        self.assertIn("does not install the repository's separate uppercase custom-command alias files", platform.lower())

if __name__ == '__main__':
    unittest.main()
