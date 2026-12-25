import bpy,bmesh,sys,math,random
from mathutils import Vector,noise
from mathutils.bvhtree import BVHTree
import os
# Folder with avatar_dl/avatar.obj (your own avatar download, not kept in this public repo) and out/
S=os.environ["MILO_WORK"].rstrip("/")+"/"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;random.seed(7)
def srgb(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(name,hexc,rough=.7,bump=None,scale=60,strength=.15,var=0,sss=0,sheen=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;b=t.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=srgb(hexc);b.inputs["Roughness"].default_value=rough
    if sss:b.inputs["Subsurface Weight"].default_value=sss;b.inputs["Subsurface Radius"].default_value=(.08,.03,.015)
    if sheen:b.inputs["Sheen Weight"].default_value=sheen
    if bump:
        co=t.nodes.new("ShaderNodeTexCoord");n=t.nodes.new("ShaderNodeTexNoise" if bump=="noise" else "ShaderNodeTexWave");n.inputs["Scale"].default_value=scale
        t.links.new(co.outputs["Object"],n.inputs["Vector"])
        if bump=="diag": n.bands_direction='DIAGONAL'
        if bump=="rib": n.bands_direction='X'
        if bump!="noise": n.inputs["Distortion"].default_value=.3
        bp=t.nodes.new("ShaderNodeBump");bp.inputs["Strength"].default_value=strength;bp.inputs["Distance"].default_value=.02
        t.links.new(n.outputs[0],bp.inputs["Height"]);t.links.new(bp.outputs[0],b.inputs["Normal"])
    if var:
        co=t.nodes.new("ShaderNodeTexCoord");n=t.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=2.2;n.inputs["Detail"].default_value=6
        r=t.nodes.new("ShaderNodeValToRGB");c=srgb(hexc);r.color_ramp.elements[0].color=tuple(x*(1-var) for x in c[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in c[:3])+(1,)
        r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
        t.links.new(co.outputs["Object"],n.inputs["Vector"]);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs["Base Color"])
    return m
SKIN=mat("skin","EDB48C",.5,sss=.12);TEAL=mat("hoodie","17959A",.85,"noise",90,.25,.12,sheen=.25);RIB=mat("rib","10797E",.9,"rib",16,.6)
APR=mat("apron","7A4A28",.8,"diag",45,.25,.12);STRAP=mat("strap","5B351B",.75);JEAN=mat("jeans","2C3E60",.85,"diag",50,.3,.3);HEM=mat("hem","223150",.85)
RED=mat("shoe","C8201F",.45,"noise",60,.08);WHT=mat("white","EFEDE6",.6);STI=mat("stitch","D9A766",.8);DARK=mat("dark","2A1610",.5)
EYEW=mat("eyew","FBFAF7",.75);IRIS=mat("iris","6B3E1E",.7);IRL=mat("irisl","A56A35",.7);PUP=mat("pup","120A07",.7);MOU=mat("mouth","7A3A2E",.5);CHEEK=mat("blush","EBA584",.6)
HL=bpy.data.materials.new("hl");HL.use_nodes=True;HL.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,1,1,1);HL.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=1
def obj(name,verts,faces,m,smooth=True,mods=()):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in verts],[],faces);me.update()
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for ty,kw in mods:
        q=o.modifiers.new(ty,ty)
        for k,v in kw.items():setattr(q,k,v)
    return o
def tube(name,pts,r,m,cyc=False,flat=None):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;cu.use_fill_caps=True
    sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    sp.use_endpoint_u=True;sp.use_cyclic_u=cyc;sp.order_u=min(4,len(pts));sp.resolution_u=8
    o=bpy.data.objects.new(name,cu);sc.collection.objects.link(o);cu.materials.append(m);return o
# ---- Roblox body
bpy.ops.wm.obj_import(filepath=S+"avatar_dl/avatar.obj",use_split_groups=True,use_split_objects=True)
P={}
for o in list(sc.objects):
    if o.name.startswith("Handle"):bpy.data.objects.remove(o);continue
    mw=o.matrix_world.copy()
    for v in o.data.vertices:
        c=mw@v.co;v.co=(-c.x,-c.y,c.z-100)
    o.matrix_world.identity();o.data.materials.clear();P[int(o.name[6:])]=o
for k in(8,9): # straighten the waist
    vs=P[k].data.vertices
    for v in vs:
        z=v.co.z;t=max(0,1-abs(z-2.85)/1.15)
        v.co.x*=1+.13*(t*t*(3-2*t))*(1 if k==9 else .0)
for k,m in{2:SKIN,5:SKIN,3:TEAL,4:TEAL,6:TEAL,7:TEAL,8:TEAL,9:TEAL,10:JEAN,13:JEAN,11:JEAN,14:JEAN,12:RED,15:RED}.items():P[k].data.materials.append(m)
# head = clean rounded Roblox head
bm=bmesh.new()
for v in P[1].data.vertices:bm.verts.new(v.co)
r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({g for g in r["geom_interior"]+r["geom_unused"] if isinstance(g,bmesh.types.BMVert)}),context='VERTS')
me=bpy.data.meshes.new("head");bm.to_mesh(me);bm.free();head=bpy.data.objects.new("Head",me);sc.collection.objects.link(head);bpy.data.objects.remove(P[1])
q=head.modifiers.new("r","REMESH");q.mode='VOXEL';q.voxel_size=.03;q.use_smooth_shade=True
q=head.modifiers.new("s","SMOOTH");q.factor=.5;q.iterations=14
dg=bpy.context.evaluated_depsgraph_get();me2=bpy.data.meshes.new_from_object(head.evaluated_get(dg));head.modifiers.clear();head.data=me2;me2.materials.clear();me2.materials.append(SKIN)
for p in me2.polygons:p.use_smooth=True
bv=BVHTree.FromPolygons([v.co for v in me2.vertices],[list(p.vertices) for p in me2.polygons])
def front(x,z,off):
    h=bv.ray_cast(Vector((x,-3,z)),Vector((0,1,0)));y=h[0].y if h[0] else -.45
    return Vector((x,y-off,z))
def shape(name,outline,m,off,rings=8):
    cx=sum(p[0] for p in outline)/len(outline);cz=sum(p[1] for p in outline)/len(outline);n=len(outline)
    V=[front(cx,cz,off)];F=[]
    for i in range(1,rings+1):
        for x,z in outline:
            k=i/rings;V.append(front(cx+(x-cx)*k,cz+(z-cz)*k,off*(1 if i<rings else .6)))
    for j in range(n):F.append((0,1+j,1+(j+1)%n))
    for i in range(rings-1):
        for j in range(n):a=1+i*n;F.append((a+j,a+n+j,a+n+(j+1)%n,a+(j+1)%n))
    return obj(name,V,F,m)
def ell(cx,cz,w,h,n=40,p=2.3,top=1.0):
    r=[]
    for i in range(n):
        a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);zz=math.copysign(abs(s)**(2/p),s)*h
        r.append((cx+math.copysign(abs(c)**(2/p),c)*w,cz+(zz*top if s>0 else zz)))
    return r
def stroke(name,pts,w,m,off): # tapered brush line on the face
    n=28;L=[];R=[]
    def at(t):
        f=t*(len(pts)-1);i=min(int(f),len(pts)-2);u=f-i
        g=lambda i:Vector(pts[max(0,min(len(pts)-1,i))]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        return .5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
    for i in range(n+1):
        t=i/n;p=at(t);d=(at(min(1,t+.01))-at(max(0,t-.01))).normalized();nn=Vector((-d.y,d.x));k=w*(math.sin(math.pi*min(1,max(0,.08+.84*t)))**.6)
        L.append(p+nn*k);R.append(p-nn*k)
    V=[];F=[]
    for a,b in zip(L,R):
        for k in range(5):q=a.lerp(b,k/4);V.append(front(q.x,q.y,off*(1 if 0<k<4 else .4)))
    for i in range(n):
        for k in range(4):F.append((i*5+k,i*5+k+1,i*5+k+6,i*5+k+5))
    return obj(name,V,F,m)
EZ=4.55
for s in(-1,1):
    cx=.225*s
    shape("eye",ell(cx,EZ,.125,.125,top=.92),EYEW,.006)
    ix=cx-.012*s
    shape("iris",ell(ix,EZ-.008,.083,.103,p=2),IRIS,.010);shape("irisl",ell(ix,EZ-.055,.056,.042,p=2),IRL,.013);shape("pupil",ell(ix,EZ,.045,.06,p=2),PUP,.016)
    shape("hl1",ell(ix-.032,EZ+.045,.025,.028,p=2),HL,.020);shape("hl2",ell(ix+.03,EZ-.05,.012,.013,p=2),HL,.020)
    stroke("lid",[(cx-.135*s,EZ+.045),(cx-.085*s,EZ+.108),(cx+.02*s,EZ+.13),(cx+.105*s,EZ+.098),(cx+.155*s,EZ+.035)],.020,DARK,.024)
    stroke("lash",[(cx-.05*s,EZ-.128),(cx+.05*s,EZ-.128),(cx+.11*s,EZ-.085)],.006,DARK,.012)
    stroke("brow",[(cx-.12*s,EZ+.255),(cx,EZ+.245),(cx+.13*s,EZ+.19)],.024,DARK,.02) # raised inner ends: hopeful / a bit sad
    shape("cheek",ell(cx+.09*s,EZ-.2,.075,.035,p=2),CHEEK,.003)
stroke("mouth",[(-.10,4.245),(-.045,4.222),(.02,4.218),(.075,4.232),(.115,4.262)],.011,MOU,.010)
stroke("lip",[(-.03,4.18),(.0,4.176),(.03,4.18)],.005,CHEEK,.006)
# ears hidden by hair. ---- hoodie details
def ring(name,cx,cy,z0,z1,hx,hy,m,n=48,p=6,th=.03):
    V=[];F=[]
    prof=[(z0,0),(z0+.02,th),(z1-.02,th),(z1,0)]
    for z,e in prof:
        for i in range(n):
            a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);V.append((cx+math.copysign(abs(c)**(2/p),c)*(hx+e),cy+math.copysign(abs(s)**(2/p),s)*(hy+e),z))
    for k in range(3):
        for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    return obj(name,V,F,m)
def bb(o):
    v=[x.co for x in o.data.vertices];return[min(c[i] for c in v) for i in range(3)],[max(c[i] for c in v) for i in range(3)]
for k in(3,6):
    a,b=bb(P[k]);lo=[v.co for v in P[k].data.vertices if v.co.z<a[2]+.25];x0,x1=min(v.x for v in lo),max(v.x for v in lo);y0,y1=min(v.y for v in lo),max(v.y for v in lo)
    ring("cuff",(x0+x1)/2,(y0+y1)/2,a[2]-.03,a[2]+.17,(x1-x0)/2,(y1-y0)/2,RIB,p=9)
a,b=bb(P[8]);ring("waist",(a[0]+b[0])/2,(a[1]+b[1])/2,2.07,2.27,(b[0]-a[0])/2,(b[1]-a[1])/2,RIB,p=9)
for k in(11,14):
    a,b=bb(P[k]);ring("hem",(a[0]+b[0])/2,(a[1]+b[1])/2,.36,.50,(b[0]-a[0])/2-.03,(b[1]-a[1])/2-.0,HEM,p=9,th=.02)
# hood: folded collar, fat at the back
n=56;mm=14;V=[];F=[]
for i in range(n):
    a=2*math.pi*i/n;bk=(1+math.sin(a))/2 # 1 at back
    R=.50+.10*bk;cx,cy=math.cos(a)*R*1.12,math.sin(a)*R*.92+.02;rad=.085+.12*bk**1.5;zc=4.08-.02*bk-.05*(1-bk)
    for j in range(mm):
        q=2*math.pi*j/mm;rr=rad*(1+.07*math.sin(5*a+j*.4))
        V.append((cx+math.cos(a)*math.cos(q)*rr*1.1,cy+math.sin(a)*math.cos(q)*rr*1.1,zc+math.sin(q)*rr*(.85+.25*bk)))
for i in range(n):
    for j in range(mm):F.append((i*mm+j,((i+1)%n)*mm+j,((i+1)%n)*mm+(j+1)%mm,i*mm+(j+1)%mm))
obj("hood",V,F,TEAL,mods=[("SUBSURF",{"levels":1,"render_levels":2})])
V=[];F=[];N=14 # hood bag hanging on the back
for i in range(N+1):
    for j in range(N+1):
        u=i/N*2-1;v=j/N;w=.56*(1-.55*v**2.2);V.append((u*w,.60+.20*(1-u*u)**.5*math.sin(math.pi*min(1,v*.8+.18))+.0,4.10-.88*v))
for i in range(N):
    for j in range(N):F.append((i*(N+1)+j,(i+1)*(N+1)+j,(i+1)*(N+1)+j+1,i*(N+1)+j+1))
obj("hoodbag",V,F,TEAL,mods=[("SOLIDIFY",{"thickness":.05}),("SUBSURF",{"levels":1,"render_levels":2})])
# ---- apron
tb=[BVHTree.FromPolygons([v.co for v in P[k].data.vertices],[list(p.vertices) for p in P[k].data.polygons]) for k in(8,9,10,11,13,14)]
def tf(x,z):
    ys=[h[0].y for t in tb for h in[t.ray_cast(Vector((x,-3,z)),Vector((0,1,0)))] if h[0]]
    return min(ys) if ys else -.5
def hw(z):
    if z>2.75:return .50+.02*(3.55-z)
    if z>2.4:k=(2.75-z)/.35;k=k*k*(3-2*k);return .516+(.86-.516)*k
    return .86+.02*(2.4-z)
V=[];F=[];NX,NZ=36,64;z1,z0=3.55,.98
for j in range(NZ+1):
    z=z1+(z0-z1)*j/NZ
    for i in range(NX+1):
        u=i/NX*2-1;x=u*hw(z);y=min(tf(max(-.78,min(.78,x)),z),-.56 if z<2.75 else 9)-.045
        if z<2.4:y-=.035*math.sin(u*7+1)*min(1,(2.4-z)/1.0)+.05*min(1,(2.4-z)/1.2);
        if abs(u)>.93:y+=.02
        V.append((x,y,z))
for j in range(NZ):
    for i in range(NX):a=j*(NX+1)+i;F.append((a,a+1,a+NX+2,a+NX+1))
ap=obj("apron",V,F,APR,mods=[("SMOOTH",{"factor":.5,"iterations":6}),("SOLIDIFY",{"thickness":.03,"offset":1}),("SUBSURF",{"levels":1,"render_levels":1})])
yb=-.72
V=[];F=[] # pocket
for j in range(13):
    for i in range(21):
        u=i/20*2-1;v=j/12;x=u*.40;z=2.10-.55*v;V.append((x*(1-.04*v),0,z))
def apy(x,z):
    j=(z1-z)/(z1-z0)*NZ;i=(x/hw(z)+1)/2*NX;return ap.data.vertices[int(round(j))*(NX+1)+int(round(i))].co.y
V=[(x,apy(x,z)-.055,z) for x,_,z in V]
for j in range(12):
    for i in range(20):a=j*21+i;F.append((a,a+1,a+22,a+21))
obj("pocket",V,F,APR,mods=[("SMOOTH",{"factor":.5,"iterations":8}),("SOLIDIFY",{"thickness":.03,"offset":1})])
def stitches(pts,step=.062,off=.09):
    acc=0
    for(a,b)in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b);L=(b-a).length;k=int(L/step)
        for i in range(k):
            p=a.lerp(b,(i+.2)/k);q=a.lerp(b,(i+.75)/k);tube("st",[(p.x,apy(p.x,p.y)-off,p.y),(q.x,apy(q.x,q.y)-off,q.y)],.006,STI)
stitches([(-.36,2.05),(-.35,1.6),(.35,1.6),(.36,2.05),(-.36,2.05)],off=.092)
stitches([(-.45,3.48),(.45,3.48)],off=.045)
for s in(-1,1): # neck straps over the shoulders + buttons
    pts=[(.43*s,-.64,3.42),(.44*s,-.65,3.75),(.44*s,-.60,4.03),(.45*s,-.40,4.13),(.46*s,.0,4.14),(.45*s,.42,4.12),(.42*s,.62,3.9),(.34*s,.66,3.2),(.2*s,.68,2.45)]
    V=[];F=[]
    for i,p in enumerate(pts):
        for d in(-.065,.065):V.append((p[0]+d,p[1],p[2]))
    for i in range(len(pts)-1):F.append((2*i,2*i+1,2*i+3,2*i+2))
    obj("strap",V,F,STRAP,mods=[("SUBSURF",{"levels":3,"render_levels":3,"subdivision_type":"CATMULL_CLARK"}),("SOLIDIFY",{"thickness":.035,"offset":0})])
    bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=.03,vertices=32,location=(.43*s,-.685,3.42),rotation=(math.pi/2,0,0));bo=bpy.context.object;bo.data.materials.append(STI)
ring("belt",0,0,2.36,2.48,.90,.60,STRAP,p=9,th=.03)
for s in(-1,1): # bow at the back
    tube("bow",[(0,.68,2.42),(.16*s,.76,2.56),(.32*s,.74,2.5),(.27*s,.72,2.33),(0,.68,2.42)],.028,STRAP);tube("tail",[(0,.68,2.42),(.10*s,.74,2.2),(.15*s,.70,1.9)],.026,STRAP)
for s in(-1,1): # hoodie strings
    tube("string",[(.17*s,-.56,4.02),(.19*s,-.66,3.9),(.18*s,-.69,3.72),(.19*s,-.68,3.60)],.017,WHT)
# soles, toe stripe, laces
for k in(12,15):
    a,b=bb(P[k]);cx=(a[0]+b[0])/2;cy=(a[1]+b[1])/2
    ring("sole",cx,cy,.0,.105,(b[0]-a[0])/2-.012,(b[1]-a[1])/2-.012,WHT,p=9,th=.03)
    for zz in(.20,.27):tube("lace",[(cx-.17,a[1]-.004,zz),(cx,a[1]-.012,zz-.012),(cx+.17,a[1]-.004,zz)],.016,WHT)
for k in(12,15):
    a,b=bb(P[k]);cx=(a[0]+b[0])/2
    for i in range(3):
        y=a[1]+.20+.1*i;tube("lace",[(cx-.16,y,.385),(cx,y-.01,.415),(cx+.16,y,.385)],.017,WHT)
# ---- hair
HM=bpy.data.materials.new("hair");HM.use_nodes=True;t=HM.node_tree;b=t.nodes["Principled BSDF"];b.inputs["Roughness"].default_value=.42;b.inputs["Specular IOR Level"].default_value=.35
uv=t.nodes.new("ShaderNodeUVMap");mp=t.nodes.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=(9,.7,1);nz=t.nodes.new("ShaderNodeTexNoise");nz.inputs["Scale"].default_value=2.5;nz.inputs["Detail"].default_value=3
cr=t.nodes.new("ShaderNodeValToRGB");cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[0].color=srgb("41230F");cr.color_ramp.elements[1].color=srgb("8A5430")
t.links.new(uv.outputs[0],mp.inputs[0]);t.links.new(mp.outputs[0],nz.inputs["Vector"]);t.links.new(nz.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs["Base Color"])
bp=t.nodes.new("ShaderNodeBump");bp.inputs["Strength"].default_value=.25;bp.inputs["Distance"].default_value=.02;t.links.new(nz.outputs[0],bp.inputs["Height"]);t.links.new(bp.outputs[0],b.inputs["Normal"])
C=Vector((0,0,4.61))
def surf(az,ph,off):
    d=Vector((math.sin(az)*math.sin(ph),-math.cos(az)*math.sin(ph),math.cos(ph)));k=4.2
    r=.6/((abs(d.x)**k+abs(d.y)**k+abs(d.z)**k)**(1/k));return C+d*(r+off)+Vector((0,0,.13*max(0,d.z)**1.5*(1-.45*min(1,math.hypot(d.x,d.y)))+0))
HV=[];HF=[];HU=[]
def lock(az0,az1,ph0,ph1,W,off0,off1,flick,curl):
    n=16;m=8;base=len(HV);pts=[]
    for i in range(n+1):
        u=i/n;az=az0+(az1-az0)*u**1.3+curl*math.sin(u*math.pi*1.3);ph=ph0+(ph1-ph0)*u
        pts.append(surf(az,ph,off0+(off1-off0)*math.sin(min(1,u*1.25)*math.pi/2)+flick*max(0,u-.62)**2*6))
    rv=random.random()*50
    for i,p in enumerate(pts):
        u=i/n;T=(pts[min(n,i+1)]-pts[max(0,i-1)]).normalized();N=(p-C);N=(N-T*N.dot(T)).normalized();B=T.cross(N)
        w=W*(min(1,.45+u*2.2))*(1-max(0,(u-.35)/.65)**1.7)+.003;h=.38*w+.004
        for j in range(m):
            q=2*math.pi*j/m;HV.append(p+B*math.cos(q)*w+N*(math.sin(q)*h));HU.append((rv+j/m,rv+u*3))
    for i in range(n):
        for j in range(m):HF.append((base+i*m+j,base+(i+1)*m+j,base+(i+1)*m+(j+1)%m,base+i*m+(j+1)%m))
R=random.uniform
def endphi(a): # hairline: front short, sides over ears, back to the nape
    f=(1+math.cos(a))/2;s=abs(math.sin(a));return 1.33 if f>.80 else (1.33+(.80-f)/.22*.70 if f>.58 else 2.03+(.58-f)*.62)
for layer,(cnt,off,W) in enumerate(((46,.035,.15),(40,.085,.135),(30,.14,.115))):
    for i in range(cnt):
        a=(i+R(-.35,.35))/cnt*2*math.pi;a=(a+math.pi)%(2*math.pi)-math.pi
        sweep=.34 if abs(a)<1.1 else R(-.15,.15)
        e=endphi(a)*(1-.10*layer)+R(-.13,.10)
        lock(a*.96-.05,a+sweep*R(.4,1.2),R(.03,.2)+.1*layer,e,W*R(.8,1.25),off*.9,off+R(0,.04),R(.02,.16)+(0.05 if abs(a)>1.1 else 0),R(-.12,.12))
for i in range(11): # wild tufts on top
    a=R(-math.pi,math.pi);lock(a,a+R(-.6,.6),R(.0,.3),R(1.0,1.35),R(.08,.12),.08,.17+R(0,.04),R(.10,.24),R(-.35,.35))
me=bpy.data.meshes.new("hair");me.from_pydata([tuple(v) for v in HV],[],HF);uvl=me.uv_layers.new()
for l in me.loops:uvl.data[l.index].uv=HU[l.vertex_index]
for p in me.polygons:p.use_smooth=True
me.materials.append(HM);ho=bpy.data.objects.new("Hair",me);sc.collection.objects.link(ho);q=ho.modifiers.new("s","SUBSURF");q.render_levels=1
bm=bmesh.new();bm.from_mesh(head.data) # scalp under the locks
for v in bm.verts:
    d=(v.co-C);v.co=C+d*1.035+Vector((0,0,.10*max(0,d.normalized().z)**2))
def bald(f):
    c=f.calc_center_median()-C;az=math.atan2(c.x,-c.y);ph=math.acos(max(-1,min(1,c.normalized().z)));return ph>endphi(az)-.34
bmesh.ops.delete(bm,geom=[f for f in bm.faces if bald(f)],context='FACES');me=bpy.data.meshes.new("scalp");bm.to_mesh(me);bm.free();me.uv_layers.new();me.materials.clear();me.materials.append(HM);sc.collection.objects.link(bpy.data.objects.new("Scalp",me))
# ---- group, stage, light
root=bpy.data.objects.new("Milo",None);sc.collection.objects.link(root)
for o in list(sc.objects):
    if o is not root and o.parent is None:o.parent=root
V=[];F=[] # curved studio backdrop
for i in range(25):
    t=i/24
    y,z=(-14+t/.5*20,0) if t<.5 else((6+4*math.sin((t-.5)/.25*math.pi/2),4-4*math.cos((t-.5)/.25*math.pi/2)) if t<.75 else(10,4+(t-.75)*60))
    V+=[(-25,y,z),(25,y,z)]
F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(24)];obj("stage",V,F,mat("stage","B9AFA3",.9))
w=bpy.data.worlds.new("w");sc.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.32,.36,.44,1);w.node_tree.nodes["Background"].inputs[1].default_value=.55
for loc,e,c,z in(((-5,-8,9),820,(1,.90,.78),2.5),((7,-7,4),230,(.72,.84,1),4),((4,6,8.5),900,(1,.82,.62),2)):
    l=bpy.data.lights.new("l",'AREA');l.energy=e;l.color=c;l.size=z;o=bpy.data.objects.new("l",l);o.location=loc;sc.collection.objects.link(o);o.rotation_euler=(Vector((0,0,3))-o.location).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new("cam");co=bpy.data.objects.new("cam",cam);sc.collection.objects.link(co);sc.camera=co
r=sc.render;r.engine='CYCLES';sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.threads_mode='FIXED';r.threads=1
bpy.ops.wm.save_as_mainfile(filepath=S+"out/milo.blend")
