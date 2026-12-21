"""Build in memory from the planning scene. Run via Blender -b homestead-review.blend -P barn.py."""
from pathlib import Path
import bpy, numpy as np, random, math, json, hashlib
from mathutils import Vector as V
from collections import defaultdict
def aim_at(cam,target):
    cam.rotation_euler=(V(target)-cam.location).to_track_quat('-Z','Y').to_euler()
out=Path(__file__).resolve().parents[1]/'barn-v1'
out.mkdir(exist_ok=True)
s=bpy.context.scene
orig=bpy.data.objects['Farm_House']
matrix=orig.matrix_world.copy()
orig.name='Reference barn'
orig.active_material.name='Reference red'
rng=random.Random(1889)
r=rng.uniform
# Grain runs along U. Each band has a different pigment or shingle course.
def atlas():
    g=np.random.default_rng(1889)
    colors=[[155,55,37],[171,65,43],[147,49,34],[162,58,38],[179,74,47],
            [200,156,105],[150,106,69],[92,61,44],[219,179,124],[57,48,43],[115,107,94],[111,74,49]]
    a=np.ones((1024,1024,4),np.float32)
    y,x=np.mgrid[:64,:1024]
    for i in range(16):
        if i<12:
            u=y+2*np.sin(x/85+i)+1.2*np.sin(x/43+y/13)
            for _ in range(4):
                dx=(x-g.integers(1024))/34
                dy=(y-g.integers(64))/5
                u+=dy*5*np.exp(-.5*(dx**2+dy**2))
            v=1+.046*np.sin(u*2)+.04*np.sin(u*.68)+.06*g.normal(size=x.shape)
            v+=.06*np.sin(x/110+u*.33)
            v[:, :90]*=np.linspace(.68,1,90)
            v*=np.where((y<3)|(y>60),.79,1)
            rgb=v[:,:,None]*colors[i]
            if i<5:
                rgb[(v>1.17)&(np.sin(x/22+y/6)>.25)]=[189,112,73]
        else:
            rgb=np.zeros((64,1024,3))
            for j in range(0,1024,32):
                tone=g.uniform(.83,1.16)
                value=tone*(.78+.22*y[:,:32]/64)+g.normal(0,.038,(64,32))+g.normal(0,.045,(1,32))
                value[:,0:2]*=.56
                value[-3:]*=1.12
                rgb[:,j:j+32]=value[:,:,None]*[115,91,77]
        a[i*64:i*64+64,:,:3]=np.clip(rgb/255,0,1)**1.28
    im=bpy.data.images.new('Oxide paint and cedar',1024,1024)
    im.pixels.foreach_set(a.ravel())
    im.filepath_raw=str(out/'timber.png')
    im.file_format='PNG'
    im.save()
    im.pack()
    mat=bpy.data.materials.new('Farm_House_Material')
    mat.use_nodes=True
    tex=mat.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image=im
    bs=mat.node_tree.nodes.get('Principled BSDF')
    mat.node_tree.links.new(tex.outputs[0],bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value=.83
    return mat
mat=atlas()
groups=defaultdict(list)
X=5.6437678
Z=.112921
F=8.36
B=21.21
Y=(F+B)/2
def beam(a,b,w,d,k,axis=(1,0,0),span=None):
    a,b=V(a),V(b)
    along=(b-a).normalized()
    across=V(axis)
    if abs(along.dot(across))>.99: across=V((0,1,0))
    normal=along.cross(across).normalized()
    across=normal.cross(along)
    pts=[p+across*w*i/2+normal*d*j/2 for p in (a,b) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    start=r(.01,.28) if span is None else span
    end=min(.994,start+max(.12,(b-a).length/7)) if span is None else start+1
    groups[group].append((pts,k,start,end))
def post(x,y,z,h,w,d,k):
    beam((x,y,z),(x,y,h),w,d,k)
def rail(x,t,y,z,w,d,k):
    beam((x,y,z),(t,y,z),d,w,k)
def run(x,y,t,z,w,d,k):
    beam((x,y,z),(x,t,z),w,d,k)
def red(): return rng.choice([0,1,2,3,3,4])
group='Stone footings and plank floor'
rail(-4.7,4.7,Y,Z+.04,.08,12.85,7)
for side in [-1,1]:
    for i in range(18):
        run(side*4.63,F+i*.714,F+(i+1)*.714-.01,.227,.34,.225,10)
    group='East wall' if side==1 else 'West wall'
    run(side*4.61,F,B,2.72,.11,4.95,7)
    for i in range(44):
        y=F+(i+.5)*(B-F)/44
        post(side*r(4.686,4.701),y,r(.30,.36),5.22,.115,r(.275,.289),red())
        if i%2==0: post(side*4.77,y-.146,.34,5.19,.048,.055,rng.choice([0,2]))
    run(side*4.736,F,B,.38,.19,.14,6)
    run(side*4.72,F-.1,B+.1,5.08,.23,.22,5)
    for y in [F,B]: post(side*4.708,y,.245,5.16,.224,.245,8)
    group='Mortised frame'
    for y in np.linspace(F+.15,B-.15,5):
        post(side*4.46,y,.19,5.12,.24,.24,6)
        beam((side*4.45,y,3.66),(side*3.05,y,5),.17,.18,6,(0,1,0))
        if side==1: rail(-4.54,4.54,y,4.99,.24,.22,6)
    group='Stone footings and plank floor'
for y in (F,B):
    group='Front siding' if y==F else 'Rear siding'
    for i in range(32):
        x=(i-15.5)*.29
        h=min(9.93-abs(x)*.51,5.22+(4.8-abs(x))*1.55)
        yy=y+r(-.012,.012)
        bottom=3.83 if y==F and abs(x)<1.74 else .205
        if abs(x)<1.16:
            post(x,yy,bottom,5.72,.282,.15,red())
            bottom=8.26
        post(x,yy,bottom,h,.282,.15,red())
        for p in groups[group][-1][0][4:]:
            p.z=min(9.94-abs(p.x)*1.47/2.73,5.06+(4.88-abs(p.x))*3.41/2.15)-.022
    sign=-1 if y==F else 1
    face=y+sign*.12
    rail(-4.72,4.72,face,5.12,.145,.135,5)
    for side in [-1,1]:
        post(side*1.19,face,5.61,8.31,.15,.15,8)
    for z in (5.69,8.29): rail(-1.32,1.32,face,z,.16,.22,8)
    if y==B:
        for i in range(12): rail(-1.13,1.13,y,5.84+i*.214,.177,.16,6)
    else:
        for side in [-1,1]:
            post(side*1.78,8.21,.19,3.94,.22,.24,8)
        rail(-2,2,8.21,3.83,.25,.26,8)
        rail(-1.69,1.69,8.29,.174,.12,.37,6)
group='Loft shutter'
for i in range(6):
    post(-1.1+(i+.5)*.18,8.374,5.78,8.21,.175,.072,red())
for z in (5.92,8.07):
    rail(-1.1,-.02,8.29,z,.123,.105,6)
    rail(-1.17,-.59,8.212,z,.078,.052,9)
beam((-1.03,8.29,6),(-.09,8.29,8),.11,.108,6,(0,1,0))
group='Hayloft'
rail(-4.5,4.5,Y,5.17,.13,12.43,7)
for sign in (-1,1):
    group='Right door' if sign==1 else 'Left door'
    def pt(t,z,offset=0): return (sign*(1.85+t*.949-offset*.315),8.187-t*.315-offset*.949,z)
    axis=(sign*.949,-.315,0)
    for i in range(8):
        t=(i+.5)*.218
        beam(pt(t,.257),pt(t,3.608),.214,.105,red(),axis)
    for t in (.07,1.674): beam(pt(t,.25,.08),pt(t,3.62,.08),.14,.08,5,axis)
    for z in (.325,1.93,3.54): beam(pt(0,z,.08),pt(1.744,z,.08),.145,.09,5,(0,0,1))
    for z in (.4,2.01): beam(pt(.13,z,.078),pt(1.61,z+1.45,.078),.13,.08,8,(-.315*sign,-.949,0))
    for z in (.49,3.38):
        beam(pt(-.035,z,.14),pt(.84,z,.14),.102,.045,9,(0,0,1))
        beam(pt(0,z-.136,.14),pt(0,z+.136,.14),.085,.085,9,axis)
        for t in (.15,.44,.75): beam(pt(t,z-.028,.173),pt(t,z+.028,.173),.05,.03,10,axis)
    beam(pt(1.59,1.47,.185),pt(1.59,1.78,.185),.043,.046,9,axis)
    for z in (1.49,1.76): beam(pt(1.59,z,.105),pt(1.59,z,.2),.058,.045,9,axis)
for side in (-1,1):
    group='Cedar shingles '+str(side)
    profile=[(4.88,5.06),(2.73,8.47),(0,9.94)]
    for (x,z),(xx,zz),n in zip(profile,profile[1:],[19,15]):
        v=V((side*(xx-x),0,zz-z))
        a=V((side*x,7.98,z))
        for i in range(n):
            p=a+v*((i+.5)/n)
            beam(p,(p.x,21.58621,p.z),v.length/n-.004,.108,rng.randrange(12,16),v,r(0,1))
        for y in [8.013,21.525]:
            p=V((side*x,y,z-.035))
            beam(p,p+v,.15,.183,5,(0,1,0))
        for y in np.linspace(8.5,21,10):
            p=V((side*x,y,z-.153))
            beam(p,p+v,.105,.225,6,(0,1,0))
    run(side*2.73,7.98,21.58621,8.486,.14,.126,6)
    run(side*4.88,7.98,21.58621,5.045,.136424,.16,6)
run(0,7.98,21.58621,9.995,.235,.14548,6)
# Fit the outermost hardware and rake boards to the original world bounds.
points=[p for parts_list in groups.values() for pts,*_ in parts_list for p in pts]
for i,(lo,hi) in enumerate([(-4.948212,4.948212),(7.5182576,21.58621),(Z,10.06774)]):
    mn=min(p[i] for p in points)
    mx=max(p[i] for p in points)
    for p in points: p[i]=lo+(p[i]-mn)*(hi-lo)/(mx-mn)
collection=bpy.data.collections.new('Barn | 1889')
s.collection.children.link(collection)
def build(name,parts):
    vertices=[]; faces=[]; uvs=[]
    inv=matrix.inverted()
    for pts,k,u,t in parts:
        idx=len(vertices)
        vertices.extend(inv@(p+V((X,0,0))) for p in pts)
        for j,face in enumerate([(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]):
            faces.append([idx+i for i in face])
            lo,hi=(k+.025)/16,(k+.975)/16
            uvs.extend([(u,lo),(u,hi),(t,hi),(t,lo)])
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],faces)
    mesh.uv_layers.new().data.foreach_set('uv',np.asarray(uvs,dtype='f').ravel())
    mesh.materials.append(mat)
    o=bpy.data.objects.new(name,mesh)
    collection.objects.link(o)
    o.matrix_world=matrix
    return o
parts=[build(n,p) for n,p in groups.items()]
def render(name):
    s.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
s.cycles.samples=10
s.render.resolution_x=1100
s.render.resolution_y=825
cam=s.camera
cam.data.type='ORTHO'
cam.data.ortho_scale=22
cam.location=(21,-10,16)
aim_at(cam,(X,Y,4.65))
for o in bpy.data.objects:
    if o.type=='MESH': o.hide_render=o!=orig
render('before')
orig.hide_render=True
for o in parts: o.hide_render=False
render('after')

def pair(label):
    for after in (False,True):
        orig.hide_render=after
        for o in parts: o.hide_render=not after
        render(label+('-after' if after else '-before'))
cam.location=(-9,35,12)
aim_at(cam,(X,Y,4.65))
pair('rear')
for o in s.objects:
    if o.type=='MESH': o.hide_render=False
cam.data.type='PERSP'
cam.data.angle=2*math.atan(math.tan(math.radians(25))*4/3)
cam.location=(30,-44,8)
aim_at(cam,(0,0,0))
pair('app')
for o in list(s.objects):
    if o.type=='MESH' and o not in parts: bpy.data.objects.remove(o,do_unlink=True)
cam.data.type='ORTHO'
cam.location=(21,-10,16)
aim_at(cam,(X,Y,4.65))
s.render.filepath='//master-preview.png'
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        view=area.spaces.active
        view.region_3d.view_location=(X,Y,4.65)
        view.region_3d.view_distance=22
        view.overlay.show_extras=False
        view.shading.color_type='TEXTURE'
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=parts[0]
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'barn.blend'))
merged=build('Farm_House',sum(groups.values(),[]))
merged.select_set(True)
bpy.context.view_layer.objects.active=merged
bpy.ops.export_scene.gltf(filepath=str(out/'barn.glb'),use_selection=True,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=86,export_draco_mesh_compression_enable=True,export_draco_position_quantization=16,export_draco_texcoord_quantization=14)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(out/'barn.glb'))
o=bpy.data.objects['Farm_House']
assert o.active_material.name=='Farm_House_Material'
coords=np.array([o.matrix_world@v.co for v in o.data.vertices])
print('BOUNDS',coords.min(0),coords.max(0),len(o.data.polygons),o.matrix_world)
print('BYTES',(out/'barn.glb').stat().st_size)

assert np.allclose(coords.min(0),[.695556,7.518258,.112921],atol=.0005)
assert np.allclose(coords.max(0),[10.59198,21.58621,10.06774],atol=.0005)
assert np.allclose(o.matrix_world,matrix,atol=.00001)
bpy.ops.wm.open_mainfile(filepath=str(out/'barn.blend'))
s=bpy.context.scene
assert all(t.image.packed_file for t in bpy.data.materials['Farm_House_Material'].node_tree.nodes if t.type=='TEX_IMAGE')
for obj in s.objects:
    if obj.type=='MESH': obj.hide_render=True
bpy.ops.import_scene.gltf(filepath=str(out/'barn.glb'))
render('roundtrip')
print('Validated')

