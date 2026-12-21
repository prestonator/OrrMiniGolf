"""Exercise the packaged materials and compare a scratch barn GLB with the baseline."""
import sys
import tempfile
import hashlib
import json
from pathlib import Path
import bpy
sys.path.insert(0, str(Path(__file__).resolve().parent))
import production as p

manifest = json.loads((p.ROOT/'ASSET_MANIFEST.json').read_text())
assert hashlib.sha256((p.ROOT/manifest['source']).read_bytes()).hexdigest() == manifest['sha256']
assert len(set(a['id'] for a in manifest['assets'])) == 33
assert set(a['stage'] for a in manifest['assets']) == set(range(1,27))
row = p.asset('Farm_House')
with tempfile.TemporaryDirectory(dir=p.ROOT) as work:
    folder = Path(work)
    bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/manifest['planning']))
    for entry in manifest['assets']:
        assert p.validate(bpy.data.objects[entry['id']], entry) == entry['triangles']
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            o.hide_render = True
    atlas = p.append_material()
    for i,name in enumerate(p.BANDS):
        mat = p.append_material(name)
        assert mat['atlas_band'] == i
        assert next(n.image for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE').packed_file
        p.timber(name,(i*.3,0,0),(i*.3,0,3),.28,.1,atlas,i)
    p.render(folder/'test.png',(2,-10,2),(2,0,1.5),6,4)
    assert (folder/'test.png').stat().st_size > 1000
    bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/row['approved']['master']))
    objects = list(bpy.data.collections['Barn | 1889'].objects)
    reference = bpy.data.objects.new(row['id'], None)
    bpy.context.collection.objects.link(reference)
    reference.matrix_world = objects[0].matrix_world
    barn = p.prepare_parts(objects, reference, objects[0].active_material)
    with tempfile.TemporaryDirectory(dir=p.ROOT) as temp:
        path = Path(temp)/'check.glb'
        count = p.export_candidate(barn,row,path)
        assert count == p.verify_glb(path,row) == row['approved']['triangles']
    assert p.verify_glb(p.ROOT/row['approved']['glb'],row) == count
print('Handoff verified')
