"""Blender background build. Supply a fresh livestock-* output directory after --."""
import sys,math,json
from pathlib import Path
from math import sin,cos,pi,tau
import bpy
import numpy as np
from mathutils import Vector as V, Matrix
sys.path.insert(0,str(Path(__file__).parent))
import production as p
out=p.ROOT/sys.argv[-1]
assert out.parent==p.ROOT and out.name.startswith('livestock-')
out.mkdir()
live=p.ROOT.parent/'public/homestead-live.glb'
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
# Bay, sorrel, points, flax, ivory, muzzle, flesh, ochre, comb, eye, brass, slate
colors=[(113,56,32),(166,82,42),(47,32,27),(201,150,86),(231,218,185),
 (84,63,54),(201,132,110),(209,140,52),(159,41,26),(20,16,15),(186,137,72),(62,70,68),
 (225,163,136),(142,71,44),(103,80,60),(193,176,146)]

def finish(horse):
    m=p.append_material()
    tex,=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE']
    path=out/('Team.png' if horse else 'Stock.png')
    if path.exists():
        im=bpy.data.images.load(str(path))
    else:
        h=1024 if horse else 256
        a=np.ones((h,512,4),'f')
        if horse:
            original=bpy.data.images.load(str(p.ROOT/'implements-review/Supplies.png'))
            original.pixels.foreach_get(a[:768].ravel())
        rng=np.random.default_rng(1889)
        v,u=np.mgrid[0:64,0:128]
        for i,color in enumerate(colors):
            fur=.028*np.sin(v*2.4+np.sin(u*.13)*2+u*.26)+rng.normal(0,.026,u.shape)
            tone=.89+.15*v/63+fur+.033*np.sin(u*.123+v*.18)
            rgb=np.clip(tone[:,:,None]*color/255,0,1)
            start=h-256+64*(i//4)
            a[start:start+64,(i%4)*128:(i%4+1)*128,:3]=rgb
        im=bpy.data.images.new(path.stem,512,h,alpha=False)
        im.pixels.foreach_set(a.ravel())
        im.file_format='PNG';im.filepath_raw=str(path);im.save()
    im.pack();tex.image=im
    return m

def pose(label,x,y,angle,size=1):
    global T,prefix
    prefix=label
    T=Matrix.Translation((x,y,.11332))@Matrix.Rotation(angle,4,'Z')@Matrix.Scale(size,4)

def skin(label,pts,faces,k,smooth=True):
    a=np.array(pts)
    lo=a.min(0);span=np.maximum(a.max(0)-lo,.001)
    uv=[]
    for face in faces:
        for i in face:
            x,y,z=(a[i]-lo)/span
            u=(k%4+.14+.72*(.84*x+.16*y))/4
            v=(k//4+.14+.72*z)/4
            uv.extend([u,.75+v*.25 if team else v])
    mesh=bpy.data.meshes.new(label)
    mesh.from_pydata([T@V(v) for v in pts],[],faces)
    mesh.uv_layers.new().data.foreach_set('uv',np.array(uv,'f'))
    for f in mesh.polygons:f.use_smooth=smooth and len(f.vertices)==4
    obj=bpy.data.objects.new(prefix+' | '+label,mesh)
    bpy.context.collection.objects.link(obj)
    p.assign(obj,mat);parts.append(obj)
    return obj

def sweep(label,sections,k,n=8,plane=None,smooth=True):
    # Cross-sections are center, half-width and depth. The transverse guide
    # stays fixed for a whole stroke to avoid twisting narrow joints.
    centers=[V(s[:3]) for s in sections]
    pts=[];faces=[]
    guide=Y if plane is None else plane
    for j,(c,s) in enumerate(zip(centers,sections)):
        axis=(centers[min(j+1,len(centers)-1)]-centers[max(0,j-1)]).normalized()
        if plane==X:axis=X
        if plane==Z:axis=-Z
        ref=Y if plane in (X,Z) else guide
        if abs(axis.dot(ref))>.96:ref=X
        b=axis.cross(ref).normalized();a=b.cross(axis)
        for i in range(n):
            theta=i*tau/n
            pts.append(c+a*cos(theta)*s[3]+b*sin(theta)*s[-1])
            if j:
                u=(j-1)*n+i;v=(j-1)*n+(i+1)%n
                faces.append((u,v,v+n,u+n))
    last=len(pts)-n
    for i in range(1,n-1):
        faces.extend([(0,i+1,i),(last,last+i,last+i+1)])
    return skin(label,pts,faces,k,smooth)

def plum(label,c,r,k,n=8):
    x,y,z=c;w,d,h=r
    return sweep(label,[(x+t*w,y,z,d*f,h*f) for t,f in
        [(-.96,.25),(-.55,.85),(.15,1),(.7,.72),(.98,.19)]],k,n,X)

def line(label,points,r,k,n=5):
    return sweep(label,[(*q,r) for q in points],k,n)

def motion(first,pivot,axis,angle,kind,phase=0):
    for obj in parts[first:]:
        motions[obj]=(T@V(pivot),(T.to_3x3()@axis).normalized(),angle,kind,phase)

def face(x,z,width,s,scale=1):
    plum('Eye surround',(x,width*s,z),(.053*scale,.021*scale,.037*scale),2,7)
    plum('Eye',(x+.006*scale,(width+.014*scale)*s,z),(.032*scale,.015*scale,.027*scale),9,7)
    plum('Catchlight',(x+.018*scale,(width+.029*scale)*s,z+.011*scale),(.007*scale,)*3,4,4)

def legs(cow,coat):
    for s in [-1,1]:
        for back in [False,True]:
            x=-.56 if back else .49
            y=s*(.244 if cow else .197)
            step=s*(.117 if back else -.044)
            q=1 if back else -1
            # Stifle in front of the hock, forearm above a straighter cannon.
            profile=[(0,1.33,.089,.159),(.04*q,1.08,.158,.208),
                     (.1 if back else -.019,.88,.108,.141),(-.088*q if back else -.024,.61,.074,.087),
                     (-.106 if back else -.041,.54,.068,.074),
                     (-.062,.252,.047,.052),(-.047,.184,.06,.068),(.009,.104,.052,.052)]
            sweep('Hindquarter and hock' if back else 'Shoulder and knee',
                [(x+dx+step*max(0,1-z),y,z,w,d) for dx,z,w,d in profile[:5]+[(-.072,.32,.043,.046)]],coat,9,Z)
            a=x+step*.88
            sock=4 if cow or (s==1)==back else 2
            sweep('Stocking',[(x-.072+step*.68,y,.326,.045,.048),(a-.052,y,.21,.056,.063),(a-.04,y,.177,.057,.062),(a+.012,y,.091,.052,.055)],sock,8,Z)
            for side in ([-1,1] if cow else [0]):
                w=.039 if cow else .077
                sweep('Hoof',[(a+.006,y+side*.041,.13,w*.8,.065),
                      (a+.043,y+side*.042,.018,w,.101),(a+.044,y+side*.042,0,w,.099)],2,8,Z,False)

def horse(j):
    coat=j
    pose(['Bay','Sorrel'][j],[-11.2,-10.29][j],-16.38,-pi/2)
    sweep('Barrel and croup',[(x,0,z,w,h) for x,z,w,h in [
        (-.896,1.31,.086,.138),(-.80,1.29,.249,.287),(-.595,1.305,.335,.39),
        (-.394,1.26,.313,.362),(-.21,1.23,.298,.345),(.08,1.22,.346,.387),
        (.31,1.26,.337,.416),(.49,1.29,.312,.407),(.642,1.285,.244,.298),(.73,1.31,.12,.181)]],coat,14,X)
    legs(False,coat)
    sweep('Crest and throat',[(.31,0,1.34,.248,.35),(.53,0,1.565,.21,.326),
        (.68,0,1.785,.165,.255),(.816,0,1.964,.127,.177),(.927,0,2.016,.11,.13)],coat,12)
    sweep('Mane',[(.182,.019,1.652,.068,.059),(.372,.025,1.837,.077,.07),
        (.542,.026,1.996,.066,.07),(.752,.019,2.133,.057,.057),(.898,0,2.143,.04,.038)],2,8)
    sweep('Cheek and nasal bridge',[(.778,0,2.01,.101,.117),(.89,0,1.976,.161,.196),
        (1.011,0,1.92,.148,.182),(1.129,0,1.82,.109,.136),(1.246,0,1.724,.105,.101)],coat,12)
    sweep('Velvet muzzle',[(1.182,0,1.761,.104,.105),(1.279,0,1.7,.123,.105),
        (1.341,0,1.674,.085,.071)],5,10)
    for s in [-1,1]:
        face(1.023,1.982,.134,s)
        plum('Nostril',(1.293,s*.101,1.733),(.039,.016,.024),9,6)
        line('Mouth',[(1.25,s*.099,1.641),(1.328,s*.062,1.627)],.009,2)
        a=len(parts)
        sweep('Ear',[(.892,.082*s,2.087,.049,.065),(.89,.115*s,2.191,.039,.047),
                     (.933,.15*s,2.283,.008,.008)],coat,7)
        motion(a,(.892,.082*s,2.087),X,.31*s,'Ear flick',j+s)
        line('Cheek strap',[(.867,.078*s,2.132),(.934,.169*s,2.012),(1.174,.123*s,1.732)],.017,2)
        line('Noseband',[(1.174,.119*s,1.7),(1.226,.107*s,1.786),(1.271,0,1.832)],.016,2)
        plum('Brass bit',(1.175,.126*s,1.713),(.034,.016,.034),10,6)
        line('Rein',[(1.175,.126*s,1.713),(.512,.278*s,1.73),(-.54,.29*s,1.81),
             (-1.91,.31*s+(.45 if j==0 else -.45),2.001)],.011,2)
        line('Padded collar',[(.338,0,1.833),(.475,.226*s,1.703),(.64,.316*s,1.389),
            (.734,.225*s,1.196),(.735,0,1.153)],.053,2,8)
        line('Hame',[(.455,.217*s,1.776),(.662,.354*s,1.39),(.734,.259*s,1.208)],.022,10)
        line('Trace',[(.65,.35*s,1.36),(-.22,.354*s,1.133),(-.88,.31*s,1.02),(-1.56,.32*s,.752)],.023,2)
        line('Back pad',[(.02,0,1.624),(.02,.257*s,1.523),(.02,.36*s,1.24),(.02,.257*s,1.007),(.02,0,.833)],.036,2)
    if j:
        line('Blaze',[(.944,0,2.135),(1.08,0,2.062),(1.171,0,1.965),(1.257,0,1.823)],.033,4,7)
    a=len(parts)
    sweep('Tail',[(-.785,0,1.506,.085),(-.948,0,1.34,.086),(-.978,.045,1.018,.106),
        (-.991,.07,.67,.092),(-1.053,.087,.417,.021)],2,9)
    motion(a,(-.785,0,1.506),X,.26,'Tail swish',j*2)

def cow(j):
    pose(['Shorthorn type','Yearling'][j],13.34+3.62*j,5.99+1.21*j,-.49-j*1.63,[1.03,.79][j])
    k=[13,1][j]
    sweep('Rib cage',[(x,0,z,w,h) for x,z,w,h in [
        (-.99,1.29,.17,.217),(-.87,1.252,.347,.39),(-.59,1.202,.392,.457),
        (-.24,1.144,.396,.491),(.126,1.143,.417,.498),(.465,1.183,.369,.468),
        (.673,1.19,.279,.371),(.755,1.207,.146,.237)]],k,12,X)
    legs(True,k)
    if not j:plum('Udder',(-.396,0,.734),(.244,.205,.163),6)
    sweep('Neck',[(.43,0,1.318,.314,.309),(.79,0,1.309,.229,.284),(1.05,0,1.43,.189,.233)],k,10)
    sweep('Dewlap',[(.575,0,1.08,.083),(.745,0,.865,.06),(.998,0,1.231,.037)],k)
    start=len(parts)
    sweep('White face',[(.948,0,1.477,.144,.177),(1.062,0,1.413,.225,.277),
         (1.21,0,1.33,.186,.225),(1.355,0,1.166,.132,.14)],4 if not j else k,11)
    plum('Soft nose',(1.356,0,1.151),(.145,.182,.118),6,9)
    for s in [-1,1]:
        face(1.198,1.436,.171,s,1.14)
        plum('Nostril',(1.473,.083*s,1.177),(.017,.038,.027),2,6)
        sweep('Ear',[(1.025,s*.154,1.523,.064),(.977,s*.311,1.56,.078),(.94,s*.426,1.572,.02)],k,7)
        if not j:sweep('Horn',[(1.035,.117*s,1.616,.061),(1.017,.238*s,1.687,.039),
                              (1.085,.335*s,1.784,.012)],15,8)
    motion(start,(.976,0,1.45),Y,.19,'Nod',j*2)
    start=len(parts)
    line('Tail',[(-.847,0,1.54),(-1.011,.028,1.23),(-1.027,.06,.609)],.026,k)
    plum('Switch',(-1.03,.062,.522),(.055,.049,.183),2)
    motion(start,(-.85,0,1.52),X,.42,'Tail swish',j)

def pig(j):
    pose(['Spotted hog','Gilt','Shoat'][j],[-11.52,-13.43,-11.63][j],[5.35,7.64,7.31][j],[-.63,-.23,-1.32][j],[1,.94,.65][j])
    k=[12,2,6][j]
    sweep('Deep flank',[(x,0,z,w,h) for x,z,w,h in [
        (-.828,.595,.126,.166),(-.709,.585,.272,.336),(-.476,.6,.327,.365),
        (-.149,.606,.348,.381),(.212,.586,.333,.366),(.451,.557,.29,.312),(.634,.533,.196,.229)]],k,12,X)
    for s in [-1,1]:
        for x in [-.528,.392]:
            y=.194*s
            q=.06*s
            sweep('Ham' if x<0 else 'Foreleg',[(x,y,.686,.119,.174),(x,y,.412,.124,.158),
                  (x-.044+q,y,.214,.064,.075),(x+q,y,.073,.042,.05)],k,8,Z)
            for side in [-1,1]:
                sweep('Claw',[(x+q,y+.025*side,.09,.03,.043),(x+q+.029,y+.028*side,0,.026,.064)],5,6,Z)
        if j==0:
            plum('Patch',(-.495,.294*s,.709),(.143,.039,.141),2)
            plum('Patch',(-.302,.334*s,.585),(.071,.018,.063),2,6)
    a=len(parts)
    sweep('Jowl',[(.431,0,.56,.203,.239),(.642,0,.489,.238,.268),
          (.806,0,.406,.163,.181),(.966,0,.337,.112,.109)],k,10)
    plum('Snout',(1,0,.338),(.063,.139,.099),6,9)
    for s in [-1,1]:
        face(.773,.502,.166,s,.74)
        plum('Nostril',(1.055,s*.05,.35),(.012,.022,.031),2,6)
        sweep('Folded ear',[(.605,s*.127,.652,.066,.077),(.652,s*.208,.791,.078,.095),
              (.794,s*.272,.682,.018,.021)],k,7)
    motion(a,(.47,0,.59),Y,.265,'Rooting',j)
    a=len(parts)
    line('Curled tail',[(-.766,0,.753)]+[(-.91+.095*cos(i*.47),i*.006,.797+.095*sin(i*.47)) for i in range(17)],.017,k)
    motion(a,(-.766,0,.753),X,.58,'Tail flick',j)

def hen(j):
    pose(['Buff hen','Cream hen'][j],17.85,15.93+2.69*j,-.42 if j==0 else -1.15,1)
    k=[3,4][j]
    plum('Breast',(0,0,.32),(.265,.172,.17),k,10)
    for s in [-1,1]:
        y=s*.068
        line('Shank',[(0,y,.25),(-.035,y,.126),(.012,y,.026)],.014,7)
        for a in [-1,0,1]:
            line('Toe',[(.012,y,.026),(.099-.023*abs(a),y+a*.043,.005)],.008,7,4)
        line('Rear toe',[(.01,y,.025),(-.05,y,.007)],.007,7,4)
        plum('Wing',(-.036,s*.127,.346),(.195,.069,.113),k,8)
        for a in range(3):
            sweep('Flight feather',[(-.087,s*.171,.346+.027*a,.022),(-.241,s*.127,.312+.038*a,.009)],14 if j==0 else 15,5)
        for i in range(4):
            plum('Scalloped covert',(-.12+.056*i,s*.184,.362+.012*sin(i)),(.043,.014,.05),3 if j==0 else 15,5)
    for t in range(-2,3):
        sweep('Tail plume',[(-.152,.018*t,.327,.048),(-.275,.038*t,.489-.026*abs(t),.056),
            (-.391,.044*t,.507-.034*abs(t),.017)],2 if not j else 15,6)
    a=len(parts)
    sweep('Hackles',[(.095,0,.332,.125),(.187,0,.455,.112),(.224,0,.579,.073)],k,9)
    plum('Head',(.241,0,.59),(.094,.084,.096),k)
    sweep('Beak',[(.31,0,.591,.041),(.394,0,.565,.006)],7,6)
    for s in [-1,1]:
        plum('Eye',(.274,.076*s,.607),(.016,.011,.017),9,5)
        plum('Wattle',(.289,.027*s,.524),(.026,.018,.045),8,5)
    for i in range(4):
        plum('Comb',(.181+i*.037,0,.67),(.028,.018,.043+.018*sin(i)),8,5)
    motion(a,(.076,0,.355),Y,1.575,'Peck',j*3)

def build(name):
    global mat,parts,team,motions
    team=name=='Horse'
    parts=[];motions={}
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(live))
    row=p.asset(name if name in ['Horse','Hen'] else 'Hen')
    ref=bpy.data.objects[row['id']]
    frame=ref.matrix_world.copy()
    if name in ['Horse','Hen']:
        row=dict(row,materials=[ref.active_material.name])
    else:
        row=dict(row,id=name,stage=20 if name=='Cattle' else 15,materials=['Livestock'])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mat=finish(team);mat.name=row['materials'][0]
    if team:
        with bpy.data.libraries.load(str(p.ROOT/'implements-review/Horse.blend')) as (src,dst):
            dst.objects=[s for s in src.objects if not s.startswith(('Draft team','Breast collar','Trace leather','Buckle','Bridle','Driving rein'))]
        for o in dst.objects:
            if o.type!='MESH':continue
            bpy.context.collection.objects.link(o)
            p.assign(o,mat)
            for v in o.data.uv_layers.active.data:v.uv.y*=.75
            parts.append(o)
    for j in range(3 if name=='Pigs' else 2):
        {'Horse':horse,'Cattle':cow,'Pigs':pig,'Hen':hen}[name](j)
    xyz=np.array([v.co for o in parts for v in o.data.vertices])
    lo,hi=xyz.min(0),xyz.max(0)
    if name in ['Horse','Hen']:
        fit=np.asarray(row['dimensions_world'])/(hi-lo)
        for obj in parts:
            for v in obj.data.vertices:v.co=(np.array(v.co)-lo)*fit+row['bounds_min']
            obj.data.update()
            if obj in motions:
                pivot,*rest=motions[obj]
                motions[obj]=(V((np.array(pivot)-lo)*fit+row['bounds_min']),*rest)
    else:
        row.update(bounds_min=lo.tolist(),bounds_max=hi.tolist())
    ref=bpy.data.objects.new(name,None)
    bpy.context.collection.objects.link(ref)
    ref.matrix_world=frame
    obj=p.prepare_parts(parts,ref,mat)
    path=out/(name+'.glb')
    count=p.export_candidate(obj,row,path,position_bits=18)
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.objects.remove(ref,do_unlink=True)
    scene=bpy.context.scene
    scene.frame_start=1;scene.frame_end=97;scene.render.fps=24
    for obj,(pivot,axis,angle,label,phase) in motions.items():
        obj.data.transform(Matrix.Translation(-pivot))
        obj.location=pivot
        obj.rotation_mode='AXIS_ANGLE'
        t=16+phase*9
        for f,m in [(1,0),(t-5,0),(t,1),(t+7,0),(t+31,0),(t+36,.7),(t+45,0),(97,0)]:
            obj.rotation_axis_angle=(angle*m,*axis)
            obj.keyframe_insert(data_path='rotation_axis_angle',frame=f,group=label)
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'.blend')),compress=True)
    assert p.verify_glb(path,row)==count
    bad=sum(t.area==0 for t in bpy.data.objects[name].data.loop_triangles)
    print('RESULT',name,count,bad,flush=True)
    return dict(id=name,stage=row['stage'],bounds_min=row['bounds_min'],bounds_max=row['bounds_max'],
                materials=row['materials'],triangles=count,bytes=path.stat().st_size,zeroArea=bad,
                parts=len(parts),keyedParts=len(motions))

items=[]
for key in ['Horse','Hen','Cattle','Pigs']:
    items.append(build(key))
    (out/'metrics.json').write_text(json.dumps(items,indent=2)+'\n')
