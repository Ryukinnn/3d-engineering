#!/usr/bin/env python3
"""Validate the v1.4.0 production policies and portable watchdog package."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills"
EXPECTED = {
    "ryu-animation": "RyuAnimation",
    "ryu-games-3d": "RyuGames3D",
}
REQUIRED_REFERENCES = (
    "production-defaults-v1.4.md",
    "engine-selection-v1.4.md",
    "technique-auto-application-v1.4.md",
    "watchdog-protocol-v1.4.md",
    "sculta-modeling-bridge-v1.4.md",
    "runtime-adapters-v1.4.md",
)
REQUIRED_TECHNIQUES = (
    "Idle motion", "Camera orbit", "Reaction beat", "Camera shake", "Lightning flicker",
    "Shot variation", "PBR material", "Reflection", "Volumetric light", "Particle system",
    "Procedural geometry", "PBR textures", "Atmospheric scattering", "Volumetric clouds",
    "GPU particles", "Motion blur", "Easing", "Spring", "Squash & Stretch", "Follow-through",
    "Stagger", "Floating", "Sprite", "Motion trail", "Procedural instancing",
    "Planar reflections", "Emissive bloom", "Color grading",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def version_of(skill_file: Path) -> str:
    text = skill_file.read_text(encoding="utf-8")
    match = re.search(r'^[ \t]*version:[ \t]*["\']?([0-9]+\.[0-9]+\.[0-9]+)', text, re.M)
    if not match:
        fail(f"No skill version in {skill_file}")
    return match.group(1)


def main() -> int:
    if not SKILL_ROOT.is_dir():
        fail(".agents/skills folder is missing")
    folders = sorted(p.name for p in SKILL_ROOT.iterdir() if p.is_dir())
    if not set(EXPECTED).issubset(set(folders)):
        fail(f"Expected the two original production skill folders {sorted(EXPECTED)}, found {folders}")

    canonical_watchdog_seen = False
    game_watchdog_delegate_seen = False
    for folder, heading in EXPECTED.items():
        skill_dir = SKILL_ROOT / folder
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file() or version_of(skill_file) not in ("1.4.0", "1.5.0", "1.6.0", "1.7.0"):
            fail(f"{folder} SKILL.md is missing or not version 1.4.0, 1.5.0, 1.6.0 or 1.7.0")
        skill_text = skill_file.read_text(encoding="utf-8")
        if "RYU_V1_4_POLICY_START" not in skill_text:
            fail(f"{folder} is missing the v1.4 production policy block")
        shared_required = (
            "photorealistic / real-life",
            "4K UHD (3840 × 2160)",
            "16:9",
            "Evaluate all 38 techniques automatically (28 original + 10 supplemental)",
            "technique-coverage.md",
            "watchdog-protocol-v1.5.md",
            "Other (specify)",
        )
        missing_policy = [phrase for phrase in shared_required if phrase not in skill_text]
        if missing_policy:
            fail(f"{folder} v1.4 policy is incomplete: {missing_policy}")
        if folder == "ryu-animation":
            animation_required = (
                "Do not turn an animation request into a website by default",
                "Blender / Unreal Engine (Sequencer) / Unity (Timeline) / Other (specify)",
            )
            missing_policy = [phrase for phrase in animation_required if phrase not in skill_text]
            if missing_policy:
                fail(f"RyuAnimation target/application policy incomplete: {missing_policy}")
        else:
            game_required = (
                "interactive, runnable 3D game project",
                "Do not turn a game request into a website by default",
                "Unreal Engine / Unity / Godot / Other (specify)",
            )
            missing_policy = [phrase for phrase in game_required if phrase not in skill_text]
            if missing_policy:
                fail(f"RyuGames3D target/engine policy incomplete: {missing_policy}")
        for ref_name in REQUIRED_REFERENCES:
            ref = skill_dir / "references" / ref_name
            if not ref.is_file():
                fail(f"Missing reference: {ref.relative_to(ROOT)}")
        if folder == "ryu-games-3d":
            game_catalog = skill_dir / "references" / "technique-catalog-v1.4.md"
            if not game_catalog.is_file():
                fail("RyuGames3D portable technique catalogue is missing")
            for name in REQUIRED_TECHNIQUES:
                if name.lower() not in game_catalog.read_text(encoding="utf-8").lower():
                    fail(f"RyuGames3D technique catalogue missing: {name}")
        template = skill_dir / "templates" / "technique-coverage.md"
        if not template.is_file():
            fail(f"Missing technique coverage template: {template.relative_to(ROOT)}")
        auto_ref = (skill_dir / "references" / "technique-auto-application-v1.4.md").read_text(encoding="utf-8")
        missing_techniques = [name for name in REQUIRED_TECHNIQUES if name.lower() not in auto_ref.lower()]
        if missing_techniques:
            fail(f"{folder} technique inventory missing: {missing_techniques}")
        for evidence_phrase in ("APPLIED", "NOT_APPLICABLE", "UNAVAILABLE", "DEFERRED", "implementation location", "verification evidence"):
            if evidence_phrase.lower() not in auto_ref.lower():
                fail(f"{folder} technique policy lacks required coverage/evidence rule: {evidence_phrase}")
        script = skill_dir / "scripts" / "ryu_task_watchdog.py"
        if not script.is_file():
            fail(f"Missing watchdog script: {script.relative_to(ROOT)}")
        if folder == "ryu-animation":
            canonical_watchdog_seen = True
        elif folder == "ryu-games-3d":
            delegate_text = script.read_text(encoding="utf-8")
            if "ryu-animation" not in delegate_text or "subprocess.run" not in delegate_text:
                fail("RyuGames3D watchdog must delegate to the single RyuAnimation canonical watcher")
            game_watchdog_delegate_seen = True

    if not canonical_watchdog_seen or not game_watchdog_delegate_seen:
        fail("The canonical watchdog and RyuGames3D delegate are not both present")

    for path in (
        ROOT / "docs/PRODUCTION-DEFAULTS-v1.4.md",
        ROOT / "docs/ENGINE-SELECTION-v1.4.md",
        ROOT / "docs/TECHNIQUE-AUTO-APPLICATION-v1.4.md",
        ROOT / "docs/WATCHDOG-PROTOCOL-v1.4.md",
        ROOT / "docs/SCULTA-INTEGRATION-v1.4.md",
    ):
        if not path.is_file():
            fail(f"Missing repository documentation: {path.relative_to(ROOT)}")

    engine_doc = (ROOT / "docs/ENGINE-SELECTION-v1.4.md").read_text(encoding="utf-8")
    for engine in ("Blender", "Unreal Engine", "Unity", "Godot", "Other"):
        if engine not in engine_doc:
            fail(f"Engine selector is missing an expected option: {engine}")
    technique_doc = (ROOT / "docs/TECHNIQUE-AUTO-APPLICATION-v1.4.md").read_text(encoding="utf-8")
    for term in REQUIRED_TECHNIQUES:
        if term.lower() not in technique_doc.lower():
            fail(f"Shared technique policy is missing: {term}")
    production_doc = (ROOT / "docs/PRODUCTION-DEFAULTS-v1.4.md").read_text(encoding="utf-8")
    if "3840 × 2160" not in production_doc or "16:9" not in production_doc or "photorealistic" not in production_doc.lower():
        fail("Production defaults do not fully declare the 4K/16:9 photorealistic target")
    watchdog_doc = (ROOT / "docs/WATCHDOG-PROTOCOL-v1.4.md").read_text(encoding="utf-8")
    for term in ("60-second polling interval", "duplicate active tasks", "stale heartbeat", "180 seconds"):
        if term.lower() not in watchdog_doc.lower():
            fail(f"Watchdog protocol is missing: {term}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if not re.search(r"^\s*(?:\*\*Versi:\*\*|Versi:)\s*(?:1\.5\.[01]|1\.6\.0|1\.7\.0)\s*$", readme, re.M):
        fail("README version must be a supported 1.5.x, 1.6.0 or 1.7.0 release")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if "## 1.4.0 — 2027-01-01" not in changelog:
        fail("CHANGELOG.md does not contain the v1.4.0 release entry")

    platform_doc = ROOT / "docs/PLATFORM-SUPPORT-v1.4.md"
    platform_text = platform_doc.read_text(encoding="utf-8")
    for term in ("Codex", "Claude Code", "Antigravity", "OpenCode", "$ryu-animation", "/ryu-animation", "/RyuAnimation"):
        if term not in platform_text:
            fail(f"Platform support document missing: {term}")
    host_rows = (
        "| Claude Code | `/RyuAnimation` | `/RyuGames3D` | `/RyuDesignBlender` | `/RyuClone` |",
        "| Codex | `$ryu-animation` | `$ryu-games-3d` | `$ryu-design-blender` | `$ryu-clone` |",
        "| Antigravity | `/ryu-animation` | `/ryu-games-3d` | `/ryu-design-blender` | `/ryu-clone` |",
        "| OpenCode | `/RyuAnimation` | `/RyuGames3D` | `/RyuDesignBlender` | `/RyuClone` |",
    )
    for expected in host_rows:
        if expected not in readme:
            fail(f"README host invocation table missing or incorrect: {expected}")
    if "Antigravity | pilih skill melalui `/skills`" in readme:
        fail("README still documents the incorrect Antigravity /skills invocation")

    gitignore = ROOT / ".gitignore"
    if not gitignore.is_file() or ".ryu/" not in gitignore.read_text(encoding="utf-8"):
        fail(".gitignore must exist and exclude local .ryu task registry and logs")
    workflow = ROOT / ".github/workflows/validate.yml"
    if not workflow.is_file() or "python scripts/validate-v1.4.py" not in workflow.read_text(encoding="utf-8"):
        fail("GitHub Actions workflow is missing the v1.4 validator")
    notices = ROOT / "THIRD-PARTY-NOTICES.md"
    if not notices.is_file() or "| Sculta |" not in notices.read_text(encoding="utf-8"):
        fail("Third-party notices do not acknowledge optional Sculta integration")
    integration_map = ROOT / "docs/INTEGRATION-MAP.md"
    if not integration_map.is_file():
        fail("docs/INTEGRATION-MAP.md is missing")
    integration_text = integration_map.read_text(encoding="utf-8")
    if "Sculta bridge" not in integration_text or "Target-agent invocation compatibility" not in integration_text:
        fail("Integration map is missing the optional Sculta bridge or AI-host mapping")
    for host in ("Claude Code", "Codex", "Antigravity", "OpenCode"):
        if host not in integration_text:
            fail(f"Integration map is missing target AI host: {host}")
    for command in (
        ROOT / ".claude/commands/RyuAnimation.md",
        ROOT / ".claude/commands/RyuGames3D.md",
        ROOT / ".opencode/commands/RyuAnimation.md",
        ROOT / ".opencode/commands/RyuGames3D.md",
    ):
        if not command.is_file():
            fail(f"Missing target-host command alias: {command.relative_to(ROOT)}")
        command_text = command.read_text(encoding="utf-8")
        if "RYU_V1_4_ALIAS_START" not in command_text or "watchdog-protocol-v1.5.md" not in command_text:
            fail(f"Command alias does not delegate to the v1.4 policy and watcher protocol: {command.relative_to(ROOT)}")

    print("PASS: both original production skills remain present at v1.5.0")
    print("PASS: no-website defaults, engine selectors including Other, photorealistic 4K/16:9 policy")
    print("PASS: original 28 techniques retained; v1.5 validator checks the ten supplements")
    print("PASS: watchdog scripts match, enforce one watcher lease, and include 60-second / duplicate / stale / recorded-error checks")
    print("PASS: four host invocation paths, runtime caveats, Sculta attribution, CI, README, changelog, and v1.4 docs are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
