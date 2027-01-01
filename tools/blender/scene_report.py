"""Read-only scene inventory helper. Run by scripts/blender/run.py inside Blender."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy


def helper_args() -> argparse.Namespace:
    values = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional path for a JSON report")
    return parser.parse_args(values)


def main() -> int:
    args = helper_args()
    scene = bpy.context.scene
    objects = list(scene.objects)
    mesh_objects = [obj for obj in objects if obj.type == "MESH"]
    armatures = [obj for obj in objects if obj.type == "ARMATURE"]
    cameras = [obj for obj in objects if obj.type == "CAMERA"]
    lights = [obj for obj in objects if obj.type == "LIGHT"]
    images = []
    for image in bpy.data.images:
        images.append({
            "name": image.name,
            "source": image.source,
            "filepath": bpy.path.abspath(image.filepath) if image.filepath else "",
            "packed": bool(getattr(image, "packed_file", None)),
            "size": list(image.size),
        })
    actions = []
    for action in bpy.data.actions:
        frame_range = list(action.frame_range) if hasattr(action, "frame_range") else None
        actions.append({"name": action.name, "frame_range": frame_range})
    meshes = []
    for obj in mesh_objects:
        mesh = obj.data
        meshes.append({
            "name": obj.name,
            "vertices": len(mesh.vertices),
            "edges": len(mesh.edges),
            "polygons": len(mesh.polygons),
            "materials": [slot.material.name if slot.material else None for slot in obj.material_slots],
            "uv_layers": [layer.name for layer in mesh.uv_layers],
            "dimensions": [round(float(v), 6) for v in obj.dimensions],
            "location": [round(float(v), 6) for v in obj.location],
            "scale": [round(float(v), 6) for v in obj.scale],
            "modifiers": [modifier.name + ":" + modifier.type for modifier in obj.modifiers],
        })
    report = {
        "status": "pass",
        "tool": "scene_report",
        "blender_version": bpy.app.version_string,
        "file": bpy.data.filepath,
        "scene": {
            "name": scene.name,
            "frame_start": scene.frame_start,
            "frame_end": scene.frame_end,
            "fps": scene.render.fps / scene.render.fps_base,
            "resolution": [scene.render.resolution_x, scene.render.resolution_y],
            "resolution_percentage": scene.render.resolution_percentage,
            "render_engine": scene.render.engine,
            "active_camera": scene.camera.name if scene.camera else None,
            "world": scene.world.name if scene.world else None,
        },
        "counts": {
            "objects": len(objects),
            "meshes": len(mesh_objects),
            "armatures": len(armatures),
            "cameras": len(cameras),
            "lights": len(lights),
            "materials": len(bpy.data.materials),
            "images": len(bpy.data.images),
            "actions": len(bpy.data.actions),
        },
        "mesh_objects": meshes,
        "armatures": [{"name": obj.name, "bones": len(obj.data.bones)} for obj in armatures],
        "images": images,
        "actions": actions,
    }
    if args.output:
        destination = Path(args.output).expanduser().resolve()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        report["report_path"] = str(destination)
    print("RYU_REPORT_JSON=" + json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
