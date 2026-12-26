"""Shot system: every shot is one small function of time, so any frame of any story can be drawn on its own."""
import bpy,math,json,os,sys,time,random
from mathutils import Matrix,Vector
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import town,rig
from town import Mesh,mat
from rig import T,R,FAR,Figure,MOVES
FONT="/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
SHOTS={};SFX={}
def shot(n,k,sfx="",when="day"):
    def d(f):SHOTS[n,k]=(f,when);SFX[n,k]=sfx;return f
    return d
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def lerp(a,b,u):return a+(b-a)*u
def step(t,a,b):return ease((t-a)/(b-a)) if b>a else float(t>=a)
def pop(t,a,l=.35):
    """0 to 1 with a bouncy overshoot, starting at time a"""
    u=(t-a)/l;return 0 if u<=0 else 1 if u>2.2 else 1-math.exp(-u*4.5)*math.cos(u*9)
class Stage:
    def __init__(s):
        bpy.ops.wm.read_factory_settings(use_empty=True);town._M.clear();s.sc=bpy.context.scene;s.town=town.Town("day");s.col=bpy.data.collections.new("Play");s.sc.collection.children.link(s.col);s.figs={};s.pr={};s.tx={};s.pl={};s.font=bpy.data.fonts.load(FONT) if os.path.exists(FONT) else None
        c=bpy.data.cameras.new("cam");c.clip_end=1200;c.clip_start=.05;s.cam=bpy.data.objects.new("cam",c);s.sc.collection.objects.link(s.cam);s.sc.camera=s.cam;s.house0={h:(h.scale.copy(),h.location.copy()) for h in s.town.houses};s.dirty=set();s.lamp=bpy.data.objects.new("fill",bpy.data.lights.new("fill",'POINT'));s.lamp.data.energy=0;s.lamp.data.shadow_soft_size=1.5;s.col.objects.link(s.lamp)
        import props;s.lib=props
    # ---- one frame
    def begin(s,n,k,t,d,when):
        for f in s.figs.values():
            if f.on:f.hide()
        for o in s.used if hasattr(s,"used") else():o.matrix_world=FAR
        for h in s.dirty:h.scale,h.location=s.house0[h]
        s.dirty=set();s.used=set();s.cnt={};s.n,s.k,s.t,s.d,s.u=n,k,t,d,min(1,t/d);s.O=Vector((0,0,0));s.lamp.data.energy=0
        if s.town.time!=when:s.town.light(when)
        for c in s.town.cars:c.hide_render=True
    def cars(s,on=True):
        for c in s.town.cars:c.hide_render=not on
    def place(s,name):
        if name not in s.pl:s.pl[name]=s.lib.place(s,name,len(s.pl))
        s.O=Vector(s.pl[name]);return s
    def house(s,i,z=1,xy=1):h=s.town.houses[i];h.scale=(xy,xy,z);s.dirty.add(h)
    def a(s,name,x=0,y=0,rz=0,do="",z=0,rx=0,ry=0,tt=0,**j):
        """actor: position, facing (0 = toward -y camera), moves by name; extra joint or face numbers override"""
        f=s.figs.get(name)
        if not f:f=s.figs[name]=Figure(name,s.col,name.endswith("#shadow"))
        t=s.t+tt;p=sum(map(ord,name))%7;J=dict(cx=math.sin(t*2.1+p)*1.2,nx=math.sin(t*1.7+p)*1.5,nz=math.sin(t*.9+p)*3,eL=9,eR=9);b=(t*.9+p*.37)%2.7;F=dict(blink=max(0,1-abs(b-.1)/.09))
        for m in do.split():
            q,e=MOVES[m](t);J.update(q);F.update(e)
        for k,v in j.items():(F if k in("lx","lz","eye","blink","brow","ang","none","nomouth","wide","open","smile") else J)[k]=v
        f.pose(T(s.O+Vector((x,y,z)))@R(rx,ry,rz),J,F);f.at=s.O+Vector((x,y,z));return f
    def shadow(s,name,x,y,do="",long=1.6,ang=0,wall=None,**j):
        """a dark flat copy on the ground (or standing on a wall at y=wall)"""
        nm=name+"#shadow";f=s.figs.get(nm)
        if not f:f=s.figs[nm]=Figure(nm,s.col,True)
        t=s.t;J={}
        for m in do.split():J.update(MOVES[m](t)[0])
        J.update(j)
        if wall is None:M=T(s.O+Vector((x,y,.36)))@R(0,0,ang)@R(-90)@Matrix.Diagonal((1,.004,long,1)) # lying flat, feet at the owner
        else:M=T(s.O+Vector((x,wall,0)))@Matrix.Diagonal((long,.004,long,1))
        f.pose(M,J,{});return f
    def _o(s,key,make,store):
        L=store.setdefault(key,[]);i=s.cnt.get(key,0);s.cnt[key]=i+1
        while len(L)<=i:L.append(make())
        s.used.add(L[i]);return L[i]
    def _new(s,name):
        g=Mesh();s.lib.P[name](g);o=g.make(name,s.col);o.matrix_world=FAR;return o
    def p(s,name,x=0,y=0,z=0,rz=0,sc=1,rx=0,ry=0):
        o=s._o(name,lambda:s._new(name),s.pr);S=Matrix.Diagonal((*(sc if isinstance(sc,tuple) else(sc,)*3),1));o.matrix_world=T(s.O+Vector((x,y,z)))@R(rx,ry,rz)@S;return o
    def on(s,fig,joint,name,off=(0,0,0),rot=(0,0,0),sc=1):
        """prop attached to a joint, e.g. handR, head, chest"""
        o=s._o(name,lambda:s._new(name),s.pr);S=Matrix.Diagonal((*(sc if isinstance(sc,tuple) else(sc,)*3),1));o.matrix_world=fig.J[joint]@T(off)@R(*rot)@S;return o
    def text(s,body,x,y,z,size=1,col="FFFFFF",rz=0,rx=90,emit=0,M=None):
        def mk():
            c=bpy.data.curves.new("txt",'FONT');c.body=body;c.align_x=c.align_y='CENTER';c.extrude=.04;c.size=1
            if s.font:c.font=s.font
            c.materials.append(mat(col,.5,emit=emit));o=bpy.data.objects.new("txt",c);s.col.objects.link(o);o.matrix_world=FAR;return o
        o=s._o(("txt",body,col),mk,s.tx);o.matrix_world=(M if M else T(s.O+Vector((x,y,z)))@R(0,0,rz)@R(rx))@Matrix.Scale(max(.001,size),4);return o
    def tag(s,fig,body,col="FFFFFF",size=.75,dz=0):
        """number floating over a head, always facing the camera"""
        h=fig.J["head"]@Vector((0,0,1.95+dz));s.over=getattr(s,"over",[]);s.over.append((h,body,col,size))
    def light(s,x,y,z,e,col="FFE2B0"):s.lamp.location=s.O+Vector((x,y,z));s.lamp.data.energy=e;s.lamp.data.color=town.srgb(col)[:3]
    # ---- camera: orbit around a point. az 0 = in front of the actor, 90 = their left; el = height angle
    def view(s,x,y,z,dist,az=0,el=6,lens=35,push=1,orb=0,rise=0,to=(0,0,0),crash=0,roll=0,shake=0,shift=-.09,snap=0):
        u=ease(s.u) if not crash else ease(min(1,max(0,s.t-snap)/crash));c=s.cam;P=s.O+Vector((x,y,z))+Vector(to)*u;D=dist*lerp(1,push,u);A,E=math.radians(az+orb*u),math.radians(el+rise*u);c.location=P+Vector((math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E)))*D
        h=shake;c.location+=Vector((math.sin(s.t*1.3)*.03+math.sin(s.t*47)*h,math.sin(s.t*.9+1)*.03,math.sin(s.t*1.7+2)*.02+math.sin(s.t*53)*h));c.rotation_euler=((P-c.location).to_track_quat('-Z','Y')@Matrix.Rotation(math.radians(roll),3,'Z').to_quaternion()).to_euler();c.data.lens=lens;c.data.shift_y=shift
    def free(s,A,B,a,b,lens=30,dur=None,shift=-.04):
        u=ease(min(1,s.t/(dur or s.d)));c=s.cam;c.location=s.O+Vector(A).lerp(Vector(B),u);P=s.O+Vector(a).lerp(Vector(b),u);c.rotation_euler=(P-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
    def crane(s,end=(0,-30,9),look=(0,40,7),lens=30):
        """the signature opening: high over the town, then a fast zoom down the street"""
        s.cars();s.free((0,-88,46),end,(0,60,4),look,lens)
    def finish(s):
        s.town.col.hide_render=s.cam.location.y<-250
        if s.sc.render.engine=='BLENDER_WORKBENCH': # cheap soft shadow under every figure, previews only
            for f in s.figs.values():
                if f.on and not f.shadow and not s.noblob:
                    v=f.J["hips"].translation;g=s.O.z+.1;h=v.z-g
                    if 0<h<6:o=s._o("blob",lambda:s._new("blob"),s.pr);k=f.size*(1.25-.12*h);o.matrix_world=T((v.x,v.y,g))@Matrix.Diagonal((k,k*.8,1,1))
    def draw(s,n,k,t,d):
        f,w=SHOTS[n,k];s.over=[];s.noblob=False;s.begin(n,k,t,d,w);f(s);s.finish();q=s.cam.rotation_euler.to_matrix().to_4x4()
        for h,b,c,z in s.over:s.text(b,0,0,0,z,c,M=T(h)@q,emit=1)
def timing(n):j=json.load(open(f"{HERE}/voice/story{n:02d}.json"));return j["shots"],j["duration"]
def frame(S,n,t):
    a,T_=timing(n);k=max(i for i,x in enumerate(a) if x<=t+1e-6);e=(a+[T_])[k+1];S.draw(n,k,t-a[k],e-a[k]);return k
def setup(S,W,H,engine="preview",spp=8):
    R_=S.sc.render;R_.resolution_x,R_.resolution_y=W,H;R_.image_settings.file_format='PNG';R_.image_settings.compression=15
    if engine=="preview":
        R_.engine='BLENDER_WORKBENCH';h=S.sc.display.shading;h.light='STUDIO';h.color_type='MATERIAL';h.show_shadows=False;h.show_cavity=True;h.cavity_type='WORLD';h.background_type='WORLD';S.sc.display.render_aa='FXAA';S.sc.view_settings.exposure=.75;S.sc.display.light_direction=(.45,.35,.82)
    if engine!='preview':S.sc.view_settings.exposure=-.12
    if engine=='preview':pass
    elif engine=="eevee":R_.engine='BLENDER_EEVEE';S.sc.eevee.taa_render_samples=spp
    else:R_.engine='CYCLES';c=S.sc.cycles;c.samples=spp;c.use_denoising=True;c.denoising_prefilter='FAST';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=1;c.caustics_reflective=c.caustics_refractive=False;R_.use_persistent_data=True
def load():
    import importlib,glob
    for f in sorted(glob.glob(HERE+"/shots_*.py")):importlib.import_module(os.path.basename(f)[:-3])

def crowd(s,n,x0,x1,y0,y1,do="happy",rz=0,seed=1,first=0,face=None):
    """n background people spread over an area; face=(x,y) makes them look there"""
    q=random.Random(seed);L=do.split("/")
    for i in range(n):
        x,y=lerp(x0,x1,(i+q.random())/n),q.uniform(y0,y1);a=math.degrees(math.atan2(y-face[1],x-face[0]))-90+360 if face else rz+q.uniform(-18,18);s.a(f"E{first+i}",x,y,a,L[i%len(L)],tt=q.random()*2)
def link(s,name,A,B_):
    """stretch a rope-like prop (1 unit tall) between two world points"""
    A,B_=Vector(A),Vector(B_);d=B_-A;o=s._o(name,lambda:s._new(name),s.pr);o.matrix_world=T(A)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,d.length,1))
def rain(s,x=0,y=0,n=70,w=14,h=14):
    q=random.Random(7)
    for i in range(n):a,b,c=q.uniform(-w,w),q.uniform(-8,14),q.random();s.p("rainline",x+a,y+b,h*(1-(s.t*1.9+c)%1),ry=4)
