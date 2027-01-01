"""Basic read-only mesh, material, texture, and rig QA inside Blender."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy
import bmesh


def helper_args() -> argparse.Namespace:
    values = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional path for a JSON report")
    parser.add_argument("--objects", help="Comma-separated object names; defaults to all mesh objects")
    parser.add_argument("--strict", action="store_true", help="Promote selected transform/UV warnings to errors")
    return parser.parse_args(values)


def add(items: list[dict], level: str, code: str, obj: str | None, message: str) -> None:
    items.append({"level": level, "code": code, "object": obj, "message": message})


def inspect_materials(obj, findings: list[dict]) -> None:
    if not obj.material_slots:
        add(findings, "warning", "MISSING_MATERIAL", obj.name, "Mesh has no material slots.")
    for slot in obj.material_slots:
        material = slot.material
        if material is None:
            add(findings, "warning", "EMPTY_MATERIAL_SLOT", obj.name, "A material slot is empty.")
            continue
        if not material.use_nodes or material.node_tree is None:
            continue
        for node in material.node_tree.nodes:
            if node.type != "TEX_IMAGE" or node.image is None:
                continue
            image = node.image
            if image.source in {"GENERATED", "VIEWER"} or getattr(image, "packed_file", None):
                continue
            raw_path = image.filepath
            if not raw_path:
                add(findings, "warning", "IMAGE_WITHOUT_PATH", obj.name, f"Image '{image.name}' has no external path and is not packed.")
                continue
            resolved = Path(bpy.path.abspath(raw_path)).expanduser()
            if not resolved.exists():
                add(findings, "error", "MISSING_IMAGE_FILE", obj.name, f"Image '{image.name}' is missing: {resolved}")


def inspect_mesh(obj, findings: list[dict], strict: bool) -> dict:
    mesh = obj.data
    scale_off = any(abs(float(value) - 1.0) > 1e-4 for value in obj.scale)
    if scale_off:
        level = "error" if strict else "warning"
        add(findings, level, "UNAPPLIED_SCALE", obj.name, "Object scale is not (1, 1, 1); confirm this is intentional for the target export.")
    if any(float(value) < 0.0 for value in obj.scale):
        add(findings, "warning", "NEGATIVE_SCALE", obj.name, "Negative scale can change winding/tangent behavior during export.")
    if len(mesh.vertices) == 0 or len(mesh.polygons) == 0:
        add(findings, "error", "EMPTY_MESH", obj.name, "Mesh has no vertices or faces.")
    if not mesh.uv_layers:
        level = "error" if strict else "warning"
        add(findings, level, "MISSING_UV", obj.name, "Mesh has no UV layer; verify whether the target material/export requires UVs.")
    degenerate = sum(1 for polygon in mesh.polygons if polygon.area <= 1e-10)
    if degenerate:
        add(findings, "warning", "DEGENERATE_FACES", obj.name, f"Found {degenerate} face(s) with near-zero area.")
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        boundary = sum(1 for edge in bm.edges if edge.is_boundary)
        wire = sum(1 for edge in bm.edges if edge.is_wire)
        non_manifold = sum(1 for edge in bm.edges if not edge.is_manifold and not edge.is_boundary and not edge.is_wire)
    finally:
        bm.free()
    if boundary:
        add(findings, "warning", "BOUNDARY_EDGES", obj.name, f"Found {boundary} boundary edge(s); these may be intentional for open surfaces.")
    if wire:
        add(findings, "warning", "WIRE_EDGES", obj.name, f"Found {wire} wire edge(s) not used by faces.")
    if non_manifold:
        add(findings, "error", "NON_MANIFOLD_EDGES", obj.name, f"Found {non_manifold} non-manifold edge(s) outside open boundaries.")
    for modifier in obj.modifiers:
        if modifier.type == "ARMATURE" and getattr(modifier, "object", None) is None:
            add(findings, "error", "ARMATURE_WITHOUT_TARGET", obj.name, f"Armature modifier '{modifier.name}' has no armature object.")
    inspect_materials(obj, findings)
    return {
        "name": obj.name,
        "vertices": len(mesh.vertices),
        "edges": len(mesh.edges),
        "faces": len(mesh.polygons),
        "triangles": sum(max(0, len(poly.vertices) - 2) for poly in mesh.polygons),
        "uv_layers": [layer.name for layer in mesh.uv_layers],
        "material_slots": [slot.material.name if slot.material else None for slot in obj.material_slots],
        "boundary_edges": boundary,
        "wire_edges": wire,
        "non_manifold_edges": non_manifold,
        "degenerate_faces": degenerate,
    }


def main() -> int:
    args = helper_args()
    all_meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    if args.objects:
        wanted = {name.strip() for name in args.objects.split(",") if name.strip()}
        meshes = [obj for obj in all_meshes if obj.name in wanted]
        missing = sorted(wanted - {obj.name for obj in meshes})
    else:
        meshes = all_meshes
        missing = []

    findings: list[dict] = []
    for name in missing:
        add(findings, "error", "OBJECT_NOT_FOUND", name, "Requested object does not exist as a mesh in the active scene.")
    if not meshes and not missing:
        add(findings, "error", "NO_MESH_OBJECTS", None, "No mesh objects were found in the active scene.")

    results = [inspect_mesh(obj, findings, args.strict) for obj in meshes]
    errors = sum(item["level"] == "error" for item in findings)
    warnings = sum(item["level"] == "warning" for item in findings)
    status = "fail" if errors else ("warn" if warnings else "pass")
    report = {
        "status": status,
        "tool": "asset_qa",
        "blender_version": bpy.app.version_string,
        "file": bpy.data.filepath,
        "checked_meshes": len(results),
        "summary": {"errors": errors, "warnings": warnings},
        "meshes": results,
        "findings": findings,
        "strict": bool(args.strict),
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
