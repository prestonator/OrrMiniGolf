import sys,bpy,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
views={'team':((-6,-21,3.8),(-10.75,-16.36,1.32),4.8),
       'hens':((21.5,14.2,1.81),(17.84,17.23,.48),4.15),
       'cattle':((17.5,1.8,3.6),(15,6.48,.93),7.65),
       'pigs':((-8,2.3,3.1),(-12.5,6.48,.61),5.7),
       'opening':((30,-44,8),(0,0,0),None),'settled':((46.01,-58.72,19.54),(0,0,0),None)}
bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/'homestead-planning/homestead-review.blend'))
for o in list(bpy.context.scene.objects):
    if o.type=='MESH':bpy.data.objects.remove(o,do_unlink=True)
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.import_scene.gltf(filepath=str(p.ROOT.parent/'public/homestead-live.glb'))
for name in ['Plants','Plants_Growing']:bpy.data.objects[name].hide_render=True
for name in ['Horse','Hen']:bpy.data.objects[name].name='Source '+name
for name in ['Horse','Hen','Cattle','Pigs']:bpy.ops.import_scene.gltf(filepath=str(out/(name+'.glb')))
for suffix in ['after','before']:
    for name in ['Horse','Hen','Cattle','Pigs']:bpy.data.objects[name].hide_render=suffix=='before'
    for name in ['Horse','Hen']:bpy.data.objects['Source '+name].hide_render=suffix=='after'
    for key,(eye,target,width) in views.items():
        path=out/f'{key}-{suffix}.png'
        if path.exists():continue
        for n in ['Hitching_Posts','Fence','Gates','Pant_Shirt_Hang','House','House_Part']:
            bpy.data.objects[n].hide_render=key in ('team','hens','cattle','pigs')
        p.render(path,eye,target,width,8 if width else 10)
