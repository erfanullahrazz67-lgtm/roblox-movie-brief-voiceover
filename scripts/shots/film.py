"""Shared acting, lip-sync, camera, light and render tools for every scene."""
import bpy,sys,math,json,os,time
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
VOICE=os.environ.get("VOICES","/home/user/roblox-movie-brief-voiceover/audio/voices/ep1/")
bpy.ops.wm.read_factory_settings(use_empty=True)
import cast
r=math.radians;FPS=30
VM={"a":{"open":.62},"i":{"wide":.45,"open":.28},"e":{"wide":.5,"open":.2},"y":{"wide":.4,"open":.12},"o":{"round":.75,"open":.3},"u":{"round":.9,"open":.05},"w":{"round":.95},"m":{"press":.7},"b":{"press":.7},"p":{"press":.7},"f":{"press":.3,"wide":.1},"v":{"press":.3}}
def visemes(f,t0):
    d=json.load(open(VOICE+f+".json"));out=[];tag=False
    for c,a,b in zip(d["characters"],d["character_start_times_seconds"],d["character_end_times_seconds"]):
        if c=="[":tag=True
        if not tag:
            c=c.lower();v=VM.get(c) or({"wide":.28,"open":.12} if c.isalpha() and c!="h" else None)
            if v:out.append((t0+a,t0+max(b,a+.05),v))
        if c=="]":tag=False
    return out
def span(f,t0):v=visemes(f,t0);return v[0][0],v[-1][1]
VIS={}
def voices(L):
    for w,f,t in L:VIS.setdefault(w,[]).extend(visemes(f,t));print("VO",f,"speaks",*[round(x,2) for x in span(f,t)],flush=True)
def mouth(w,t,loud=1):
    m={"open":0,"wide":0,"round":0,"press":0};tot=0
    for a,b,v in VIS.get(w,()):
        k=max(0,1-abs(t+.03-(a+b)/2)/((b-a)/2+.055))
        if k>0:
            tot+=k
            for q,x in v.items():m[q]+=k*x
    m={q:x/max(1,tot) for q,x in m.items()};m["open"]*=loud;return m
def ss(u):u=max(0,min(1,u));return u*u*u*(u*(6*u-15)+10)
def tw(t,K):
    if t<=K[0][0]:return K[0][1]
    v=K[-1][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:v=x+(y-x)*ss((t-a)/(b-a));break
    for (a,x),(b,y) in zip(K,K[1:]):
        if b<t<b+.7:v+=(y-x)*.07*math.sin((t-b)*13)*math.exp(-(t-b)*6)
    return v
def B(c,b,p=0,y=0,z=0):c.arm.pose.bones[b].rotation_euler=(r(p),r(y),r(z))
def F(c,**k):
    for o in c.face:
        kb=o.data.shape_keys.key_blocks
        for n in kb.keys()[1:]:kb[n].value=max(0,min(1.2,k.get(n,0)))
def blink(t,T):return max([0]+[max(0,1-abs(t-b)/.09) if t<b else max(0,1-(t-b)/.15) for b in T])
def autoblink(t,s):T=[1.1+s*.37%1.3+i*(2.7+.45*math.sin(s*3+i*2)) for i in range(-1,40)];return blink(t,T)
def idle(t,p,a=1):return math.sin(t*1.9+p)*1.1*a,math.sin(t*.83+p*2)*1.6*a,math.sin(t*.61+p*3)*.9*a
def at(c,x,y,z=0,rz=0):c.arm.location=(x,y,z);c.arm.rotation_euler[2]=r(rz)
def face_to(c,x,y):v=c.arm.location;return math.degrees(math.atan2(y-v.y,x-v.x))+90
def legs(c,walk=None,stand=0):
    """walk=(phase,stride,amount): feet stay planted while the body travels"""
    L=2.28*c.scale;bob=0
    for sd,o,q in((".L",0,1),(".R",.5,-1)):
        if walk and walk[2]>0:
            ph,st,n=walk;f=(ph+o)%1
            if f<.5:off=st/2-f*2*st;k=0
            else:u=(f-.5)*2;off=-st/2+st*ss(u);k=math.sin(u*math.pi)*36
            off*=n;k*=n;an=-math.degrees(math.asin(off/L));B(c,"uleg"+sd,an-k*.55);B(c,"lleg"+sd,k);B(c,"foot"+sd,-an-k*.35)
            if f<.5:bob=min(bob,L*math.cos(math.asin(off/L))-L)
        else:B(c,"uleg"+sd,0,0,q*1.5);B(c,"lleg"+sd);B(c,"foot"+sd)
    return bob
def arm(c,sd,p=0,yaw=0,out=0,el=0,ey=0,hp=0,hy=0,hr=0):
    q=1 if sd=="L" else -1;B(c,"uarm."+sd,p,q*yaw,q*out);B(c,"larm."+sd,el,q*ey,0);B(c,"hand."+sd,hp,q*hy,q*hr)
FIX=Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))
def bone(c,b):
    """World matrix of a bone with plain axes: x=their left, -y=forward, z=up"""
    bpy.context.view_layer.update();return c.arm.matrix_world@c.arm.pose.bones[b].matrix@FIX
class Prop:
    """An object group that can stand still or be held in a hand"""
    def __init__(s,D,make):
        n0=set(D.c.col.objects);make();s.e=bpy.data.objects.new("prop",None);D.c.col.objects.link(s.e)
        for o in set(D.c.col.objects)-n0-{s.e}:o.parent=s.e
    def free(s,x,y,z,rx=0,ry=0,rz=0):s.e.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(r(rz),4,'Z')@Matrix.Rotation(r(rx),4,'X')@Matrix.Rotation(r(ry),4,'Y')
    def held(s,c,sd,off=(0,-.1,-.25),rot=None,level=None):
        M=bone(c,"hand."+sd)
        if level is None:s.e.matrix_world=M@Matrix.Translation(off)@(rot or Matrix())
        else:s.e.matrix_world=Matrix.Translation(M@Vector(off))@Matrix.Rotation(r(level),4,'Z')
        s.e.scale=(1,1,1)
def reach(c,sd,target,bend=1,grip=(0,-.05,-.28)):
    """Aim an arm so the hand lands on a world point (two-bone solve by small steps)."""
    P=c.arm.pose.bones;T=Vector(target);U,L=P["uarm."+sd],P["larm."+sd]
    def err():return((bone(c,"hand."+sd)@Vector(grip))-T).length
    q=1 if sd=="L" else -1;lim=[(-2.9,.9),(-1.3,1.3),(-1.2,1.2),(-2.5,-.05)]
    def put(x):U.rotation_euler=x[:3];L.rotation_euler=(x[3],0,0)
    best=None;last=getattr(c,"_ik"+sd,None)
    for x in([last] if last else [])+[[-.6,0,0,-1.2],[-1.2,-.5*q,.3*q,-1.6],[-1.5,.5*q,.5*q,-1.0],[-.9,-.9*q,.8*q,-2.0]]:
        x=list(x);s=.4;put(x);e=err()
        while s>.004 and e>.01:
            ok=False
            for i in range(4):
                for d in(s,-s):
                    y=list(x);y[i]=max(lim[i][0],min(lim[i][1],y[i]+d));put(y);k=err()
                    if k<e-1e-5:x,e,ok=y,k,True;break
            if not ok:s*=.5
        if best is None or e<best[0]-.05:best=(e,x)
        if e<.03:break
    put(best[1]);setattr(c,"_ik"+sd,best[1]);bpy.context.view_layer.update();return best[0]
TB=[(-4.6,7.2),(4.9,7.4),(-10.4,1.9),(10.2,2.6),(-10.6,8.2),(10.9,9.0),(-9.6,-5),(9.4,-5)]
SEAT=[(0,150),(0,35),(1,205),(1,-35),(1,90),(2,60),(2,200),(3,120),(3,-60),(3,30),(4,-20),(5,200),(6,70),(7,110)]
def dining_room(skip=()):
    import dining;D=dining.Set();D.build();G=[]
    for x,y in TB:D.table(x,y)
    for i,(k,a) in enumerate(SEAT):
        x,y=TB[k];a=r(a);rz=math.atan2(math.sin(a),math.cos(a))-math.pi/2;h=D.chair(0,0,0);c=cast.critic() if i==2 else cast.guest(i);c.d=Vector((math.cos(a),math.sin(a),0));c.p0=Vector((x,y,0))+c.d*2.55;c.rz=rz;c.chair=h;c.i=i;h.location=c.p0;h.rotation_euler[2]=rz;G.append(c);sit(c,0)
    for x,y,e in((-4.6,7.2,170),(4.9,7.4,170),(-10.4,1.9,170),(10.2,2.6,170),(0,2.5,120)):D.pendant(x,y,7.6 if y!=2.5 else 8.6,e)
    return D,G
def sit(c,up):
    """0 = sitting, 1 = standing; the chair slides back as they rise"""
    u=ss(up);c.chair.location=c.p0+c.d*(1.05*ss(up*1.6));c.arm.location=c.p0+c.d*(.1-.02*u)+Vector((0,0,-.52*c.scale*(1-u)));c.arm.rotation_euler[2]=c.rz
    for sd,g in((".L",1),(".R",-1)):B(c,"uleg"+sd,-88*(1-u),0,g*3);B(c,"lleg"+sd,86*(1-u));B(c,"foot"+sd)
def look(c,x,y,q,mx=62):
    v=c.arm.location;h=(math.atan2(y-v.y,x-v.x)+math.pi/2-c.arm.rotation_euler[2]+math.pi)%(2*math.pi)-math.pi;return max(-mx,min(mx,math.degrees(h)))*q
def guest_idle(c,t,q,tx,ty,joy=0,cheer=0,laugh=0,shock=0):
    p=c.i*1.7;w1,w2,w3=idle(t,p);h=look(c,tx,ty,q);hop=abs(math.sin(t*6.3+p))*cheer;c.arm.location.z+=.16*hop*c.scale;lb=math.sin(t*15+p)*laugh
    B(c,"hips");B(c,"chest",3+w1-7*cheer-5*laugh+lb*2,h*.22+w2,w3+cheer*3*math.sin(t*3.1+p));B(c,"head",2-w1*.5-9*cheer-7*laugh+math.sin(t*2.3+p)*3*(1-q),h*.7+w2*2+(1-q)*14*math.sin(p),w3*1.5+4*laugh*math.sin(p*2))
    clap=c.i%3==0
    for sd,g in(("L",1),("R",-1)):
        if clap:arm(c,sd,-34-34*cheer,0,4,-48-22*cheer+w1,16+24*cheer+10*cheer*math.sin(t*19+p))
        else:arm(c,sd,-34-(112+10*math.sin(t*7+p+g))*cheer,0,4+16*cheer,(-48+w1)*(1-cheer)-24*cheer,16*(1-cheer))
    talk=(1-q)*(.5+.5*math.sin(t*11+p))*(c.i%2);F(c,smile=max(joy,cheer*1.1,laugh*1.1),open=.5*talk+.75*cheer*(.7+.3*math.sin(t*9+p))+laugh*(.75+.35*math.sin(t*15+p)),browUp=max(.5*q*(1-laugh),cheer,shock),round=.6*shock,squint=.45*laugh,blink=max(autoblink(t,p),.22*laugh))
def shake(t,a=.012):return Vector((math.sin(t*.9)*a,math.sin(t*1.2+1)*a,math.sin(t*.7+2)*a))
class Stage:
    def __init__(s,bg=(.20,.17,.18),bgs=.5,exposure=.4,cols=((1,.84,.66),(.70,.80,1),(1,.70,.42)),sizes=(2.6,4.5,2.2)):
        sc=bpy.context.scene;w=bpy.data.worlds.new("w");sc.world=w;w.use_nodes=True;n=w.node_tree.nodes["Background"];n.inputs[0].default_value=(*bg,1);n.inputs[1].default_value=bgs
        cd=bpy.data.cameras.new("c");s.cam=bpy.data.objects.new("c",cd);sc.collection.objects.link(s.cam);sc.camera=s.cam;s.rig=[];sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exposure
        for col,z in zip(cols,sizes):l=bpy.data.lights.new("k",'AREA');l.color=col;l.size=z;o=bpy.data.objects.new("k",l);o.visible_camera=False;sc.collection.objects.link(o);s.rig.append(o)
    def shot(s,t,loc,tgt,lens,lights,focus=None,f=2,aim=(0,0,4),wob=.012):
        c=s.cam;tgt=Vector(tgt);c.location=Vector(loc)+shake(t,wob);c.rotation_euler=(tgt-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.dof.use_dof=True;c.data.dof.focus_distance=(Vector(focus or tgt)-c.location).length;c.data.dof.aperture_fstop=f*.8
        for o,(p,e) in zip(s.rig,lights):o.location=p;o.data.energy=e;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
def cut(t,C):k=next((i for i in range(len(C)-1) if t<C[i+1]),len(C)-2);u=(t-C[k])/(C[k+1]-C[k]);return k,u*u*(3-2*u)
def main(pose):
    out,W,H,spp=sys.argv[1],*map(int,sys.argv[2:5]);s=bpy.context.scene;R=s.render;R.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;c.use_light_tree=False
    R.use_persistent_data=True;R.threads_mode='FIXED';R.threads=int(os.environ.get("TH","4"));R.resolution_x,R.resolution_y=W,H;R.image_settings.file_format='PNG'
    for a in sys.argv[5:]:
        for f in(range(*map(int,a.split(":"))) if ":" in a else[int(a)]):
            p=f"{out}/f{f:04d}.png"
            if os.path.exists(p) and os.path.getsize(p)>1000:continue
            q=time.time();pose(f/FPS);R.filepath=p;bpy.ops.render.render(write_still=True);print("FRAME",f,round(time.time()-q,1),flush=True)
