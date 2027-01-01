# Upgrade guide — 3D Engineering 1.2.0

This release extends the two existing skills. It does not introduce new skill IDs or slash commands.

## Apply to the existing GitHub repository

1. Download and extract the `3d-engineering-v1.2.0.zip` archive.
2. Open the extracted `3d-engineering/` folder.
3. Copy its contents into the existing local clone of `Ryukinnn/3d-engineering` and allow files with matching names to be replaced.
4. Keep existing files that are not present in the archive. In particular, retain `assets/banner.png` and any other user-created assets if they already exist in the repository.
5. Run the validation commands from the repository root:

   ```bash
   python scripts/validate.py
   python -m unittest discover -s tests -v
   python scripts/blender/run.py --list
   ```

6. Review `git status` and the diff, then commit and push the changes using the repository's normal workflow.

Do not delete the repository folder and recreate it from the archive: this release is intended to be applied as an overlay so files unique to the current GitHub checkout are preserved.

## What changed

- `/RyuAnimation`: deeper Blender DCC production guidance and an optional HyperFrames finishing bridge.
- `/RyuGames3D`: Blender-to-engine export/QA guidance and an optional Stitch UI-design bridge.
- Added read-only scene/asset QA helpers and a preview-render helper for Blender background mode.
- Added integration mapping, third-party notices, examples, and tests.

The HyperFrames and Stitch services remain optional external dependencies. Blender helper execution requires a local Blender installation. No credentials or upstream repositories are bundled.
