"""The Golden Pan dining room."""
import bpy,math,random,mathutils
from mathutils import Vector
import cast
from cast import mat,srgb,SUB,SOL
def nodes(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;return m,t,t.nodes["Principled BSDF"],t.nodes.new,t.links.new
def brick():
    m,t,b,N,L=nodes("brick");co=N("ShaderNodeTexCoord");mp=N("ShaderNodeMapping");L(co.outputs["UV"],mp.inputs[0]);br=N("ShaderNodeTexBrick");br.inputs["Scale"].default_value=1;br.inputs["Brick Width"].default_value=.95;br.inputs["Row Height"].default_value=.32;br.inputs["Mortar Size"].default_value=.022;br.inputs["Mortar Smooth"].default_value=.35
    br.inputs["Color1"].default_value=srgb("8E4330");br.inputs["Color2"].default_value=srgb("6B2E22");br.inputs["Mortar"].default_value=srgb("9C8B7A");L(mp.outputs[0],br.inputs["Vector"])
    n=N("ShaderNodeTexNoise");n.inputs["Scale"].default_value=7;n.inputs["Detail"].default_value=8;L(mp.outputs[0],n.inputs["Vector"]);mx=N("ShaderNodeMix");mx.data_type='RGBA';mx.blend_type='OVERLAY';mx.inputs["Factor"].default_value=.55;L(br.outputs["Color"],mx.inputs["A"]);L(n.outputs["Color"],mx.inputs["B"]);hs=N("ShaderNodeHueSaturation");hs.inputs["Saturation"].default_value=.85;L(mx.outputs["Result"],hs.inputs["Color"]);L(hs.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=.88
    ma=N("ShaderNodeMath");ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=-1;L(br.outputs["Fac"],ma.inputs[0]);L(n.outputs[0],ma.inputs[2]);bp=N("ShaderNodeBump");bp.inputs["Strength"].default_value=.8;bp.inputs["Distance"].default_value=.05;L(ma.outputs[0],bp.inputs["Height"]);L(bp.outputs[0],b.inputs["Normal"]);return m
def wood(a="3A2012",c="6B3F22",rough=.4,s=(1,8,8)):
    m,t,b,N,L=nodes("wood"+a);co=N("ShaderNodeTexCoord");mp=N("ShaderNodeMapping");mp.inputs["Scale"].default_value=s;n=N("ShaderNodeTexNoise");n.inputs["Scale"].default_value=1.3;n.inputs["Detail"].default_value=7;n.inputs["Distortion"].default_value=1.2;r=N("ShaderNodeValToRGB");e=r.color_ramp.elements;e[0].color,e[1].color=srgb(a),srgb(c);e[0].position,e[1].position=.32,.68
    L(co.outputs["Object"],mp.inputs[0]);L(mp.outputs[0],n.inputs["Vector"]);L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=rough;b.inputs["Coat Weight"].default_value=.12;b.inputs["Coat Roughness"].default_value=.45;bp=N("ShaderNodeBump");bp.inputs["Strength"].default_value=.12;bp.inputs["Distance"].default_value=.02;L(n.outputs[0],bp.inputs["Height"]);L(bp.outputs[0],b.inputs["Normal"]);return m
def carpet():
    m,t,b,N,L=nodes("carpet");co=N("ShaderNodeTexCoord");n=N("ShaderNodeTexNoise");n.inputs["Scale"].default_value=55;n.inputs["Detail"].default_value=4;L(co.outputs["Object"],n.inputs["Vector"]);v=N("ShaderNodeTexVoronoi");v.feature='DISTANCE_TO_EDGE';v.inputs["Scale"].default_value=.9;v.inputs["Randomness"].default_value=0;rt=N("ShaderNodeMapping");rt.inputs["Rotation"].default_value=(0,0,.7854);L(co.outputs["Object"],rt.inputs[0]);L(rt.outputs[0],v.inputs["Vector"])
    r=N("ShaderNodeValToRGB");e=r.color_ramp.elements;e[0].color=srgb("94602A");e[1].color=srgb("6E0F1A");e[0].position=.012;e[1].position=.022;L(v.outputs[0],r.inputs[0]);mx=N("ShaderNodeMix");mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs["Factor"].default_value=.55;L(r.outputs[0],mx.inputs["A"]);L(n.outputs["Color"],mx.inputs["B"]);g=N("ShaderNodeBrightContrast");g.inputs["Bright"].default_value=.02;L(mx.outputs["Result"],g.inputs[0]);L(g.outputs[0],b.inputs["Base Color"])
    b.inputs["Roughness"].default_value=.95;b.inputs["Sheen Weight"].default_value=.05;bp=N("ShaderNodeBump");bp.inputs["Strength"].default_value=.5;bp.inputs["Distance"].default_value=.03;L(n.outputs[0],bp.inputs["Height"]);L(bp.outputs[0],b.inputs["Normal"]);return m
class Set:
    def __init__(s):
        s.c=cast.Char("Set",2);s.WD=wood();s.WL=wood("5A3318","8C5A30");s.G=mat("C9963A",.25,metal=1);s.CL=mat("F1ECE2",.85,"noise",120,.1);s.PL=mat("F7F5F0",.15,coat=.6);s.R=random.Random(4)
    def box(s,c,d,m,bev=.03,rz=0):
        x,y,z=(v/2 for v in d);cs,sn=math.cos(rz),math.sin(rz);V=[(c[0]+a*x*cs-b*y*sn,c[1]+a*x*sn+b*y*cs,c[2]+e*z) for a in(-1,1) for b in(-1,1) for e in(-1,1)]
        o=s.c.obj(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,"set",[("BEVEL",{"width":bev,"segments":3})] if bev else []);
        if bev:
            for p in o.data.polygons:p.use_smooth=True
            q=o.modifiers.new("wn","WEIGHTED_NORMAL")
        return o
    def lathe(s,c,prof,m,n=28):
        V=[(c[0]+r*math.cos(2*math.pi*i/n),c[1]+r*math.sin(2*math.pi*i/n),c[2]+z) for r,z in prof for i in range(n)];return s.c.obj(V,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)],m,"set")
    def text(s,body,loc,rot,size,m,ext=.03):
        cu=bpy.data.curves.new("t",'FONT');cu.body=body;cu.size=size;cu.extrude=ext;cu.bevel_depth=.008;cu.align_x='CENTER';cu.align_y='CENTER';o=bpy.data.objects.new("t",cu);o.location=loc;o.rotation_euler=rot;cu.materials.append(m);s.c.col.objects.link(o);return o
    def wall(s,a,b,h,m):
        L=math.dist(a,b);o=s.c.obj([(*a,0),(*b,0),(*b,h),(*a,h)],[(0,1,2,3)],m,"set",uv=[(0,0),(L,0),(L,h),(0,h)],smooth=False);return o
    def wains(s,a,b,n):# wooden panels low on the wall; n = inward normal
        a,b,n=Vector(a),Vector(b),Vector(n);L=(b-a).length;d=(b-a)/L;rz=math.atan2(d.y,d.x);mid=(a+b)/2
        def bx(p,w,t,z,h,m,bev=.03):q=a+d*p+n*(t/2);s.box((q.x,q.y,z),(w,t,h),m,bev,rz)
        bx(L/2,L,.10,1.6,3.2,s.WD);bx(L/2,L,.26,.2,.4,s.WD);bx(L/2,L,.30,3.25,.16,s.WL,.05);k=int(L/2.1)
        for i in range(k):bx((i+.5)*L/k,L/k-.45,.17,1.75,2.1,s.WL,.06)
    def table(s,x,y,r=1.75,food=True):
        H=2.02;n=72;V=[];F=[];prof=[(0,H),(r*.6,H),(r-.05,H),(r+.01,H-.03),(r+.05,H-.25),(r+.09,H-.7),(r+.12,H-1.15)]
        for k,(q,z) in enumerate(prof):
            for i in range(n):a=2*math.pi*i/n;w=max(0,k-3)*.030*math.sin(a*12+x)+max(0,k-3)*.018*math.sin(a*7);V.append((x+(q+w)*math.cos(a),y+(q+w)*math.sin(a),z))
        F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)];s.c.obj(V,F,s.CL,"set");s.lathe((x,y,0),[(.8,0),(.8,.08),(.2,.2),(.14,.5),(.14,2)],s.WD)
        s.lathe((x,y,H),[(.0,.0),(.16,0),(.16,.03),(.05,.05),(.045,.22),(.1,.26),(.1,.29),(.06,.29)],s.G);s.lathe((x,y,H+.28),[(.055,0),(.055,.42),(0,.43)],mat("F6EFD9",.4,sss=.3));f=mat("FFB45A",.5,emit=22);s.lathe((x,y,H+.72),[(0,0),(.035,.05),(.028,.11),(0,.2)],f,12)
        for a in[.3+i*math.pi/2 for i in range(4)]:
            px,py=x+1.12*math.cos(a),y+1.12*math.sin(a);s.lathe((px,py,H),[(0,.012),(.22,.012),(.38,.05),(.39,.06),(.37,.055),(.22,.03),(0,.03)],s.PL)
            if food:
                s.c.ball((px,py,H+.07),.15,mat(["7A3B1C","B5722E","8E2F22"][int(a)%3],.45,"noise",25,.5),"set",(1.1,.85,.5),12)
                for j in range(4):s.c.ball((px+.13*math.cos(j*1.7),py+.13*math.sin(j*1.7),H+.07),.05,mat(["4F8A35","E2A63A","C23B2A"][j%3],.5),"set",(1,1,.8),8)
            gx,gy=x+1.1*math.cos(a+.45),y+1.1*math.sin(a+.45);s.lathe((gx,gy,H),[(.10,.0),(.10,.015),(.018,.03),(.016,.24),(.09,.30),(.115,.42),(.10,.56),(.09,.56),(.10,.42),(.07,.32),(0,.31)],s.glass,16)
            for q in(-1,1):
                b=a+q*.40;s.box((x+1.12*math.cos(b),y+1.12*math.sin(b),H+.012),(.42,.028,.014),mat("C9CCD2",.2,metal=1),.005,a)
    def chair(s,x,y,rz):
        n0=set(s.c.col.objects);c,n=math.cos(rz),math.sin(rz);P=lambda a,b:(x+a*c-b*n,y+a*n+b*c);RED=mat("7A1A22",.55,"noise",30,.1)
        s.box((*P(0,0),.72),(1.7,1.5,.14),s.WD,.05,rz);s.box((*P(0,-.0),.83),(1.55,1.35,.16),RED,.07,rz)
        for a in(-.75,.75):
            for b in(-.65,.65):s.box((*P(a,b),.35),(.13,.13,.7),s.WD,.02,rz)
            s.box((*P(a,.72),2.0),(.14,.13,2.6),s.WD,.04,rz)
        s.box((*P(0,.72),3.2),(1.65,.15,.3),s.WL,.06,rz);s.box((*P(0,.72),2.25),(1.2,.13,1.3),RED,.06,rz)
        h=bpy.data.objects.new("chair",None);s.c.col.objects.link(h)
        for o in set(s.c.col.objects)-n0-{h}:o.parent=h
        return h
    def pendant(s,x,y,z=7.2,e=170):
        B=mat("1E1B1A",.35,metal=.8);s.c.tube([(x,y,12),(x,y,z+.7)],.025,B,"set");s.lathe((x,y,z),[(.06,.72),(.14,.68),(.20,.5),(.62,.05),(.66,0),(.64,.0),(.60,.05),(.17,.47),(0,.5)],B);s.lathe((x,y,z),[(.655,-.01),(.67,.02),(.655,.04)],s.G);s.c.ball((x,y,z+.12),.17,mat("FFD9A0",.5,emit=14),"set",n=14)
        l=bpy.data.lights.new("p",'SPOT');l.energy=e*6;l.color=(1,.72,.42);l.spot_size=2.2;l.spot_blend=.8;l.shadow_soft_size=.35;o=bpy.data.objects.new("p",l);o.location=(x,y,z-.1);s.c.col.objects.link(o)
    def frame(s,p,n,w,h,i):
        n=Vector(n);rz=math.atan2(n.y,n.x)+math.pi/2;q=Vector(p)+n*.06;s.box(q,(w,.12,h),s.G,.05,rz);q+=n*.035;s.box(q,(w-.3,.12,h-.3),mat(["2F4A44","56324A","3E4A6B","6B4A2A"][i%4],.6,"noise",3,.3,.5),.0,rz)
        q+=n*.07
        if i%2==0:s.c.ball(q,.42,mat("D9A441",.4,"noise",8,.2,.2),"set",(1 if abs(n.y)>.5 else .06,.06 if abs(n.y)>.5 else 1,1),24)
        else:
            for j in range(3):s.c.ball(q+Vector((n.y*(-.35+.35*j),n.x*(-.35+.35*j),-.12+.1*(j%2))),.22,mat(["C23B2A","E2A63A","7FA04A"][j],.5),"set",(1 if abs(n.y)>.5 else .1,.1 if abs(n.y)>.5 else 1,1),16)
    def sconce(s,p,n):
        n=Vector(n);p=Vector(p);s.c.ball(p,.13,s.G,"set",n=12);s.c.tube([p,p+n*.28+Vector((0,0,-.1)),p+n*.38+Vector((0,0,.15))],.035,s.G,"set");q=p+n*.38;s.lathe((q.x,q.y,q.z+.15),[(.12,0),(.16,.1),(.24,.42),(.22,.42),(.10,.05)],mat("FFE2B0",.6,emit=3.5),18)
    def plant(s,x,y):
        s.lathe((x,y,0),[(.0,0),(.45,0),(.60,.9),(.66,.95),(.62,1.0),(.52,.95),(0,.9)],mat("B07B3A",.4,"noise",10,.1));LF=mat("2E6B35",.5,"noise",20,.2,.3)
        for i in range(34):
            a=i*2.4;t=.5+s.R.random()*.9;h=1.6+s.R.random()*1.7;P=[];V=[]
            for j in range(7):u=j/6;q=Vector((x+math.cos(a)*t*u**1.4*1.1,y+math.sin(a)*t*u**1.4*1.1,.9+h*math.sin(u*2.0)));w=.16*math.sin(math.pi*min(1,u*.93+.07))+.01;k=Vector((-math.sin(a),math.cos(a),0))*w;V+=[q-k,q+Vector((0,0,-.03)),q+k]
            s.c.obj(V,[(3*j+e,3*j+e+1,3*j+e+4,3*j+e+3) for j in range(6) for e in(0,1)],LF,"set")
    def build(s):
        g=s.glass=bpy.data.materials.new("glass");g.use_nodes=True;b=g.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(.95,.97,1,1);b.inputs["Roughness"].default_value=.05;b.inputs["Alpha"].default_value=.28;b.inputs["Coat Weight"].default_value=1
        X,Y,Y0,H=15,12,-13,12;B=brick();s.box((0,-.5,-.1),(30,25,.2),carpet(),0)
        for a,b_,n in(((-X,Y),(-2.12,Y),(0,-1)),((2.12,Y),(X,Y),(0,-1)),((-X,Y0),(-X,Y),(1,0)),((X,Y0),(X,Y),(-1,0))):s.wall(a,b_,H,B)
        s.wains((-X,Y),(-2.3,Y),(0,-1));s.wains((2.3,Y),(X,Y),(0,-1));s.wains((-X,Y0),(-X,Y),(1,0));s.wains((X,Y0),(X,Y),(-1,0))
        s.box((0,-.5,H+.1),(30,25,.2),wood("2A170D","45291A",.6),0)
        for y in(-9,-4,1,6,11):s.box((0,y,H-.25),(30,.6,.6),s.WD,.05)
        s.c.obj([(-2.12,Y,6.8),(2.12,Y,6.8),(2.12,Y,H),(-2.12,Y,H)],[(0,1,2,3)],B,'set',uv=[(12.88,6.8),(17.12,6.8),(17.12,H),(12.88,H)],smooth=False);s.door={}
        # swinging kitchen doors
        ST=mat("9AA0A6",.35,metal=.9);D=mat("7E1B24",.45,"noise",14,.05);s.box((0,Y-.12,7.15),(4.9,.35,.45),s.WL,.06)
        for q in(-1,1):
            s.box((q*2.35,Y-.12,3.5),(.45,.35,7),s.WL,.06);n0=set(s.c.col.objects);s.box((q*1.03,Y-.1,3.42),(2.0,.16,6.8),D,.04);s.box((q*1.03,Y-.2,.85),(1.8,.05,1.3),ST,.02);s.box((q*.35,Y-.21,3.3),(.28,.05,.9),ST,.02)
            V=[(q*1.03+.50*math.cos(a)*r,Y-.2-(.05 if r==1 else 0),4.9+.50*math.sin(a)*r) for r in(1.12,1,.9) for a in[2*math.pi*i/32 for i in range(32)]];s.c.obj(V,[(k*32+i,k*32+(i+1)%32,(k+1)*32+(i+1)%32,(k+1)*32+i) for k in(0,1) for i in range(32)],ST,"set")
            s.c.obj([(q*1.03+.46*math.cos(a),Y-.21,4.9+.46*math.sin(a)) for a in[2*math.pi*i/32 for i in range(32)]],[tuple(range(32))],mat("FFE3B5",.4,emit=1.6),"set")
            h=bpy.data.objects.new("hinge",None);h.location=(q*2.06,Y-.1,0);s.c.col.objects.link(h);s.door[q]=h
            for o in set(s.c.col.objects)-n0-{h}:o.parent=h;o.matrix_parent_inverse=mathutils.Matrix.Translation(h.location).inverted()
        s.text("KITCHEN",(0,Y-.33,7.15),(math.pi/2,0,0),.36,s.G)
        s.text("The Golden Pan",(-8.2,Y-.12,8.6),(math.pi/2,0,0),1.05,s.G,.06);s.text("The Golden Pan",(X-.12,1.5,8.7),(math.pi/2,0,-math.pi/2),1.0,s.G,.06)
        for i,(p,n) in enumerate((((-5.6,Y,5.6),(0,-1)),((-11,Y,5.6),(0,-1)),((5.6,Y,5.8),(0,-1)),((11,Y,5.8),(0,-1)),((-X,6,5.8),(1,0)),((-X,-3.5,5.8),(1,0)),((X,6.2,5.6),(-1,0)),((X,-3.6,5.6),(-1,0)))):s.frame(p,(*n,0),2.3,1.8,i)
        for p,n in(((-3.5,Y,5.9),(0,-1)),((3.5,Y,5.9),(0,-1)),((8.3,Y,5.9),(0,-1)),((-8.3,Y,5.9),(0,-1)),((-X,1.2,5.9),(1,0)),((X,1.2,5.9),(-1,0)),((X,-6.5,5.9),(-1,0)),((-X,-6.5,5.9),(1,0))):s.sconce(p,(*n,0))
        for x,y in((-3.9,10.9),(4.0,10.9),(-13.8,10.7),(13.8,10.7)):s.plant(x,y)
        # street side: windows onto the night and the front door
        s.wall((X,Y0),(-X,Y0),H,B);s.wains((X,Y0),(2.2,Y0),(0,1));s.wains((-2.2,Y0),(-X,Y0),(0,1));NI=mat("20304F",.12,emit=.55,coat=.6)
        for x in(-10.2,-5.4,5.4,10.2):
            s.box((x,Y0+.06,5.7),(3.6,.10,3.9),NI,0)
            for q in(-1,0,1):s.box((x+q*1.8,Y0+.16,5.7),(.2,.2,4.1),s.WL,.03)
            for q in(-1,.1,1):s.box((x,Y0+.16,5.7+q*2.0),(3.8,.2,.2),s.WL,.03)
            for q in(-1,1):s.box((x+q*2.25,Y0+.3,5.6),(.75,.22,4.7),mat("6E1420",.85,"diag",9,.8),.08)
            s.c.tube([(x-2.7,Y0+.3,8.0),(x+2.7,Y0+.3,8.0)],.06,s.G,"set")
        s.box((0,Y0+.10,3.5),(3.4,.2,7.0),s.WL,.05);s.box((0,Y0+.18,3.3),(2.7,.16,6.3),s.WD,.05);s.box((0,Y0+.27,4.6),(1.7,.05,2.6),NI,.02);s.c.ball((.95,Y0+.36,3.1),.13,s.G,"set",n=14)
