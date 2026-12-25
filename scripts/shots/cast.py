"""Builds the cast on the Roblox body, with bones, blinking eyes and talking mouths."""
import bpy,bmesh,sys,math,random,os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W_=os.environ.get("MILO_WORK","/tmp/claude-0/s/141189074397/scratchpad").rstrip("/")+"/"
C=Vector((0,0,4.61))
def srgb(h):
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in[int(h[i:i+2],16)/255 for i in(0,2,4)])+(1,)
_M={}
def mat(hexc,rough=.7,bump=None,scale=60,strength=.15,var=0,sss=0,sheen=0,metal=0,emit=0,coat=0):
    key=(hexc,rough,bump,scale,strength,var,sss,sheen,metal,emit,coat)
    if key in _M:return _M[key]
    m=bpy.data.materials.new("m_"+hexc);m.use_nodes=True;t=m.node_tree;b=t.nodes["Principled BSDF"];c=srgb(hexc)
    b.inputs["Base Color"].default_value=c;b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal;b.inputs["Coat Weight"].default_value=coat
    if sss:b.inputs["Subsurface Weight"].default_value=sss;b.inputs["Subsurface Radius"].default_value=(.08,.03,.015)
    if sheen:b.inputs["Sheen Weight"].default_value=sheen
    if emit:b.inputs["Emission Color"].default_value=c;b.inputs["Emission Strength"].default_value=emit
    if bump:
        co=t.nodes.new("ShaderNodeTexCoord");n=t.nodes.new("ShaderNodeTexNoise" if bump=="noise" else "ShaderNodeTexWave");n.inputs["Scale"].default_value=scale;t.links.new(co.outputs["Object"],n.inputs["Vector"])
        if bump=="diag":n.bands_direction='DIAGONAL'
        if bump!="noise":n.inputs["Distortion"].default_value=.3
        bp=t.nodes.new("ShaderNodeBump");bp.inputs["Strength"].default_value=strength;bp.inputs["Distance"].default_value=.02;t.links.new(n.outputs[0],bp.inputs["Height"]);t.links.new(bp.outputs[0],b.inputs["Normal"])
    if var:
        co=t.nodes.new("ShaderNodeTexCoord");n=t.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=2.2;n.inputs["Detail"].default_value=6;r=t.nodes.new("ShaderNodeValToRGB")
        for e,k,p in zip(r.color_ramp.elements,(1-var,1+var),(.3,.7)):e.color=tuple(min(1,x*k) for x in c[:3])+(1,);e.position=p
        t.links.new(co.outputs["Object"],n.inputs["Vector"]);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs["Base Color"])
    _M[key]=m;return m
def hairmat(a,b_):
    k=("hair",a,b_)
    if k in _M:return _M[k]
    m=bpy.data.materials.new("hair_"+a);m.use_nodes=True;t=m.node_tree;b=t.nodes["Principled BSDF"];b.inputs["Roughness"].default_value=.42;b.inputs["Specular IOR Level"].default_value=.35
    uv=t.nodes.new("ShaderNodeUVMap");mp=t.nodes.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=(9,.7,1);nz=t.nodes.new("ShaderNodeTexNoise");nz.inputs["Scale"].default_value=2.5;nz.inputs["Detail"].default_value=3
    cr=t.nodes.new("ShaderNodeValToRGB");e=cr.color_ramp.elements;e[0].position,e[1].position=.3,.72;e[0].color,e[1].color=srgb(a),srgb(b_)
    bp=t.nodes.new("ShaderNodeBump");bp.inputs["Strength"].default_value=.25;bp.inputs["Distance"].default_value=.02
    for x,y in((uv.outputs[0],mp.inputs[0]),(mp.outputs[0],nz.inputs["Vector"]),(nz.outputs[0],cr.inputs[0]),(cr.outputs[0],b.inputs["Base Color"]),(nz.outputs[0],bp.inputs["Height"]),(bp.outputs[0],b.inputs["Normal"])):t.links.new(x,y)
    _M[k]=m;return m
_BODY=None
def body_parts():
    global _BODY
    if _BODY:return _BODY
    old=set(bpy.data.objects);bpy.ops.wm.obj_import(filepath=W_+"avatar_dl/avatar.obj",use_split_groups=True,use_split_objects=True);_BODY={}
    for o in[o for o in bpy.data.objects if o not in old]:
        if o.name.startswith("Player"):
            mw=o.matrix_world
            _BODY[int(o.name[6:].split(".")[0])]=([(-(c:=mw@v.co).x,-c.y,c.z-100) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
        bpy.data.objects.remove(o)
    return _BODY
SUB=lambda n=1:("SUBSURF",{"levels":n,"render_levels":n})
SOL=lambda t,o=1:("SOLIDIFY",{"thickness":t,"offset":o})
SMO=lambda n:("SMOOTH",{"factor":.5,"iterations":n})
BONES={ # name:(joint, parent)
 "root":((0,0,0),None),"hips":((0,0,2.3),"root"),"chest":((0,0,2.45),"hips"),"head":((0,.05,4.06),"chest"),
 "uarm.L":((1.2,0,3.72),"chest"),"larm.L":((1.27,0,2.99),"uarm.L"),"hand.L":((1.27,0,2.25),"larm.L"),
 "uarm.R":((-1.2,0,3.72),"chest"),"larm.R":((-1.27,0,2.99),"uarm.R"),"hand.R":((-1.27,0,2.25),"larm.R"),
 "uleg.L":((.44,0,2.28),"hips"),"lleg.L":((.44,0,1.37),"uleg.L"),"foot.L":((.44,.1,.36),"lleg.L"),
 "uleg.R":((-.44,0,2.28),"hips"),"lleg.R":((-.44,0,1.37),"uleg.R"),"foot.R":((-.44,.1,.36),"lleg.R")}
PART={8:"hips",9:"chest"}
class Char:
    def __init__(s,name,seed=1,wide=1.0,scale=1.0):
        s.name=name;s.R=random.Random(seed);s.col=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(s.col);s.by={};s.face=[];s.wide=wide;s.scale=scale;s.skin=[]
    # ---- mesh helpers
    def obj(s,V,F,m,bone,mods=(),smooth=True,uv=None):
        me=bpy.data.meshes.new(s.name);me.from_pydata([tuple(v) for v in V],[],F)
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        o=bpy.data.objects.new(s.name,me);s.col.objects.link(o);me.materials.append(m)
        if uv:
            l=me.uv_layers.new()
            for q in me.loops:l.data[q.index].uv=uv[q.vertex_index]
        for p in me.polygons:p.use_smooth=smooth
        for ty,kw in mods:
            q=o.modifiers.new(ty,ty)
            for k,v in kw.items():setattr(q,k,v)
        s.by.setdefault(bone,[]).append(o);return o
    def tube(s,pts,r,m,bone,taper=None,n=10,k=6):
        P=[Vector(p) for p in pts]
        def at(t):
            f=t*(len(P)-1);i=min(int(f),len(P)-2);u=f-i;g=lambda i:P[max(0,min(len(P)-1,i))];a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
            return .5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
        N=max(2,n if len(P)>2 else 1);V=[];F=[];Q=[at(i/N) for i in range(N+1)]
        for i,p in enumerate(Q):
            T=(Q[min(N,i+1)]-Q[max(0,i-1)]).normalized();B=T.cross(Vector((0,0,1)) if abs(T.z)<.9 else Vector((0,1,0))).normalized();M=T.cross(B);rr=r*(taper(i/N) if taper else 1)
            for j in range(k):a=2*math.pi*j/k;V.append(p+B*math.cos(a)*rr+M*math.sin(a)*rr)
        for i in range(N):
            for j in range(k):F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
        F+=[tuple(range(k)),tuple(N*k+j for j in range(k))];return s.obj(V,F,m,bone)
    def ball(s,c,r,m,bone,sq=(1,1,1),n=20):
        V=[];F=[];h=n//2
        for i in range(h+1):
            for j in range(n):
                a=math.pi*i/h;b=2*math.pi*j/n;V.append((c[0]+r*sq[0]*math.sin(a)*math.cos(b),c[1]+r*sq[1]*math.sin(a)*math.sin(b),c[2]+r*sq[2]*math.cos(a)))
        for i in range(h):
            for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        return s.obj(V,F,m,bone)
    def ring(s,cx,cy,prof,hx,hy,m,bone,n=48,p=6,wob=0):
        V=[];F=[]
        for z,e in prof:
            for i in range(n):
                a=2*math.pi*i/n;c,q=math.cos(a),math.sin(a);w=wob*math.sin(a*9)*(1-(z-prof[0][0])/((prof[-1][0]-prof[0][0]) or 1))
                V.append((cx+math.copysign(abs(c)**(2/p),c)*(hx+e+w),cy+math.copysign(abs(q)**(2/p),q)*(hy+e+w),z))
        for k in range(len(prof)-1):
            for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
        return s.obj(V,F,m,bone)
    def band(s,cx,cy,z0,z1,hx,hy,m,bone,p=9,th=.03):return s.ring(cx,cy,[(z0,0),(z0+.02,th),(z1-.02,th),(z1,0)],hx,hy,m,bone,p=p)
    # ---- body
    def body(s,skin,torso,sleeve,legs,shoe,hips=None,sole=None):
        w=s.wide;s.SK=skin;s.bb={};s.bv={};B=body_parts();dx=.9*(w-1)
        s.J={k:Vector(v[0]) for k,v in BONES.items()}
        for k in s.J:
            if "arm" in k or "hand" in k:s.J[k].x+=math.copysign(dx,s.J[k].x)
            if "leg" in k or "foot" in k:s.J[k].x*=w
        M={2:skin,5:skin,3:sleeve,4:sleeve,6:sleeve,7:sleeve,8:hips or torso,9:torso,10:legs,11:legs,13:legs,14:legs,12:shoe,15:shoe}
        for k,m in M.items():
            V,F=B[k];V=[Vector(v) for v in V]
            for v in V:
                if k==9:
                    t=max(0,1-abs(v.z-2.85)/1.15);v.x*=(1+.13*t*t*(3-2*t))
                if k in(8,9,10,11,12,13,14,15):v.x*=w;v.y*=1+(w-1)*.6 if k in(8,9) else 1
                else:v.x+=math.copysign(dx,v.x)
            cx=sum(v.x for v in V)/len(V);sd=".L" if cx>0 else ".R"
            bone=PART.get(k) or {2:"hand",5:"hand",3:"larm",6:"larm",4:"uarm",7:"uarm",10:"uleg",13:"uleg",11:"lleg",14:"lleg",12:"foot",15:"foot"}[k]+sd
            s.obj(V,F,m,bone);s.bv[k]=BVHTree.FromPolygons(V,F);s.bb[(k if k in(8,9) else bone)]=([min(v[i] for v in V) for i in range(3)],[max(v[i] for v in V) for i in range(3)])
        for sd in(".L",".R"): # soft joint fillers hide gaps when elbows and knees bend
            for b,m,r in(("larm",sleeve,(.36,.31,.3)),("lleg",legs,(.36,.40,.3))):s.ball(s.J[b+sd],1,m,b+sd,r)
            s.ball(s.J["uarm"+sd]+Vector((0,0,-.05)),1,sleeve,"chest",(.22,.24,.22))
        if sole:
            for sd in(".L",".R"):
                a,b=s.bb["foot"+sd];s.band((a[0]+b[0])/2,(a[1]+b[1])/2,0,.105,(b[0]-a[0])/2-.012,(b[1]-a[1])/2-.012,sole,"foot"+sd)
        s.head()
    def head(s):
        V,_=body_parts()[1];bm=bmesh.new()
        for v in V:bm.verts.new(v)
        r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({g for g in r["geom_interior"]+r["geom_unused"] if isinstance(g,bmesh.types.BMVert)}),context='VERTS')
        me=bpy.data.meshes.new("h");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("h",me);s.col.objects.link(o)
        q=o.modifiers.new("r","REMESH");q.mode='VOXEL';q.voxel_size=.04;q.use_smooth_shade=True;q=o.modifiers.new("s","SMOOTH");q.factor=.5;q.iterations=9
        me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
        s.hv=[v.co.copy() for v in me.vertices];s.hf=[tuple(p.vertices) for p in me.polygons];s.hb=BVHTree.FromPolygons(s.hv,s.hf);s.obj(s.hv,s.hf,s.SK,"head")
    def front(s,x,z,off):
        h=s.hb.ray_cast(Vector((x,-3,z)),Vector((0,1,0)));return Vector((x,(h[0].y if h[0] else -.42)-off,z))
    def tfront(s,x,z,ks=(8,9)):
        y=[h[0].y for k in ks for h in[s.bv[k].ray_cast(Vector((x,-3,z)),Vector((0,1,0)))] if h[0]];return min(y) if y else -.55
    # flat decal on the chest (lapels, shirts, ties)
    def panel(s,poly,m,off=.02,th=.02,bone="chest",rings=6,step=.05):
        P=[]
        for a,b in zip(poly,poly[1:]+poly[:1]):
            k=max(1,int(math.dist(a,b)/step))
            P+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(k)]
        cx=sum(p[0] for p in P)/len(P);cz=sum(p[1] for p in P)/len(P);n=len(P);V=[(cx,s.tfront(cx,cz)-off,cz)];F=[]
        for i in range(1,rings+1):
            for x,z in P:x=cx+(x-cx)*i/rings;z=cz+(z-cz)*i/rings;V.append((x,s.tfront(x,z)-off,z))
        for j in range(n):F.append((0,1+j,1+(j+1)%n))
        for i in range(rings-1):
            for j in range(n):a=1+i*n;F.append((a+j,a+n+j,a+n+(j+1)%n,a+(j+1)%n))
        return s.obj(V,F,m,bone,[SOL(th,0)])
    def button(s,x,z,r,m,off=.03,bone="chest"):s.ball((x,s.tfront(x,z)-off,z),r,m,bone,(1,.45,1),14)
    # ---- animated face
    def keyed(s,V0,F,m,keys):
        o=s.obj(V0,F,m,"_face");s.by["_face"].remove(o);o.shape_key_add(name="Basis")
        for k,V in keys.items():
            q=o.shape_key_add(name=k);q.value=0
            for i,v in enumerate(V):q.data[i].co=v
        s.face.append(o);return o
    def fill(s,outf,m,off,keys={},rings=6):
        def vs(P):
            cx=sum(p[0] for p in P)/len(P);cz=sum(p[1] for p in P)/len(P);V=[s.front(cx,cz,off)]
            for i in range(1,rings+1):V+=[s.front(cx+(x-cx)*i/rings,cz+(z-cz)*i/rings,off*(1 if i<rings else .75)) for x,z in P]
            return V
        P=outf();n=len(P);F=[(0,1+j,1+(j+1)%n) for j in range(n)]
        for i in range(rings-1):
            for j in range(n):a=1+i*n;F.append((a+j,a+n+j,a+n+(j+1)%n,a+(j+1)%n))
        return s.keyed(vs(P),F,m,{k:vs(outf(**kw)) for k,kw in keys.items()})
    def stroke(s,ptf,w,m,off,keys={}):
        n=20
        def vs(pts):
            def at(t):
                f=t*(len(pts)-1);i=min(int(f),len(pts)-2);u=f-i;g=lambda i:Vector(pts[max(0,min(len(pts)-1,i))]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
                return .5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
            V=[]
            for i in range(n+1):
                t=i/n;p=at(t);d=(at(min(1,t+.01))-at(max(0,t-.01))).normalized();q=Vector((-d.y,d.x))*w*(math.sin(math.pi*(.08+.84*t))**.6)
                for k in range(5):x=(p+q).lerp(p-q,k/4);V.append(s.front(x.x,x.y,off*(1 if 0<k<4 else .7)))
            return V
        F=[(i*5+k,i*5+k+1,i*5+k+6,i*5+k+5) for i in range(n) for k in range(4)]
        return s.keyed(vs(ptf()),F,m,{k:vs(ptf(**kw)) for k,kw in keys.items()})
    def make_face(s,iris="6B3E1E",iris2="A56A35",brow="2A1610",browth=.024,eyeh=.125,eyew=.125,lid=0.0,mouthz=4.232,lip="7A3A2E",ez=4.55,blush="EBA584",lash=True,browz=.25):
        DARK=mat("2A1610",.5);e=lambda cx,cz,w,h,n=36,p=2.3:[(cx+math.copysign(abs(math.cos(a))**(2/p),math.cos(a))*w,cz+math.copysign(abs(math.sin(a))**(2/p),math.sin(a))*h) for a in[2*math.pi*i/n for i in range(n)]]
        L=.034;look={"lookL":dict(dx=L),"lookR":dict(dx=-L),"lookU":dict(dz=.03),"lookD":dict(dz=-.035)}
        for q in(-1,1):
            cx=.225*q;ix=cx-.012*q;H=eyeh
            s.fill(lambda:e(cx,ez,eyew,H),mat("FBFAF7",.75),.006)
            def disc(ox,oz,w,h,m,off,p=2):s.fill(lambda dx=0,dz=0:e(ix+ox+dx,ez+oz+dz,w,h,24,p),m,off,look,rings=3)
            k=H/.125
            disc(0,-.008,.083,.100*k,mat(iris,.7),.010);disc(0,-.050*k,.056,.042*k,mat(iris2,.7),.013);disc(0,0,.045,.058*k,mat("120A07",.7),.016)
            disc(-.032,.045*k,.025,.028,mat("FFFFFF",.5,emit=1),.019);disc(.03,-.05*k,.012,.013,mat("FFFFFF",.5,emit=1),.019)
            up=lambda x:(max(0,1-(abs(x)/eyew)**2.3))**(1/2.3)*H
            def lidv(b,lo=False,wx=eyew*1.03):
                V=[]
                for j in range(7):
                    for i in range(17):
                        x=(i/16*2-1)*wx;u=up(min(abs(x),eyew));A,B=(ez-u-.012,ez-u-.004) if lo else (ez+u+.016,ez+u+.002);T=ez-H*.45*(1 if u>.02 else 0)-(0)
                        full=(ez-u*.35) if lo else (ez-u*.96);z=A+((B+(full-B)*b)-A)*j/6;V.append(s.front(cx+x,z,.0225 if j else .012))
                return V
            F=[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for j in range(6) for i in range(16)]
            s.keyed(lidv(lid*.5),F,s.SK,{"blink":lidv(1)});s.keyed(lidv(0,True),F,s.SK,{"squint":lidv(1,True)})
            def lidline(b=lid*.5):
                r=[]
                for x in(-1.06,-.62,.1,.72,1.2):
                    X=x*eyew;u=up(min(abs(X),eyew*.985));z=(ez+u+.004)+((ez-u*.96)-(ez+u+.004))*b-(.012 if x>1.1 else 0);r.append((cx+X*q,z))
                return r
            s.stroke(lidline,.019 if lash else .012,DARK,.0265,{"blink":dict(b=1)})
            if lash:s.stroke(lambda:[(cx-.05*q,ez-H-.004),(cx+.05*q,ez-H-.003),(cx+.11*q,ez-H*.68)],.006,DARK,.012)
            s.stroke(lambda a=0,b=0,c=0:[(cx-.12*q,ez+browz+a),(cx,ez+browz-.005+b),(cx+.13*q,ez+browz-.05+c)],browth,mat(brow,.6),.022,{"browUp":dict(a=.05,b=.055,c=.05),"browSad":dict(a=.05,b=.01,c=-.035),"browAngry":dict(a=-.095,b=-.035,c=.03)})
            if blush:s.fill(lambda:e(cx+.09*q,ez-.2,.075,.035,p=2),mat(blush,.6),.003,rings=3)
        MZ=mouthz
        KE={"open":dict(h=.17,W=.10),"wide":dict(W=.155,h=.055),"round":dict(W=.055,h=.12),"smile":dict(W=.135,c=.05),"frown":dict(W=.105,c=-.042),"press":dict(W=.08,c=.0)}
        def out(W=.105,h=0,c=.014,t0=.011,m="lip"):
            N=13;T=[i/(N-1)*2-1 for i in range(N)];b=lambda t:max(0,1-t*t)**.5
            top=lambda t:MZ+c*(t*t-.35)+b(t)*h*.35;bot=lambda t:MZ+c*(t*t-.35)-b(t)*h*.65
            if m=="lip":return[(W*1.06*t,top(t)+t0*b(t)+.002) for t in T]+[(W*1.06*t,bot(t)-t0*b(t)-.002) for t in T[::-1][1:-1]]
            if m=="in":return[(W*t*.97,top(t)) for t in T]+[(W*t*.97,bot(t)-.0004) for t in T[::-1][1:-1]]
            if m=="teeth":d=min(.036,h*.36);return[(W*.86*t,top(t*.86)-.001) for t in T]+[(W*.86*t,top(t*.86)-.0014-d*b(t)**.5) for t in T[::-1][1:-1]]
            d=min(.055,h*.38);return[(W*.62*t,bot(t*.62)+.001+d*b(t)) for t in T]+[(W*.62*t,bot(t*.62)+.0006) for t in T[::-1][1:-1]]
        for mm,ma,off in(("lip",mat(lip,.5),.010),("in",mat("3A0F10",.6),.013),("tongue",mat("C4595A",.5),.0155),("teeth",mat("FFFDF6",.4),.0165)):s.fill(lambda mm=mm,**k:out(m=mm,**k),ma,off,KE,rings=4)
    # ---- hair
    def surf(s,d,off,dome=.13):
        d=Vector(d).normalized();k=4.2;r=.6/((abs(d.x)**k+abs(d.y)**k+abs(d.z)**k)**(1/k));return C+d*(r+off)+Vector((0,0,dome*max(0,d.z)**1.5*(1-.45*min(1,math.hypot(d.x,d.y)))))
    def locks(s,L,m,bone="head",w0=.45,wk=2.2): # L: list of (points,width,thickness)
        V=[];F=[];U=[];n=8
        for pts,W,th in L:
            b0=len(V);N=len(pts)-1;rv=s.R.random()*50
            for i,p in enumerate(pts):
                u=i/N;T=(pts[min(N,i+1)]-pts[max(0,i-1)]).normalized();Q=p-C;Q=(Q-T*Q.dot(T)).normalized();B=T.cross(Q);w=W*min(1,w0+u*wk)*(1-max(0,(u-.35)/.65)**1.7)+.003
                for j in range(n):a=2*math.pi*j/n;V.append(p+B*math.cos(a)*w+Q*math.sin(a)*(th*w+.004));U.append((rv+j/n,rv+u*3))
            for i in range(N):
                for j in range(n):F.append((b0+i*n+j,b0+(i+1)*n+j,b0+(i+1)*n+(j+1)%n,b0+i*n+(j+1)%n))
        return s.obj(V,F,m,bone,uv=U)
    def scalp(s,m,keep,k=1.035,dome=.10):
        V=[C+(v-C)*k+Vector((0,0,dome*max(0,(v-C).normalized().z)**2)) for v in s.hv];F=[f for f in s.hf if keep((sum((s.hv[i] for i in f),Vector())/len(f)-C).normalized())]
        used=sorted({i for f in F for i in f});ix={a:b for b,a in enumerate(used)};s.obj([V[i] for i in used],[tuple(ix[i] for i in f) for f in F],m,"head",uv=[(v.x,v.z) for v in(V[i] for i in used)])
    def hair_messy(s,m,side=2.03,back=.62,tufts=11,bang=1.33):
        R=s.R.uniform;L=[]
        def endphi(a):f=(1+math.cos(a))/2;return bang if f>.8 else(bang+(.8-f)/.22*(side-bang) if f>.58 else side+(.58-f)*back)
        def lock(a0,a1,p0,p1,W,o0,o1,fl,cu):
            P=[]
            for i in range(15):
                u=i/14;a=a0+(a1-a0)*u**1.3+cu*math.sin(u*math.pi*1.3);p=p0+(p1-p0)*u;P.append(s.surf((math.sin(a)*math.sin(p),-math.cos(a)*math.sin(p),math.cos(p)),o0+(o1-o0)*math.sin(min(1,u*1.25)*math.pi/2)+fl*max(0,u-.62)**2*6))
            L.append((P,W,.38))
        for ly,(cnt,off,W) in enumerate(((46,.035,.15),(40,.085,.135),(30,.14,.115))):
            for i in range(cnt):
                a=(i+R(-.35,.35))/cnt*2*math.pi;a=(a+math.pi)%(2*math.pi)-math.pi;sw=.34 if abs(a)<1.1 else R(-.15,.15)
                lock(a*.96-.05,a+sw*R(.4,1.2),R(.03,.2)+.1*ly,endphi(a)*(1-.10*ly)+R(-.13,.10),W*R(.8,1.25),off*.9,off+R(0,.04),R(.02,.16)+(.05 if abs(a)>1.1 else 0),R(-.12,.12))
        for i in range(tufts):a=R(-math.pi,math.pi);lock(a,a+R(-.6,.6),R(0,.3),R(1,1.35),R(.08,.12),.08,.17+R(0,.04),R(.10,.24),R(-.35,.35))
        s.locks(L,m);s.scalp(m,lambda d:math.acos(d.z)<endphi(math.atan2(d.x,-d.y))-.34)
    def hair_slick(s,m,off=.09,front=.62,end=3.35,quiff=.10,sides=True,part=0,cnt=24,bun=None):
        R=s.R.uniform;L=[]
        for ly in(0,1):
            for i in range(cnt):
                x=((i+R(-.3,.3)+.5)/cnt*2-1)*.98;x0=x+part*(1-abs(x))*.5;P=[]
                for j in range(17):
                    u=j/16;th=(front+R(-.01,.01)+.16*abs(x))+(end-.25*abs(x)-front)*u;xx=x0+(x*(.92 if not bun else .15)-x0)*u;o=off*(.55+.5*ly)*min(1,.05+u*3)+quiff*math.exp(-((u-.10)/.12)**2)*(1-.5*abs(x))
                    P.append(s.surf((xx*.95,-math.cos(th),math.sin(th) if th<math.pi else math.sin(th)*.9),o,.10))
                L.append((P,R(.075,.11),.4))
        if sides:
            for q in(-1,1):
                for i in range(20):
                    f=i/19;z=.98-1.35*f;y0=-.50+.16*max(0,f-.45)*2+(.62*max(0,f-.72)/.28);P=[s.surf((q*1.0,y0+(1.55-y0)*j/12,z-(.22*f)*j/12+(0 if not bun else (.25-z)*j/12*.7)),.004+off*.38*min(1,j/4)) for j in range(13)];L.append((P,R(.075,.10),.26))
        s.locks(L,m,w0=.12,wk=3)
        def keep(d):
            th=math.atan2(d.z,-d.y);return(d.z>.55 and th>front+.12) or(abs(d.x)>.5 and d.y>-.36 and d.z>-.12+.0*d.y) or(d.y>.35 and d.z>-.55)
        s.scalp(m,keep,1.03,.08)
        if bun:
            c=Vector(bun);L=[]
            for i in range(26):
                a0=i/26*2*math.pi;P=[]
                for j in range(13):
                    u=j/12;t=.15+u*2.7;a=a0+u*1.6;P.append(c+Vector((math.sin(t)*math.cos(a),-math.cos(t)*.85+.05,math.sin(t)*math.sin(a)))*.26)
                L.append((P,.055,.5))
            s.locks(L,m);s.ball(c,.245,m,"head")
    # ---- finish: join per bone, add armature
    def rig(s,skins=()):
        ad=bpy.data.armatures.new(s.name);A=s.arm=bpy.data.objects.new(s.name+"_rig",ad);s.col.objects.link(A);bpy.context.view_layer.objects.active=A;bpy.ops.object.mode_set(mode='EDIT')
        for n,(_,p) in BONES.items():
            b=ad.edit_bones.new(n);b.head=s.J[n];b.tail=s.J[n]+Vector((0,0,.2));b.roll=0;b.parent=ad.edit_bones[p] if p else None
        bpy.ops.object.mode_set(mode='OBJECT');dg=bpy.context.evaluated_depsgraph_get()
        for bone,obs in s.by.items():
            if not obs:continue
            ms=[]
            for o in obs:
                me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));ms.append(me)
            for o in obs:bpy.data.objects.remove(o)
            V=[];F=[];mi=[];sm=[];mats=[];uv=[]
            for me in ms:
                off=len(V);V+=[v.co[:] for v in me.vertices];ix=[]
                for m in me.materials:
                    if m not in mats:mats.append(m)
                    ix.append(mats.index(m))
                l=me.uv_layers.active
                for p in me.polygons:F.append(tuple(off+i for i in p.vertices));mi.append(ix[p.material_index]);sm.append(p.use_smooth);uv+=[tuple(l.data[i].uv) if l else (0,0) for i in p.loop_indices]
            me=bpy.data.meshes.new(f"{s.name}.{bone}");me.from_pydata(V,[],F);[me.materials.append(m) for m in mats];l=me.uv_layers.new()
            for p,a,b in zip(me.polygons,mi,sm):p.material_index=a;p.use_smooth=b
            for i,x in enumerate(uv):l.data[i].uv=x
            o=bpy.data.objects.new(f"{s.name}.{bone}",me);s.col.objects.link(o)
            if bone in("cloth",):
                o.parent=A;g={b:o.vertex_groups.new(name=b) for b in("hips","chest","uleg.L","uleg.R")}
                for v in me.vertices:
                    t=max(0,min(1,(v.co.z-2.3)/.5));t=t*t*(3-2*t);q=max(0,min(1,(2.35-v.co.z)/.65));q=.92*q*q*(3-2*q);e=max(0,min(1,v.co.x/.2+.5));e=e*e*(3-2*e)
                    for k,x in(("chest",t),("hips",(1-t)*(1-q)),("uleg.L",(1-t)*q*e),("uleg.R",(1-t)*q*(1-e))):
                        if x>0:g[k].add([v.index],x,'REPLACE')
                q=o.modifiers.new("a","ARMATURE");q.object=A
            else:s._par(o,bone)
        for o in s.face:s._par(o,"head")
        A.scale=(s.scale,)*3
        for b in A.pose.bones:b.rotation_mode='XYZ'
        A["char"]=s.name;return A
    def _par(s,o,bone):
        o.parent=s.arm;o.parent_type='BONE';o.parent_bone=bone;o.matrix_parent_inverse=(__import__("mathutils").Matrix.Translation(s.J[bone]+Vector((0,0,.2)))@__import__("mathutils").Matrix.Rotation(math.pi/2,4,'X')).inverted()
SKIN=lambda h="EDB48C":mat(h,.5,sss=.12)
def cuffs(c,m,bones=("larm.L","larm.R"),h=.2,th=.03):
    for b in bones:
        a,d=c.bb[b];c.band((a[0]+d[0])/2,(a[1]+d[1])/2,a[2]-.03,a[2]+h-.03,(d[0]-a[0])/2,(d[1]-a[1])/2,m,b,th=th)
def laces(c,m):
    for sd in(".L",".R"):
        a,b=c.bb["foot"+sd];cx=(a[0]+b[0])/2
        for z in(.20,.27):c.tube([(cx-.17,a[1]-.004,z),(cx,a[1]-.012,z-.012),(cx+.17,a[1]-.004,z)],.016,m,"foot"+sd)
def milo(name="Milo"):
    c=Char(name,7);T=mat("17959A",.85,"noise",90,.25,.12,sheen=.25);RIB=mat("10797E",.9,"rib",16,.6);J=mat("2C3E60",.85,"diag",50,.3,.3);W=mat("EFEDE6",.6);AP=mat("7A4A28",.8,"diag",45,.25,.12);ST=mat("5B351B",.75);SI=mat("D9A766",.8)
    c.body(SKIN(),T,T,J,mat("C8201F",.45,"noise",60,.08),sole=W);laces(c,W);cuffs(c,RIB);cuffs(c,mat("223150",.85),("lleg.L","lleg.R"),.14,.012)
    c.make_face();c.hair_messy(hairmat("41230F","8A5430"))
    a,b=c.bb[8];c.band(0,(a[1]+b[1])/2,2.07,2.27,(b[0]-a[0])/2,(b[1]-a[1])/2,RIB,"hips");n,k=56,14;V=[];F=[]
    for i in range(n):
        a=2*math.pi*i/n;bk=(1+math.sin(a))/2;R=.5+.1*bk;cx,cy=math.cos(a)*R*1.12,math.sin(a)*R*.92+.02;rd=.085+.12*bk**1.5;zc=4.03+.03*bk
        for j in range(k):q=2*math.pi*j/k;r=rd*(1+.07*math.sin(5*a+j*.4));V.append((cx+math.cos(a)*math.cos(q)*r*1.1,cy+math.sin(a)*math.cos(q)*r*1.1,zc+math.sin(q)*r*(.85+.25*bk)))
    for i in range(n):
        for j in range(k):F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    c.obj(V,F,T,"chest",[SUB()]);N=14;V=[];F=[]
    for i in range(N+1):
        for j in range(N+1):u=i/N*2-1;v=j/N;V.append((u*.56*(1-.55*v**2.2),.60+.20*(1-u*u)**.5*math.sin(math.pi*min(1,v*.8+.18)),4.10-.88*v))
    for i in range(N):
        for j in range(N):F.append((i*(N+1)+j,(i+1)*(N+1)+j,(i+1)*(N+1)+j+1,i*(N+1)+j+1))
    c.obj(V,F,T,"chest",[SOL(.05),SUB()])
    ks=(8,9,10,11,13,14);NX,NZ=28,52;z1,z0=3.55,.98;V=[];F=[]
    def hw(z):
        if z>2.75:return .50+.02*(3.55-z)
        if z>2.4:k=(2.75-z)/.35;k=k*k*(3-2*k);return .516+.344*k
        return .86+.02*(2.4-z)
    for j in range(NZ+1):
        z=z1+(z0-z1)*j/NZ
        for i in range(NX+1):
            u=i/NX*2-1;x=u*hw(z);y=min(c.tfront(max(-.78,min(.78,x)),z,ks),-.56 if z<2.75 else 9)-.045
            if z<2.4:y+=-.035*math.sin(u*7+1)*min(1,2.4-z)+.05*min(1,(2.4-z)/1.2)
            V.append((x,y+(.02 if abs(u)>.93 else 0),z))
    for j in range(NZ):
        for i in range(NX):a=j*(NX+1)+i;F.append((a,a+1,a+NX+2,a+NX+1))
    c.obj(V,F,AP,"cloth",[SMO(6),SOL(.03)]);ay=lambda x,z:V[int(round((z1-z)/(z1-z0)*NZ))*(NX+1)+int(round((x/hw(z)+1)/2*NX))][1]
    PV=[(i/20*.8-.4,ay(i/20*.8-.4,2.1-.55*j/12)-.055,2.1-.55*j/12) for j in range(13) for i in range(21)];c.obj(PV,[(j*21+i,j*21+i+1,j*21+i+22,j*21+i+21) for j in range(12) for i in range(20)],AP,"cloth",[SMO(8),SOL(.03)])
    for pts,o in(([(-.36,2.05),(-.35,1.6),(.35,1.6),(.36,2.05),(-.36,2.05)],.092),([(-.45,3.48),(.45,3.48)],.045)):
        for a,b in zip(pts,pts[1:]):
            a,b=Vector(a),Vector(b);k=int((b-a).length/.062)
            for i in range(k):p=a.lerp(b,(i+.2)/k);q=a.lerp(b,(i+.75)/k);c.tube([(p.x,ay(*p)-o,p.y),(q.x,ay(*q)-o,q.y)],.006,SI,"cloth",k=5)
    for q in(-1,1):
        P=[(.43,-.64,3.42),(.44,-.65,3.75),(.44,-.60,4.03),(.45,-.40,4.13),(.46,0,4.14),(.45,.42,4.12),(.42,.62,3.9),(.34,.66,3.2),(.2,.68,2.45)]
        c.obj([(p[0]*q+d,p[1],p[2]) for p in P for d in(-.065,.065)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],ST,"cloth",[SUB(3),SOL(.035,0)]);c.ball((.43*q,-.68,3.42),.05,SI,"cloth",(1,.4,1))
        c.tube([(0,.68,2.42),(.16*q,.76,2.56),(.32*q,.74,2.5),(.27*q,.72,2.33),(0,.68,2.42)],.028,ST,"cloth");c.tube([(0,.68,2.42),(.10*q,.74,2.2),(.15*q,.70,1.9)],.026,ST,"cloth")
        c.tube([(.17*q,-.56,4.02),(.19*q,-.66,3.9),(.18*q,-.69,3.72),(.19*q,-.68,3.60)],.017,W,"chest")
    c.band(0,0,2.36,2.48,.90,.60,ST,"cloth");c.rig();return c
def suit(c,S,shirt,tie,bow=None,buttons="1B1414",vz=2.95,skirt=False):
    w=c.wide;LP=mat(S[1],.6,"diag",60,.12);c.panel([(-.30*w,4.08),(.30*w,4.08),(.05,vz),(-.05,vz)],shirt,.012,.012)
    for q in(-1,1):
        c.panel([(q*.30*w,4.08),(q*.52*w,4.02),(q*.56*w,3.62),(q*.44*w,3.56),(q*.50*w,3.46),(q*.04,vz-.04),(q*.10,vz+.10)],LP,.035,.035)
        c.panel([(q*.02,4.07),(q*.26*w,4.07),(q*.27*w,3.84),(q*.10,3.92)],shirt,.055,.025) # shirt collar points
    if tie:c.panel([(-.075,3.98),(.075,3.98),(.05,3.86),(-.05,3.86)],tie,.07,.05);c.panel([(-.05,3.86),(.05,3.86),(.10,vz+.22),(0,vz+.02),(-.10,vz+.22)],tie,.045,.03)
    if bow:
        for q in(-1,1):c.panel([(0,3.93),(q*.10,4.0),(q*.27,4.06),(q*.29,3.80),(q*.10,3.88)],bow,.09,.07);c.tube([(0,c.tfront(0,3.9)-.09,3.9),(q*.08,c.tfront(0,3.7)-.09,3.74),(q*.12,c.tfront(0,3.6)-.08,3.55)],.035,bow,"chest")
        c.ball((0,c.tfront(0,3.93)-.10,3.93),.06,bow,"chest")
    c.tube([(0,c.tfront(0,vz-.05)-.018,vz-.04),(.02,c.tfront(0,2.7)-.018,2.7),(.05,c.tfront(0,2.42)-.018,2.42)],.010,LP,"chest")
    for z in(vz-.13,vz-.36):c.button(.06,z,.042,mat(buttons,.35))
    for q in(-1,1):c.panel([(q*.42*w,2.62),(q*.76*w,2.66),(q*.76*w,2.58),(q*.42*w,2.54)],LP,.02,.02)
    a,b=c.bb[9];c.ring(0,(a[1]+b[1])/2*0,[(3.98,.03),(4.07,.0),(4.14,-.05),(4.12,-.10)],.50,.47,LP,"chest",p=3);c.ring(0,0,[(4.0,.0),(4.16,-.03),(4.15,-.07)],.45,.43,shirt,"chest",p=3)
    a,b=c.bb[8];c.ring(0,(a[1]+b[1])/2,[(1.86,.045),(1.88,.055),(2.3,.03),(2.42,.0)],(b[0]-a[0])/2,(b[1]-a[1])/2,mat(*S[:1],.8,"diag",60,.15,.12),"cloth",p=9)
    cuffs(c,shirt,h=.07,th=.004)
def dad(name="Dad"):
    c=Char(name,3,1.16,1.13);S="6E1420";M=mat(S,.8,"diag",60,.15,.12);c.body(SKIN("E0A27C"),M,M,mat("551019",.8,"diag",60,.15,.12),mat("1A1312",.25,coat=.5))
    c.make_face("3E2A1A","6B4A2C","1C120D",.036,.092,.112,.35,4.165,"8A4638",blush=None,lash=False,browz=.19);suit(c,(S,"4A0C15"),mat("F2EFE8",.7),mat("141216",.45,"diag",40,.2))
    H=hairmat("120C0A","3A2A22");c.hair_slick(H,.055,.72,3.45,.07,part=.35);R=c.R.uniform;L=[]
    for q in(-1,1):
        for i in range(9):
            z=4.285+R(-.018,.022);P=[]
            for j in range(9):u=j/8;x=q*(.005+(.20+R(-.01,.01))*u);P.append(c.front(x,z+.018*math.sin(u*2.4)-.085*u**2.2,.03+.03*math.sin(math.pi*min(1,u+.2))))
            L.append((P,.032,.7))
    c.locks(L,H);c.rig();return c
def jace(name="Jace"):
    c=Char(name,5,1.0,1.05);W=mat("F4F2EC",.75,"noise",80,.12,.03);G=mat("D9A441",.25,metal=1);K=mat("1B1B20",.8,"diag",60,.15,.1);c.body(SKIN("F0BC97"),W,W,K,mat("121214",.25,coat=.6))
    c.make_face("2F6FA8","7FB9E0","8A6426",.022,.108,.122,.30,4.232,"94503F",blush=None,browz=.215);c.hair_slick(hairmat("A9772B","F0CF78"),.10,.60,3.5,.17,part=-.15)
    c.ring(0,0,[(3.98,.02),(4.05,.02),(4.18,-.02),(4.17,-.06)],.50,.47,W,"chest",p=3);T=mat("D8D4C8",.8)
    c.tube([(-.34,c.tfront(-.34,4.0)-.014,4.0),(-.36,c.tfront(-.36,3.4)-.014,3.4),(-.36,c.tfront(-.36,2.45)-.014,2.45)],.011,T,"chest")
    for q in(-1,1):
        for i in range(5):c.button(q*.24,3.72-.29*i,.052,G)
    a,b=c.bb[8];c.ring(0,(a[1]+b[1])/2,[(1.80,.05),(1.82,.06),(2.3,.03),(2.42,0)],(b[0]-a[0])/2,(b[1]-a[1])/2,W,"cloth",p=9);cuffs(c,W,h=.30,th=.045)
    for i in range(34):
        a=math.pi*(i/33);x=-math.cos(a)*.33;z=4.02-.30*math.sin(a);c.ball((x,min(c.tfront(x,z),-.5)-.055,z),.026,G,"chest",(1,.7,1),8)
    c.rig();return c
def critic(name="Critic"):
    c=Char(name,9,.92,1.0);S="7C8088";M=mat(S,.8,"diag",60,.15,.1);c.body(SKIN("F2C7A8"),M,M,mat("6A6E76",.8,"diag",60,.15,.1),mat("2A1D33",.25,coat=.5))
    c.make_face("4C5A46","8A9A78","5E5A58",.013,.105,.118,.35,4.225,"A32C44",browz=.262);suit(c,(S,"5D6169"),mat("F5F1EC",.6),None,bow=mat("6B2F96",.4,"noise",30,.1),buttons="4A2A66")
    c.hair_slick(hairmat("77787E","C9CACF"),.05,.70,3.2,.05,bun=(0,.42,5.32));B=mat("101012",.2,coat=.5)
    for q in(-1,1):
        P=[c.front(.225*q+.172*math.cos(a),4.55+.165*math.sin(a),.055) for a in[2*math.pi*i/28 for i in range(29)]];c.tube(P,.017,B,"head",n=56);c.tube([(q*.39,P[0].y+.03,4.57),(q*.55,-.45,4.58),(q*.625,-.1,4.58)],.014,B,"head")
        c.ball((q*.62,-.02,4.36),.045,mat("F3EDE2",.2,coat=.6),"head")
    c.tube([c.front(-.055,4.575,.06),c.front(0,4.592,.065),c.front(.055,4.575,.06)],.015,B,"head");c.rig();return c
def ray(name="Ray"):
    c=Char(name,11,1.04,.98);Y=mat("E9B418",.35,"noise",25,.12,.06,coat=.35);c.body(SKIN("DDA07E"),Y,Y,mat("4A4238",.9,"noise",50,.3,.25),mat("2E3B2C",.4))
    c.make_face("4F6F86","8FB0C4","D8D5CE",.036,.09,.110,.40,4.19,"8A4A3C",lash=False,blush="E08E74",browz=.20);H=hairmat("B9B6AE","F4F2EC");R=c.R.uniform;L=[]
    for ly in(0,1):
        for i in range(34):
            a=-1.75+3.5*(i+R(-.3,.3))/33;top=1.95+.0*abs(a)-.32*min(1,max(0,(abs(a)-.55)/.6));d=lambda p:(math.sin(a)*math.sin(p),-math.cos(a)*math.sin(p),math.cos(p));P=[];ln=.62*(1-.33*abs(a)/1.75)*R(.85,1.1)*(1-.25*ly)
            st=c.surf(d(top+.05*ly),.01+.03*ly,0)
            for j in range(11):u=j/10;P.append(st+Vector((-st.x*.30*u*u+R(-.008,.008),-.10*math.sin(u*2.6)*math.cos(a)-.03*ly,-ln*u)))
            L.append((P,R(.06,.085),.5))
    for q in(-1,1):
        for i in range(9):
            z=4.30+R(-.02,.02);L.append(([c.front(q*(.005+.23*j/8),z+.02*math.sin(j/8*2.4)-.11*(j/8)**1.8,.035+.035*math.sin(math.pi*min(1,j/8+.2))) for j in range(9)],.036,.7))
        for i in range(10):L.append(([c.surf((q*1.0,-.25+.95*i/9,.55-1.0*j/10),.03+.03*math.sin(j/3.2)) for j in range(11)],.09,.4))
    for i in range(12):L.append(([c.surf((-.8+1.6*i/11,1,.5-1.1*j/10),.035) for j in range(11)],.09,.4))
    c.locks(L,H);K=mat("5C5344",.9,"diag",30,.5,.25);V=[];F=[];n=48 # flat cap
    PR=[(.665,5.00,0),(.70,5.03,0),(.72,5.12,-.03),(.69,5.25,-.06),(.55,5.34,-.05),(.28,5.39,-.02),(.02,5.40,0)]
    for r,z,sh in PR:
        for i in range(n):a=2*math.pi*i/n;cs,sn=math.cos(a),math.sin(a);p=3.2;V.append((math.copysign(abs(cs)**(2/p),cs)*r,math.copysign(abs(sn)**(2/p),sn)*r+sh,z+(.05*sn if z>5.05 else 0)))
    for k in range(len(PR)-1):
        for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    c.obj(V,F,K,"head",[SUB()]);V=[];F=[]
    for j in range(7):
        for i in range(19):a=(i/18*2-1);x=a*.56;V.append((x,-.60-.33*(j/6)*(1-a*a*.75),5.05-.10*(j/6)-.05*a*a))
    c.obj(V,[(j*19+i,j*19+i+1,j*19+i+20,j*19+i+19) for j in range(6) for i in range(18)],K,"head",[SOL(.05),SUB()]);c.ball((0,-.03,5.42),.05,K,"head",(1,1,.5))
    a,b=c.bb[8];c.ring(0,(a[1]+b[1])/2,[(1.42,.14),(1.45,.16),(2.0,.09),(2.3,.04),(2.42,0)],(b[0]-a[0])/2,(b[1]-a[1])/2,Y,"cloth",p=8,wob=.015)
    c.ring(0,0,[(3.96,.10),(4.0,.13),(4.12,.08),(4.14,.0)],.52,.48,Y,"chest",p=3);D=mat("C8940E",.4);c.tube([(0,c.tfront(0,3.95)-.015,3.95),(0,c.tfront(0,3.2)-.015,3.2),(0,c.tfront(0,2.4)-.015,2.42)],.013,D,"chest")
    for z in(3.65,3.2,2.75):c.button(.13,z,.055,mat("4A3A1A",.4))
    for q in(-1,1):c.panel([(q*.34,2.86),(q*.74,2.86),(q*.74,2.76),(q*.34,2.76)],D,.03,.03)
    cuffs(c,D,h=.12);c.rig();return c
def guest(i,name=None):
    P=[("8C2F39","2B2B33","3A2417","6E4A30","EDB48C"),("3E6B4F","4A4038","17120F","3A302A","8D5A3C"),("D9D4C7","3B4A66","6B4423","B98350","F2C7A8"),("4B4F86","25262C","0F0D0D","2E2826","6B4129"),("C77B30","3A3A3A","7A2E17","C5613A","F0C3A0"),("5E3A6E","2C2A30","1C1512","4A3628","C98F68"),("2F6F7A","41372E","8C6A34","D9B66C","F0BC97")][i%7]
    c=Char(name or f"Guest{i}",40+i,.96+.05*(i%3),.97+.03*(i%3));M=mat(P[0],.85,"noise",70,.2,.1);c.body(SKIN(P[4]),M,M,mat(P[1],.85,"diag",50,.2,.15),mat("1C1614",.4))
    c.make_face(["6B3E1E","3A2413","4C6A46"][i%3],["A56A35","6E4A2A","88A678"][i%3],P[2],.02,.118,.122,.15,browz=.24,blush=None);H=hairmat(P[2],P[3])
    if i%2:c.hair_slick(H,.07,.62,3.4,.10,part=.3)
    else:c.hair_messy(H,side=2.0+.35*(i%4==2),back=.7+(.35 if i%4==2 else 0),tufts=5)
    if i%3==1:suit(c,(P[0],P[1]),mat("EFECE4",.7),mat("22222A",.5))
    else:c.ring(0,0,[(3.97,.04),(4.05,.06),(4.13,.0)],.50,.47,M,"chest",p=3);cuffs(c,mat(P[0],.9),h=.12)
    c.rig();return c
