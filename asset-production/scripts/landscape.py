"""Blender -b --factory-startup --python-exit-code 1 -P landscape.py -- landscape-next"""
from pathlib import Path
import sys, math, json, random
from math import sin, cos, tau
import bpy, bmesh
import numpy as np
from mathutils import Vector as V


def islands(o):
    bm=bmesh.new()
    bm.from_mesh(o.data)
    bm.transform(o.matrix_world)
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.001)
    left=set(bm.verts)
    boxes=[]
    while left:
        queue=[left.pop()]
        for v in queue:
            for e in v.link_edges:
                u=e.other_vert(v)
                if u in left:
                    queue.append(u)
                    left.remove(u)
        a=np.array([v.co for v in queue])
        boxes.append((a.min(0),a.max(0)))
    bm.free()
    return sorted(boxes,key=lambda v:(-v[1][2]+v[0][2],v[0][0]))

sys.path.insert(0,str(Path(__file__).parent))
import production as p

out=p.ROOT/sys.argv[-1]
assert out.parent==p.ROOT and out.name.startswith('landscape-')
out.mkdir()
live=p.ROOT.parent/'public/homestead-live.glb'
names=['Tree','Tree6','tree','Shrubs','Grass','green','Ground.001','Plant_Sand','Sand_Stone','Cut_Tree']
Z=V((0,0,1))
rng=random.Random(1889)
r=rng.uniform
def direction(a):
    return V((cos(a),sin(a),0))


def noise(n,k,g):
    a=g.standard_normal((k+1,k+1)).astype('f')
    t=np.arange(n,dtype='f')*k/n
    i=t.astype('i')
    f=t-i
    f=(f*f*(3-2*f)).astype('f')
    cols=a[:,i]*(1-f)+a[:,i+1]*f
    return cols[i]*(1-f[:,None])+cols[i+1]*f[:,None]


def tint(a,b,t):
    return np.asarray(a,dtype='f')+(np.asarray(b,dtype='f')-a)*t[...,None]


def pixels(kind):
    g=np.random.default_rng(1889)
    n=1536 if kind=='Prairie' else 512
    y,x=np.mgrid[0:n,0:n].astype('f')/(n-1)
    cloud,patch,dust=[noise(n,k,g) for k in (12,47,154)]
    grit=g.standard_normal(x.shape).astype('f')
    if kind=='Prairie':
        # Concentrate texels on the claim while retaining both road cutouts.
        x=np.interp(x,U,AX).astype('f')
        y=np.interp(y,U,AY).astype('f')
        # Far-field texels cover a larger area. Sample those in world units
        # to avoid long streaks where the UV density changes on just one axis.
        edge=np.clip((np.maximum(abs(x-7),abs(y+2))-33)/11,0,1)
        def field(step):
            a=noise(n,int(280/step),g)
            ix=np.clip(((x+187)*n/280).astype(int),0,n-1)
            iy=np.clip(((y+60)*n/280).astype(int),0,n-1)
            return a[iy,ix]
        cloud=cloud*(1-edge)+edge*.74*field(10)
        patch=patch*(1-edge)+edge*.69*field(3.6)
        dust=dust*(1-edge)+edge*.55*field(1.4)
        grit*=1-.8*edge
        dry=np.clip(.43+.21*cloud+.12*patch+.065*dust,0,1)
        rgb=tint([82,112,51],[170,150,78],dry)
        wear=np.zeros_like(x)
        for ax,ay,bx,by,w in [
                (-9,-21.7,-4,-14,1.4),(4,-21.7,6,-25,1.1),(9,-21.7,5,-15,1),
                (4.6,-14,3.7,-3,1.2),(4,-4,1.6,2,1.1),(1.6,2,5.6,8,1.55),
                (5,6,15,16,1),(4.6,-6,8,-6,.65),(12,-20,23.4,-13,1.1),
                (27,-13,33,-4,.78),(15,-17,18,-13,.7),(-5,-14,-4,-6,1.1)]:
            dx,dy=bx-ax,by-ay
            t=np.clip(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy),0,1)
            d=np.hypot(x-ax-t*dx,y-ay-t*dy)/w
            wear=np.maximum(wear,np.exp(-d*d))
        for line in (-30.2,-34.1,-20.7,-22.8):
            wear=np.maximum(wear,.71*np.exp(-((y-line)/.84)**2))
        for a,b,w in [(5.7,8,4),(6,-26.4,2.2),(24,-11,4),(6,-1,2.5),(-4,-9,2.9),
                      (9,-14,4),(14,16,2.4),(0,-26,2.5)]:
            wear=np.maximum(wear,.89*np.exp(-((x-a)**2+(y-b)**2)/w**2))
        wear=np.clip(wear*(1+.25*patch+.2*dust+.14*grit),0,1)
        rgb=tint(rgb,[158,110,70],wear)
        return rgb*(1+.043*patch+.042*dust+.048*grit)[...,None]
    if kind=='Loam':
        rows=np.where(y<.47,np.where(x<.51,9.1,11.25),np.where(x<.51,12.6,11.25))
        phase=np.where(x<.51,(x-.13)*rows,(x-.625)*rows)
        wave=np.cos(tau*(phase+.056*cloud+.028*patch))
        ridge=.11*wave-.04*np.cos(wave*3)
        return np.array([106,65,40])*(1+ridge+.069*cloud+.084*patch+.094*dust+.08*grit)[...,None]
    if kind=='Hills':
        return tint([91,117,68],[156,150,83],np.clip(.5+.19*cloud+.11*patch,0,1))*(1+.03*dust)[...,None]
    # Tiles 0-5 canopy, 6 bark, 7 end grain, 8-11 grasses, 12-15 stone and earth.
    colors=[[72,99,46],[99,125,52],[127,144,59],[153,158,68],
            [87,110,53],[126,140,77],[107,75,50],[186,137,84],
            [95,119,45],[137,147,59],[176,157,76],[215,182,102],
            [140,103,79],[161,121,86],[113,84,65],[181,143,104]]
    u,v=(x*4)%1,(y*4)%1
    tile=np.minimum((y*4).astype(int),3)*4+np.minimum((x*4).astype(int),3)
    tone=.76+.38*v+.075*patch+.058*dust+.034*grit
    tone+=.11*(dust+.5*grit>1)
    tone[tile<6]+=(.075*np.sign(dust+grit*.38)+.08*noise(n,82,g))[tile<6]
    cracks=np.sin(u*83+2*cloud+1.7*patch)
    tone[tile==6]=(.82+.25*v+.11*patch+.07*dust-.21*(cracks>.78))[tile==6]
    radius=np.hypot(u-.48,v-.55)+.009*patch
    tone[tile==7]=(1+.07*dust+.09*np.sin(115*radius)-.21*(radius>.42))[tile==7]
    tone[tile>=12]=(1+.084*cloud+.08*patch+.064*dust+.055*grit)[tile>=12]
    return np.asarray(colors)[tile]*tone[...,None]


AX=[-183,-38,53,87]
AY=[-59,-46,43,181]
U=[0,.217,.81,1]
def material(kind,row):
    mat=p.append_material()
    mat.name=row['materials'][0]
    tex,=[n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE']
    path=out/(kind+'.png')
    if path.exists():
        im=bpy.data.images.load(str(path))
    else:
        rgb=pixels(kind)
        h,w=rgb.shape[:2]
        im=bpy.data.images.new(kind,w,h,alpha=False)
        rgba=np.ones((h,w,4),dtype='f')
        rgba[:,:,:3]=np.clip(rgb/255,0,1)
        im.pixels.foreach_set(rgba.ravel())
        im.filepath_raw=str(path)
        im.file_format='PNG'
        im.save()
    im.pack()
    tex.image=im
    return mat


def tile(i,u,v):
    return ((i%4+.065+.87*u)/4,(i//4+.065+.87*v)/4)


class Part:
    def __init__(self,name):
        self.name=name
        self.points=[]
        self.faces=[]
        self.uv=[]
        parts.append(self)

    def add(self,points,faces,uv):
        off=len(self.points)
        self.points.extend(points)
        for face in faces:
            self.faces.append(tuple(off+i for i in face))
            self.uv.extend(uv[i] for i in face)

    def limb(self,path,radii,band=6,sides=6):
        axis=(path[-1]-path[0]).normalized()
        b=axis.orthogonal().normalized()
        c=axis.cross(b)
        pts=[]
        uv=[]
        faces=[]
        for j,(center,size) in enumerate(zip(path,radii)):
            for i in range(sides+1):
                a=tau*i/sides
                pts.append(center+size*(b*cos(a)+c*sin(a)))
                uv.append(tile(band,i/sides,j/(len(path)-1)))
                if j and i:
                    k=len(pts)-1
                    faces.append((k-sides-2,k-sides-1,k,k-1))
        self.add(pts,faces,uv)

    def sprays(self,center,radius,band,angle):
        # Small sprays break the skyline without alpha cards.
        for j in range(6):
            d=direction(angle+j*2.4)
            side=Z.cross(d)
            start=center+d*radius*.51+Z*radius*.08
            middle=start+d*radius*.42
            for sign in (-1,1):
                edge=middle+side*radius*.24*sign+Z*radius*.22
                tip=middle+d*radius*(.21+.11*sin(j))+side*radius*.12*sign+Z*radius*.14
                self.add([start,edge,tip],[(0,1,2)] if sign<0 else [(2,1,0)],
                         [tile(band,.5,0),tile(band,0,.7),tile(band,1,1)])

    def crown(self,center,size,band,detail=1):
        pts,faces=icos[detail]
        a=r(0,tau)
        values=[]
        uv=[]
        for x,y,z in pts:
            dx,dy=x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)
            values.append(center+V((dx*size[0],dy*size[1],z*size[2]))*r(.81,1.18))
            uv.append(tile(band,.5+.46*dx,.5+.46*z))
        self.add(values,faces,uv)


def ico(n):
    bm=bmesh.new()
    bmesh.ops.create_icosphere(bm,subdivisions=n,radius=1)
    bm.verts.index_update()
    result=[tuple(v.co) for v in bm.verts],[tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    return result


icos={i:ico(i) for i in (1,2)}


def trees(name,boxes):
    far=name=='tree'
    for j,(lo,hi) in enumerate(boxes):
        if hi[2]-lo[2]<3.1 or hi[0]-lo[0]>1:
            continue
        x,y,_=(hi+lo)/2
        root=V((x,y,lo[2]))
        a=r(0,tau)
        h=(hi[2]-lo[2])*r(1.45,1.64)
        w=h*(.23 if name=='Tree6' else r(.26,.33))
        wood=Part(f'Oak {j+1} | bole and spreading limbs')
        leaves=Part(f'Oak {j+1} | crown')
        d=direction(a)
        fork=root+Z*h*.345+d*.14
        top=root+Z*h*.77-d*.15
        wood.limb([root,root+Z*.46,fork,top],[.32,.224,.167,.052],sides=6 if far else 9)
        if not far:
            for i in range(5):
                v=direction(a+i*tau/5)
                wood.limb([root+Z*.64+v*.09,root+v*.27+Z*.18,root+v*.47+Z*.002],
                          [.112,.104,.018],sides=4)
        base=rng.choice([0,1,4])
        leaves.crown(top,(w*.86,w*.81,h*.169),rng.choice([1,2,5]),1 if far else 2)
        for i in range(5 if far else 7):
            ang=a+i*2.4
            v=direction(ang)
            start=fork.lerp(top,i*.089)
            tip=root+v*w*r(.55,.86)+Z*h*(r(.49,.59)+.041*i)
            elbow=start.lerp(tip,.58)+v*.17-Z*.18
            wood.limb([start,elbow,tip],[.117,.084,.031],sides=4 if far else 5)
            size=w*r(.49,.71)
            leaves.crown(tip,(size,size*.98,size*.65),base if i<2 else rng.choice([1,2,4,5]),1 if far else 2)
            if not far:
                for k in range(2):
                    u=direction(ang+k*1.75)
                    pt=tip+u*size*.74+Z*size*r(-.23,.41)
                    radius=size*r(.44,.68)
                    leaves.crown(pt,(radius,radius*.96,radius*.49),rng.choice([base,1,2,3]),1)
                    leaves.sprays(pt,radius,2 if k else 1,ang)
                wood.limb([elbow,tip+direction(ang+1.4)*size*.49],[.06,.021],sides=4)


def shrubs():
    for j,(x,y,size) in enumerate([(-18,-11,1),(-17.3,-10,.66),(-17.6,1.6,.89),
            (-14,1.4,.65),(12.5,24,.98),(16,25,.85),(32,6,.82),(33.3,7,.56),
            (6,-36,.75),(8.9,-35.9,.61),(-6.7,7,.82),(-7.6,7.5,.55)]):
        b=Part(f'Sumac thicket {j+1}')
        root=V((x,y,.091))
        for i in range(5):
            d=direction(i*2.4+j)
            b.crown(root+size*(d*.32+Z*.28),(.44*size,.35*size,.25*size),rng.choice([0,4,1]))
            tip=root+size*(d*r(.28,.72)+Z*r(.38,.97))
            b.limb([root,root.lerp(tip,.56)+d*.1,tip],[.037,.026,.008],sides=3)
            for k in range(2):
                b.crown(tip+direction(i+k*2.1)*.18*size,(.45*size,.36*size,.28*size),
                        rng.choice([0,1,4,5,2]))


def grass(boxes):
    roots=[]
    for lo,hi in boxes:
        x,y,_=(lo+hi)/2
        if not any(math.hypot(x-a,y-b)<.24 for a,b in roots):
            roots.append((x,y))
    for i,(x,y) in enumerate(roots):
        b=Part(f'Prairie bunch {i+1}')
        for j in range(12):
            p=V((x,y,.108))+direction(r(0,tau))*(r(.18,1.4) if j else 0)
            if j and not (.54<p.x<19.4 and -28.9<p.y<-24.86):
                continue
            h=r(.18,.41) if j else r(.43,.55)
            for k in range(11):
                d=direction(k*2.4+i)
                side=Z.cross(d)*r(.017,.037)
                start=p+d*r(.01,.106)
                bend=start+h*(d*.23+Z*.53)
                tip=start+h*(d*r(.31,.88)+Z*r(.55,1.19))
                band=rng.choice([8,8,9,9,10])
                b.add([start+side,start-side,bend-side*.63,bend+side*.63,tip],
                      [(0,1,2,3),(3,2,4)],[tile(band,u,v) for u,v in
                      [(0,0),(1,0),(1,.6),(0,.6),(.5,1)]])
            if j==0:
                tip=p+Z*h*1.25+direction(i)*.11
                b.limb([p,tip],[.012,.006],10,3)
                b.crown(tip,(.034,.034,.097),11)

def hills(boxes):
    for idx,(lo,hi) in enumerate(boxes):
        long=int(hi[1]-lo[1]>hi[0]-lo[0])
        side=1-long
        b=Part(['Western rise','North rise'][idx])
        pts=[]
        uv=[]
        faces=[]
        for i in range(66):
            t=i/65
            fade=min(1,10*t,10*(1-t))
            peak=(4.9+1.6*sin(t*29+idx)+.85*cos(t*58)+r(-.34,.34))*fade
            for j in range(19):
                q=j/18
                a=(q-.48-.095*sin(t*17)-.057*cos(t*32))*2.2
                h=peak*(1-a*a)-1.25*abs(a)+r(-.27,.27)
                if i in (0,65) or j in (0,18):
                    h=-19
                v=V((0,0,h))
                v[long]=lo[long]+t*(hi[long]-lo[long])
                v[side]=lo[side]+q*(hi[side]-lo[side])
                pts.append(v)
                uv.append((t,q))
                if i and j:
                    k=len(pts)-1
                    face=(k-20,k-1,k,k-19)
                    faces.append(face[::-1] if long else face)
        b.add(pts,faces,uv)


def surface(name,o):
    bm=bmesh.new()
    bm.from_mesh(o.data)
    bm.transform(o.matrix_world)
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00008)
    lo,hi=[np.array(row[key]) for key in ('bounds_min','bounds_max')]
    if name=='Ground.001':
        for axis,knots in enumerate([AX,AY]):
            for knot in knots[1:3]:
                normal=V((0,0,0))
                normal[axis]=1
                bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],
                    plane_co=normal*knot,plane_no=normal,dist=.00002)
    if name in ('Plant_Sand','Sand_Stone'):
        bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1,use_grid_fill=True)
        for v in bm.verts:
            x,y,z=v.co
            if name=='Plant_Sand' and .368<z<.44:
                u=(x-lo[0])/(hi[0]-lo[0])
                count=(12.6 if y>-14.2 else 9.1) if x<9.55 else 11.25
                u-=.13 if x<9.55 else .625
                v.co.z+=.013*cos(tau*u*count)+r(-.005,.005)
            if name=='Sand_Stone' and .14<z<.82:
                v.co.z+=r(-.018,.018)
    bmesh.ops.triangulate(bm,faces=bm.faces[:])
    bm.normal_update()
    bm.verts.index_update()
    seen=set()
    for first in bm.verts:
        if first in seen:
            continue
        queue=[first]
        seen.add(first)
        for v in queue:
            for e in v.link_edges:
                other=e.other_vert(v)
                if other not in seen:
                    queue.append(other)
                    seen.add(other)
        faces=sorted({f for v in queue for f in v.link_faces},key=lambda f:f.index)
        if not faces:
            continue
        b=Part(f'{name} | section {len(parts)+1:02}')
        xyz=np.array([v.co for v in queue])
        center=(xyz.min(0)+xyz.max(0))/2
        size=np.maximum(xyz.max(0)-xyz.min(0),.0001)
        length=2
        if name=='Cut_Tree' and size.max()>1.6:
            length=int(size.argmax())
        q=[i for i in range(3) if i!=length]
        for face in faces:
            points=[v.co.copy() for v in face.verts]
            uv=[]
            axis=int(np.abs(face.normal).argmax())
            band=rng.choice([12,12,12,12,13])
            for pt in points:
                x,y,z=pt
                a=(np.array(pt)-center)/size+.5
                if name=='Ground.001':
                    uv.append((float(np.interp(x,AX,U)),float(np.interp(y,AY,U))))
                elif name=='Plant_Sand':
                    uv.append(tuple(((np.array(pt)-lo)/(hi-lo))[:2]))
                elif name=='Cut_Tree':
                    if abs(face.normal[length])>.83 and size.max()>.65:
                        uv.append(tile(7,a[q[0]],a[q[1]]))
                    else:
                        uv.append(tile(6,a[q[0] if axis==q[1] else q[1]],a[length]))
                else:
                    uv.append(tile(band,a[(axis+1)%3],a[(axis+2)%3]))
            b.add(points,[tuple(range(len(points)))],uv)
    bm.free()


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def generate(name):
    global row,parts,rng,r
    rng=random.Random(1889+names.index(name))
    r=rng.uniform
    parts=[]
    new=name=='Shrubs'
    row=p.asset('Tree' if new else name)
    original=bpy.data.objects[row['id']]
    if not new:
        assert p.validate(original,row)==row['triangles']
    frame=original.matrix_world.copy()
    if name in ('Tree','Tree6','tree'):
        trees(name,islands(original))
    elif new:
        shrubs()
    elif name=='Grass':
        grass(islands(original))
    elif name=='green':
        hills(islands(original))
    else:
        surface(name,original)
    xyz=np.vstack([np.asarray(b.points) for b in parts])
    low,high=xyz.min(0),xyz.max(0)
    if new:
        row=dict(row,id=name,bounds_min=list(low),bounds_max=list(high),materials=['Prairie_Shrubs'])
    # Preserve stem anchors. Fit canopy overhangs only near the four limits.
    lower,upper=np.array(row['bounds_min']),np.array(row['bounds_max'])
    kind={'Ground.001':'Prairie','Plant_Sand':'Loam','green':'Hills'}.get(name,'Woodland')
    reset()
    mat=material(kind,row)
    objects=[]
    for b in parts:
        points=np.asarray(b.points)
        fitted=lower+(points-low)*(upper-lower)/(high-low)
        if name in ('Tree','Tree6','tree'):
            for i in (0,1):
                fitted[:,i]=points[:,i]
                for end,desired,sign in ((low[i],lower[i],1),(high[i],upper[i],-1)):
                    width=max(1.1,sign*(desired-end)+1.06)
                    t=np.clip(1-(points[:,i]-end)*sign/width,0,1)
                    fitted[:,i]+=t*(desired-end)
        mesh=bpy.data.meshes.new(b.name)
        mesh.from_pydata(fitted.tolist(),[],b.faces)
        mesh.uv_layers.new().data.foreach_set('uv',np.array(b.uv,dtype='f').ravel())
        bm=bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00001)
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()
        if name in ('green','Sand_Stone'):
            for face in mesh.polygons:
                face.use_smooth=True
        obj=bpy.data.objects.new(b.name,mesh)
        bpy.context.collection.objects.link(obj)
        p.assign(obj,mat)
        objects.append(obj)
    stem='Distant_oaks' if name=='tree' else name
    master=out/(stem+'.blend')
    path=out/(stem+'.glb')
    bpy.context.scene.name=name+' | editable'
    bpy.ops.wm.save_as_mainfile(filepath=str(master),compress=True)
    ref=bpy.data.objects.new(name,None)
    bpy.context.collection.objects.link(ref)
    ref.matrix_world=frame
    obj=p.prepare_parts(objects,ref,mat)
    bits=20 if name in ('Ground.001','green','tree') else 18
    count=p.export_candidate(obj,row,path,position_bits=bits)
    assert p.verify_glb(path,row)==count
    data=bpy.data.objects[name].data
    zeros=sum(t.area==0 for t in data.loop_triangles)
    print('RESULT',name,count,zeros,flush=True)
    assert not zeros
    return dict(id=name,stage=row['stage'],master=master.name,glb=path.name,triangles=count,
                bytes=path.stat().st_size,texture=kind+'.png',position_bits=bits,
                bounds_min=list(lower),bounds_max=list(upper),materials=row['materials'])


def build():
    records=[]
    selected=sys.argv[sys.argv.index('--')+1:-1] or names
    for name in selected:
        reset()
        bpy.ops.import_scene.gltf(filepath=str(live))
        records.append(generate(name))
        (out/'metrics.json').write_text(json.dumps(records,indent=2,default=float)+'\n')


build()

