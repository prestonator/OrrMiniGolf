"""Blender background build. Pass a fresh revision folder name after --."""
import sys, json, math, random, hashlib
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector as V
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).parent))
import production as p
root=p.ROOT
out=root/sys.argv[sys.argv.index('--')+1]
assert out.resolve().parent==root
out.mkdir()
manifest=json.loads((root/'ASSET_MANIFEST.json').read_text())
assert hashlib.sha256((root/manifest['source']).read_bytes()).hexdigest()==manifest['sha256']
rng=random.Random(1889)
r=rng.uniform
def wood(): return rng.choice([6,6,11,11,6])
# Each named assembly stays editable. Grain follows the first axis.
def beam(a,b,w,d,k,guide=(1,0,0),repeat=None):
    a,b=V(a),V(b)
    axis=(b-a).normalized()
    u=V(guide)
    if abs(axis.dot(u.normalized()))>.999: u=V((0,1,0))
    v=axis.cross(u).normalized()
    u=v.cross(axis)
    pts=[q+i*w*u/2+j*d*v/2 for q in (a,b) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    start=r(.01,.32) if repeat is None else r(0,1)
    end=min(.995,start+max(.13,(b-a).length/6)) if repeat is None else start+repeat
    groups[label].append((pts,k,start,end))
    return pts

def box(x,y,z,w,l,h,k):
    if h>=max(w,l): return beam((x,y,z-h/2),(x,y,z+h/2),w,l,k)
    if l>w: return beam((x,y-l/2,z),(x,y+l/2,z),w,h,k)
    return beam((x-w/2,y,z),(x+w/2,y,z),l,h,k)

def roof(x,y,z,X,Y,Z,width,n,along_x=False):
    a=V((x,y,z)); b=V((X,Y,Z)); slope=(b-a)/n
    ridge=V((1,0,0) if along_x else (0,1,0))
    for i in range(n):
        q=a+slope*(i+.5)
        beam(q-ridge*width/2,q+ridge*width/2,slope.length+.002,.076,rng.randrange(12,16),slope,width/9)
    for sign in [-1,1]:
        off=ridge*sign*(width/2-.036)-V((0,0,.037))
        beam(a+off,b+off,.085,.15,5,ridge)
    beam(a-ridge*width/2,a+ridge*width/2,.092,.145,6,(0,0,1))

def door(x,y,z,w,h,band=6):
    box(x,y,z+h/2,w,.071,h,7)
    for i in range(7):
        box(x+w*((i+.5)/7-.5),y-.05,z+h/2,w/7-.009,.051,h-.02,band)
    for side in [-1,1]:
        box(x+side*(w/2+.048),y-.05,z+h/2,.105,.15,h+.04,5)
    box(x,y-.05,z+h+.06,w+.29,.18,.13,8)
    for t in [.14,.84]:
        box(x,y-.1,z+h*t,w,.057,.114,5)
        box(x-w*.31,y-.145,z+h*t,w*.4,.04,.06,9)
        box(x-w*.49,y-.15,z+h*t,.048,.055,.135,9)
    beam((x-w*.43,y-.095,z+.17*h),(x+w*.43,y-.095,z+.81*h),.052,.105,5,(0,1,0))
    box(x+w*.37,y-.135,z+h*.48,.055,.085,.19,9)
    box(x+w*.44,y-.155,z+h*.49,.21,.042,.041,9)

def window(x,y,z,side=0,w=1.46,h=1.88):
    def part(t,d,b,W,D,H,k):
        if side: box(x+side*d,y+t,z+b,D,W,H,k)
        else: box(x+t,y-d,z+b,W,D,H,k)
    part(0,.045,0,w,.07,h,9)
    for i in [-1,1]:
        part(i*w/2,.11,0,.118,.12,h+.13,8)
        part(0,.12,i*h/2,w+.27,.16,.118,8)
    part(0,.16,-h/2-.06,w+.34,.23,.07,6)
    part(0,.104,0,.048,.054,h,5)
    for t in [-1,1]: part(0,.105,t*h/6,w,.06,.05,5)

def farmhouse():
    global label
    label='Lap siding'
    # Gable ends face east and west. Porch faces the original approach.
    box(0,-1.47,2.02,8.97,11.15,2.95,7)
    for i in range(18):
        z=.66+i*.218
        for y in (-7.1,4.15):
            if y>0 and z>3.60: continue
            box(0,y,z,9.09,.12,.208,rng.choice([5,5,5,6]))
        for sign in [-1,1]:
            length=11.27 if z<3.60 else 7.89
            box(sign*4.54,-7.11+length/2,z,.117,length,.208,rng.choice([5,5,5,6]))
    for sign in [-1,1]:
        for y in [-7.1,4.15]: box(sign*4.54,y,2.54 if y<0 else 2.08,.21,.23,4 if y<0 else 3.06,8)
        for i in range(12):
            tips=box(sign*4.54,-3.23,4.57+i*.216,.123,7.72-(i+.5)*.642,.22,5)
            for pt in tips:
                pt.z=min(pt.z,7.07-.66*abs(pt.y+3.23))
        for i in range(4):
            tips=box(sign*4.54,2.36-i*.385,3.73+i*.18,.129,3.12-i*.77,.18,5)
            for q in tips:
                q.y=min(q.y,4.43-(q.z-3.56)*3.69)

        window(sign*4.57,-5.65,2.57,sign)
        window(sign*4.57,-.85,2.57,sign)
        window(sign*4.57,2.44,2.5,sign,1.17,1.6)
        for i in range(5): box(sign*4.63,-3.23,5.1+i*.14,.08,1.13,.098,7)
    label='Sash windows and front door'
    for x in (-2.93,2.93): window(x,-7.15,2.49)
    door(0,-7.24,.64,1.54,2.86,11)
    for x in (-2.66,0,2.66):
        box(x,4.23,2.2,1.3,.09,1.7,9)
        for t in (-1,0,1):
            box(x+t*.65,4.31,2.2,.078,.09,1.81,8)
            box(x,4.31,2.2+t*.85,1.48,.09,.088,8)
    label='Porch and steps'
    for i in range(15): box(0,-10.48+i*.228,.565,9.12,.222,.112,wood())
    for x in [-4.43,-1.62,1.62,4.43]:
        box(x,-10.43,2.09,.195,.195,3.01,8)
        box(x,-10.43,.86,.27,.27,.5,6)
        for sign in [-1,1]:
            if abs(x+sign*.68)<4.56:
                beam((x,-10.43,2.82),(x+sign*.65,-10.43,3.5),.13,.15,5,(0,1,0))
    box(0,-10.43,3.54,9.27,.236,.234,6)
    for i in range(3):
        box(0,-11.46+i*.349,.15+i*.174,2.15,.36,.129,5)
    for x in [-.89,.89]: beam((x,-11.56,.055),(x,-10.51,.427),.135,.147,7)
    return (25.43,0,0)

def house_roof():
    global label
    label='Coursed stone and chimney'
    box(0,-3.18,.321,9.15,14.76,.419,7)
    for side in [-1,1]:
        for i in range(19): box(side*4.54,-10.18+i*.778,.322,.167,.765,.407,10)
        for i in range(12): box(-4.18+i*.76,-3.18+side*7.36,.322,.75,.15,.409,10)
    box(4.67,-3.22,3.21,.61,1.01,6.18,7)
    for i in range(25):
        box(4.67,-3.22,.26+i*.301,.81 if i<12 else .659,1.49 if i<12 else 1.07,.295,10)
    box(4.67,-3.22,7.72,.883,1.36,.211,10)
    box(4.67,-3.22,7.84,.55,1,.03,9)
    label='Cedar courses and fascias'
    for side in [-1,1]:
        roof(0,-3.23+side*4.11,4.5,0,-3.23,7.19,9.63,21,True)
        roof(0,-3.23+side*7.66,3.64,0,-3.23+side*3.79,4.69,9.63,17,True)
    for side in [-1,1]:
        for y0,y1,z0,z1 in [(-10.89,-7.02,3.64,4.69),(.56,4.43,4.69,3.64)]:
            beam((side*4.77,y0,z0-.12),(side*4.77,y1,z1-.12),.113,.196,6)
    box(0,-3.23,7.226,9.63,.2,.118,6)
    return (25.43,0,0)

def small(kind):
    global label
    coop=kind=='Hen_House'
    shed=kind=='Storage_Shed'
    w,l,z,h=(2.29,1.96,.77,2.46) if coop else ((4.32,3.48,.215,2.87) if shed else (1.55,1.23,.16,2.88))
    peak=h+(.89 if coop else 1.31 if shed else .31)
    label='Sills and siding'
    box(0,l/2,z,w,l,.1,7)
    if not coop: box(0,l/2,z/2,w-.05,l+.09,z,10)
    for side in [-1,1]:
        for y in (0,l):
            box(side*(w/2-.05),y,h/2,.116,.12,h,5)
        n=round(l/.204)
        for i in range(n):
            y=(i+.5)*l/n
            top=h if coop or shed else peak-.31*y/l
            box(side*w/2,y,(top+z)/2,.071,l/n-.005,top-z,wood())
        box(side*w/2,l/2,z+.1,.115,l,.105,5)
    for y in (0,l):
        box(0,y,z+.05,w,.146,.19,6)
    for y in (0,l):
        n=round(w/.214)
        for i in range(n):
            x=w*((i+.5)/n-.5)
            top=peak-(peak-h)*abs(x)/(w/2+.14) if coop or shed else peak-.31*y/l
            if coop and not y and abs(x)<.41: low=1.83
            else: low=z
            pts=box(x,y,(top+low)/2,w/n-.006,.089,top-low,wood())
            if coop or shed:
                for q in pts:
                    if q.z>low+.01: q.z=peak-(peak-h)*abs(q.x)/(w/2+.14)-.015
        box(0,y,h-.04,w+.1,.125,.11,5)
    label='Weather cap and rafters'
    if coop or shed:
        for side in [-1,1]:
            roof(side*(w/2+.18),l/2,h,0,l/2,peak,l+.37,8 if coop else 13)
        box(0,l/2,peak+.04,.14,l+.37,.088,6)
    else:
        roof(0,l+.12,h-.04,0,-.19,peak+.04,w+.31,8,True)
    label='Doors and vents'
    if coop:
        for side in (-1,1): box(side*.44,-.06,1.29,.086,.106,1.07,8)
        box(0,-.06,1.84,1.02,.108,.099,8)
        for i in range(4): box(0,-.082,2.04+i*.09,.75,.053,.048,7)
        for side in [-1,1]:
            for i in range(3): box(side*1.19,.96,2.03+i*.116,.05,.94,.058,7)
        label='Cleated ramp and poultry run'
        beam((0,-1.66,.061),(0,0,.79),.68,.08,6)
        for i in range(8): box(0,-1.55+.19*i,.17+.083*i,.69,.065,.049,5)
        for side in (-1,1):
            for y in (-2.54,-1.26): box(side*1.15,y,.77,.095,.095,1.54,5)
            for z1 in (.138,1.43):
                box(side*1.15,-1.27,z1,.095,2.54,.111,6)
                if side==1: box(0,-2.54,z1,2.32,.095,.111,6)
            for i in range(14): box(side*1.15,-2.46+i*.179,.79,.021,.021,1.28,9)
            for i in range(6): box(side*1.15,-1.27,.316+i*.193,.019,2.54,.019,9)
        for i in range(13): box(-1.045+i*.174,-2.54,.79,.021,.021,1.28,9)
        for i in range(6): box(0,-2.54,.316+i*.193,2.3,.018,.019,9)
    elif shed:
        for side in (-1,1):
            n=len(groups[label])
            door(side*.635,-.067,.27,1.149,2.31)
            if side==1:
                for pts,*_ in groups[label][n:]:
                    for pt in pts: pt.x=1.27-pt.x
                    pts[:]=pts[4:]+pts[:4]
            window(side*2.195,1.89,1.67,side,1.24,1.13)
        for i in range(5): box(0,-.089,3.1+i*.116,1.18-i*.123,.077,.065,7)
    else:
        door(0,-.035,.2,.994,2.31)
        for i in range(3): box(0,-.089,2.696+i*.096,.79,.066,.051,9)
        for side in (-1,1):
            for i in range(3): box(side*.81,.61,2.57+i*.1,.047,.76,.051,7)

def cellar():
    global label
    label='Coursed cellar cheeks'
    for i in range(5):
        pts=box(-.936+i*.465,0,.5,.464,2.64,1,10)
        for q in pts:
            if q.z>.5: q.z=.69-.369*q.x
    label='Sloping plank leaves and straps'
    for i in range(14):
        y=-1.107+i*.17
        beam((-1.055,y,1.076),(1.13,y,.27),.161,.086,wood(),(0,1,0))
    for y in (-1.21,0,1.21):
        beam((-1.066,y,1.117),(1.14,y,.31),.103,.096,5,(0,1,0))
    for x in (-.826,.79):
        for side in (-1,1):
            box(x,side*.61,.784-x*.369,.115,1.18,.087,5)
            box(x,side*.961,.84-x*.369,.078,.494,.047,9)
    for side in (-1,1):
        for x in (.125,.335): box(x,side*.15,.754-.369*x,.044,.048,.1,9)
        beam((.125,side*.15,.747),(.335,side*.15,.668),.05,.043,9,(0,1,0))


ids=['House','House_Part','Hen_House','Washroom','Out_Door','Storage_Shed']
names=['farmhouse','farmhouse','coop','outhouse','cellar','shed']
rows={o['id']:o for o in manifest['assets']}
rows['Storage_Shed']=dict(rows['Washroom'],id='Storage_Shed',materials=['Storage_Shed_Material'],
    bounds_min=[-10,11,.113],bounds_max=[-5.32,14.85,4.38],stage=None)
views={'farmhouse':((25.43,-3.25,3.52),22),'coop':((15.4,19,1.51),6.6),
       'outhouse':((8.08,-6.09,1.64),4.99),'cellar':((33.08,-2.1,.56),4.35),'shed':((-7.66,12.925,2.15),8.24)}
def view(name,suffix,back=False):
    center,width=views[name]
    eye=V(center)+V((-.85,1.4,.66) if back else (1,-1.45,.73))*width
    p.render(out/(name+'-'+suffix+'.png'),eye,center,width,6)
def scene():
    bpy.ops.wm.open_mainfile(filepath=str(root/manifest['planning']))
    bpy.context.preferences.filepaths.save_version=0
    for obj in bpy.context.scene.objects:
        if obj.type=='MESH': obj.hide_render=True
def assemble(key):
    global groups
    groups=defaultdict(list)
    if key=='House': farmhouse()
    elif key=='House_Part': house_roof()
    elif key=='Out_Door': cellar()
    else: small(key)
    row=rows[key]
    ref=bpy.data.objects.get(key)
    if not ref:
        ref=bpy.data.objects.new(key,None)
        bpy.context.collection.objects.link(ref)
        ref.matrix_world=bpy.data.objects['Washroom'].matrix_world.copy()
    frame=ref.matrix_world.copy()
    xyz=np.array([pt for parts in groups.values() for pts,*_ in parts for pt in pts])
    lo=xyz.min(0)
    scale=(np.array(row['bounds_max'])-row['bounds_min'])/(xyz.max(0)-lo)
    matname=row['materials'][0]
    if matname in bpy.data.materials: bpy.data.materials[matname].name='Original '+matname
    mat=atlas.copy()
    mat.name=matname
    coll=bpy.data.collections.new(key+' | construction')
    bpy.context.scene.collection.children.link(coll)
    parts=[]
    for name,blocks in groups.items():
        verts=[]; faces=[]; uv=[]
        for points,k,u,t in blocks:
            n=len(verts)
            verts.extend(frame.inverted()@V((np.array(pt)-lo)*scale+row['bounds_min']) for pt in points)
            for face in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
                faces.append([n+i for i in face])
                a,b=(k+.025)/16,(k+.975)/16
                uv.extend([(u,a),(u,b),(t,b),(t,a)])
        mesh=bpy.data.meshes.new(name)
        mesh.from_pydata(verts,[],faces)
        mesh.uv_layers.new().data.foreach_set('uv',np.asarray(uv,dtype='f').ravel())
        ob=bpy.data.objects.new(name,mesh)
        coll.objects.link(ob)
        ob.matrix_world=frame
        p.assign(ob,mat)
        parts.append(ob)
    return parts,ref,mat

results={}
for name in views:
    scene()
    keys=[key for key,n in zip(ids,names) if n==name]
    originals=list(bpy.data.collections['Homestead - imported source'].objects)
    for obj in originals: obj.hide_render=obj.name not in keys
    if name!='shed':
        view(name,'before')
    for obj in originals: obj.hide_render=True
    atlas=p.append_material()
    built={key:assemble(key) for key in keys}
    for obj in originals:
        if obj.name not in keys: bpy.data.objects.remove(obj,do_unlink=True)
        else: obj.hide_set(True)
    view(name,'after')
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_location=views[name][0]
            space.region_3d.view_distance=views[name][1]
            space.overlay.show_extras=False
            space.shading.color_type='TEXTURE'
    bpy.context.scene.render.filepath='//preview.png'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'.blend')))
    for key,(parts,ref,mat) in built.items():
        obj=p.prepare_parts(parts,ref,mat)
        path=out/(key+'.glb')
        count=p.export_candidate(obj,rows[key],path)
        results[key]=dict(master=out.name+'/'+name+'.blend',glb=out.name+'/'+path.name,triangles=count,bytes=path.stat().st_size)
    if name=='farmhouse':
        bpy.ops.object.select_all(action='DESELECT')
        for key in keys: bpy.data.objects[key].select_set(True)
        bpy.ops.export_scene.gltf(filepath=str(out/'farmhouse.glb'),use_selection=True,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=86,export_draco_mesh_compression_enable=True,export_draco_position_quantization=16,export_draco_texcoord_quantization=14)
    for key in keys:
        assert p.verify_glb(out/(key+'.glb'),rows[key])==results[key]['triangles']
(out/'metrics.json').write_text(json.dumps(results,indent=2))

scene()
originals=list(bpy.data.collections['Homestead - imported source'].objects)
for o in originals:
    if o.name in ids+['Farm_House']: bpy.data.objects.remove(o,do_unlink=True)
    else: o.hide_render=False
def imported(path):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    obj,=set(bpy.data.objects)-before
    return obj
barn=imported(root/'barn-v1/barn.glb')
new={key:imported(out/(key+'.glb')) for key in ids}
p.render(out/'opening.png',(30,-44,8),(0,0,0),samples=8)
p.render(out/'settled.png',(46.01,-58.72,19.54),(0,0,0),samples=8)
for name in views:
    if name=='cellar' and (out/'cellar-reverse.png').exists(): continue
    for o in bpy.context.scene.objects:
        if o.type=='MESH': o.hide_render=o not in [new[k] for k,n in zip(ids,names) if n==name]
    view(name,'reverse',True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(out/'farmhouse.glb'))
for key in ids[:2]:
    assert p.validate(bpy.data.objects[key],rows[key])==results[key]['triangles']
for name in views:
    bpy.ops.wm.open_mainfile(filepath=str(out/(name+'.blend')))
    for obj in bpy.context.scene.objects:
        if obj.type=='MESH' and not obj.hide_render:
            assert next(n.image for n in obj.active_material.node_tree.nodes if n.type=='TEX_IMAGE').packed_file
print('DONE')

