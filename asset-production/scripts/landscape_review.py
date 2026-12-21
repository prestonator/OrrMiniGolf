import bpy,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
live=p.ROOT.parent/'public/homestead-live.glb'
records=json.loads((out/'metrics.json').read_text())
views={
    'opening':((30,-44,8),(0,0,0),None),
    'settled':((46.01,-58.72,19.54),(0,0,0),None),
    'oaks':((12,-47,6),(5.7,-35.7,2.75),11.8),
    'verge':((17,-36,4.5),(14,-27,.36),11.5),
    'earth':((15,-24,8),(9.5,-14,.18),14.7),
    'clearing':((7,-37,6),(1.5,-26.5,.25),11),
    'ridge':((-84,60,31),(-147,77,2),94),
    'claim':((-19,26,22),(3,-3,.8),59)
}
def review():
    bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/'homestead-planning/homestead-review.blend'))
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH':
            bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.import_scene.gltf(filepath=str(live))
    for stage in ['after','before']:
        if stage=='after':
            for item in records:
                o=bpy.data.objects.get(item['id'])
                if o:
                    o.name='Original '+o.name
                bpy.ops.import_scene.gltf(filepath=str(out/item['glb']))
        for obj in bpy.context.scene.objects:
            if obj.type=='MESH':
                obj.hide_render=(obj.name.startswith('Original ') if stage=='after' else obj.name in [i['id'] for i in records])
        for key,(eye,target,ortho) in views.items():
            if (out/f'{key}-{stage}.png').exists():
                continue
            for name in ['Plants','Plants_Growing','Plants_Mature']:
                bpy.data.objects[name].hide_render=name!='Plants_Mature' or key=='earth'
            p.render(out/f'{key}-{stage}.png',eye,target,ortho)
review()

