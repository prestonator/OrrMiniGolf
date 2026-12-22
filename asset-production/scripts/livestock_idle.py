"""Optional multi-node animation exports for AnimationMixer. Run after livestock.py."""
import sys,json,bpy
from pathlib import Path

import numpy as np
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
assert out.parent==p.ROOT and out.name.startswith('livestock-')
rows=json.loads((out/'metrics.json').read_text())
for row in rows:
    name=row['id']
    path=out/(name+'-idle.glb')
    if path.exists() and 'idleClip' in row:continue
    assert not path.exists()
    bpy.ops.wm.open_mainfile(filepath=str(out/(name+'.blend')))
    sc=bpy.context.scene
    sc.frame_set(1)
    groups={}
    for obj in list(sc.objects):
        assert obj.active_material.node_tree and obj.data.uv_layers
        key=(obj.name.split(' | ')[0],tuple(obj.location)) if obj.animation_data else ('Body',(0,0,0))
        groups.setdefault(key,[]).append(obj)
    for (label,pos),objects in groups.items():
        bpy.ops.object.select_all(action='DESELECT')
        for o in objects:o.select_set(True)
        first=objects[0]
        bpy.context.view_layer.objects.active=first
        if len(objects)>1:bpy.ops.object.join()
        first.name=name+' '+label+' '+first.name.split(' | ')[-1]
    def positions(frame):
        sc.frame_set(frame)
        return np.array([tuple(o.matrix_world@v.co) for o in sc.objects for v in o.data.vertices])
    base=positions(1)
    assert np.allclose(base,positions(97),atol=1e-5)
    assert np.max(np.abs(base-positions(16)))>.01
    sc.frame_set(1)
    bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',export_image_format='JPEG',
        export_jpeg_quality=86,export_draco_mesh_compression_enable=True,
        export_draco_position_quantization=18,export_draco_texcoord_quantization=14,
        export_animation_mode='SCENE',export_anim_slide_to_zero=True,
        export_anim_scene_split_object=False,export_frame_range=True,export_force_sampling=True)
    raw=path.read_bytes()
    doc=json.loads(raw[20:20+int.from_bytes(raw[12:16],'little')])
    clip,=doc['animations']
    assert clip['channels']
    times=[doc['accessors'][s['input']] for s in clip['samplers']]
    assert min(t['min'][0] for t in times)==0 and max(t['max'][0] for t in times)==4
    row.update(idleBytes=len(raw),idleClip=clip['name'],idleMeshes=len(doc['meshes']))
    print('RESULT',name,clip['name'],len(raw),len(doc['meshes']),flush=True)
(out/'metrics.json').write_text(json.dumps(rows,indent=2)+'\n')
