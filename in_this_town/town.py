"""The town: a colorful blocky set shared by all 20 stories. No characters in here.
Every house is its own object with its origin on the ground, so a story can shrink, stretch or drop it."""
import bpy,math,random
from mathutils import Vector,Matrix
r=math.radians
def srgb(h):return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in[int(h[i:i+2],16)/255 for i in(0,2,4)])+(1,)
_M={}
def mat(h,rough=.6,emit=0,var=0,scale=1.5,metal=0,coat=0):
    k=(h,rough,emit,var,scale,metal,coat)
    if k in _M:return _M[k]
    m=bpy.data.materials.new("t_"+h);m.use_nodes=True;m.diffuse_color=srgb(h);m.roughness=rough;t=m.node_tree;b=t.nodes["Principled BSDF"];c=srgb(h);b.inputs["Base Color"].default_value=c;b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal;b.inputs["Coat Weight"].default_value=coat
    if emit:b.inputs["Emission Color"].default_value=c;b.inputs["Emission Strength"].default_value=emit
    if var: # soft hand-painted color variation
        co=t.nodes.new("ShaderNodeNewGeometry");n=t.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=scale;n.inputs["Detail"].default_value=3;q=t.nodes.new("ShaderNodeValToRGB")
        for e,f,p in zip(q.color_ramp.elements,(1-var,1+var),(.35,.65)):e.color=tuple(min(1,x*f) for x in c[:3])+(1,);e.position=p
        t.links.new(co.outputs["Position"],n.inputs["Vector"]);t.links.new(n.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],b.inputs["Base Color"])
    _M[k]=m;return m
class Mesh:
    """Collects many beveled shapes into one object"""
    def __init__(s):s.V=[];s.F=[];s.I=[];s.S=[];s.ms=[]
    def add(s,V,F,m,smooth=False,M=None):
        o=len(s.V);s.V+=[(M@Vector(v) if M else Vector(v)) for v in V]
        if m not in s.ms:s.ms.append(m)
        i=s.ms.index(m)
        for f in F:s.F.append([o+k for k in f]);s.I.append(i);s.S.append(smooth)
    def box(s,c,z,m,b=.08,rot=None,top=1.0,topy=None):
        """beveled box: center, size, material, bevel; top<1 narrows the upper end"""
        h=[q/2 for q in z];b=min(b,*[q*.95 for q in h]);V=[];ix={};ty=top if topy is None else topy
        for a in(-1,1):
            for e in(-1,1):
                for g in(-1,1):
                    fx,fy=(top,ty) if g>0 else(1,1)
                    for k in range(3):
                        p=[a*h[0]*fx,e*h[1]*fy,g*h[2]]
                        for j,q in enumerate((a,e,g)):
                            if j!=k:p[j]-=q*b
                        ix[a,e,g,k]=len(V);V.append(p)
        F=[];sg=(-1,1)
        for k in range(3):
            i,j=[(1,2),(2,0),(0,1)][k]
            def K(q,u,v):d=[0,0,0];d[k]=q;d[i]=u;d[j]=v;return tuple(d)
            for q in sg:
                f=[ix[(*K(q,u,v),k)] for u,v in((-1,-1),(1,-1),(1,1),(-1,1))];F.append(f if q>0 else f[::-1])
            for u in sg:
                for v in sg: # edge running along axis k
                    f=[ix[(*K(-1,u,v),i)],ix[(*K(1,u,v),i)],ix[(*K(1,u,v),j)],ix[(*K(-1,u,v),j)]];F.append(f if u*v<0 else f[::-1])
        for a in sg:
            for e in sg:
                for g in sg:f=[ix[a,e,g,k] for k in range(3)];F.append(f if a*e*g>0 else f[::-1])
        M=Matrix.Translation(c)
        if rot:M=M@Matrix.Rotation(r(rot[2]),4,'Z')@Matrix.Rotation(r(rot[1]),4,'Y')@Matrix.Rotation(r(rot[0]),4,'X')
        s.add(V,F,m,False,M)
    def cyl(s,c,rad,h,m,n=20,top=1,b=.05,rot=None):
        P=[(0,-h/2),(rad-b,-h/2),(rad,-h/2+b),(rad*top,h/2-b),(max(0,rad*top-b),h/2),(0,h/2)];V=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for q,z in P[1:-1] for i in range(n)];F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]
        M=Matrix.Translation(c)
        if rot:M=M@Matrix.Rotation(r(rot[1]),4,'Y')@Matrix.Rotation(r(rot[0]),4,'X')
        s.add(V,F,m,True,M);s.add(V[:n]+V[3*n:],[tuple(range(n))[::-1],tuple(range(n,2*n))],m,False,M)
    def ball(s,c,q,m,n=20):
        h=n//2;V=[(c[0]+q[0]*math.sin(math.pi*i/h)*math.cos(2*math.pi*j/n),c[1]+q[1]*math.sin(math.pi*i/h)*math.sin(2*math.pi*j/n),c[2]+q[2]*math.cos(math.pi*i/h)) for i in range(h+1) for j in range(n)];s.add(V,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(h) for j in range(n)],m,True)
    def prism(s,c,w,d,h,m,b=0):
        """gable roof, ridge along y"""
        x,y=w/2,d/2;V=[(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)];s.add(V,[(0,1,2),(4,3,5),(1,4,5,2),(3,0,2,5),(0,3,4,1)],m,False,Matrix.Translation(c))
    def make(s,name,col,loc=(0,0,0),rz=0):
        me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in s.V],[],s.F)
        for m in s.ms:me.materials.append(m)
        me.polygons.foreach_set("material_index",s.I);me.polygons.foreach_set("use_smooth",s.S);me.update();o=bpy.data.objects.new(name,me);col.objects.link(o);o.location=loc;o.rotation_euler[2]=r(rz);return o
WIN=lambda:mat("7FD0F6",.12,coat=.6)
WHITE,WOOD,GLASS,DARK=lambda:mat("FFF8EC",.55),lambda:mat("8A5632",.65),lambda:mat("7FD0F5",.12,coat=.6),lambda:mat("2B2D3A",.6)
def window(g,x,y,z,w=2.0,h=2.4,lit=False,shut=None,box=False,seed=0):
    g.box((x,y-.06,z),(w+.5,.34,h+.5),WHITE(),.07);g.box((x,y-.20,z),(w,.16,h),WIN(),.03);g.box((x,y-.27,z),(.13,.14,h),WHITE(),.03);g.box((x,y-.27,z+.1),(w,.14,.13),WHITE(),.03);g.box((x,y-.24,z-h/2-.3),(w+.8,.62,.2),WHITE(),.05)
    if shut:
        for q in(-1,1):
            g.box((x+q*(w/2+.62),y-.10,z),(.72,.2,h+.3),shut,.05)
            for i in range(5):g.box((x+q*(w/2+.62),y-.21,z-h*.4+i*h*.2),(.52,.08,.14),shut,.02)
    if box:
        g.box((x,y-.62,z-h/2-.42),(w+.3,.62,.5),WOOD(),.06);R=random.Random(seed)
        for i in range(7):p=(x-w/2+.05+i*w/6.4,y-.66+R.uniform(-.1,.1),z-h/2-.02+R.uniform(-.05,.08));g.ball(p,(.24,.24,.2),mat("4FA83D",.8),8);g.ball((p[0],p[1]-.1,p[2]+.16),(.14,.14,.12),mat(R.choice(["FF5C8A","FFD23F","FF7A3D","FFFFFF"]),.6),8)
def door(g,x,y,m,h=5.6,w=2.9):
    g.box((x,y-.08,h/2+.4),(w+.7,.4,h+.6),WHITE(),.08);g.box((x,y-.24,h/2+.35),(w,.24,h),m,.05)
    for i in(0,1):g.box((x,y-.37,1.9+i*2.5),(w*.66,.1,1.9 if i==0 else 1.8),m if i==0 else GLASS(),.05)
    g.ball((x+w*.36,y-.46,2.9),(.15,.15,.15),mat("FFC83D",.25,metal=1),12);g.box((x,y-1.0,.2),(w+1.6,2.0,.4),mat("CFC8BC",.8),.08)
def house(col,name,loc,rz,w=11,d=9,floors=2,wall="FF8A5C",roof="C0392B",dr="2E86C1",style="gable",shop=None,lit=False,seed=0):
    """front faces -y before turning"""
    R=random.Random(seed);g=Mesh();fh=6.6;H=fh*floors+.4;W=mat(wall,.75,var=.05);Rf=mat(roof,.7,var=.10,scale=.8);D=mat(dr,.5);y=-d/2;g.box((0,0,.35),(w+.5,d+.5,.7),mat("A9A39A",.85),.1);g.box((0,0,H/2+.3),(w,d,H),W,.12)
    for q in(-1,1):
        for e in(-1,1):
            for i in range(int(H/1.2)):g.box((q*w/2,e*d/2,.95+i*1.2),((.95 if i%2 else .62),(.62 if i%2 else .95),.98),WHITE(),.07)
    g.box((0,0,H+.25),(w+.7,d+.7,.45),WHITE(),.08);dx=0 if shop else R.choice((-1,1))*w*.24
    if shop:
        g.box((0,y-.12,3.0),(w-1.2,.4,4.9),WHITE(),.08)
        for q in(-1,1):g.box((q*(w*.27+.2),y-.28,3.2),(w*.32,.2,4.0),mat("FFE9A8",.25,emit=.35,coat=.4),.04)
        door(g,0,y-.12,D,5.0,2.4);n=9;aw=w/n
        for i in range(n):g.box((-w/2+aw*(i+.5),y-1.35,6.25),(aw*1.0,3.0,.24),mat(shop,.7) if i%2==0 else WHITE(),.05,rot=(24,0,0));g.cyl((-w/2+aw*(i+.5),y-2.68,5.52),aw*.5,.22,mat(shop,.7) if i%2==0 else WHITE(),14,rot=(90,0))
        g.box((0,y-.35,7.75),(w*.72,.4,1.35),D,.1);g.box((0,y-.55,7.75),(w*.66,.1,1.02),WHITE(),.04)
    else:
        door(g,dx,y,D);g.box((dx,y-1.0,6.7),(4.5,2.2,.3),Rf,.08,rot=(14,0,0))
        for q in(-1,1):g.box((dx+q*1.95,y-1.75,3.5),(.3,.3,6.1),WHITE(),.06)
        window(g,-dx*1.02,y,3.9,2.6,2.6,lit,D,True,seed)
    for f in range(1,floors):
        for i,x in enumerate((-w*.27,w*.27) if w<13 else(-w*.33,0,w*.33)):window(g,x,y,f*fh+4.1,1.9,2.5,lit and R.random()<.7,D if w<13 else None,(f+i)%2==0,seed+i)
    for q in(-1,1): # side windows
        for f in range(floors):g.box((q*(w/2+.05),0,f*fh+4.0),(.3,2.4,2.9),WHITE(),.07);g.box((q*(w/2+.17),0,f*fh+4.0),(.16,1.9,2.4),WIN(),.03)
    z=H+.45
    if style=="gable":
        h=w*.42;g.prism((0,0,z),w-.2,d-.1,h-.3,W);a=math.degrees(math.atan2(h,w/2));L=math.hypot(h,w/2)+1.0
        for q in(-1,1):
            n=8
            for i in range(n):
                u=(i+.5)/n;cx=q*(w/2+.75)*(1-u)+q*.05;cz=z-.45+(h+.65)*u+.15;k=8
                for j in range(k):g.box((cx,-d/2-.55+(d+1.1)*(j+.5)/k,cz+.05),(L/n+.32,(d+1.1)/k-.05,.32),Rf,.08,rot=(0,q*(a+5),0))
        g.box((0,0,z+h+.32),(.8,d+1.5,.5),Rf,.14);g.cyl((0,y-.02,z+h*.42),.95,.3,WHITE(),20,rot=(90,0));g.cyl((0,y-.14,z+h*.42),.7,.2,GLASS(),20,rot=(90,0))
        g.box((w*.25,d*.15,z+h*.85),(1.5,1.5,3.6),mat("B5543C",.85,var=.1),.08);g.box((w*.25,d*.15,z+h*.85+1.85),(1.9,1.9,.4),WHITE(),.06)
    elif style=="hip":
        for i in range(6):u=i/6;g.box((0,0,z+.45+i*.82),((w+1.6)*(1-u*.82),(d+1.6)*(1-u*.82),.86),Rf,.16,top=.94)
        g.ball((0,0,z+5.6),(.45,.45,.6),mat("FFC83D",.25,metal=1),14)
    else:
        for q in(-1,1):g.box((0,q*(d/2),z+.7),(w+.5,.55,1.5),W,.1);g.box((q*(w/2),0,z+.7),(.55,d+.5,1.5),W,.1)
        g.box((0,0,z+.05),(w,d,.2),mat("8D8F98",.9),.03);g.box((w*.2,0,z+1.1),(2.2,2.2,1.8),mat("D5D9DE",.5),.1);g.cyl((-w*.25,d*.1,z+2.4),1.4,2.8,WOOD(),18);g.cyl((-w*.25,d*.1,z+4.2),1.6,1.0,Rf,18,top=.1)
        for i in range(int(w/1.3)):g.box((-w/2+.8+i*1.3,y-.1,z+1.65),(.75,.6,.5),WHITE(),.08)
    return g.make(name,col,loc,rz)
def town_hall(col,loc,time=(10,8)):
    g=Mesh();W=mat("FFF1D0",.75,var=.04);A=mat("F2B544",.6);Rf=mat("2A8C82",.6,var=.08);g.box((0,0,.6),(30,16,1.2),mat("CFC8BC",.85),.12)
    for i in range(4):g.box((0,-8.6-i*.8,.95-i*.27),(15-i*.0,1.1,.36),mat("E4DDD0",.8),.06)
    g.box((0,0,7.2),(27,13,12),W,.15);g.box((0,0,13.5),(28.4,14.4,.8),WHITE(),.12);g.box((0,0,14.5),(26,12,1.4),Rf,.2,top=.94)
    for x in(-6,-2.1,2.1,6):g.cyl((x,-8,6.4),.72,10.4,WHITE(),24,top=.88);g.box((x,-8,1.4),(1.9,1.9,.5),WHITE(),.08);g.box((x,-8,11.8),(1.9,1.9,.5),WHITE(),.08)
    g.box((0,-7.6,12.7),(15.4,3.6,1.3),A,.12);g.prism((0,-7.6,13.3),16.4,3.8,3.4,WHITE());g.prism((0,-7.75,13.55),13.6,3.8,2.5,Rf);door(g,0,-6.5,mat("B03A2E",.5),7.2,4.2)
    for x in(-10.2,10.2):window(g,x,-6.5,5,2.8,4,False,Rf,True,3);window(g,x,-6.5,10.4,2.4,1.8)
    g.box((0,0,19.6),(7.4,7.4,10),W,.15);g.box((0,0,24.9),(8.6,8.6,.8),WHITE(),.12)
    for i in range(6):u=i/6;g.box((0,0,25.8+i*1.15),(8.4*(1-u*.9),8.4*(1-u*.9),1.2),Rf,.18,top=.9)
    g.cyl((0,0,34),.12,3.2,mat("FFC83D",.25,metal=1),10);g.box((.95,0,35),(1.8,.1,1.1),mat("FF4D4D",.6),.03)
    for q,a in((0,0),(1,90),(-1,-90)):
        g.cyl((3.8*q,-3.8 if q==0 else 0,20.8),2.7,.4,A,32,rot=(90,0) if q==0 else (0,90));g.cyl((3.95*q,-3.95 if q==0 else 0,20.8),2.3,.3,WHITE(),32,rot=(90,0) if q==0 else (0,90))
    for i in range(12):a=r(30*i);g.box((1.9*math.sin(a),-4.13,20.8+1.9*math.cos(a)),(.16,.1,.42),DARK(),.02,rot=(0,math.degrees(a),0))
    for v,L,w in((time[0]*30+time[1]*2.5,1.1,.24),(time[1]*30,1.7,.16)):a=r(v);g.box((L/2*math.sin(a),-4.2,20.8+L/2*math.cos(a)),(w,.1,L),DARK(),.03,rot=(0,v,0))
    return g.make("TownHall",col,loc)
def tree(col,loc,k=1,kind=0,seed=0):
    R=random.Random(seed);g=Mesh();g.cyl((0,0,1.8*k),.5*k,3.6*k,mat("8B5A35",.9,var=.12),10,top=.75)
    if kind==0:
        C=mat(R.choice(["5CC24A","49B04B","7ACB3F"]),.8,var=.08)
        for x,y,z,s in((0,0,4.9,4.6),(1.3,.4,6.6,3.1),(-1.1,-.5,6.9,2.8),(.1,.2,8.2,2.4)):g.box((x*k,y*k,z*k),(s*k,s*k,s*.82*k),C,.55*k,rot=(0,0,R.uniform(0,40)))
    elif kind==1:
        C=mat("2FA37A",.8,var=.08)
        for i in range(4):g.box((0,0,(3.6+i*1.9)*k),((5-i*1.15)*k,(5-i*1.15)*k,1.9*k),C,.3*k,top=.55,rot=(0,0,i*17))
    else:
        C=mat(R.choice(["FF8FB8","FFA94D"]),.8,var=.08)
        for x,y,z,s in((0,0,5.2,4.4),(1.2,.3,6.8,2.9),(-1.2,-.3,6.6,2.7)):g.box((x*k,y*k,z*k),(s*k,s*k,s*.8*k),C,.55*k,rot=(0,0,R.uniform(0,40)))
    return g.make("Tree",col,loc,R.uniform(0,360))
def lamp(col,loc,lit=False):
    g=Mesh();M=mat("30455C",.45);g.cyl((0,0,.4),.55,.8,M,12);g.cyl((0,0,4.8),.16,8.4,M,10);g.box((0,0,9.1),(1.0,1.0,.25),M,.05);g.box((0,0,9.9),(.95,.95,1.4),mat("FFE08A",.3,emit=.6),.12);g.box((0,0,10.8),(1.4,1.4,.4),M,.1,top=.5);return g.make("Lamp",col,loc)
def pole(col,loc):
    g=Mesh();W=mat("7A5134",.9,var=.1);g.cyl((0,0,8),.32,16,W,12,top=.8);g.box((0,0,14.6),(6,.32,.36),W,.05)
    for x in(-2.6,-1.3,1.3,2.6):g.cyl((x,0,15),.14,.5,mat("9FD8E8",.3),8)
    return g.make("Pole",col,loc)
def car(col,loc,rz,c="FF5252",bus=False):
    g=Mesh();P=mat(c,.28,coat=.7);T=mat("22242C",.8);L,W,H=(19,6,7.2) if bus else(9.4,4.8,2.3)
    if bus:
        g.box((0,0,4.6),(W,L,H-1),P,.4);g.box((0,0,4.1),(W+.08,L-.6,.4),DARK(),.04);g.box((0,-L/2-.02,5.9),(W-1,.2,2.4),GLASS(),.08);g.box((0,-L/2-.05,7.6),(3.4,.2,.7),mat("FFF3C4",.4,emit=.8),.05)
        for q in(-1,1):
            for i in range(6):g.box((q*(W/2+.02),-L/2+2.6+i*2.75,5.9),(.16,2.1,2.0),GLASS(),.06)
    else:
        g.box((0,0,1.75),(W,L,1.9),P,.4);g.box((0,.5,3.35),(W*.9,L*.52,1.7),P,.35,top=.86);g.box((0,.5,3.35),(W*.93,L*.40,1.1),GLASS(),.12,top=.93);g.box((0,.5,3.35),(W*.72,L*.545,1.1),GLASS(),.12,top=.93)
    y=L/2;hl=2.6 if bus else 1.9
    for q in(-1,1):
        g.cyl((q*W*.33,-y,hl),.42,.25,mat("FFF7D6",.2,emit=1.2),16,rot=(90,0));g.box((q*W*.35,y,hl),(.8,.2,.45),mat("FF3B30",.3,emit=.6),.05)
        for e in(-1,1):g.cyl((q*(W/2-.12),e*L*.31,1.05),1.05,.75,T,22,b=.14,rot=(0,90));g.cyl((q*(W/2+.27),e*L*.31,1.05),.55,.1,mat("DfE3E8",.3,metal=.6),18,rot=(0,90))
        g.box((0,q*(y+.05),1.15),(W*.96,.5,.5),mat("DFE3E8",.3,metal=.6),.12)
    return g.make("Bus" if bus else "Car",col,loc,rz)
def fence(col,a,b):
    a,b=Vector(a),Vector(b);L=(b-a).length;n=int(L/.95);g=Mesh();W=WHITE()
    for i in range(n+1):g.box((i*L/n,0,1.25),(.5,.18,2.3),W,.05);g.box((i*L/n,0,2.5),(.35,.18,.35),W,.02,rot=(0,45,0))
    for z in(.9,1.9):g.box((L/2,.14,z),(L+.3,.14,.28),W,.03)
    return g.make("Fence",col,a,math.degrees(math.atan2((b-a).y,(b-a).x)))
def cloud(col,loc,k=1,seed=0):
    R=random.Random(seed);g=Mesh();m=mat("FFFFFF",.9,emit=.35)
    for i in range(6):s=R.uniform(3,6);g.box(((i-2.5)*3+R.uniform(-1,1),R.uniform(-1.5,1.5),R.uniform(0,1.8)+(2.2 if i in(2,3) else 0)),(s*1.35,s,s*.85),m,1.1)
    o=g.make("Cloud",col,loc);o.scale=(k,)*3;o.visible_shadow=False;return o
LOTS=[("E8604C","7A3B2E","FFD166","gable",2,None),("FFC145","D1495B","2A9D8F","flat",2,"E8505B"),("6FC3DF","34568B","FF6F59","hip",2,None),("F78FB3","A23B72","FFFFFF","gable",3,None),("8BD17C","2F6B4F","F4A259","flat",3,"2A9D8F"),("B79CED","5A3E99","FFD166","gable",2,None),("FF9F5A","B0413E","3D7EA6","hip",3,None),("5BC0BE","25506B","FF5E5B","flat",2,"FFB703"),("FFE08A","D9792B","5A8F3C","gable",2,None),("F26D85","6B2D5C","FFE8A3","hip",2,None)]
class Town:
    """time: day, sunset, night or storm"""
    def __init__(s,time="day"):
        s.col=C=bpy.data.collections.new("Town");bpy.context.scene.collection.children.link(C);lit=time in("night","sunset","storm");s.time=time;R=random.Random(4);s.houses=[];s.trees=[];s.cars=[];s.clouds=[]
        g=Mesh();G=mat("7BC950",.95,var=.10,scale=.12);g.box((0,60,-1),(420,420,2),G,.1);g.box((0,42,.02),(15,190,.12),mat("5B6070",.9,var=.06,scale=.5),.03);g.box((0,96,.03),(90,26,.14),mat("5B6070",.9,var=.06,scale=.5),.03)
        for q in(-1,1):
            g.box((q*10.6,16,.12),(6.2,134,.4),mat("E9DFCF",.9,var=.04,scale=.6),.08);g.box((q*7.55,16,.14),(.55,134,.46),mat("CFC8BC",.85),.08)
            for i in range(33):g.box((q*10.6,-49+i*4,.33),(6.0,.07,.03),mat("CDBFA9",.95),.01)
        for i in range(24):g.box((0,-48+i*5.6,.09),(.42,2.8,.05),mat("FFF6D8",.8),.02)
        for i in range(7):g.box((-5.6+i*1.87,76,.10),(1.1,5,.05),mat("FFFFFF",.8),.02)
        g.make("Ground",C)
        for i in range(12):
            q=-1 if i%2 else 1;k=i//2;w,rf,dr,st,fl,sh=LOTS[(i*3+k)%10];hw=(11,12.5,10.5)[i%3];y=-26+k*17.5+(3 if q<0 else 0);s.houses.append(house(C,f"House{i}",(q*(20+(i%3)*.4),y,0),-q*90,hw,9.5,fl,w,rf,dr,st,sh,lit,i))
        for i in range(14):
            q=-1 if i%2 else 1;k=i//2;w,rf,dr,st,fl,sh=LOTS[(i*7+3)%10];s.houses.append(house(C,f"Back{i}",(q*(41+R.uniform(-2,3)),-20+k*17+R.uniform(-2,2),0),-q*90,11,9,2+(i%3==0),w,rf,dr,st,None,lit,20+i))
        s.hall=town_hall(C,(0,122,0))
        for i in range(8):
            q=-1 if i%2 else 1;w,rf,dr,st,fl,sh=LOTS[(i*3+1)%10];s.houses.append(house(C,f"Far{i}",(q*(27+(i//2)*14),124+R.uniform(-2,5),0),0,11.5,9,2+(i%3==1),w,rf,dr,st,sh,lit,50+i))
        for i in range(14):q=-1 if i%2 else 1;s.trees.append(tree(C,(q*12.4,-34+(i//2)*17.5+(3 if q<0 else 0)-.4,.3),.72,(0,2,0,1)[i%4],i))
        for i in range(60):q=-1 if i%2 else 1;s.trees.append(tree(C,(q*R.uniform(52,95),R.uniform(-30,150),0),R.uniform(.9,1.7),R.choice((0,0,1,1,2)),100+i))
        for i in range(12):s.trees.append(tree(C,(R.uniform(-90,90),R.uniform(140,165),0),R.uniform(1.2,1.9),R.choice((0,1,1)),200+i))
        g=Mesh() # hills
        for i in range(13):a=i/12;h=R.uniform(16,34);g.box((-190+a*380,205+R.uniform(-12,18),h/2-3),(58,46,h),mat(R.choice(["8FD16A","6FBF63","A5DB78"]),.95,var=.06,scale=.05),7,top=.5,rot=(0,0,R.uniform(-14,14)))
        g.make("Hills",C)
        for i in range(10):q=-1 if i%2 else 1;lamp(C,(q*8.7,-36+(i//2)*25,.3),lit)
        for y in(-14,30,66):pole(C,(-13.6,y,0))
        for q,y,c in((-1,-9,"FF5252"),(1,18,"3DA5F4"),(-1,46,"FFC93C"),(1,62,"FFFFFF")):s.cars.append(car(C,(q*4.9,y,.08),0 if q<0 else 180,c))
        for i in range(9):s.clouds.append(cloud(C,(-120+i*30+R.uniform(-8,8),R.uniform(150,215),R.uniform(52,92)),R.uniform(1.2,2.2),i))
        g=Mesh() # small street things
        for q,y in((1,3),(-1,24),(1,40)):
            g.box((q*13,y,1.55),(1.4,4.6,.28),WOOD(),.06);g.box((q*13.75,y,2.7),(.28,4.6,1.5),WOOD(),.06)
            for e in(-1,1):g.box((q*13.1,y+e*1.8,.9),(1.4,.3,1.2),DARK(),.05)
        for q,y in((-1,-3),(1,28)):g.cyl((q*8.8,y,1.2),.55,2.0,mat("E63946",.4,coat=.4),14);g.ball((q*8.8,y,2.35),(.55,.55,.45),mat("E63946",.4,coat=.4),14);g.cyl((q*8.8,y,1.6),.25,1.6,mat("FFC83D",.35,metal=.8),10,rot=(0,90))
        g.box((13.2,-6,2.0),(1.9,1.7,2.8),mat("2F6FDE",.4,coat=.4),.3);g.box((12.24,-6,2.7),(.1,1.1,.22),DARK(),.03);g.make("Street",C);s.light(time)
    def light(s,time):
        """day, sunset, night or storm; can change from shot to shot"""
        sc=bpy.context.scene;s.time=time;top,low,st,sun,en,rot={"day":("3FA0F5","CFEFFF",1.0,"FFF0D2",4.2,(48,0,-38)),"sunset":("5B5FC7","FFB27A",.8,"FF9F55",4.0,(74,0,-52)),"night":("0B1238","33488F",.75,"8FA8FF",1.2,(50,0,35)),"storm":("3B4356","77839A",.7,"B9C6DD",.9,(40,0,20))}[time]
        if not hasattr(s,"ramp"):
            w=bpy.data.worlds.new("Sky");sc.world=w;w.use_nodes=True;t=w.node_tree;s.bg=t.nodes["Background"];c=t.nodes.new("ShaderNodeTexCoord");x=t.nodes.new("ShaderNodeSeparateXYZ");q=t.nodes.new("ShaderNodeValToRGB");s.ramp=q.color_ramp.elements;s.ramp[0].position,s.ramp[1].position=.0,.42
            t.links.new(c.outputs["Generated"],x.inputs[0]);t.links.new(x.outputs[2],q.inputs[0]);t.links.new(q.outputs[0],s.bg.inputs[0]);l=bpy.data.lights.new("Sun",'SUN');l.angle=r(1.5);s.sun=bpy.data.objects.new("Sun",l);s.col.objects.link(s.sun);sc.view_settings.view_transform='Standard'
        s.ramp[0].color,s.ramp[1].color=srgb(low),srgb(top);s.bg.inputs[1].default_value=st;sc.world.color=[.35*a+.65*b for a,b in zip(srgb(low)[:3],srgb(top)[:3])];sc.view_settings.exposure=(dict(day=.75,sunset=.45,night=-.25,storm=.1)[time] if sc.render.engine=='BLENDER_WORKBENCH' else -.12);s.sun.data.color=srgb(sun)[:3];s.sun.data.energy=en;s.sun.rotation_euler=[r(a) for a in rot]
        on=time!="day";c=srgb("FFD66B") if on else srgb("7FD0F6");m=WIN();b=m.node_tree.nodes["Principled BSDF"];m.diffuse_color=c;b.inputs["Base Color"].default_value=c;b.inputs["Emission Color"].default_value=c;b.inputs["Emission Strength"].default_value=1.6 if on else 0
        mat("FFE08A",.3,emit=.6).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=5 if on else .6
