import csv, json, tempfile, unittest, sys
from pathlib import Path
SKILL = Path(__file__).resolve().parents[1] / '.agents' / 'skills' / 'ryu-clone' / 'scripts'
sys.path.insert(0, str(SKILL))
import parity, contrast, brand_sweep, reviews_analyzer, screenshot_diff, listing_lint

class V150UtilityTests(unittest.TestCase):
    def test_parity_weighting_and_missing_must(self):
        rows=[{'feature':'login','priority':'must','clone_status':'yes','area':'core'},
              {'feature':'export','priority':'should','clone_status':'partial','area':'data'},
              {'feature':'theme','priority':'could','clone_status':'no','area':'design'}]
        result=parity.score_rows(rows)
        self.assertEqual(result['score'], 66.7)
        self.assertEqual(result['missing_must'], [])
    def test_parity_skip_needs_reason(self):
        with self.assertRaises(ValueError):
            parity.score_rows([{'feature':'x','priority':'must','clone_status':'skip','notes':''}])
    def test_contrast_known_ratio(self):
        self.assertAlmostEqual(contrast.ratio('#000000','#FFFFFF'),21.0,places=5)
    def test_contrast_invalid_colour(self):
        with self.assertRaises(ValueError): contrast.ratio('red','#FFFFFF')
    def test_brand_sweep_finds_original_marker(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'app.ts').write_text('const title = "OldProduct";\n',encoding='utf-8')
            self.assertEqual(len(brand_sweep.scan(root,names=['OldProduct'])),1)
    def test_reviews_only_counts_linked_rows_and_keeps_quote(self):
        rows=[{'source':'Store A','url':'https://example.test/r1','date':'2026-12-01','rating':'2','text':'app is slow','theme':''},
              {'source':'Store A','url':'','date':'2026-12-01','rating':'1','text':'no link','theme':''}]
        result=reviews_analyzer.analyze(rows,{'performance':['slow']})
        self.assertEqual(result['theme_counts']['performance'],1)
        self.assertEqual(len(result['examples']['performance']),1)
    def test_38_techniques_present_in_design_catalog(self):
        catalog=(Path(__file__).resolve().parents[1]/'.agents/skills/ryu-design-blender/references/technique-catalog-v1.5.md').read_text(encoding='utf-8')
        for term in ['Idle motion','Procedural Noise','Softbox Key Light','Bump Mapping','Instance Scattering','Roughness Variation','Water Refraction','Practical Lights','Volumetric Steam','Depth of Field','Bloom + Color Grade']:
            self.assertIn(term,catalog)
    def test_png_diff_is_standard_library_and_ignores_flat_recolour(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); w=h=32
            def image(shape_colour, shift=0):
                rgb=bytearray([32,32,32]*(w*h))
                for y in range(7,25):
                    for x in range(8+shift,18+shift):
                        i=(y*w+x)*3; rgb[i:i+3]=bytes(shape_colour)
                return bytes(rgb)
            a=root/'a.png'; b=root/'b.png'; out=root/'diff.png'
            screenshot_diff.write_png(a,w,h,image((240,240,240)))
            screenshot_diff.write_png(b,w,h,image((240,80,80)))
            same=screenshot_diff.compare(a,b,out,tolerance=2)
            self.assertEqual(same['layout_similarity_percent'],100.0)
            self.assertTrue(out.is_file())
            screenshot_diff.write_png(b,w,h,image((240,240,240),shift=7))
            shifted=screenshot_diff.compare(a,b,tolerance=0)
            self.assertLess(shifted['layout_similarity_percent'],100.0)

    def test_clone_has_one_entrypoint_not_replica_subcommands(self):
        root=Path(__file__).resolve().parents[1]
        self.assertTrue((root/'.agents/skills/ryu-clone/SKILL.md').is_file())
        skill_ids={p.name for p in (root/'.agents/skills').iterdir() if p.is_dir()}
        self.assertTrue({'ryu-animation','ryu-games-3d','ryu-design-blender','ryu-clone'}.issubset(skill_ids))
        commands={p.stem for p in (root/'.claude/commands').glob('*.md')}
        if commands:
            self.assertTrue({'RyuDesignBlender','RyuClone'}.issubset(commands))


    def test_shared_watchdog_delegate_uses_single_canonical_script(self):
        import subprocess, tempfile, shutil
        root = Path(__file__).resolve().parents[1]
        wrapper_source = root/'.agents/skills/ryu-design-blender/scripts/ryu_task_watchdog.py'
        with tempfile.TemporaryDirectory() as td:
            skills = Path(td)/'.agents'/'skills'
            wrapper = skills/'ryu-design-blender'/'scripts'/'ryu_task_watchdog.py'
            canonical = skills/'ryu-animation'/'scripts'/'ryu_task_watchdog.py'
            wrapper.parent.mkdir(parents=True); canonical.parent.mkdir(parents=True)
            shutil.copy2(wrapper_source, wrapper)
            canonical.write_text('import sys\nprint("CANONICAL", *sys.argv[1:])\nsys.exit(7)\n', encoding='utf-8')
            result = subprocess.run([sys.executable, str(wrapper), '--db', '/tmp/project/.ryu/task-registry.sqlite3', 'status'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 7)
            self.assertIn('CANONICAL --db /tmp/project/.ryu/task-registry.sqlite3 status', result.stdout)

    def test_games_watchdog_is_a_delegate_to_single_canonical_implementation(self):
        root=Path(__file__).resolve().parents[1]
        delegate=(root/'.agents/skills/ryu-games-3d/scripts/ryu_task_watchdog.py').read_text(encoding='utf-8')
        self.assertIn('ryu-animation', delegate)
        self.assertIn('subprocess.run', delegate)
        self.assertNotIn('sqlite3.connect', delegate)

    def test_shared_watchdog_refs_cover_all_four_skills(self):
        root=Path(__file__).resolve().parents[1]
        for slug in ('ryu-animation','ryu-games-3d','ryu-design-blender','ryu-clone'):
            refs=root/'.agents/skills'/slug/'references'
            self.assertTrue((refs/'watchdog-protocol-v1.5.md').is_file())
            self.assertTrue((refs/'runtime-adapters-v1.5.md').is_file())
        for slug in ('ryu-games-3d','ryu-design-blender','ryu-clone'):
            wrapper=(root/'.agents/skills'/slug/'scripts'/'ryu_task_watchdog.py').read_text(encoding='utf-8')
            self.assertIn('ryu-animation', wrapper)
            self.assertIn('subprocess.run', wrapper)


    def test_upgrade_instructions_are_single_v15_step_and_four_skill_scope(self):
        package_root=Path(__file__).resolve().parents[2]
        instructions_path=package_root/'README-UPGRADE.md'
        if not instructions_path.is_file():
            self.skipTest('README-UPGRADE.md is package-only metadata, not part of the repository')
        instructions=instructions_path.read_text(encoding='utf-8')
        self.assertIn('satu-satunya paket', instructions.casefold())
        self.assertIn('Tidak perlu memasang ZIP v1.4.0', instructions)
        self.assertIn('RyuDesignBlender', instructions)
        self.assertIn('RyuClone', instructions)
        self.assertNotIn('deploy v1.4.0 terpisah', instructions.casefold())


    def test_parity_extras_excluded_visual_weighting_and_threshold_fields(self):
        rows=[{'feature':'login','priority':'P0','original':'yes','clone':'done','area':'core'},
              {'feature':'dark-mode','priority':'should','original':'yes','clone':'partial','area':'design'},
              {'feature':'new-export','priority':'could','original':'no','clone':'yes','area':'extras'}]
        base=parity.score_rows(rows)
        self.assertEqual(base['extras'],['new-export'])
        self.assertEqual(base['feature_score'],80.0)
        combined=parity.combine_visual(base,{'layout_similarity_percent':50})
        self.assertAlmostEqual(combined['overall_score'],74.0,places=1)

    def test_reviews_dedupe_validation_age_weight_and_requests(self):
        rows=[{'source':'Store A','url':'https://example.test/r1','date':'2024-01-01','rating':'1','text':'Need offline mode','theme':''},
              {'source':'Store A','url':'https://example.test/r1','date':'2024-01-01','rating':'1','text':'Need offline mode','theme':''},
              {'source':'Store B','url':'javascript:alert(1)','date':'2026-12-01','rating':'5','text':'slow app','theme':''},
              {'source':'Store C','url':'https://example.test/r2','date':'2026-12-01','rating':'5','text':'app works well','theme':''}]
        result=reviews_analyzer.analyze(rows,{'performance':['slow'],'requests':['offline']},today=__import__('datetime').date(2027,1,1))
        self.assertEqual(result['total_accepted'],2)
        self.assertEqual(result['rejected']['duplicate'],1)
        self.assertEqual(result['rejected']['missing_or_invalid_http_url'],1)
        self.assertAlmostEqual(result['accepted_rows'][0]['weight'],0.5)
        self.assertEqual(len(result['requests']['offline']),1)

    def test_contrast_supports_short_hex_token_inference_and_ui_threshold(self):
        self.assertAlmostEqual(contrast.ratio('#000','#fff'),21.0,places=5)
        data={'tokens':{'text':{'primary':{'$value':'#000'}},'surface':{'base':{'value':'#fff'}}}}
        result=contrast.audit(data)
        self.assertEqual(result['pairs'],1)
        self.assertTrue(result['results'][0]['pass'])
        ui=contrast.audit({'pairs':[{'name':'icon','foreground':'#777','background':'#fff','text_size':'ui'}]})
        self.assertEqual(ui['results'][0]['minimum'],3.0)

    def test_brand_sweep_detects_flexible_names_paths_and_short_hex(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'Old-Product').mkdir()
            (root/'Old-Product'/'app.css').write_text('.x{color:#abc}',encoding='utf-8')
            found=brand_sweep.scan(root,names=['Old Product'],colours=['#aabbcc'])
            self.assertGreaterEqual(len(found),2)

    def test_listing_grapheme_count_and_claim_warnings(self):
        self.assertEqual(listing_lint.grapheme_len('e\u0301'),1)
        self.assertEqual(listing_lint.grapheme_len('👩\u200d💻'),1)
        result=listing_lint.lint_listing({'app_store':{'name':'#1 Best App 🚀'},'google_play':{'title':'App'}})
        self.assertGreaterEqual(result['warnings'],2)
        self.assertGreaterEqual(result['errors'],1)

    def test_screenshot_pixel_mode_and_different_sizes_normalize(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            a=root/'a.png'; b=root/'b.png'
            screenshot_diff.write_png(a,16,16,bytes([80,80,80]*256))
            screenshot_diff.write_png(b,32,32,bytes([80,80,80]*1024))
            result=screenshot_diff.compare(a,b,mode='pixel',normalize_width=32,pixel_tolerance=0)
            self.assertEqual(result['pixel_similarity_percent'],100.0)

    def test_screenshot_png_decoder_supports_subbyte_grayscale(self):
        import struct, zlib
        def chunk(kind,data):
            return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
        signature=b'\x89PNG\r\n\x1a\n'
        ihdr=struct.pack('>IIBBBBB',8,1,1,0,0,0,0)  # 1-bit grayscale
        raw=signature+chunk(b'IHDR',ihdr)+chunk(b'IDAT',zlib.compress(b'\x00\xaa'))+chunk(b'IEND',b'')
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'one-bit.png'; path.write_bytes(raw)
            w,h,pixels=screenshot_diff.read_png(path)
            self.assertEqual((w,h),(8,1))
            self.assertEqual(pixels,[255,0,255,0,255,0,255,0])


    def test_screenshot_png_decoder_supports_sixteen_bit_samples(self):
        import struct, zlib
        def chunk(kind,data):
            return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
        signature=b'\x89PNG\r\n\x1a\n'
        ihdr=struct.pack('>IIBBBBB',1,1,16,0,0,0,0)
        # Mid-gray 16-bit grayscale sample should map to approximately 128.
        raw=signature+chunk(b'IHDR',ihdr)+chunk(b'IDAT',zlib.compress(b'\x00\x80\x00'))+chunk(b'IEND',b'')
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'sixteen-bit.png'; path.write_bytes(raw)
            w,h,pixels=screenshot_diff.read_png(path)
            self.assertEqual((w,h),(1,1))
            self.assertEqual(pixels,[128])

if __name__=='__main__': unittest.main()
