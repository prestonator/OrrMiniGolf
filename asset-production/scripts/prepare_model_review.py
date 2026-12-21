"""Import a GLB unchanged and save a self-contained blend plus framed review views."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blender_common import aim_at, import_glb, reset_scene


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--detail-objects", nargs="*", default=[], help="Object names whose combined bounds frame extra close-up views")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    source = args.source.resolve(strict=True)
    output = args.output.resolve()
    production = Path(__file__).resolve().parents[2] / "public"
    if output == production or production in output.parents:
        raise ValueError("Review output must be outside public/")
    output.mkdir(parents=True, exist_ok=False)
    source_hash = digest(source)
    reset_scene()
    imported = import_glb(source)
    meshes = sorted((obj for obj in imported if obj.type == "MESH"), key=lambda obj: obj.name)
    assert meshes, "No meshes imported"
    asset = bpy.data.collections.new("Homestead - imported source")
    bpy.context.scene.collection.children.link(asset)
    for obj in imported:
        for collection in list(obj.users_collection):
            collection.objects.unlink(obj)
        asset.objects.link(obj)
    bpy.context.view_layer.update()
    points = [obj.matrix_world @ Vector(corner) for obj in meshes for corner in obj.bound_box]
    low = Vector(tuple(min(point[i] for point in points) for i in range(3)))
    high = Vector(tuple(max(point[i] for point in points) for i in range(3)))
    center = (low + high) * 0.5
    size = (high - low).length
    rig = bpy.data.collections.new("Review rig - cameras and lights")
    bpy.context.scene.collection.children.link(rig)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.world = bpy.data.worlds.new("Review studio")
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes["Background"]
    background.inputs[0].default_value = (0.22, 0.25, 0.3, 1)
    background.inputs[1].default_value = 0.8
    for name, offset, energy in [
        ("Key", (1, -1, 2), 80), ("Fill", (-1, 0.5, 1), 55), ("Rim", (0, 1, 2), 65)
    ]:
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy * size * size
        data.shape = "DISK"
        data.size = size
        light = bpy.data.objects.new(name, data)
        rig.objects.link(light)
        light.location = center + Vector(offset) * size
        aim_at(light, center)
    views = [
        ("01-quarter-positive-x-negative-y", "Quarter: +X / -Y", (1, -1, 0.75)),
        ("02-quarter-negative-x-negative-y", "Quarter: -X / -Y", (-1, -1, 0.75)),
        ("03-quarter-negative-x-positive-y", "Quarter: -X / +Y", (-1, 1, 0.75)),
        ("04-quarter-positive-x-positive-y", "Quarter: +X / +Y", (1, 1, 0.75)),
        ("05-elevation-negative-y", "Elevation: looking from -Y", (0, -1, 0)),
        ("06-elevation-positive-x", "Elevation: looking from +X", (1, 0, 0)),
        ("07-top", "Top: +Z (north on image is +Y)", (0, 0, 1)),
    ]
    full_view_count = len(views)
    detail_points = []
    if args.detail_objects:
        for name in args.detail_objects:
            obj = next(obj for obj in meshes if obj.name == name)
            detail_points.extend(obj.matrix_world @ Vector(corner) for corner in obj.bound_box)
        views.extend([
            ("08-detail-positive-x-negative-y", "Buildings and yard: +X / -Y", (1, -1, 0.7)),
            ("09-detail-negative-x-positive-y", "Buildings and yard: -X / +Y", (-1, 1, 0.7)),
            ("10-detail-top", "Buildings and yard: top", (0, 0, 1)),
        ])
    cameras = []
    for index, (stem, label, direction) in enumerate(views):
        frame_points = detail_points if index >= full_view_count else points
        frame_center = Vector(tuple((min(p[i] for p in frame_points) + max(p[i] for p in frame_points)) / 2 for i in range(3)))
        data = bpy.data.cameras.new(label)
        camera = bpy.data.objects.new(label, data)
        rig.objects.link(camera)
        camera.location = frame_center + Vector(direction).normalized() * size * 2
        aim_at(camera, frame_center)
        if direction == (0, 0, 1):
            camera.rotation_euler = (0, 0, 0)
        data.type = "ORTHO"
        data.clip_start = max(size / 10000, 0.001)
        data.clip_end = size * 10
        inverse_rotation = camera.rotation_euler.to_matrix().transposed()
        projected = [inverse_rotation @ (point - frame_center) for point in frame_points]
        width = max(p.x for p in projected) - min(p.x for p in projected)
        height = max(p.y for p in projected) - min(p.y for p in projected)
        data.ortho_scale = max(width, height * 1200 / 900) * (1.4 if index >= full_view_count else 1.15)
        cameras.append(camera)
    scene.camera = cameras[0]
    scene.render.filepath = str(output / (views[0][0] + ".png"))
    # Embedded GLB images become packed into the editable working copy.
    bpy.ops.file.pack_all()
    bpy.ops.object.select_all(action="DESELECT")
    for obj in meshes:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_distance = size * 1.5
                area.spaces.active.region_3d.view_location = center
    blend_path = output / "homestead-review.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    for camera, (stem, label, _) in zip(cameras, views):
        scene.camera = camera
        scene.render.filepath = str(output / (stem + ".png"))
        bpy.ops.render.render(write_still=True)
        print("REVIEW_RENDERED", label, flush=True)
    # Reopen the saved working file and verify the import survived serialization.
    bpy.ops.wm.open_mainfile(filepath=str(blend_path))
    saved_meshes = list(bpy.data.collections["Homestead - imported source"].objects)
    assert sum(obj.type == "MESH" for obj in saved_meshes) == len(meshes)
    assert digest(source) == source_hash, "Production GLB changed"
    report = {
        "source": str(source), "source_sha256_before": source_hash,
        "source_sha256_after": digest(source), "blender_version": bpy.app.version_string,
        "blend_reopened": True, "imported_mesh_count": len(meshes),
        "bounds_min": list(low), "bounds_max": list(high),
        "views": [{"file": stem + ".png", "label": label} for stem, label, _ in views],
        "objects": [{"name": obj.name, "vertices": len(obj.data.vertices), "polygons": len(obj.data.polygons), "materials": [slot.material.name if slot.material else None for slot in obj.material_slots]} for obj in saved_meshes if obj.type == "MESH"],
    }
    (output / "review-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    cards = "\n".join(f'<figure><a href="{stem}.png"><img src="{stem}.png" alt="{html.escape(label)}"></a><figcaption>{html.escape(label)}</figcaption></figure>' for stem, label, _ in views)
    (output / "index.html").write_text('<!doctype html><meta charset="utf-8"><title>Homestead review</title><style>body{background:#17212c;color:#eef2f6;font:16px system-ui;margin:32px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(440px,1fr));gap:24px}figure{margin:0}img{width:100%;border-radius:8px}figcaption{padding:8px}a{color:#9bd5ff}</style><h1>Homestead: imported source review</h1><p>Original geometry and materials. Orthographic views labeled in Blender coordinates (Z up). Click a view for full resolution.</p><p><a href="homestead-review.blend">Editable Blender copy</a> · <a href="review-report.json">Object inventory and source verification</a></p><main>' + cards + '</main>', encoding="utf-8")
    print("REVIEW_COMPLETE", output, flush=True)


if __name__ == "__main__":
    main()
