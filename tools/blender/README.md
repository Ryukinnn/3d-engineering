# Ryu Blender helper tools

These are small, optional, headless Blender helpers maintained as part of 3D Engineering. They complement the Blender production guidance; they are not a copy of the upstream Blender Skills tool suite and do not attempt to provide its full 28-skill/45-tool coverage.

## Requirements

- Python 3.9+ to run the wrapper.
- A Blender installation accessible through `BLENDER_EXE` or `PATH`.
- A saved `.blend` file for background inspection of a scene. If the user has unsaved edits in a live Blender session, save a versioned copy first or use a live-session integration; a background process cannot inspect unsaved UI state.

## Commands

From the repository root:

```bash
# List supported helpers without needing Blender installed
python scripts/blender/run.py --list

# Locate Blender and print its version
python scripts/blender/run.py --which
python scripts/blender/run.py --version

# Summarize a scene
python scripts/blender/run.py --blend path/to/scene.blend --tool scene_report -- --output reports/scene-report.json

# Check mesh assets, UVs, materials, image paths, and topology
python scripts/blender/run.py --blend path/to/asset.blend --tool asset_qa -- --output reports/asset-qa.json

# Fail the wrapper when the QA report contains errors (warnings remain visible)
python scripts/blender/run.py --blend path/to/asset.blend --tool asset_qa --require-pass -- --output reports/asset-qa.json

# Render a single preview frame
python scripts/blender/run.py --blend path/to/shot.blend --tool render_preview -- --frame 48 --output-dir renders/preview

# Render a low-resolution PNG sequence for a frame range
python scripts/blender/run.py --blend path/to/shot.blend --tool render_preview -- --start 1 --end 96 --step 2 --resolution-percent 50 --output-dir renders/preview
```

Set a custom binary when needed:

```bash
BLENDER_EXE=/path/to/blender python scripts/blender/run.py --which
```

Windows PowerShell:

```powershell
$env:BLENDER_EXE = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
python scripts/blender/run.py --blend .\scene.blend --tool asset_qa -- --output .\reports\asset-qa.json
```

## Helper behavior

| Tool | Read/write behavior | Purpose |
|---|---|---|
| `scene_report` | Reads the opened scene; writes only the optional JSON report | Scene inventory, render setup, object/material/image/action summary |
| `asset_qa` | Reads mesh/rig/material data; writes only the optional JSON report | Basic geometry, UV, material, texture path, transform, and armature checks |
| `render_preview` | Renders to the requested output folder; does not save changes to the `.blend` | Single-frame or image-sequence preview |

The wrapper always uses an argument list rather than a shell command, restricts tool names to the bundled allowlist, and can apply a timeout. It prints Blender's output and a structured JSON result when the helper emits one. `--require-pass` returns a failing exit code when the helper report contains errors or warnings. It does not prove that an asset imports correctly into a specific game engine.

## Limitations

- This is an intentionally small toolset. It does not build a full production rig, retopologize automatically, guarantee clean UVs, bake textures, validate every renderer, or replace artistic review.
- Non-manifold/open boundaries are warnings because they may be intentional for single-surface assets.
- Texture-path checks depend on Blender's resolved paths, packed images, and the current machine's filesystem.
- Render output quality depends on the blend file, renderer, device, add-ons, codecs, and hardware.
- Always inspect JSON warnings and review the actual scene/render before handoff.
