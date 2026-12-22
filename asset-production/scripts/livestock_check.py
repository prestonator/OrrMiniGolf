"""Inspect animated companions at frame 16 and verify their loop seams."""
from pathlib import Path
import sys,bpy,numpy as np,json
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
views={'Horse':((-5,-16.65,2.33),(-10.79,-16.4,1.27),4),
 'Hen':((19.7,18,1.04),(17.85,15.94,.45),1.6),
 'Cattle':((10,1,2.76),(15,6.35,1.04),7.1),
 'Pigs':((-14,2,1.9),(-12.3,6.37,.68),5.55)}
for row in json.loads((out/'metrics.json').read_text()):
    name=row['id']
    bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/'homestead-planning/homestead-review.blend'))
    scene=bpy.context.scene
    scene.render.fps=24
    for o in list(scene.objects):
        if o.type=='MESH' and o.name!='Ground.001':bpy.data.objects.remove(o,do_unlink=True)
    bpy.ops.import_scene.gltf(filepath=str(out/(name+'-idle.glb')))
    objects=[o for o in scene.objects if o.type=='MESH' and o.name!='Ground.001']
    def xyz(f):
        scene.frame_set(f)
        return np.array([o.matrix_world@v.co for o in objects for v in o.data.vertices])
    rest=xyz(0)
    assert np.allclose(rest,xyz(96),atol=.0005)
    assert np.allclose(rest.min(0),row['bounds_min'],atol=.0005)
    assert np.allclose(rest.max(0),row['bounds_max'],atol=.0005)
    feet=rest[:,2]<.155
    for f in [15,24,33,42]:
        moved=xyz(f)
        assert np.allclose(rest[feet],moved[feet],atol=.0005)
    assert np.abs(xyz(15)-rest).max()>.01
    print('RESULT',name,len(objects),flush=True)
    if not (out/(name+'-motion.png')).exists():
        p.render(out/(name+'-motion.png'),*views[name],samples=7)
