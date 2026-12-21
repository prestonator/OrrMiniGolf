"""Read an existing GLB, then build an isolated mini-golf GLB round-trip demo."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blender_common import cube, export_glb, import_glb, material, preview_setup, reset_scene


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    source = args.source.resolve(strict=True)
    output = args.output.resolve()
    # Never reuse an output directory or write into the production asset tree.
    production = Path(__file__).resolve().parents[2] / "public"
    if output == production or production in output.parents:
        raise ValueError("Test output must be outside public/")
    output.mkdir(parents=True, exist_ok=False)
    original_hash = sha256(source)
    reset_scene()
    imported = import_glb(source)
    source_meshes = [obj for obj in imported if obj.type == "MESH"]
    assert source_meshes, "Existing GLB contains no meshes"
    report = {
        "blender_version": bpy.app.version_string,
        "python_version": sys.version,
        "source": str(source),
        "source_sha256_before": original_hash,
        "source_import_objects": len(imported),
        "source_import_meshes": len(source_meshes),
    }
    # Discard imported production data; build the demonstration independently.
    reset_scene()
    green = material("Putting green", (0.06, 0.38, 0.16))
    wood = material("Warm wood rails", (0.46, 0.22, 0.07))
    cream = material("Golf ball", (0.95, 0.92, 0.79), 0.3)
    red = material("Flag red", (0.8, 0.035, 0.025))
    dark = material("Cup", (0.015, 0.022, 0.018))
    objects = [cube("Green", (0, 0, 0), (3, 5, 0.25), green, 0.06)]
    for x in (-1.55, 1.55):
        objects.append(cube("Side rail", (x, 0, 0.22), (0.15, 5.3, 0.4), wood, 0.04))
    for y in (-2.575, 2.575):
        objects.append(cube("End rail", (0, y, 0.22), (3, 0.15, 0.4), wood, 0.04))
    objects.append(cube("Obstacle", (0, 0, 0.35), (1.2, 0.3, 0.45), wood, 0.05))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.13, location=(0.2, -1.7, 0.255))
    ball = bpy.context.object
    ball.name = "Golf ball"
    ball.data.materials.append(cream)
    objects.append(ball)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.22, depth=0.012, location=(0, 1.65, 0.132))
    cup = bpy.context.object
    cup.name = "Cup marker"
    cup.data.materials.append(dark)
    objects.append(cup)
    objects.append(cube("Flagpole", (0, 1.65, 1), (0.035, 0.035, 1.75), cream))
    objects.append(cube("Flag", (0.3, 1.65, 1.65), (0.6, 0.035, 0.35), red))
    export_glb(output / "test-source.glb", objects)
    reset_scene()
    objects = import_glb(output / "test-source.glb")
    obstacle = next(obj for obj in objects if obj.name == "Obstacle")
    before = list(obstacle.scale)
    obstacle.scale.x *= 1.35
    obstacle.rotation_euler.z = 0.35
    obstacle.data.materials.clear()
    obstacle.data.materials.append(material("Modified golden obstacle", (0.95, 0.5, 0.055)))
    report["modification"] = {"object": obstacle.name, "scale_before": before, "scale_after": list(obstacle.scale), "rotation_z": obstacle.rotation_euler.z, "material": "Modified golden obstacle"}
    report["asset_meshes"] = sum(obj.type == "MESH" for obj in objects)
    export_glb(output / "test-asset.glb", objects)
    floor = material("Studio floor", (0.055, 0.075, 0.105))
    cube("Preview floor", (0, 0, -0.24), (200, 200, 0.15), floor)
    preview_setup()
    bpy.context.scene.render.filepath = str(output / "preview.png")
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "test-asset.blend"))
    bpy.ops.render.render(write_still=True)
    report["source_sha256_after"] = sha256(source)
    assert report["source_sha256_after"] == original_hash, "Source changed during workflow"
    (output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("WORKFLOW_CREATED", output)


if __name__ == "__main__":
    main()
