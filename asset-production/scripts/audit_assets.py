"""Read-only project asset audit and isolated previews. Run inside Blender."""
import bpy, sys, json, hashlib, struct, re, math, html
from pathlib import Path
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
from blender_common import reset_scene, import_glb, aim_at
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'asset-production' / 'audit'
OUT.mkdir(exist_ok=True)
(OUT / 'previews').mkdir(exist_ok=True)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def bounds(objects):
    pts = [o.matrix_world @ Vector(c) for o in objects for c in o.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return pts, lo, hi

def setup():
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 12; s.cycles.use_denoising = True
    s.render.resolution_x = 480; s.render.resolution_y = 360; s.render.resolution_percentage = 100
    s.render.image_settings.file_format = 'PNG'
    s.world = bpy.data.worlds.new('Audit studio'); s.world.use_nodes = True
    s.world.node_tree.nodes['Background'].inputs[0].default_value = (0.25, 0.28, 0.32, 1)
    s.world.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    camera = bpy.data.objects.new('Audit camera', bpy.data.cameras.new('Audit camera'))
    s.collection.objects.link(camera); camera.data.type = 'ORTHO'; s.camera = camera
    lights=[]
    for i in range(2):
        l=bpy.data.objects.new('Audit light',bpy.data.lights.new('Audit light','AREA')); s.collection.objects.link(l); lights.append(l)
    return camera, lights

def render(objects, all_meshes, filename, camera, lights):
    for o in all_meshes: o.hide_render = o not in objects
    pts, lo, hi = bounds(objects); center=(lo+hi)/2; size=max((hi-lo).length,0.01)
    camera.location=center+Vector((1,-1,0.8)).normalized()*size*2; aim_at(camera,center)
    rot=camera.rotation_euler.to_matrix().transposed(); q=[rot@(p-center) for p in pts]
    camera.data.ortho_scale=max(max(p.x for p in q)-min(p.x for p in q),(max(p.y for p in q)-min(p.y for p in q))*4/3)*1.18
    camera.data.clip_start=max(size/10000,0.00001); camera.data.clip_end=size*10
    for l,d,power in zip(lights,[(1,-1,2),(-1,1,1)],[55,35]):
        l.location=center+Vector(d)*size; l.data.energy=power*size*size; l.data.size=size; aim_at(l,center)
    bpy.context.scene.render.filepath=str(OUT/'previews'/filename)
    bpy.ops.render.render(write_still=True)
    return 'previews/'+filename

paths=sorted(p for p in ROOT.rglob('*') if p.suffix.lower() in {'.blend','.glb','.gltf'} and not any(x in p.relative_to(ROOT).parts for x in ['node_modules','.git','audit']))
paths.sort(key=lambda p: (p.relative_to(ROOT).as_posix() != 'public/homestead.glb', str(p)))
records=[]; unique={}
for n,path in enumerate(paths):
    h=sha(path); rel=path.relative_to(ROOT).as_posix()
    if h in unique:
        records.append(dict(path=rel,bytes=path.stat().st_size,sha256=h,duplicate_of=unique[h]['path'],preview=unique[h]['preview']))
        continue
    print('AUDIT_START',rel,flush=True)
    if path.suffix=='.blend':
        bpy.ops.wm.open_mainfile(filepath=str(path))
        objects=[o for o in bpy.context.scene.objects if o.type=='MESH']
        for o in bpy.context.scene.objects:
            if o.type in {'LIGHT','CAMERA'}: o.hide_render=True
    else:
        reset_scene(); objects=[o for o in import_glb(path) if o.type=='MESH']
    bpy.context.view_layer.update()
    rec=dict(path=rel,bytes=path.stat().st_size,sha256=h,objects=[],materials=[],textures=[],actions=[a.name for a in bpy.data.actions])
    for o in objects:
        o.data.calc_loop_triangles(); pts,lo,hi=bounds([o])
        rec['objects'].append(dict(name=o.name,mesh=o.data.name,dimensions_world=list(hi-lo),bounds_min=list(lo),bounds_max=list(hi),origin_world=list(o.matrix_world.translation),rotation_world_degrees=[math.degrees(x) for x in o.matrix_world.to_euler()],scale_world=list(o.matrix_world.to_scale()),triangles=len(o.data.loop_triangles),vertices=len(o.data.vertices),materials=[s.material.name if s.material else None for s in o.material_slots],uv_layers=[u.name for u in o.data.uv_layers],mesh_users=o.data.users))
    for m in bpy.data.materials:
        shader=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m.use_nodes else None
        rec['materials'].append(dict(name=m.name,users=m.users,base_color=list(shader.inputs['Base Color'].default_value) if shader else list(m.diffuse_color),metallic=shader.inputs['Metallic'].default_value if shader else None,roughness=shader.inputs['Roughness'].default_value if shader else None,textures=[n.image.name for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image] if m.use_nodes else []))
    for im in bpy.data.images:
        if im.type not in {'RENDER_RESULT','COMPOSITING'}:
            rec['textures'].append(dict(name=im.name,dimensions=list(im.size),channels=im.channels,filepath=im.filepath,packed=bool(im.packed_file),packed_bytes=im.packed_file.size if im.packed_file else 0))
    if path.suffix=='.glb':
        raw=path.read_bytes(); length=struct.unpack_from('<I',raw,12)[0]; doc=json.loads(raw[20:20+length]);
        rec['gltf']=dict(extensions=doc.get('extensionsUsed',[]),nodes=doc.get('nodes',[]),textures=doc.get('textures',[]),images=doc.get('images',[]),animations=len(doc.get('animations',[])))
    pts,lo,hi=bounds(objects); rec['dimensions_world']=list(hi-lo); rec['bounds_min']=list(lo);rec['bounds_max']=list(hi);rec['triangles']=sum(o['triangles'] for o in rec['objects'])
    camera, lights=setup();rec['preview']=render(objects,objects,f'file-{n:02}.png',camera,lights)
    if rel=='public/homestead.glb':
        for i,(o,item) in enumerate(zip(objects,rec['objects'])):
            item['preview']=render([o],objects,f'object-{i:02}-{re.sub("[^a-zA-Z0-9_-]","_",o.name)}.png',camera,lights)
            print('AUDIT_OBJECT',o.name,flush=True)
    assert sha(path)==h
    records.append(rec);unique[h]=rec
    (OUT/'inventory.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
for r in records: assert sha(ROOT/r['path'])==r['sha256']
(OUT/'inventory.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
cards=[]
for r in records:
    cards.append(f'<figure><a href="{r["preview"]}"><img src="{r["preview"]}"></a><figcaption>{html.escape(r["path"])}<br>{r["bytes"]:,} bytes'+(' · identical copy' if 'duplicate_of' in r else f' · {r["triangles"]:,} triangles')+'</figcaption></figure>')
canonical=next(r for r in records if r['path']=='public/homestead.glb')
for o in canonical['objects']:
    cards.append(f'<figure><a href="{o["preview"]}"><img src="{o["preview"]}"></a><figcaption>{html.escape(o["name"])} · {o["triangles"]:,} triangles</figcaption></figure>')
(OUT/'contact-sheet.html').write_text('<!doctype html><meta charset="utf-8"><title>1889 asset audit contact sheet</title><style>body{background:#18212b;color:#eee;font:15px system-ui;margin:24px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}figure{margin:0}img{width:100%}figcaption{overflow-wrap:anywhere;padding:8px}</style><h1>1889 asset audit</h1><p>All files, followed by individually isolated production meshes. Thumbnails are independently framed, not to a shared scale. Studio lighting; original geometry and materials.</p><main>'+''.join(cards)+'</main>',encoding='utf-8')
print('AUDIT_COMPLETE',len(records),'files; source hashes unchanged',flush=True)
