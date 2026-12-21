"""Blender 5.3 helpers for single-node homestead candidates."""
import json
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / 'MATERIAL_LIBRARY.blend'
ATLAS = 'Farm_House_Material'
BANDS = ['Oxide A', 'Oxide B', 'Oxide C', 'Oxide D', 'Oxide E',
         'Honey trim', 'Timber', 'Dark timber', 'Pale frame', 'Iron',
         'Stone', 'Brown reserve', 'Cedar A', 'Cedar B', 'Cedar C', 'Cedar D']


def asset(name):
    data = json.loads((ROOT / 'ASSET_MANIFEST.json').read_text(encoding='utf-8'))
    return next(row for row in data['assets'] if row['id'] == name)


def append_material(name=ATLAS):
    """Keep the returned reference even if Blender suffixes a duplicate name."""
    with bpy.data.libraries.load(str(LIBRARY), link=False) as (src, dst):
        if name not in src.materials:
            raise KeyError(name)
        dst.materials = [name]
    return dst.materials[0]


def assign(obj, material):
    """Replace all slots on a candidate mesh. Never edit a linked source mesh."""
    if obj.data.users > 1:
        obj.data = obj.data.copy()
    obj.data.materials.clear()
    obj.data.materials.append(material)
    for face in obj.data.polygons:
        face.material_index = 0


def timber(name, start, end, width, depth, material, band=6, u0=.04, u1=.96):
    """World endpoints. Width follows projected X, or Y along X. Atlas UVs."""
    a, b = Vector(start), Vector(end)
    if min(width, depth, (b-a).length) <= 0 or band not in range(16):
        raise ValueError('Invalid beam dimensions or atlas band')
    axis = (b-a).normalized()
    guide = Vector((1, 0, 0)) if abs(axis.x) < .99 else Vector((0, 1, 0))
    v = axis.cross(guide).normalized()
    u = v.cross(axis)
    points = [p + u*i*width/2 + v*j*depth/2 for p in (a,b)
              for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [(3,2,1,0),(4,5,6,7),(0,1,5,4),
                                 (1,2,6,5),(2,3,7,6),(3,0,4,7)])
    lo, hi = (band+.025)/16, (band+.975)/16
    mesh.uv_layers.new().data.foreach_set('uv', np.array(
        [(u0,lo),(u0,hi),(u1,hi),(u1,lo)]*6, dtype='f').ravel())
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    assign(obj, material)
    return obj


def prepare_parts(parts, reference, material):
    """Duplicate plain atlas-mapped meshes and bake them into the source frame."""
    if not parts or any(o.type != 'MESH' or o.modifiers or not o.data.uv_layers for o in parts):
        raise ValueError('Supply finished UV meshes with modifiers applied')
    bpy.context.view_layer.update()
    frame = reference.matrix_world.copy()
    bpy.ops.object.select_all(action='DESELECT')
    for part in parts:
        mesh = part.data.copy()
        mesh.transform(frame.inverted() @ part.matrix_world)
        mesh.uv_layers.active.name = 'UVMap'
        copy = bpy.data.objects.new('Export part', mesh)
        bpy.context.collection.objects.link(copy)
        copy.matrix_world = frame
        assign(copy, material)
        copy.select_set(True)
    bpy.context.view_layer.objects.active = copy
    if len(parts) > 1:
        bpy.ops.object.join()
    name = reference.name
    reference.name = 'Reference ' + name
    copy.name = copy.data.name = name
    return copy


def render(path, eye, target, ortho=None, samples=10):
    """Use existing scene lighting. Supply ortho width or omit for app FOV."""
    scene = bpy.context.scene
    camera = scene.camera
    if not camera:
        raise ValueError('Open the planning rig or barn master first')
    camera.location = eye
    camera.rotation_euler = (Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.type = 'ORTHO' if ortho else 'PERSP'
    if ortho:
        camera.data.ortho_scale = ortho
    else:
        camera.data.angle = 2*math.atan(math.tan(math.radians(25))*4/3)
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1100, 825
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = str(Path(path).resolve())
    bpy.ops.render.render(write_still=True)


def validate(obj, row, tolerance=.0005):
    if obj.type != 'MESH' or not obj.data.polygons:
        raise ValueError('Expected nonempty mesh')
    if obj.name != row['id'] or [m.name for m in obj.data.materials] != row['materials']:
        raise ValueError('Node or material binding changed')
    mat = obj.active_material
    images = [n.image for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE'] if mat.node_tree else []
    if images and (not obj.data.uv_layers or any(not im or not im.size[0] for im in images)):
        raise ValueError('Missing UV or texture')
    world = obj.matrix_world
    xyz = np.array([world @ v.co for v in obj.data.vertices])
    for actual, key in [(xyz.min(0),'bounds_min'),(xyz.max(0),'bounds_max'),
                        (world.translation,'origin_world'),(world.to_scale(),'scale_world'),
                        (np.degrees(world.to_euler()),'rotation_world_degrees')]:
        if not np.allclose(actual, row[key], atol=tolerance, rtol=0):
            raise ValueError(f'{key} changed: {actual}')
    obj.data.calc_loop_triangles()
    return len(obj.data.loop_triangles)


def export_candidate(obj, row, path, *, position_bits=16):
    """Export one opaque, prepared mesh without altering its geometry."""
    path = Path(path).resolve()
    if ROOT not in path.parents or path.exists() or path.suffix != '.glb':
        raise ValueError('Choose a new .glb under asset-production')
    bpy.context.view_layer.update()
    triangles = validate(obj, row)
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(filepath=str(path), use_selection=True,
        export_format='GLB', export_image_format='JPEG', export_jpeg_quality=86,
        export_draco_mesh_compression_enable=True, export_draco_position_quantization=position_bits,
        export_draco_texcoord_quantization=14)
    if not path.is_file():
        raise RuntimeError('GLB export failed')
    return triangles


def verify_glb(path, row):
    """Destructive to in-memory scene. Use in a disposable background process."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(Path(path).resolve(strict=True)))
    obj, = bpy.context.scene.objects
    return validate(obj, row)
