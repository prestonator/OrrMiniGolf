"""Run via Blender -b --factory-startup -P yard.py -- yard-v1"""
from pathlib import Path
import sys, json, hashlib, math, random
import bpy
import numpy as np
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).parent))
import production as p

root=p.ROOT
out=root/sys.argv[sys.argv.index('--')+1]
assert out.resolve().parent==root
out.mkdir()
live=root.parent/'public/homestead-live.glb'
manifest=json.loads((root/'ASSET_MANIFEST.json').read_text())
assert hashlib.sha256((root/manifest['source']).read_bytes()).hexdigest()==manifest['sha256']
names=['Fence','Gates','Hitching_Posts','Road','Wooden_Platforms']
stage=[15,15,21,1,20]
views={
 'Fence':((17,-18,1),(22,-26,4.4),8.4),
 'Gates':((25.44,-19.18,.74),(27,-26,3.1),5.48),
 'Hitching_Posts':((-10.76,-18.34,.91),(-7,-22,3.85),5.4),
 'Road':((25,-21,.11),(33,-33,12),21),
 'Wooden_Platforms':((-7.66,10.11,.28),(-4.45,8.45,3.8),5.1),
 'Well_landing':((6.17,-28,.26),(9,-33,4),5.4),
 'Barn_gate':((1.38,1.88,.82),(-.8,-3.6,3.1),6.35)}
def reset(keep=None):
    bpy.ops.wm.open_mainfile(filepath=str(root/manifest['planning']))
    bpy.context.preferences.filepaths.save_version=0
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and o.name!=keep: bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.orphans_purge(do_recursive=True)
def load(path):
    old=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    return list(set(bpy.data.objects)-old)
def shot(key,suffix):
    center,eye,width=views[key]
    bpy.context.scene.camera.data.clip_start=.01
    hidden=[]
    if key in ('Wooden_Platforms','Barn_gate'):
        for obj in bpy.context.scene.objects:
            if obj.name in ('Tree','tree','Tent') and not obj.hide_render:
                hidden.append(obj)
                obj.hide_render=True
    p.render(out/f'{key}-{suffix}.png',eye,center,width,8)
    for obj in hidden: obj.hide_render=False
def app(suffix):
    p.render(out/f'opening-{suffix}.png',(30,-44,8),(0,0,0),samples=7)
    p.render(out/f'settled-{suffix}.png',(46.01,-58.72,19.54),(0,0,0),samples=7)
def wood(): return rng.choice([5,6,6,11,6])
def stick(name,a,b,w,d,k):
    obj=p.timber(name,a,b,w,d,finish,k,rng.uniform(.013,.22),rng.uniform(.73,.99))
    parts.append(obj)
    return obj
def upright(name,x,y,z1,z2,w,d,k):
    return stick(name,(x,y,z1),(x,y,z2),w,d,k)
def post(x,y,h,w):
    obj=upright('Hewn post',x,y,.114857726,h,w,w,wood())
    for v in obj.data.vertices[4:]:
        v.co.z-=.043 if v.co.y>y else 0
    return obj
def fence():
    # Surveyed line centers. Break the continuous barn rail at the cart entrance.
    segments=[((-15.9619,-19.21),(-15.9619,1.88)),((-15.9619,1.88),(-2.4,1.88)),
              ((-14.13,-23.72142),(3.52,-23.72142)),((-2.4,1.88),(-2.4,22.04994)),
              ((-2.4,22.04994),(19.32,22.04994)),((19.32,1.88),(19.32,22.04994)),
              ((-2.4,1.88),(-.62,1.88)),((3.38,1.88),(17.04,1.88)),
              ((17.04,1.88),(19.32,1.88)),((17.04,-19.21),(17.04,1.88)),
              ((17.04,-19.21),(23.67,-19.21)),((27.18,-19.21),(38.38287,-19.21))]
    seen=set()
    for a,b in segments:
        n=math.ceil(math.dist(a,b)/3.12)
        points=[tuple(np.round(t,6)) for t in np.linspace(a,b,n+1)]
        for i,(x,y) in enumerate(points):
            if (x,y) in seen: continue
            seen.add((x,y))
            end=i in (0,n)
            post(x,y,1.25267589 if end else rng.uniform(1.18,1.248),.16 if end else .134)
        for (x,y),(X,Y) in zip(points,points[1:]):
            for z in (.355,.69,1.025):
                stick('Rail',(x,y,z),(X,Y,z+rng.uniform(-.012,.012)),.078,.139,wood())
def gates():
    for left,right,y in [(23.67,27.18,-19.21),(-.62,3.38,1.88)]:
        mid=(left+right)/2
        for x,sign in [(left,1),(right,-1)]:
            a,b=x+.162*sign,mid-.087*sign
            for t in (a,b): upright('Gate stile',t,y,.222,1.186,.13,.109,6)
            for z in (.325,.686,1.07):
                stick('Framed rail',(a,y,z),(b,y,z),.085,.136,5)
            stick('Compression brace',(a,y-.077,.31),(b,y-.077,1.075),.111,.066,6)
            for z in (.325,1.07):
                stick('Forged strap',(x,y-.128,z),(a+sign*.48,y-.128,z),.044,.079,9)
                upright('Pintle',x+sign*.082,y-.101,z-.082,z+.082,.058,.075,9)
                for dx in (.08,.39): upright('Rivet',a+sign*dx,y-.158,z-.021,z+.021,.042,.025,10)
        stick('Latch bar',(mid-.226,y-.131,.901),(mid+.226,y-.131,.901),.052,.061,9)
        for x in (mid-.106,mid+.106): upright('Keeper',x,y-.118,.814,.998,.046,.108,9)
def hitch():
    for x in (-12.37,-10.76,-9.15):
        post(x,-18.35,1.72,.197)
        upright('Iron collar',x,-18.35,1.537,1.61,.214,.214,9)
        upright('Coach bolt',x,-18.54,1.35,1.415,.065,.048,9)
    stick('Hitch rail',(-12.64,-18.436,1.38),(-8.88,-18.436,1.38),.181,.194,5)
    for x in (-11.54,-9.98):
        upright('Tie staple',x,-18.52,1.322,1.445,.066,.123,9)
        for i in range(10):
            def point(j):
                t=math.pi*j/5
                return (x+.096*math.cos(t),-18.58,1.245+.096*math.sin(t))
            stick('Tie ring',point(i),point(i+1),.022,.023,9)
def platforms():
    for x,y,w,l,h in [(-7.66,10.212,3.44,1.904,.301),(6.13,-28.235,2.84,1.56,.285)]:
        for t in (-.42,0,.42):
            stick('Sleepers',(x+w*t,y-l/2,.134+(h-.231)/2),(x+w*t,y+l/2,.134+(h-.231)/2),.144,h-.187,7)
        n=round(l/.215)
        for i in range(n):
            yy=y-l/2+(i+.5)*l/n
            stick('Deck plank',(x-w/2,yy,h-.043),(x+w/2,yy,h-.043),l/n-.009,.086,wood())
            for t in (-.42,.42): upright('Cut nail',x+w*t,yy,h-.005,h+.003,.027,.027,9)
        for sign in [-1,1]:
            stick('Fascia',(x-w/2,y+sign*l/2,h-.116),(x+w/2,y+sign*l/2,h-.116),.072,.17,6)
        if x<0: stick('Tread',(x-1.23,y-l/2-.174,.18),(x+1.23,y-l/2-.174,.18),.312,.148,5)
def roads():
    # Keep existing cutout edges and vertical relief. All rut depth is painted.
    global finish
    finish=bpy.data.materials.new('Wagon earth')
    finish.use_nodes=True
    nt=finish.node_tree
    bs=nt.nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.95
    g=np.random.default_rng(1889)
    y,x=np.mgrid[0:384,0:1024]
    u=x/1024*2*np.pi
    v=y/383
    wave=.014*np.sin(2*u)+.009*np.sin(5*u+v)+.006*np.cos(9*u)
    noise=g.normal(size=x.shape)
    def mottling(h,w):
        a=g.normal(size=(h,w))
        X=x*w/1024
        Y=y*h/384
        i=X.astype(int);j=Y.astype(int)
        f=X-i;b=Y-j
        return sum(a[(j+dj)%h,(i+di)%w]*(f if di else 1-f)*(b if dj else 1-b)
                   for di in (0,1) for dj in (0,1))
    dust=mottling(16,26)
    small=mottling(70,110)
    val=1+.05*dust+.044*small+.041*noise
    for center in [.262,.738]:
        d=v-center-wave-.008*small
        val-=.186*np.exp(-(d/.037)**2)+.07*np.exp(-(d/.089)**2)
        val+=.06*np.exp(-((abs(d)-.061)/.024)**2)
    val-=.11*np.exp(-((v-.5)/.126)**2)
    edge=np.clip((abs(v-.5)+.026*dust+.014*small-.356)*7,0,1)
    rgb=np.array([196,151,105])+(np.array([138,124,74])-[196,151,105])*edge[:,:,None]
    rgb*=val[:,:,None]
    for _ in range(1250):
        j,i=g.integers(3,381),g.integers(3,1021)
        rgb[j:j+2,i:i+3]*=rng.choice([.7,1.17])
    # Bake crossroad color into the first few feet of the spur.
    spur=rgb.copy()
    for i in range(146):
        mix=(1-i/146)**2
        along=((27.31-np.arange(384)/383*3.692+183.281)/12*1024).astype(int)%1024
        spur[:,i]=rgb[-1,along]*mix+spur[:,i]*(1-mix)
    rgb=np.concatenate([rgb,spur])
    im=bpy.data.images.new('Packed earth and wheel wear',1024,768)
    rgba=np.ones((768,1024,4),dtype='f')
    rgba[:,:,:3]=(rgb.clip(0,255)/255)**1.7
    im.pixels.foreach_set(rgba.ravel())
    im.filepath_raw=str(out/'earth.png')
    im.file_format='PNG'
    im.save()
    im.pack()
    tex=nt.nodes.new('ShaderNodeTexImage')
    tex.image=im
    nt.links.new(tex.outputs[0],bs.inputs['Base Color'])

    for face in ref.data.polygons:
        pts=[ref.matrix_world@ref.data.vertices[i].co for i in face.vertices]
        mesh=bpy.data.meshes.new('Track')
        mesh.from_pydata(pts,[],[list(range(len(pts)))])
        uv=mesh.uv_layers.new()
        for i,(x,y,z) in enumerate(pts):
            if max(q.y for q in pts)>-15: xy=((y+19.911)/12,(27.31-x)/3.692)
            elif y<-25: xy=((x+183.281)/13,(y+34.134)/4.714)
            else: xy=((x+183.281)/12,(y+23.734)/3.823)
            uv.data[i].uv=(xy[0],(.007+.986*xy[1]+int(max(q.y for q in pts)>-15))/2)
        obj=bpy.data.objects.new('Wagon track',mesh)
        bpy.context.collection.objects.link(obj)
        p.assign(obj,finish)
        parts.append(obj)

stats={}
reset()
load(live)
app('before')
for key in views: shot(key,'before')
for name,builder,visit in zip(names,[fence,gates,hitch,roads,platforms],stage):
    reset(name if name=='Road' else None)
    rng=random.Random(1889)
    source=p.asset(name if name in ('Fence','Road') else 'Fence')
    frame=V(source['origin_world'])
    if name=='Road':
        ref=bpy.data.objects[name]
        ref.hide_render=True
        ref.hide_set(True)
        ref.active_material.name='Original ground'
    else:
        ref=bpy.data.objects.new(name,None)
        bpy.context.collection.objects.link(ref)
    ref.location=frame
    ref.rotation_euler=tuple(math.radians(t) for t in source['rotation_world_degrees'])
    ref.scale=source['scale_world']
    finish=p.append_material()
    parts=[]
    builder()
    row=dict(source,id=name,stage=visit)
    if name not in ('Road','Fence'):
        xyz=np.array([v.co for ob in parts for v in ob.data.vertices])
        row.update(bounds_min=xyz.min(0).tolist(),bounds_max=xyz.max(0).tolist(),
                   dimensions_world=np.ptp(xyz,axis=0).tolist(),materials=['Homestead_Timber'])
    finish.name=row['materials'][0]
    center,eye,width=views[name]
    cam=bpy.context.scene.camera
    cam.location=eye
    cam.rotation_euler=(V(center)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=width
    bpy.context.scene.render.filepath='//preview.png'
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_location=center
            space.region_3d.view_distance=width
            space.overlay.show_extras=False
            space.shading.color_type='TEXTURE'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'.blend')))
    candidate=p.prepare_parts(parts,ref,finish)
    path=out/(name+'.glb')
    n=p.export_candidate(candidate,row,path,position_bits=19 if name=='Road' else 16)
    assert n==p.verify_glb(path,row)
    stats[name]={k:row[k] for k in ['id','stage','bounds_min','bounds_max','dimensions_world','origin_world','rotation_world_degrees','scale_world','materials']}
    stats[name].update(triangles=n,bytes=path.stat().st_size,glb=out.name+'/'+path.name,
                       master=out.name+'/'+name+'.blend',preview=out.name+'/'+name+'-after.png')
(out/'metrics.json').write_text(json.dumps(stats,indent=2))
reset()
load(live)
for key in ['Fence','Road']: bpy.data.objects.remove(bpy.data.objects[key],do_unlink=True)
for key in names: load(out/(key+'.glb'))
app('after')
for key in views: shot(key,'after')
print('YARD VERIFIED')

