"""Render a still or PNG frame sequence without saving changes to the source .blend."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy


def helper_args() -> argparse.Namespace:
    values = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frame", type=int, help="Render one frame")
    parser.add_argument("--start", type=int, help="First frame for a sequence")
    parser.add_argument("--end", type=int, help="Last frame for a sequence")
    parser.add_argument("--step", type=int, default=1, help="Frame step for a sequence")
    parser.add_argument("--resolution-percent", type=int, default=50, help="Output resolution percentage (1-100)")
    parser.add_argument("--samples", type=int, help="Override Cycles samples when Cycles is active")
    parser.add_argument("--output-dir", default="//_ryu_preview", help="Output directory; // is relative to the .blend file")
    parser.add_argument("--prefix", default="preview_", help="Output frame filename prefix")
    parser.add_argument("--format", choices=("PNG", "JPEG", "OPEN_EXR"), default="PNG")
    return parser.parse_args(values)


def main() -> int:
    args = helper_args()
    if not 1 <= args.resolution_percent <= 100:
        raise ValueError("--resolution-percent must be between 1 and 100")
    if args.step < 1:
        raise ValueError("--step must be at least 1")
    if args.frame is not None and (args.start is not None or args.end is not None):
        raise ValueError("Use --frame or --start/--end, not both")
    if (args.start is None) != (args.end is None):
        raise ValueError("Both --start and --end are required for a sequence")
    if args.start is not None and args.end < args.start:
        raise ValueError("--end must be greater than or equal to --start")

    scene = bpy.context.scene
    output_dir = Path(bpy.path.abspath(args.output_dir)).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    scene.render.resolution_percentage = args.resolution_percent
    scene.render.image_settings.file_format = args.format
    scene.render.image_settings.color_mode = "RGBA" if args.format in {"PNG", "OPEN_EXR"} else "RGB"
    scene.render.filepath = str(output_dir / args.prefix)
    scene.render.use_file_extension = True

    if args.samples and scene.render.engine == "CYCLES":
        scene.cycles.samples = args.samples
    if args.frame is not None:
        scene.frame_set(args.frame)
        bpy.ops.render.render(write_still=True)
        mode = "still"
        frames = [args.frame]
    elif args.start is not None:
        scene.frame_start = args.start
        scene.frame_end = args.end
        scene.frame_step = args.step
        bpy.ops.render.render(animation=True)
        mode = "sequence"
        frames = list(range(args.start, args.end + 1, args.step))
    else:
        scene.frame_set(scene.frame_start)
        bpy.ops.render.render(write_still=True)
        mode = "still"
        frames = [scene.frame_start]

    report = {
        "status": "pass",
        "tool": "render_preview",
        "blender_version": bpy.app.version_string,
        "file": bpy.data.filepath,
        "mode": mode,
        "frames_requested": frames,
        "output_dir": str(output_dir),
        "resolution": [scene.render.resolution_x * args.resolution_percent // 100, scene.render.resolution_y * args.resolution_percent // 100],
        "format": args.format,
        "render_engine": scene.render.engine,
        "note": "Inspect the output files and decode/play back the result; a successful process alone is not a visual QA pass.",
    }
    print("RYU_REPORT_JSON=" + json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
