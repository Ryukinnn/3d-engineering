#!/usr/bin/env python3
"""Validate the Ryu 3D AI Skills repository using only the Python standard library."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
EXPECTED_SKILLS = {"ryu-animation", "ryu-games-3d", "ryu-design-blender", "ryu-clone"}
REQUIRED_TECHNIQUES = [
    "Idle motion", "Camera orbit", "Reaction beat", "Camera shake", "Lightning flicker",
    "Shot variation", "PBR material", "Reflection", "Volumetric light", "Particle system",
    "Procedural geometry", "PBR textures", "Atmospheric scattering", "Volumetric clouds",
    "GPU particles", "Motion blur", "Easing", "Spring", "Squash & Stretch",
    "Follow-through", "Stagger", "Floating", "Sprite", "Motion trail",
    "Procedural instancing", "Planar reflections", "Emissive bloom", "Color grading",
    "Procedural Noise", "Softbox Key Light", "Bump Mapping", "Instance Scattering",
    "Roughness Variation", "Water Refraction", "Practical Lights", "Volumetric Steam",
    "Depth of Field", "Bloom + Color Grade",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)} must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        fail(f"{path.relative_to(ROOT)} has no closing frontmatter delimiter")
    block = text[4:end]
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if line and not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip().strip("'\"")] = value.strip().strip("'\"")
    return fields


def check_skill(path: Path) -> None:
    skill_md = path / "SKILL.md"
    if not skill_md.is_file():
        fail(f"Missing SKILL.md: {path}")
    fields = parse_frontmatter(skill_md)
    name = fields.get("name", "")
    description = fields.get("description", "")
    if name != path.name:
        fail(f"Skill name mismatch in {skill_md}: expected {path.name}, got {name!r}")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        fail(f"Invalid Agent Skills name: {name!r}")
    if not description or len(description) > 1024:
        fail(f"Description must be non-empty and <= 1024 chars: {skill_md}")
    if not (path / "references").is_dir():
        fail(f"Missing references directory: {path}")
    if not any((path / "references").glob("*.md")):
        fail(f"No reference Markdown files found: {path}")


def check_local_markdown_links() -> None:
    markdown_files = list(ROOT.rglob("*.md"))
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for md in markdown_files:
        content = md.read_text(encoding="utf-8")
        for raw in link_pattern.findall(content):
            target = raw.split("#", 1)[0]
            if not target or re.match(r"^[a-z]+://", target) or target.startswith("mailto:"):
                continue
            candidate = (md.parent / target).resolve()
            if not candidate.exists():
                fail(f"Broken local Markdown link in {md.relative_to(ROOT)}: {raw}")


def check_technique_coverage() -> None:
    catalog = SKILLS_DIR / "ryu-animation" / "references" / "technique-catalog.md"
    matrix = ROOT / "docs" / "TECHNIQUE-MATRIX.md"
    text = catalog.read_text(encoding="utf-8")
    expansion = ROOT / "docs" / "TECHNIQUE-EXPANSION-v1.5.md"
    if expansion.is_file():
        text += "\n" + expansion.read_text(encoding="utf-8")
    execution = ROOT / "docs" / "TECHNIQUE-EXECUTION-v1.6.md"
    if execution.is_file():
        text += "\n" + execution.read_text(encoding="utf-8")
    matrix_text = matrix.read_text(encoding="utf-8")
    for technique in REQUIRED_TECHNIQUES:
        if technique.lower() not in text.lower():
            fail(f"Technique missing from animation catalog: {technique}")
        if technique.lower() not in matrix_text.lower():
            fail(f"Technique missing from matrix: {technique}")
    anim_skill = (SKILLS_DIR / "ryu-animation" / "SKILL.md").read_text(encoding="utf-8")
    game_skill = (SKILLS_DIR / "ryu-games-3d" / "SKILL.md").read_text(encoding="utf-8")
    for label, body in [("RyuAnimation", anim_skill), ("RyuGames3D", game_skill)]:
        if "PBR material" not in body or "PBR textures" not in body:
            fail(f"{label} must explain PBR material and PBR textures separately")
    design = (SKILLS_DIR / "ryu-design-blender" / "SKILL.md").read_text(encoding="utf-8")
    clone = (SKILLS_DIR / "ryu-clone" / "SKILL.md").read_text(encoding="utf-8")
    if "blender" not in design.lower() or "rig" not in design.lower() or "weapon" not in design.lower():
        fail("RyuDesignBlender must cover Blender modeling, rigging, and weapon/prop assets")
    for phase in ("Recon", "Architecture", "Design system", "Build", "Backend", "Test", "Diff", "Entrepreneur", "Brand", "Launch", "Deploy"):
        if phase.lower() not in clone.lower():
            fail(f"RyuClone is missing an integrated phase: {phase}")


def main() -> None:
    if not SKILLS_DIR.is_dir():
        fail("Missing .agents/skills directory")
    actual = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    if actual != EXPECTED_SKILLS:
        fail(f"Expected skills {sorted(EXPECTED_SKILLS)}, found {sorted(actual)}")
    for name in sorted(EXPECTED_SKILLS):
        check_skill(SKILLS_DIR / name)
    for required in ["README.md", "LICENSE", "CHANGELOG.md", "THIRD-PARTY-NOTICES.md", "docs/TECHNIQUE-MATRIX.md", "docs/INTEGRATION-MAP.md", "scripts/install.sh", "scripts/install.ps1", "scripts/blender/run.py", "tools/blender/README.md"]:
        if not (ROOT / required).is_file():
            fail(f"Missing required file: {required}")
    for required_ref in [
        SKILLS_DIR / "ryu-animation/references/blender-production.md",
        SKILLS_DIR / "ryu-animation/references/hyperframes-video-bridge.md",
        SKILLS_DIR / "ryu-games-3d/references/blender-runtime-bridge.md",
        SKILLS_DIR / "ryu-games-3d/references/stitch-ui-bridge.md",
        ROOT / "tools/blender/scene_report.py",
        ROOT / "tools/blender/asset_qa.py",
        ROOT / "tools/blender/render_preview.py",
        ROOT / "docs/TECHNIQUE-EXECUTION-v1.6.md",
        ROOT / "docs/2.5D-PRODUCTION-v1.6.md",
    ]:
        if not required_ref.is_file():
            fail(f"Missing integration reference/tool: {required_ref.relative_to(ROOT)}")
    check_local_markdown_links()
    check_technique_coverage()
    print("PASS: 3D Engineering structure, four-skill scope, metadata, links, integrations, and technique coverage are valid.")


if __name__ == "__main__":
    main()
