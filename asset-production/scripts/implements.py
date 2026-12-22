import bpy,sys,json,random
import numpy as np
from mathutils import Vector as V
from math import sin,cos,tau,pi
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import production as p
live=p.ROOT.parent/'public/homestead-live.glb'

X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
out=p.ROOT/sys.argv[-1]
assert out.parent==p.ROOT and out.name.startswith('implements-')
out.mkdir()
stages={'Barrels':8,'Crates':11,'Troughs':21}
names=['Horse','Trolley','Shovel4','Pitch_Fork','Water_Shower','Water_Basket','Lamp','Wood','Pant_Shirt_Hang','Well','Bonfire',*stages]
def atlas():
    m=p.append_material()
    tex,=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE']
    file=out/'Supplies.png'
    if file.exists():
        im=bpy.data.images.load(str(file))
    else:
        a=np.empty(1024*1024*4,'f')
        tex.image.pixels.foreach_get(a)
        pix=np.ones((768,512,4),'f')
        pix[:512]=a.reshape(512,2,512,2,4).mean((1,3))
        g=np.random.default_rng(1889)
        v,u=np.mgrid[0:32,0:512]
        for i,color in enumerate([(220,201,162),(77,46,32),(62,81,96),(114,120,115),
                                 (80,112,110),(248,178,69),(164,116,74),(44,36,30)]):
            t=.97+.026*np.sin(u*.8)+.025*np.cos(v*2)+g.normal(0,.034,u.shape)
            t-=.135*np.exp(-v/4)+.085*np.exp(-(31-v)/3)
            if i==0:t+=.045*np.sin(u*.072+.25*np.sin(v*.2))
            if i==5:t+=.18*np.exp(-((v-11)/7)**2)
            pix[512+i*32:544+i*32,:,:3]=np.clip(t[:,:,None]*color/255,0,1)
        # Reserve two unused paint strips for orange flame and limestone.
        pix[64:96,:,:3]=np.clip(np.array([1,.29,.046])+np.exp(-u[:,:,None]/205)*[0,.55,.16],0,1)
        pix[96:128,:,:3]=pix[320:352,:,:3]*[1.23,1.18,1.08]
        im=bpy.data.images.new('Supply atlas',512,768,alpha=False)
        im.pixels.foreach_set(pix.ravel())
        im.filepath_raw=str(file)
        im.file_format='PNG'
        im.save()
    im.pack()
    tex.image=im
    return m

def mesh(label,pts,faces,band,uv=None):
    data=bpy.data.meshes.new(label)
    data.from_pydata(pts,[],faces)
    coords=[]
    for j,face in enumerate(faces):
        k=band if isinstance(band,int) else band[j]
        for t,i in enumerate(face):
            u,v=uv[i] if uv else [(0,0),(1,0),(1,1),(0,1)][t%4]
            if label=='Limestone block':
                # Limit texture derivatives so distant stones never sample the flame band.
                coords.extend((.34+.042*u,(k+.32+.36*v)/24))
            else:
                coords.extend((.04+.92*u,(k+.085+.83*v)/24))
    data.uv_layers.new().data.foreach_set('uv',np.array(coords,'f'))
    obj=bpy.data.objects.new(label,data)
    bpy.context.collection.objects.link(obj)
    p.assign(obj,mat)
    parts.append(obj)
    return obj

def beam(label,a,b,w,h,k=6):
    obj=p.timber(label,V(a),V(b),w,h,mat,k%16,rng.uniform(.02,.18),rng.uniform(.83,.98))
    for v in obj.data.uv_layers.active.data:v.uv.y=(v.uv.y+k//16)*2/3
    parts.append(obj)
    return obj

def box(label,c,w,d,h,k=6):
    c=V(c)
    if w>d:beam(label,c-X*w/2,c+X*w/2,d,h,k)
    else:beam(label,c-Y*d/2,c+Y*d/2,w,h,k)

def lathe(label,c,axis,profile,k,n=16,cap=False):
    c=V(c)
    z=axis.normalized()
    x=z.orthogonal().normalized()
    y=z.cross(x)
    pts=[];faces=[];uv=[];bands=[]
    for j,(h,r) in enumerate(profile):
        for i in range(n):
            a=tau*i/n
            pts.append(c+z*h+r*(x*cos(a)+y*sin(a)))
            uv.append((j/(len(profile)-1),i/n))
            if j:
                b=(j-1)*n
                u=b+i;v=b+(i+1)%n
                faces.append((u,v,v+n,u+n))
                bands.append(k if isinstance(k,int) else k[i%len(k)])
    if cap:
        for first,sign in [(0,-1),(len(pts)-n,1)]:
            for i in range(1,n-1):
                faces.append((first,first+i,first+i+1)[::sign])
                bands.append(k if isinstance(k,int) else k[0])
    return mesh(label,pts,faces,bands,uv)

def rod(label,a,b,r,k=9,n=7,end=None):
    a,b=V(a),V(b)
    return lathe(label,a,b-a,[(0,r),((b-a).length,end or r)],k,n,True)

def ring(label,c,axis,r,w,d,k=9,n=16):
    lathe(label,c,axis,[(-w/2,r),(w/2,r),(w/2,r-d),(-w/2,r-d),(-w/2,r)],k,n)

def arc(label,pts,width,k=9,n=5):
    for a,b in zip(pts,pts[1:]):rod(label,a,b,width,k,n)

def wheel(c,x,r,width,spokes):
    y=Z.cross(x)
    ring('Shrunk iron tyre',c,x,r,width,.025,9,24)
    ring('Segmented felloe',c,x,r-.023,width*.89,r*.12,5,24)
    for i in range(spokes):
        a=i*tau/spokes
        d=Z*cos(a)+y*sin(a)
        rod('Hickory spoke',c,c+d*(r-.03),r*.06,6,5,r*.038)
    rod('Turned nave',c-x*width*.82,c+x*width*.82,r*.18,5,10)
    for s in [-1,1]:
        rod('Axle nut',c+x*s*width*.8,c+x*s*width,r*.115,9,8)

def wagon(o):
    world=o.matrix_world
    # Retain both animal meshes and eyes as separate editable components.
    for j,x in enumerate([-11.2,-10.29]):
        pts=[];idx={};faces=[];bands=[];uv=[]
        for f in o.data.polygons:
            c=world@f.center
            if c.y>=-14.9 or abs(c.x-x)>.44:continue
            face=[]
            for i in f.vertices:
                if i not in idx:
                    v=world@o.data.vertices[i].co
                    idx[i]=len(pts);pts.append(v)
                    uv.append(((v.y+17.8)/2.8,v.z/2.5))
                face.append(idx[i])
            faces.append(face)
            bands.append(23 if c.z<.29 or c.y>-15.32 or (c.y<-17.4 and c.z>2 and c.z<2.09) else [17,22][j])
        mesh('Draft team '+str(j+1),pts,faces,bands,uv)
        for s in (-1,1):
            a=V((x+s*.308,-16.78,1.27))
            arc('Breast collar',[a+Y*.23-Z*.36,a,a+Z*.38,a+Z*.61-X*s*.26],.054,17)
            arc('Trace leather',[a,V((x+s*.32,-15.55,1.09)),V((x+s*.32,-14.82,.86))],.023,17)
            rod('Buckle',a-X*.036,a+X*.036,.046,5)
            arc('Bridle',[V((x+s*.115,-17.61,1.78)),V((x+s*.14,-17.39,2.12)),V((x,-17.23,2.22))],.016,17)
            arc('Driving rein',[V((x+s*.115,-17.61,1.78)),V((x+s*.26,-16.13,1.88)),V((-10.75+s*.32,-14.48,2.12))],.011,17,4)
    x=-10.755
    box('Tongue',(x,-15.49,.81),.11,2.46,.12)
    for s in [-1,1]:
        box('Underframe',(x+s*.576,-12.34,.855),.13,4.84,.16,7)
        beam('Hound',V((x+s*.58,-13.38,.82)),V((x,-15.25,.81)),.103,.109,6)
    box('Doubletree',(x,-14.82,.86),1.82,.11,.12)
    for y,r in [(-10.69,.765),(-13.93,.55)]:
        rod('Axle',(x-1.11,y,.11+r),(x+1.11,y,.11+r),.074,9,10)
        box('Bolster',(x,y,.5*(.99+r)),1.84,.19,max(.12,.81-r))
        for s in [-1,1]:wheel(V((x+s*1.092,y,.11+r)),X,r,.156,12)
    for i in range(9):
        box('Floor plank',(x+(i-4)*.202,-12.23,.96),.199,4.94,.11,6+i%2)
    for s in [-1,1]:
        xx=x+s*.845
        for j in range(5):
            box('Box side',(xx,-12.23,1.098+.174*j),.077,4.92,.166,[5,6,11,6,5][j])
            box('End gate',(x,-12.23+s*2.413,1.098+.174*j),1.61,.08,.166,6+j%2)
        for i in range(5):
            y=-14.54+1.154*i
            box('Stake',(xx+s*.063,y,1.46),.073,.107,1.09,6)
            for z in [1.13,1.8]:
                a=V((xx+s*.095,y,z))
                rod('Coach bolt',a,a+X*s*.027,.028)
            if s==1:
                arc('Bent bow',[V((x+.88*cos(t*pi/14),y,1.86+2.1*sin(t*pi/14))) for t in range(15)],.045,5)
        box('Iron sill',(xx,-12.23,.966),.126,4.98,.066,9)
        for i in range(8):
            y=-14.45+i*.625
            arc('Canvas lashing',[V((xx+s*.09,y,1.93)),V((xx+s*.11,y+.17,1.62)),V((xx+s*.09,y+.32,1.93))],.014,8)
    box('Driver seat',(x,-14.27,1.92),1.64,.42,.1,5)
    for i in range(3):box('Seat riser',(x+(i-1)*.62,-14.26,1.46),.08,.38,.85)
    pts=[];uv=[];faces=[]
    for j in range(33):
        y=-14.6+4.74*j/32
        for i in range(25):
            a=pi*i/24
            slack=.09*sin(pi*j/8)**2
            pts.append((x+(.942-.36*slack+.01*sin(j*2))*cos(a),y,1.89+(2.19-slack)*sin(a)))
            uv.append((j/32,i/24))
            t=len(pts)-1
            if j*i:faces.append((t-26,t-1,t,t-25))
    mesh('Wagon duck',pts,faces,16,uv)
    for j in (0,32):
        arc('Seamed canvas',list(map(V,pts[j*25:j*25+25])),.017,8,4)

def barrows():
    for x,y,a in [(13.81,-18.14,.447),(2.65,-13.79,.178)]:
        c=V((x,y,.39))
        d=V((sin(a),cos(a),0));u=V((cos(a),-sin(a),0))
        wheel(c,u,.28,.095,8)
        rod('Wheel pin',c-u*.26,c+u*.26,.042)
        for s in (-1,1):
            beam('Shaft',c+u*s*.17-d*.06,c+u*s*.45+d*1.88+Z*.28,.073,.08)
            beam('Foot',c+d*1.24+u*s*.35-Z*.28,c+d*1.04+u*s*.34+Z*.24,.074,.082)
            for i in range(3):
                h=.218+i*.146
                q=c+u*s*(.315+i*.053)+Z*h
                beam('Flared cheek',q+d*(.28-i*.086),q+d*1.37,.05,.14,5 if i==2 else 6)
                q=c+d*(1.35 if s==1 else .28-i*.086)+Z*h
                beam('End board',q-u*(.318+i*.05),q+u*(.318+i*.05),.055,.14,11)
            for t in [.31,1.28]:
                beam('Strap',c+u*s*.346+d*t+Z*.14,c+u*s*.473+d*t+Z*.574,.03,.05,9)
        for i in range(6):
            q=c+u*(i-2.5)*.112+Z*.137
            beam('Bed',q+d*.24,q+d*1.38,.11,.063)

def tools(fork):
    sites=[((9.35,7.75,.06),(9.65,8.33,2.81)),((11.19,9.28,.11),(10.47,9.1,2.46))] if fork else [
        ((-1.31,-16.31,.54),(-2.19,-15.63,1.66)),((-.57,-25.77,.405),(-.34,-24.58,1.35)),((-1.72,-18.28,.34),(-2.34,-18.2,1.84))]
    for a,b in sites:
        a,b=V(a),V(b)
        d=(b-a).normalized()
        u=d.cross(Z).normalized()
        v=d.cross(u)
        h=.74 if fork else .41
        q=a+h*d
        rod('Ash haft',q,b if fork else b-d*.25,.039,5,9,.034)
        rod('Socket',q-d*.06,q+d*.2,.053,9,9,.042)
        rod('Rivet',q-u*.063+d*.11,q+u*.063+d*.11,.015,19)
        if fork:
            for i in (-1,0,1):
                points=[q,q-d*.12+u*i*.178,a+d*.28+u*i*.208-v*.034,a+u*i*.22+v*.041]
                for j in range(3):rod('Drawn tine',points[j],points[j+1],.028-j*.004,9,6,.005 if j==2 else .024-j*.004)
        else:
            for s in [-1,1]:
                rod('D socket',b-d*.265,b+u*s*.128,.022)
            rod('Cross grip',b-u*.142,b+u*.142,.034,6,9)
            for i in range(-3,3):
                def point(j,t):
                    return a+u*j*.058+d*(t*h+(1-t)*.014*j*j)+v*(.005*j*j+.03*t)
                mesh('Dished blade',[point(i,0),point(i+1,0),point(i+1,1),point(i,1)],[(0,1,2,3)],19)
                rod('Cutting edge',point(i,0),point(i+1,0),.009,9,5)
            rod('Tread',q-u*.19,q+u*.19,.021)

def cooper(c,h,r,bucket=False):
    n=12 if bucket else 16
    def radius(t):return r*(.8+.2*t if bucket else .86+.14*sin(pi*t))
    for i in range(n):
        pts=[]
        for t in [0,.25,.5,.75,1]:
            for j in [.018,.982]:
                a=tau*(i+j)/n
                pts.append(c+V((cos(a)*radius(t),sin(a)*radius(t),t*h)))
        mesh('Oak stave',pts,[(j,j+1,j+3,j+2) for j in range(0,8,2)],rng.choice([5,6,11]),[(j//2/4,j%2) for j in range(10)])
    for t in ([.12,.76,.96] if bucket else [.07,.26,.74,.93]):
        ring('Hoop',c+Z*t*h,Z,radius(t)+.014,h*.063,.024,9,n)
    rod('Head',c,c+Z*.027,radius(0),7,n)
    if bucket:
        ring('Lip',c+h*Z,Z,r,.023,.031,5,n)
        rod('Water',c+Z*.33,c+Z*.34,.243,20,n)
        arc('Bail',[c+Z*(h*.81+.116*sin(i*pi/12))+X*r*cos(i*pi/12)-Y*.224*sin(i*pi/12) for i in range(13)],.012)
        for s in (-1,1):rod('Ear',c+X*r*s+Z*h*.81,c+X*(r+.035)*s+Z*h*.81,.03)
    else:
        rod('Lid',c+Z*(h-.054),c+Z*(h-.021),r*.86,5,n)
        for i in range(-2,3):
            x=i*r*.296
            y=math.sqrt((r*.846)**2-x*x)
            box('Head joint',c+V((x,0,h-.021)),.007,y*2,.004,7)
        rod('Bung',c+Z*(h-.03)+X*r*.4,c+Z*h+X*r*.4,.052,6)
        ring('Chime',c+Z*(h-.012),Z,r*.873,.031,.035,6,n)

def crates():
    for x,y,z,w in [(12.19,8.57,.114,1.14),(13.4,8.71,.114,1.04),(12.19,8.57,.924,.86)]:
        c=V((x,y,z))
        for s in (-1,1):
            for t in (-1,1):
                box('Corner cleat',c+V((s*(w/2-.067),t*.36,.405)),.095,.092,.81,6)
            for j in range(5):
                box('Slat',c+V((0,.413*s,.084+j*.16)),w,.047,.15,6 if j%2 else 5)
                box('End',c+V((s*(w/2-.015),0,.084+j*.16)),.044,.78,.15,11)
            for t in [-1,1]:
                box('Batten',c+V((t*(w/2-.084),s*.46,.405)),.112,.05,.81,6)
                for h in [.11,.68]:
                    q=c+V((t*(w/2-.084),s*.482,h))
                    rod('Nail',q,q+s*Y*.012,.015)
            beam('Diagonal',c+V((-.5*w+.15,s*.46,.064)),c+V((.5*w-.15,s*.46,.74)),.095,.048,5)
        for i in range(5):box('Lid plank',c+V((0,(i-2)*.153,.785)),w-.14,.15,.049,6+i%2)

def troughs():
    for x,y,w in [(-7.42,-17.55,2.14),(15.65,4.12,2.32)]:
        c=V((x,y,.112))
        for s in (-1,1):
            box('Sleeper',c+s*X*w*.34+Z*.085,.19,1.04,.17,7)
            for i in range(3):
                box('Side plank',c+Y*s*.398+Z*(.324+i*.185),w,.079,.18,[11,6,5][i])
                box('Stop end',c+X*s*(w/2-.06)+Z*(.324+i*.185),.091,.72,.18,6)
            for t in (-1,1):
                q=c+V((w*.375*t,.447*s,.495))
                box('Keeper',q,.077,.028,.575,9)
                for dz in [-.199,.2]:rod('Bolt',q+Z*dz,q+Z*dz+s*Y*.035,.023)
        box('Bottom',c+Z*.21,w,.87,.082,7)
        box('Water',c+Z*.67,w-.19,.728,.018,20)
        for j in range(7):box('Reflected sky',c+V((rng.uniform(-.62,.62),rng.uniform(-.29,.29),.68)),rngu(.1,.32),.009,.003,19)

def watering():
    c=V((13.86,-11.93,.11))
    lathe('Tinned body',c,Z,[(0,.287),(.047,.3),(.586,.3),(.634,.259),(.65,.195)],19,20,True)
    for h in [.045,.537,.585]:ring('Rolled bead',c+Z*h,Z,.31,.017,.017,9,20)
    ring('Neck',c+Z*.653,Z,.204,.043,.02,19)
    rod('Opening',c+Z*.65,c+Z*.657,.185,23,16)
    arc('Top grip',[c+X*.29*cos(i*pi/12)+Z*(.582+.354*sin(i*pi/12)) for i in range(13)],.025,9)
    arc('Loop handle',[c+Y*(.283+.19*sin(i*pi/10))+Z*(.35+.22*cos(i*pi/10)) for i in range(11)],.021,19)
    a=c-Y*.242+Z*.137;b=c-Y*.68+Z*.66
    d=(b-a).normalized()
    rod('Spout',a,b,.092,19,12,.035)
    rod('Stay',c-Y*.29+Z*.505,a.lerp(b,.68),.012,9)
    rod('Rose',b,b+.071*d,.043,19,14,.113)
    for i in range(9):
        q=b+.071*d+.078*(X*cos(i*tau/9)+d.cross(X)*sin(i*tau/9))
        rod('Perforation',q,q+.006*d,.009,23,4)

def lamp():
    c=V((-6.59,-5.7,.111))
    for label,profile,band in [('Reservoir',[(0,.166),(.028,.18),(.086,.158),(.127,.09)],9),
        ('Burner',[(.12,.097),(.158,.103)],5),('Amber globe',[(.15,.095),(.22,.129),(.32,.117),(.424,.081)],21),
        ('Vent',[(.41,.145),(.451,.116),(.496,.084),(.513,.113),(.532,.059)],9)]:
        lathe(label,c,Z,profile,band,16,True)
    for s in [-1,1]:
        arc('Side tube',[c+X*.11*s+Z*.078,c+X*.164*s+Z*.165,c+X*.164*s+Z*.383,c+X*.076*s+Z*.477],.02)
        arc('Guard',[c+X*.155*s+Z*.143,c+X*.089*s-Y*.124+Z*.204,c-Y*.146+Z*.27,c-X*.088*s-Y*.109+Z*.344,c-X*.156*s+Z*.41],.008)
    arc('Bail',[c+X*.16*cos(i*pi/10)+Z*(.357+.241*sin(i*pi/10)) for i in range(11)],.009)

def well():
    c=V((6.14,-26.10,.111))
    for i in range(4):
        for j in range(14):
            a=tau*(j+.5*(i%2))/14
            d=V((cos(a),sin(a),0))
            b=Z.cross(d)
            pts=[c+(d*cos(t)+b*sin(t))*radius+Z*(i*.252+height)
                 for height in [0,.248] for radius in [.84,rngu(1.14,1.174)] for t in [-.222,.222]]
            mesh('Limestone block',pts,[(0,1,3,2),(4,6,7,5),(0,2,6,4),(1,5,7,3),(0,4,5,1),(2,3,7,6)],
                 3 if j%3 else 10)
    rod('Water',c+Z*.1,c+Z*.12,.905,20,24)
    for s in [-1,1]:
        box('Standard',c+X*s+.0*Y+Z*1.684,.163,.208,1.52,6)
        for h in [1.12,2.29]:box('Bearing strap',c+X*s+Z*h,.177,.231,.086,9)
    q=c+Z*2.22
    rod('Windlass',q-X*.95,q+X*.95,.121,6,16)
    rod('Spindle',q-X*1.09,q+X*1.15,.052,9)
    for i in range(11):ring('Hemp',q+X*(i-5)*.043,X,.15,.041,.033,8,12)
    rod('Line',q-Y*.14,c-Y*.14+Z*.12,.019,5)
    rod('Crank',q+X*1.14,q+X*1.14-Z*.365,.043)
    rod('Crank grip',q+X*1.12-Z*.365,q+X*1.27-Z*.365,.048,5)

def laundry(o):
    for y in [-14.86,-10.57]:box('Line post',(18.27,y,1.11),.14,.13,2,6)
    def height(y):return 2.04-.17*sin(pi*(y+14.86)/4.29)
    arc('Cord',[V((18.27,y,height(y))) for y in np.linspace(-14.86,-10.57,17)],.011,8)
    for j,(y,w) in enumerate([(-14,1.36),(-12.73,.942),(-11.46,1.195)]):
        pts=[];uv=[];faces=[]
        for i in range(17):
            t=i/16-.5
            yy=y+t*w
            for k in range(6):
                d=k/5
                hem=1.31 if j==1 else (1.12 if abs(t)<.38 else (.74 if j==0 else .42))
                z=height(yy)-d*hem-.022*sin(i)*d
                pts.append((18.27+.056*sin(i*1.93+j)*(.42+.58*d),yy,z))
                uv.append((i/16,d))
                if i*k and not (j==1 and i in [8,9] and k>1 or j!=1 and i in [2,15] and k>2):
                    a=len(pts)-1
                    faces.append((a-7,a-1,a,a-6))
        mesh('Work trousers' if j==1 else 'Linen shirt',pts,faces,18 if j==1 else 16,uv)
        for s in [-1,1]:
            yy=y+s*w*.31
            box('Clothes peg',(18.287,yy,height(yy)),.073,.039,.127,5)

def fire():
    c=V((-3.27,-8.37,.027))
    rod('Ash bed',c,c+Z*.125,.831,23,22)
    for i in range(11):
        a=tau*i/11
        d=V((cos(a),sin(a),0))
        h=rngu(.76,1.15)
        lathe('Fieldstone',c+d*rngu(.883,.97),Z,[(0,.187),(.186*h,.315),(.31*h,.218),(.36*h,.095)],3 if i%2 else 10,7,True)
    for i in range(8):
        d=V((cos(i*2.4),sin(i*2.4),0))
        rod('Charred oak',c+d*.71+Z*.211,c-d*.15+Z*.74,.104,7,8)
        h=rngu(.5,1.21)
        flame=lathe('Flame',c+d*.283+Z*.226,Z,[(0,.167),(.35*h,.206),(.67*h,.098),(h,.01)],21 if i%3==0 else 2,6,True)
        for j,v in enumerate(flame.data.vertices):
            v.co+=d*[0,.065,-.047,.062][j//6]+X*.154*(j//6)**2/9
        flame.data.update()

def build(name):
    global parts,mat,rng,rngu
    rng=random.Random(1889);rngu=rng.uniform
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(live))
    row=p.asset('Wood' if name in stages else name)
    ref=bpy.data.objects[row['id']]
    frame=ref.matrix_world.copy()
    if name in stages:row=dict(row,id=name,materials=['Homestead_Supplies'],stage=stages[name])
    else:assert p.validate(ref,row)==row['triangles']
    prev=bpy.data.materials.get(row['materials'][0])
    if prev:prev.name='Source finish'
    mat=atlas()
    mat.name=row['materials'][0]
    parts=[]
    if name=='Horse':wagon(ref)
    elif name=='Trolley':barrows()
    elif name in ['Pitch_Fork','Shovel4']:tools(name=='Pitch_Fork')
    elif name=='Barrels':
        for x,y,h in [(12.2,15.88,1.32),(13.31,15.75,1.18),(9.41,-3.01,1.08)]:
            cooper(V((x,y,.113)),h,.421*h)
    elif name=='Water_Basket':cooper(V((7.97,-26.85,.11)),.498,.259,True)
    elif name=='Crates':crates()
    elif name=='Troughs':troughs()
    elif name=='Water_Shower':watering()
    elif name=='Lamp':lamp()
    elif name=='Well':well()
    elif name=='Bonfire':fire()
    elif name=='Pant_Shirt_Hang':laundry(ref)
    elif name=='Wood':
        for j in range(5):
            for i in range(2 if j<4 else 1):
                box('Rough sawn plank',(10.01 if j==4 else 9.69+.647*i,-5.12+rngu(-.045,.045),.162+.103*j),rngu(.54,.63),2.52,.102,[5,6,11][(i+j)%3])
    xyz=np.array([v.co for obj in parts for v in obj.data.vertices])
    lo,hi=xyz.min(0),xyz.max(0)
    if name in stages:row=dict(row,bounds_min=lo.tolist(),bounds_max=hi.tolist())
    else:
        scale=np.asarray(row['dimensions_world'])/(hi-lo)
        for obj in parts:
            for v in obj.data.vertices:v.co=(np.array(v.co)-lo)*scale+row['bounds_min']
            obj.data.update()
    keep=set(parts)
    for obj in list(bpy.context.scene.objects):
        if obj not in keep:bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.orphans_purge(do_recursive=True)
    master=out/(name+'.blend')
    path=out/(name+'.glb')
    bpy.context.scene.name=name+' | components'
    bpy.ops.wm.save_as_mainfile(filepath=str(master),compress=True)
    ref=bpy.data.objects.new(name,None)
    bpy.context.collection.objects.link(ref)
    ref.matrix_world=frame
    obj=p.prepare_parts(parts,ref,mat)
    count=p.export_candidate(obj,row,path,position_bits=18)
    assert p.verify_glb(path,row)==count
    bad=sum(tri.area==0 for tri in bpy.data.objects[name].data.loop_triangles)
    print('RESULT',name,count,bad,flush=True)
    return dict(id=name,stage=row['stage'],triangles=count,bytes=path.stat().st_size,parts=len(parts),
                bounds_min=row['bounds_min'],bounds_max=row['bounds_max'],materials=row['materials'],zeroArea=bad)

items=[]
for name in sys.argv[sys.argv.index('--')+1:-1] or names:
    items.append(build(name))
    (out/'metrics.json').write_text(json.dumps(items,indent=2)+'\n')

