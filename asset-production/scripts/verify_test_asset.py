"""Verify saved outputs in a fresh Blender process, including GLB reimport."""
import argparse
import json
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blender_common import import_glb, reset_scene

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
output = args.output.resolve(strict=True)
report = json.loads((output / "report.json").read_text(encoding="utf-8"))
bpy.ops.wm.open_mainfile(filepath=str(output / "test-asset.blend"))
obstacle = bpy.data.objects["Obstacle"]
assert abs(obstacle.scale.x - 1.35) < 0.0001
assert abs(obstacle.rotation_euler.z - 0.35) < 0.0001
assert obstacle.data.materials[0].name == "Modified golden obstacle"
expected_transform = obstacle.matrix_world.copy()
assert bpy.context.scene.camera is not None
assert (output / "preview.png").read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
preview = bpy.data.images.load(str(output / "preview.png"))
assert tuple(preview.size) == (960, 720)
reset_scene()
objects = import_glb(output / "test-asset.glb")
assert sum(obj.type == "MESH" for obj in objects) == report["asset_meshes"]
obstacle = next(obj for obj in objects if obj.name == "Obstacle")
assert obstacle.data.materials[0].name == "Modified golden obstacle"
assert abs(obstacle.scale.x - 1.35) < 0.0001
assert max(abs(obstacle.matrix_world[row][col] - expected_transform[row][col]) for row in range(4) for col in range(4)) < 0.0001
assert not any(obj.type in {"LIGHT", "CAMERA"} for obj in objects)
assert not any(obj.name == "Preview floor" for obj in objects)
report["verification"] = {"blend_reopened": True, "modified_transform_and_material_verified": True, "preview_dimensions": [960, 720], "exported_glb_reimported": True, "preview_helpers_excluded_from_glb": True}
(output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print("WORKFLOW_VERIFIED", output)
