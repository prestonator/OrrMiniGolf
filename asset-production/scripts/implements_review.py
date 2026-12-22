import bpy,sys,json
from pathlib import Path
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
records=json.loads((out/'metrics.json').read_text())
bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/'homestead-planning/homestead-review.blend'))
for o in list(bpy.context.scene.objects):
    if o.type=='MESH':bpy.data.objects.remove(o,do_unlink=True)
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.import_scene.gltf(filepath=str(p.ROOT.parent/'public/homestead-live.glb'))
views={
 'wagon':((-10.75,-13.6,1.94),(1,-20,6.8),10.4),
 'team':((-10.75,-15.95,1.55),(-16,-21,4.6),6.7),
 'garden':((14,-17.36,.56),(18,-21,3.5),3.6),
 'well':((6.54,-26.23,1.21),(10,-32,4.2),5.6),
 'barn':((11.68,8.55,1.3),(16,4,4.1),7),
 'water':((13.88,-12.05,.6),(17,-14,2),2.45),
 'supplies':((12.8,15.72,.77),(16,19,3),4.35),
 'trough':((-7.45,-17.57,.58),(-5,-21,2.7),3.8),
 'laundry':((18.27,-12.7,1.25),(24,-16,3),5.9),
 'spades':((-1.83,-17,1),(.8,-21,2.9),4.95),
 'lamp':((-6.59,-5.7,.43),(-5,-7,1),1.3),
 'wood':((10,-4.6,.69),(14,-8,3.5),5),
 'fire':((-3.27,-8.36,.71),(-1,-12,3),3.5),
 'opening':((0,0,0),(30,-44,8),None),
 'settled':((0,0,0),(46.01,-58.72,19.54),None),
}
for state in ('after','before'):
    if state=='after':
        for item in records:
            name=item['id']
            old=bpy.data.objects.get(name)
            if old:old.name='Source '+name
            bpy.ops.import_scene.gltf(filepath=str(out/(name+'.glb')))
    for obj in bpy.context.scene.objects:
        if obj.type=='MESH':
            obj.hide_render=(obj.name.startswith('Source ') if state=='after' else obj.name in [i['id'] for i in records]) or obj.name in ('Plants','Plants_Growing')
    for key,(target,eye,width) in views.items():
        path=out/f'{key}-{state}.png'
        if path.exists() or (sys.argv[sys.argv.index('--')+1:-1] and key not in sys.argv[sys.argv.index('--')+1:-1]):continue
        hidden=[]
        for obj in bpy.context.scene.objects:
            if obj.name in {'lamp':['Tent'],'spades':['Trolley','Source Trolley'],'supplies':['Hen_House'],'wood':['Big_Fan'],'water':['Plants_Mature']}.get(key,[]) and not obj.hide_render:
                obj.hide_render=True
                hidden.append(obj)
        p.render(path,eye,target,width,8 if width else 10)
        for obj in hidden:obj.hide_render=False

