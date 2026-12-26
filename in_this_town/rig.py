"""Stand-in figures with full joints and a simple face. The look lives only in Figure.build(), so real characters
made from the reference pictures can replace it without touching any animation."""
import bpy,math
from mathutils import Matrix,Vector
from town import Mesh,mat
r=math.radians;T=Matrix.Translation
def R(x=0,y=0,z=0):return Matrix.Rotation(r(z),4,'Z')@Matrix.Rotation(r(y),4,'Y')@Matrix.Rotation(r(x),4,'X')
FAR=T((0,0,-4000))
ROLE={"Leo":("2D9CDB","kid"),"Mia":("F2699C","kid"),"Mom":("9B5DE5","adult"),"Grandpa":("8A9A5B","adult"),"Mayor":("D9A21B","wide"),"Officer":("2B4C9B","adult"),"Cashier":("EF5B5B","adult"),"Baker":("E8DCC8","wide"),"Dentist":("4CC9C0","adult"),"Teacher":("A0673C","adult"),"Principal":("3A3F55","tiny"),"Stranger":("2B2B30","tall"),"RichGuy":("C9971C","adult"),"Villain":("6C2BD9","tall"),"Biscuit":("C98A4B","dog"),"Dog":("8F6B4A","dog"),"Monster":("3F8F7A","monster"),"Other":("C95F8A","kid")}
SIZE=dict(kid=.80,adult=1.0,wide=1.0,tiny=.55,tall=1.18,dog=.92,monster=1.9)
EXTRA=["7FB069","E6AA68","CA3C25","5C80BC","9A7AA0","4D9078","D17A22","B4436C","86BBD8","6D6875","84A98C","E07A5F"]
class Figure:
    def __init__(s,name,col,shadow=False):
        s.name=name;s.col=col;base=name.split("#")[0];s.color,s.kind=ROLE.get(base,(EXTRA[(int(base[1:]) if base[1:].isdigit() else 0)%12],"adult" if base[0]=="E" else "kid"));s.size=SIZE[s.kind];s.shadow=shadow;s.o={};s.build();s.hide()
    def part(s,k,g):o=g.make(f"{s.name}.{k}",s.col);o.matrix_world=FAR;s.o[k]=o
    def build(s):
        SK,C,D,K=mat("C9CDD3",.7),mat(s.color,.75),mat("5A606B",.8),mat("1E2026",.5);w=1.3 if s.kind=="wide" else 1.0
        if s.shadow:SK=C=D=K=mat("11121A",1)
        if s.kind in("dog","monster"):SK=C;D=C
        s.w=w;g=Mesh();g.box((0,0,1.0),(2.0*w,1.05*w,2.0),C,.12)
        s.part("chest",g);g=Mesh();g.box((0,0,.62),(1.3,1.25,1.25),SK,.3)
        if s.kind=="dog":
            g.box((0,-.75,.42),(.75,.6,.5),mat("F0DFC4",.8),.14);g.box((0,-1.05,.62),(.3,.16,.22),K,.06)
            for q in(-1,1):g.box((q*.72,.05,.85),(.28,.5,.95),mat("5E4028",.8),.1)
        if s.kind=="monster":
            for q in(-1,1):g.box((q*.5,.1,1.5),(.26,.26,.7),mat("F3E9D2",.6),.08,top=.3)
        s.part("head",g)
        for q,sd in((1,"L"),(-1,"R")):
            g=Mesh();g.box((0,0,-.45),(.9,.95,1.1),C,.12);s.part("uarm"+sd,g);g=Mesh();g.box((0,0,-.42),(.88,.93,1.0),C,.1);g.box((0,0,-.98),(.7,.75,.36),SK,.12);s.part("larm"+sd,g)
            g=Mesh();g.box((0,0,-.5),(.97*w,1.0,1.1),D,.1);s.part("uleg"+sd,g);g=Mesh();g.box((0,0,-.45),(.95*w,.98,1.0),D,.1);g.box((0,-.1,-.9),(.98*w,1.2,.3),K,.08);s.part("lleg"+sd,g)
        if s.shadow:
            s.root=bpy.data.objects.new(s.name+".root",None);s.col.objects.link(s.root)
            for o in s.o.values():o.parent=s.root
            return
        if s.kind!="dog" or s.name=="Biscuit":
            c=bpy.data.curves.new("tag",'FONT');c.body=s.name.split("#")[0].upper() if s.name.split("#")[0] in ROLE else "";c.align_x=c.align_y='CENTER';c.size=.42 if len(c.body)<7 else .30;c.extrude=.01;c.materials.append(mat("FFFFFF",.6));o=bpy.data.objects.new("tag",c);s.col.objects.link(o);s.o["tag"]=o
        for q,sd in((1,"L"),(-1,"R")):
            g=Mesh();g.box((0,0,0),(.2,.1,.3),K,.05);s.part("eye"+sd,g);g=Mesh();g.box((0,-.05,0),(.06,.02,.08),mat("FFFFFF",.5),.01);s.part("glint"+sd,g);g=Mesh();g.box((0,0,0),(.32,.1,.08),K,.03);s.part("brow"+sd,g);g=Mesh();g.box((0,0,0),(.16,.08,.07),K,.03);s.part("lip"+sd,g)
        g=Mesh();g.box((0,0,0),(1,.08,1),mat("3A1114",.6),.02);s.part("mouth",g)
    def hide(s):
        if s.shadow:
            if hasattr(s,"root"):s.root.matrix_world=FAR
        else:
            for o in s.o.values():o.matrix_world=FAR
        s.on=False
    def pose(s,M,j,face):
        """M: world matrix of the feet; j: joint angles; face: expression numbers"""
        M0=M;M=Matrix() if s.shadow else M;g=j.get;S=Matrix.Scale(s.size*g("size",1),4);sx=Matrix.Diagonal((g("fat",1),g("fat",1),g("tall",1),1));M=M@S@sx;w=s.w;J=s.J={}
        J["hips"]=M@T((0,g("dy",0),2.05+g("dz",0)))@R(g("hx",0),g("hy",0),g("hz",0));J["chest"]=J["hips"]@R(g("cx",0),g("cy",0),g("cz",0));hs=g("hs",1)
        J["head"]=J["chest"]@T((0,0,2.0+g("neck",0)))@R(g("nx",0),g("ny",0),g("nz",0))@Matrix.Scale(hs,4)
        for q,sd in((1,"L"),(-1,"R")):
            J["uarm"+sd]=J["chest"]@T((q*(1.0*w+.47),0,1.62))@R(0,-q*g("o"+sd,4),0)@R(-g("f"+sd,0),0,0)@R(0,0,q*g("t"+sd,0));J["larm"+sd]=J["uarm"+sd]@T((0,0,-.95))@R(-g("e"+sd,6),0,0);J["hand"+sd]=J["larm"+sd]@T((0,0,-1.0))
            J["uleg"+sd]=J["hips"]@T((q*.51*w,0,.02))@R(-g("l"+sd,0),-q*g("s"+sd,0),0);J["lleg"+sd]=J["uleg"+sd]@T((0,0,-1.02))@R(g("k"+sd,0),0,0)
        if s.shadow: # flattening needs a parent, because objects cannot store a skewed matrix themselves
            s.root.matrix_world=M0
            for k,o in s.o.items():o.matrix_basis=J[k]
            s.on=True;return
        for k,o in s.o.items():
            if k in J:o.matrix_world=J[k]
        s.on=True
        if s.shadow:return
        if "tag" in s.o:s.o["tag"].matrix_world=J["chest"]@T((0,-.54*w,1.25))@R(90)
        f=face.get;H=J["head"];Z=-.64;dx,dz=f("lx",0)*.07,f("lz",0)*.06
        for q,sd in((1,"L"),(-1,"R")):
            if f("none",0):
                for k in("eye","glint","brow"):s.o[k+sd].matrix_world=FAR
                continue
            es=f("eye",1);E=H@T((q*.29+dx,Z,.72+dz));s.o["eye"+sd].matrix_world=E@Matrix.Diagonal((es**.5,1,max(.10,es*(1-f("blink",0))),1));s.o["glint"+sd].matrix_world=E@T((.04,-.01,.07*es))@Matrix.Scale(max(.01,1-f("blink",0)) if es>.5 else .01,4)
            s.o["brow"+sd].matrix_world=H@T((q*.29,Z,min(1.08,1.0+f("brow",0)*.12+max(0,es-1)*.1)))@R(0,-q*f("ang",0)*28,0)
        if f("nomouth",0):
            for k in("mouth","lipL","lipR"):s.o[k].matrix_world=FAR
            return
        mw,mh=.30*f("wide",1),max(.055,f("open",0)*.42);c=f("smile",0) if f("open",0)<.45 or f("smile",0) else -9;s.o["mouth"].matrix_world=H@T((0,Z,.33-mh*.25))@Matrix.Diagonal((mw,1,mh,1))
        for q,sd in((1,"L"),(-1,"R")):s.o["lip"+sd].matrix_world=FAR if c==-9 else H@T((q*(mw/2+.04),Z,.33+c*.055))@R(0,-q*c*38,0)
# ---- ready-made moves: time -> (joints, face)
sn,cs=lambda x:math.sin(x),lambda x:math.cos(x)
def _walk(t,v=1.0,a=30):p=t*7.5*v;return dict(lL=sn(p)*a,lR=-sn(p)*a,kL=max(0,-cs(p))*a*1.2,kR=max(0,cs(p))*a*1.2,fL=-sn(p)*a*.9,fR=sn(p)*a*.9,dz=abs(sn(p))*.08,cz=sn(p)*5),{}
MOVES={
"walk":lambda t:_walk(t),"run":lambda t:(lambda j:({**j[0],"cx":14,"eL":80,"eR":80,"dz":abs(sn(t*13))*.22},{"open":.25}))(_walk(t,1.75,52)),"slow":lambda t:_walk(t*.12+.25,1,32),
"wave":lambda t:(dict(oR=150+sn(t*11)*16,eR=20,ny=-6),{"smile":1}),"point":lambda t:(dict(fR=92,eR=2,oR=2),{}),"pointL":lambda t:(dict(fL=92,eL=2),{}),"pointback":lambda t:(dict(fR=-60,oR=30,eR=0),{}),
"wide":lambda t:(dict(oL=88+sn(t*5)*5,oR=88-sn(t*5)*5,eL=4,eR=4),{}),"up":lambda t:(dict(oL=158+sn(t*13)*8,oR=158-sn(t*13)*8,eL=8,eR=8),{}),"front":lambda t:(dict(fL=88,fR=88,eL=4,eR=4),{}),
"shrug":lambda t:(dict(fL=38,fR=38,eL=78,eR=78,oL=38,oR=38,ny=8,neck=-.08),{"brow":1}),"cross":lambda t:(dict(fL=48,fR=48,eL=92,eR=92,tL=-52,tR=-52,oL=0,oR=0),{}),"hips":lambda t:(dict(oL=48,oR=48,eL=70,eR=70,tL=-70,tR=-70),{}),
"phone":lambda t:(dict(fR=56,eR=84,tR=-28,nx=20+sn(t*2)*2),{"lz":-1}),"call":lambda t:(dict(fR=70,eR=128,oR=22,nz=sn(t*3)*9),{"open":abs(sn(t*9))*.5}),"type":lambda t:(dict(fL=50,fR=50,eL=62+sn(t*23)*7,eR=62-sn(t*19)*7,tL=-22,tR=-22,nx=16),{"lz":-1}),
"hold":lambda t:(dict(fL=52,fR=52,eL=52,eR=52,tL=-16,tR=-16),{}),"offer":lambda t:(dict(fR=78,eR=14),{}),"chin":lambda t:(dict(fR=54,eR=118,tR=-38,fL=30,eL=90,tL=-60,ny=7),{}),"write":lambda t:(dict(fL=48,eL=70,tL=-25,fR=48+sn(t*15)*3,eR=68+sn(t*21)*6,tR=-28,nx=18),{"lz":-1}),
"dance":lambda t:(dict(hz=sn(t*7)*22,hy=sn(t*7)*7,dz=abs(sn(t*7))*.3,oL=110+sn(t*7)*50,oR=110-sn(t*7)*50,eL=50,eR=50,lL=max(0,sn(t*7))*38,lR=max(0,-sn(t*7))*38,kL=max(0,sn(t*7))*50,kR=max(0,-sn(t*7))*50,ny=sn(t*7)*12),{"smile":1,"open":.35}),
"twerk":lambda t:(dict(cx=48,hx=-14+sn(t*17)*16,dz=-.35,lL=38,lR=38,kL=46,kR=46,sL=14,sR=14,fL=38,fR=38,eL=28,eR=28,nx=-42),{}),"ballet":lambda t:(dict(hz=t*330,oL=150,oR=150,eL=38,eR=38,lR=22,sR=28,kR=84,dz=.12),{}),
"flap":lambda t:(dict(oL=52+sn(t*12)*34,oR=52+sn(t*12)*34,eL=66,eR=66,dz=abs(sn(t*6))*.25,lL=max(0,sn(t*6))*50,kL=max(0,sn(t*6))*70,lR=max(0,-sn(t*6))*50,kR=max(0,-sn(t*6))*70,neck=sn(t*12)*.1),{}),
"jump":lambda t:(dict(dz=abs(sn(t*6.2))*.95,oL=130,oR=130,kL=22,kR=22),{"smile":1,"open":.6}),"clap":lambda t:(dict(fL=64,fR=64,eL=48,eR=48,tL=-20-sn(t*20)*16,tR=-20-sn(t*20)*16),{"smile":1,"open":.35}),"flail":lambda t:(dict(oL=95+sn(t*17)*55,oR=95+sn(t*15+1)*55,fL=sn(t*13)*50,fR=sn(t*16)*50,lL=sn(t*15)*38,lR=-sn(t*15)*38,kL=28,kR=28),{"open":1,"eye":1.4}),
"sit":lambda t:(dict(dz=-.98,lL=88,lR=88,kL=86,kR=86,fL=24,fR=24,eL=48,eR=48),{}),"cross-sit":lambda t:(dict(dz=-1.55,lL=72,lR=72,sL=36,sR=36,kL=118,kR=118),{}),"kneel":lambda t:(dict(dz=-1.0,lL=84,kL=88,lR=-6,kR=88),{}),"beg":lambda t:(dict(dz=-1.03,lL=0,lR=0,kL=90,kR=90,fL=62,fR=62,eL=100,eR=100),{"brow":1,"ang":-1}),
"lie":lambda t:(dict(hx=-90,dz=-1.5),{}),"fly":lambda t:(dict(hx=78,fL=172,fR=20,eL=2,eR=2,nx=-62,dz=sn(t*3)*.15),{"smile":1}),"hang":lambda t:(dict(oL=22+sn(t*3)*8,oR=22-sn(t*3)*8,lL=sn(t*3.4)*16,lR=-sn(t*3.4)*16,kL=16,kR=16,hy=sn(t*1.7)*7),{}),"hangup":lambda t:(dict(fR=178,eR=0,lL=sn(t*3.4)*16,lR=-sn(t*3.4)*16,kL=16,kR=16,hy=sn(t*1.7)*8),{}),
"tip":lambda t:(dict(cx=12,lL=14+sn(t*9)*26,lR=14-sn(t*9)*26,kL=24,kR=24,fL=60,fR=60,eL=92,eR=92,nz=sn(t*4)*24),{}),"climb":lambda t:(dict(fL=140+sn(t*8)*24,fR=140-sn(t*8)*24,eL=40,eR=40,lL=40+sn(t*8)*28,lR=40-sn(t*8)*28,kL=64,kR=64),{}),"tense":lambda t:(dict(oL=16,oR=16,eL=22,eR=22,neck=-.12,cx=-3,hy=sn(t*40)*.7),{"eye":1.35}),
"sneeze":lambda t:(dict(cx=34*max(0,1-abs(t-.35)/.16)-14*max(0,1-abs(t-.1)/.2),nx=26*max(0,1-abs(t-.35)/.2)-20*max(0,1-abs(t-.08)/.2),fL=40,eL=80,fR=40,eR=80),{"blink":1 if t<.6 else 0,"open":.9 if .2<t<.6 else .2}),"meter":lambda t:(dict(nx=-26,cx=-6),{"lz":1}),"headdown":lambda t:(dict(nx=34,cx=9),{"lz":-1}),"nod":lambda t:(dict(nx=9+sn(t*8)*10),{}),"no":lambda t:(dict(nz=sn(t*10)*22),{}),"tilt":lambda t:(dict(ny=22),{}),
"tie":lambda t:(dict(fL=68,fR=68,eL=40,eR=40),{}),"serve":lambda t:(dict(fR=70,eR=8,tR=10),{}),"fall":lambda t:(dict(hx=60+t*60,oL=130,oR=130,lL=20,lR=-20,kL=30,kR=30),{"open":1,"eye":1.5}),"stomp":lambda t:(dict(lR=max(0,sn(t*9))*48,kR=max(0,sn(t*9))*70),{}),
# faces
"happy":lambda t:({},{"smile":1,"open":.12}),"grin":lambda t:({},{"smile":1.5,"wide":1.5,"open":.1,"brow":.4}),"laugh":lambda t:(dict(cx=-8+sn(t*18)*3,nx=-14),{"smile":1.4,"open":.6+.3*sn(t*18),"blink":.7}),"sad":lambda t:(dict(nx=14),{"smile":-1.3,"brow":.4,"ang":-1}),"cry":lambda t:(dict(nx=12,neck=sn(t*22)*.03),{"smile":-1.5,"open":.45+.2*sn(t*20),"ang":-1.2,"brow":.4,"blink":.6}),"angry":lambda t:({},{"smile":-1,"ang":1.2,"brow":-.6}),
"shock":lambda t:(dict(cx=-6,nx=-5,neck=.08),{"eye":1.65,"open":.8,"wide":.75,"brow":1.3}),"flat":lambda t:({},{"smile":0,"eye":.62}),"dead":lambda t:({},{"smile":-.2,"eye":.45,"brow":-.3}),"sleep":lambda t:(dict(nx=20+sn(t*2)*3,ny=8),{"blink":1,"open":.2+.15*sn(t*2)}),"scared":lambda t:(dict(neck=-.1,hy=sn(t*38)*1.1),{"eye":1.45,"smile":-1.2,"open":.25,"wide":1.3,"ang":-1}),"smirk":lambda t:(dict(ny=7),{"smile":.9,"ang":.7,"eye":.8}),"talk":lambda t:(dict(nx=sn(t*5)*4),{"open":abs(sn(t*10.5))*.6}),"wide-eyes":lambda t:({},{"eye":1.75}),"nomouth":lambda t:({},{"nomouth":1}),"blinkhard":lambda t:({},{"blink":1}),"look-up":lambda t:(dict(nx=-22),{"lz":1}),"look-side":lambda t:({},{"lx":1.4}),"creepy":lambda t:(dict(ny=14),{"smile":1.8,"wide":2.0,"eye":1.3,"open":.12})}
