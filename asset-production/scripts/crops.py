"""Build review-only garden assets. Blender -b --factory-startup -P crops.py -- crops-v2"""
import sys, json, random, math
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector as V

sys.path.insert(0, str(Path(__file__).resolve().parent))
import production as p

out = p.ROOT / sys.argv[-1]
assert out.parent == p.ROOT and out.name.startswith('crops-')
out.mkdir()
row = p.asset('Plants')
stages = ['seedling', 'growing', 'harvest']
Z = V((0, 0, 1))
rand = random.Random(1889)
r = rand.uniform


def axis(a):
    return V((math.cos(a), math.sin(a), 0))


def finish():
    # Use the approved rough opaque shader with botanical bands instead of wood.
    mat = p.append_material()
    mat.name = row['materials'][0]
    palette = [(85,116,45),(123,151,60),(162,166,68),(215,161,68),
               (235,192,110),(171,128,66),(71,119,76),(123,158,87),
               (182,197,111),(107,140,51),(188,119,118),(213,207,164)]
    v,u = np.mgrid[0:64,0:256]/np.array([63,255])[:,None,None]
    d = abs(v-.5)
    rng = np.random.default_rng(1889)
    bands = []
    for i,color in enumerate(palette):
        grain = .045*np.cos(84*v+2*np.sin(8*u))
        if i in (6,7,8,9):
            grain = .12*np.maximum(0,np.cos(38*u-13*d))**8
        if i in (3,4):
            grain = .16*np.sin(39*u-5*d)
        tone = .66+.42*np.sqrt(u)+grain+.15*np.exp(-450*d*d)-.16*d
        tone += rng.normal(0,.028,u.shape)
        rgb = tone[:,:,None]*color
        if i == 10:
            rgb += (1-u[:,:,None])**2 * [46,92,60]
        bands.append(np.dstack((rgb/255,np.ones_like(v))))
    atlas = np.clip(np.vstack(bands),0,1).astype('f')
    im = bpy.data.images.new('Garden veins and grain',256,len(atlas),alpha=False)
    im.pixels.foreach_set(atlas.ravel())
    im.filepath_raw = str(out/'garden.png')
    im.file_format = 'PNG'
    if not (out/'garden.png').exists():
        im.save()
    im.pack()
    tex, = [n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE']
    tex.image = im
    return mat


class Bed:
    def __init__(self, name):
        self.name = name
        self.xyz, self.faces, self.uv = [], [], []

    def strip(self, rows, band):
        # Rings for stalks, folded open sections for blades. A single tip closes a fan.
        prev = []
        for i,points in enumerate(rows):
            cur = list(range(len(self.xyz),len(self.xyz)+len(points)))
            self.xyz.extend(points)
            for j in range(len(prev)-1):
                f = [prev[j],prev[j+1],cur[min(j+1,len(cur)-1)]]
                if len(cur)>1:
                    f.append(cur[j])
                self.faces.append(f)
                for k in f:
                    section = cur if k in cur else prev
                    t = section.index(k)/(len(section)-1) if len(section)>1 else .5
                    self.uv.append((.04+.92*(i-(k in prev))/(len(rows)-1),
                                    (band+.09+.82*t)/12))
            prev = cur

    def spindle(self, base, delta, radius, band, profile, sides=4):
        a = delta.normalized()
        b = a.orthogonal().normalized()
        c = a.cross(b)
        ring = [b*math.cos(i*math.tau/sides)+c*math.sin(i*math.tau/sides)
                for i in range(sides)]
        self.strip([[base+delta*t+v*radius*w for v in ring+[ring[0]]]
                    if w else [base+delta*t] for t,w in profile],band)

    def blade(self, base, angle, length, width, band, shape, fold=True):
        rows = []
        for t,(x,z,w) in enumerate(shape):
            a = angle+.075*t
            center = base+length*(x*axis(a)+z*Z)
            side = axis(a+math.pi/2)*width*w
            mid = [center-Z*width*w*.25] if fold else []
            rows.append([center+side,*mid,center-side] if w else [center])
        self.strip(rows,band)


def corn(b,root,a,h,s):
    b.spindle(root,Z*h,.019*h,0,[(0,1),(.78,.53),(1,0)],5)
    for k in range([4,7,9][s]):
        t = k/[4,7,9][s]
        b.blade(root+Z*h*(.11+.72*t),a+k*3.03+r(-.36,.36),
                h*(1.18 if s==1 else 1)*r(.31,.4)*(1.08-.42*t),h*(.097 if s==0 else .046),[2,0,1,0,1][k%5] if s==2 else k%2,
                [(0,0,.27),(.29,.43,1),(.64,.51+.22*t,.81),
                 (.9,.22+.54*t,.43),(1,-.12+.81*t,0)])
    if s==2:
        for j in range(2):
            at = root+Z*h*(.4+.14*j)
            ear = (axis(a+3*j)*.113+Z*.21)*h
            b.spindle(at,ear,.039*h,2,[(0,.37),(.34,1),(.73,.77),(1,0)],6)
            b.spindle(at+ear*.66,ear*.52,.031*h,3,[(0,1),(.72,.8),(1,0)],5)
        for j in range(7):
            b.blade(root+Z*h*.91,a+j*2.4,.15*h,.009*h,4,
                    [(0,0,.5),(.19,.4,1),(.43,1 if j%2 else .62,0)],False)


def wheat(b,root,a,h,s):
    for j in range(3):
        ang = a+j*2.09
        stem = (axis(ang)*.13+Z*r(.78,1))*h
        if s:
            b.spindle(root,stem,.011,5 if s==2 else 0,[(0,1),(1,.72)],3)
        for k in range(3):
            b.blade(root+stem*(.24*k if s else 0),ang+2.6*k,
                    h*(.42 if s else 1),.028, (2+k%2 if s==2 else k%2),
                    [(0,0,.35),(.34,.64,1),(.83,.44+.28*k,0)],False)
        if s==2:
            head = stem*.215+axis(ang)*.028
            b.spindle(root+stem*.96,head,.038,3+j%2,
                      [(0,.41),(.36,1),(.8,.78),(1,0)],4)
            for sign in (-1,1):
                b.blade(root+stem*.96+head*.7,ang+sign*1.4,.14,.01,4,
                        [(0,0,1),(.32,1,0)],False)


def vegetables(b,root,a,h,s,cabbage):
    if s:
        b.spindle(root,Z*h*(1 if cabbage else .32),h*(.42 if cabbage else .24),
                  8 if cabbage else 10,[(0,.38),(.43,1),(.83,.82),(.97,.44),(1,0)],8)
    for k in range([4,7,10][s]):
        t = k/[4,7,10][s]
        b.blade(root+Z*h*(.06+.28*t if s else .07),a+2.4*k,
                h*r(.89,1.07),h*(.34 if cabbage else .23 if not s else .17),
                (6+k%2 if t<.6 else 7+k%2) if cabbage else [9,1,0][k%3],
                [(0,0,.13),(.44-.22*t,.14,.66),(.7-.32*t,.32,1),
                 (.76-.45*t,.43+.24*t,.79),(.77-.58*t,.47+.32*t,0)]
                if cabbage and s else
                [(0,0,.1),(.25,.43,.51),(.48,.71,1),(.74,.68+.33*t,0)])


def beds(s):
    result = []
    for name,nx,ny,x,y,dx,dy,heights in [
            ('Corn',4,4,10.47,-10.54,.69,.94,[.41,1.16,1.84]),
            ('Wheat',5,11,6.34,-10.26,.62,.34,[.21,.56,1.04]),
            ('Cabbage',4,3,6.58,-15.17,.86,1.1,[.24,.36,.59]),
            ('Turnips',4,4,10.46,-14.98,.7,.84,[.24,.31,.48])]:
        for i in range(nx):
            b = Bed(f'{name} row {i+1}')
            for j in range(ny):
                rand.seed(1889+10000*ord(name[0])+100*i+j+nx*1000+ny)
                root = V((x+i*dx+r(-.055,.055),y-j*dy+r(-.055,.055),row['bounds_min'][2]))
                a,h = r(0,6.28),heights[s]*r(.83,1.04)
                if name=='Corn':
                    corn(b,root,a,h,s)
                elif name=='Wheat':
                    wheat(b,root,a,h,s)
                else:
                    vegetables(b,root,a,h,s,name=='Cabbage')
            result.append(b)
    return result

def bounds(beds):
    xyz = np.array([v for b in beds for v in b.xyz])
    return xyz.min(0),xyz.max(0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(live))
    ref = bpy.data.objects['Plants']
    assert p.validate(ref,row)==row['triangles']
    frame = ref.matrix_world.copy()
    lower,upper = bounds(beds(2))
    scale = np.array(row['dimensions_world'])/(upper-lower)
    records = []
    for s,stage in enumerate(stages):
        source = beds(s)
        for b in source:
            b.xyz = (np.asarray(b.xyz)-lower)*scale+row['bounds_min']
        for group,names in [('Corn',['Corn']),('Wheat',['Wheat']),
                            ('Vegetables',['Cabbage','Turnips']),('Plants',[])]:
            bpy.ops.wm.read_factory_settings(use_empty=True)
            mat = finish()
            parts = []
            subset = [b for b in source if not names or b.name.split()[0] in names]
            lo,hi = bounds(subset)
            expected = dict(row,id=group,bounds_min=list(lo),bounds_max=list(hi))
            if group=='Plants' and s==2:
                expected = row
            for b in subset:
                mesh = bpy.data.meshes.new(b.name)
                mesh.from_pydata(b.xyz.tolist(),[],b.faces)
                mesh.uv_layers.new().data.foreach_set('uv',np.array(b.uv,dtype='f').ravel())
                obj = bpy.data.objects.new(b.name,mesh)
                bpy.context.collection.objects.link(obj)
                p.assign(obj,mat)
                parts.append(obj)
            stem = group+'-'+stage
            master = out/(stem+'.blend')
            path = out/(stem+'.glb')
            bpy.context.scene.name = stem
            bpy.ops.wm.save_as_mainfile(filepath=str(master),compress=True)
            ref = bpy.data.objects.new(group,None)
            bpy.context.collection.objects.link(ref)
            ref.matrix_world = frame
            obj = p.prepare_parts(parts,ref,mat)
            count = p.export_candidate(obj,expected,path)
            assert p.verify_glb(path,expected)==count
            mesh = bpy.data.objects[group].data
            assert all(tri.area>0 for tri in mesh.loop_triangles)
            records.append(dict(node=group,stage=stage,triangles=count,bytes=path.stat().st_size,
                                bounds_min=list(lo),bounds_max=list(hi),dimensions=list(hi-lo),
                                master=master.relative_to(p.ROOT).as_posix(),
                                glb=path.relative_to(p.ROOT).as_posix()))
    (out/'metrics.json').write_text(json.dumps(records,indent=2)+'\n')


def review():
    bpy.ops.wm.open_mainfile(filepath=str(p.ROOT/'homestead-planning/homestead-review.blend'))
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH':
            bpy.data.objects.remove(o,do_unlink=True)
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.import_scene.gltf(filepath=str(live))
    center = (9.5,-13.94,1)
    for stage in ['before','harvest','growing','seedling']:
        if stage!='before':
            bpy.data.objects.remove(bpy.data.objects['Plants'],do_unlink=True)
            bpy.ops.import_scene.gltf(filepath=str(out/f'Plants-{stage}.glb'))
        p.render(out/f'bed-{stage}.png',(16,-24,10),center,13.6)
        p.render(out/f'opening-{stage}.png',(30,-44,8),(0,0,0))
        if stage in ('before','harvest'):
            p.render(out/f'settled-{stage}.png',(46.01,-58.72,19.54),(0,0,0))
            p.render(out/f'reverse-{stage}.png',(4,-6,13),center,14.4)


live = p.ROOT.parent/'public/homestead-live.glb'
build()
review()

