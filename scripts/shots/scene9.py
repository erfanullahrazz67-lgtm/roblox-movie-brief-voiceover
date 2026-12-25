"""Shots 9 and 10: Milo tells Dad the truth. Usage: scene9.py OUTDIR W H SPP frame frame ... (or a:b:step)"""
import bpy,sys,math,json,os
S="/tmp/claude-0/s/141189074397/scratchpad/scripts2";sys.path.insert(0,S)
bpy.ops.wm.read_factory_settings(use_empty=True)
import cast,dining
from mathutils import Vector
r=math.radians;FPS=30
VO=[("milo","shot09_milo_take2",2.3),("dad","shot10_dad_take2",6.5)];CUT=[0,2.5,6.5,10.6,12.4]
A="/home/user/roblox-movie-brief-voiceover/audio/voices/ep1/"
def visemes(f,t0):
    d=json.load(open(A+f+".json"));out=[];tag=False
    for c,a,b in zip(d["characters"],d["character_start_times_seconds"],d["character_end_times_seconds"]):
        if c=="[":tag=True
        if not tag:
            c=c.lower();v={"a":{"open":.62},"i":{"wide":.45,"open":.28},"e":{"wide":.5,"open":.2},"y":{"wide":.4,"open":.12},"o":{"round":.75,"open":.3},"u":{"round":.9,"open":.05},"w":{"round":.95},"m":{"press":.7},"b":{"press":.7},"p":{"press":.7},"f":{"press":.3,"wide":.1},"v":{"press":.3}}.get(c)
            if v is None and c.isalpha():v={"wide":.28,"open":.12}
            if v and c not in"h":out.append((t0+a,t0+max(b,a+.05),v))
        if c=="]":tag=False
    return out
VIS={w:visemes(f,t) for w,f,t in VO}
def mouth(w,t):
    m={"open":0,"wide":0,"round":0,"press":0};tot=0
    for a,b,v in VIS.get(w,()):
        c=(a+b)/2;k=max(0,1-abs(t+.03-c)/((b-a)/2+.055))
        if k>0:
            tot+=k
            for q,x in v.items():m[q]+=k*x
    return {q:x/max(1,tot) for q,x in m.items()}
def ss(u):u=max(0,min(1,u));return u*u*u*(u*(6*u-15)+10)
def tw(t,K): # keyframes (time,value) with soft ease and a small settle
    if t<=K[0][0]:return K[0][1]
    v=K[-1][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:v=x+(y-x)*ss((t-a)/(b-a));break
    for (a,x),(b,y) in zip(K,K[1:]):
        if b<t<b+.7:v+=(y-x)*.07*math.sin((t-b)*13)*math.exp(-(t-b)*6)
    return v
D=dining.Set();D.build()
TB=[(-4.6,7.2),(4.9,7.4),(-10.4,1.9),(10.2,2.6),(-10.6,8.2),(10.9,9.0),(-9.6,-5),(9.4,-5)]
for x,y in TB:D.table(x,y)
SEAT=[(0,150),(0,35),(1,205),(1,-35),(1,90),(2,60),(2,200),(3,120),(3,-60),(3,30),(4,-20),(5,200),(6,70),(7,110)]
G=[]
for i,(k,a) in enumerate(SEAT):
    x,y=TB[k];a=r(a);px,py=x+2.55*math.cos(a),y+2.55*math.sin(a);rz=math.atan2(math.sin(a),math.cos(a))-math.pi/2;D.chair(px,py,rz)
    c=cast.critic() if i==2 else cast.guest(i);c.arm.location=(px+.1*math.cos(a),py+.1*math.sin(a),-.52*c.scale);c.arm.rotation_euler[2]=rz;c.rz=rz;G.append(c)
# merge the set into one mesh for speed
dg=bpy.context.evaluated_depsgraph_get()
milo,dad,jace=cast.milo(),cast.dad(),cast.jace()
for x,y,e in((-4.6,7.2,170),(4.9,7.4,170),(-10.4,1.9,170),(10.2,2.6,170),(0,2.5,120)):D.pendant(x,y,7.6 if y!=2.5 else 8.6,e)
def B(c,b,p=0,y=0,z=0):c.arm.pose.bones[b].rotation_euler=(r(p),r(y),r(z))
def F(c,**k):
    for o in c.face:
        kb=o.data.shape_keys.key_blocks
        for n in kb.keys()[1:]:kb[n].value=max(0,min(1.2,k.get(n,0)))
def blink(t,T):return max([0]+[max(0,1-abs(t-b)/.09) if t<b else max(0,1-(t-b)/.15) for b in T])
def idle(c,t,p,amt=1):return math.sin(t*1.9+p)*1.1*amt,math.sin(t*.83+p*2)*1.6*amt,math.sin(t*.61+p*3)*.9*amt
def pose(t):
    s=bpy.context.scene
    # ---- Milo: small nervous walk, stop, fidget, look up, speak
    L=2.28;st=.80;x0,x1=-5.0,-1.62;u=max(0,min(1,(t+.35)/2.35));dist=(x1-x0)*(u if u<.6 else .6+.4*(1-(1-(u-.6)/.4)**1.6)*1.0) if u<1 else x1-x0
    a=milo.arm;ph=dist/(2*st)
    n=max(0,min(1,(2.05-t)/.35));bob=0
    for sd,o in((".L",0),(".R",.5)):
        f=(ph+o)%1
        if f<.5:off=st/2-f*2*st;k=0
        else:q=(f-.5)*2;off=-st/2+st*ss(q);k=math.sin(q*math.pi)*34
        off*=n;k*=n;an=-math.degrees(math.asin(off/L));B(milo,"uleg"+sd,an-k*.55);B(milo,"lleg"+sd,k);B(milo,"foot"+sd,-an-k*.35)
        if f<.5:bob=min(bob,L*math.cos(math.asin(off/L))-L)
    a.location=(x0+dist,0,bob);a.rotation_euler[2]=r(90)
    i1,i2,i3=idle(milo,t,.4);sw=math.sin(ph*2*math.pi)*n;fid=math.sin(t*5.2)*1.8*(1-n)
    slump=tw(t,[(10.5,0),(11.4,1)]);br=tw(t,[(2.6,0),(3.1,1),(4.0,.35),(4.75,.35),(5.05,1),(6.3,.8),(7.0,.2)])
    B(milo,"hips",0,sw*4,i3*.6);B(milo,"chest",5-br*5+i1+slump*9,-sw*5,i3*.5)
    hp=tw(t,[(0,9),(1.6,10),(2.55,12),(3.05,-9),(3.9,-7),(4.5,6),(4.95,-10),(6.5,-10),(8.1,-9),(10.75,-7),(11.5,9)])
    B(milo,"head",hp-i1*.6,i2*.7+tw(t,[(3.9,0),(4.4,-7),(4.95,0)]),tw(t,[(4.0,0),(4.4,3),(5.0,-2.5),(6.4,-2.5),(10.7,0),(11.5,4)]))
    h=tw(t,[(1.3,0),(2.2,1),(4.95,1),(5.3,.55),(6.2,1),(10.7,1),(11.5,.15)]);sh=tw(t,[(4.9,0),(5.25,1),(5.9,.7),(6.3,0)])
    for sd,q in((".L",1),(".R",-1)):
        B(milo,"uarm"+sd,-q*sw*13-14*h-4*sh+i1*.5,0,q*(3-1.5*h));B(milo,"larm"+sd,-8-58*h+fid*q*h-6*sh,-q*(26*h),0);B(milo,"hand"+sd,fid*2*h,0,0)
    m=mouth("milo",t);lk=tw(t,[(0,.4),(2.6,.9),(3.0,0),(4.05,0),(4.4,1),(4.9,0)]);up=tw(t,[(2.6,0),(3.0,.85),(4.0,.8),(4.4,0),(4.95,.9),(10.7,.8),(11.3,0)])
    F(milo,browSad=.45+.35*tw(t,[(2.6,0),(3.1,.6),(4.9,.6),(5.2,1),(10.6,.6),(11.2,1.3)]),browUp=.25*br,blink=max(.04,blink(t,[1.3,2.62,4.12,4.78,6.2,8.4,10.95,11.95]),.16*slump),lookU=up,lookD=lk,lookL=.0,frown=.35+.75*slump,squint=.05*slump,**m)
    # ---- Dad: proud with the guests, turns, leans over Milo
    turn=tw(t,[(.95,0),(1.95,1)]);lean=tw(t,[(6.5,0),(7.35,.55),(8.0,.55),(8.7,1),(10.6,1),(12,.9)]);j1,j2,j3=idle(dad,t,2.2)
    dad.arm.location=(1.95-.10*lean,0,0);dad.arm.rotation_euler[2]=r(-22-68*turn);laugh=max(0,1-t/.9)*math.sin(t*16)
    B(dad,"hips",0,0,j3*.5);B(dad,"chest",-4*(1-turn)+laugh*1.5+j1+13*lean,tw(t,[(.7,0),(1.35,-9),(2.1,0)]),j3*.4)
    you=tw(t,[(6.7,0),(6.95,1),(7.6,.3)]);dish=tw(t,[(7.95,0),(8.2,1),(8.55,.35),(8.85,1),(9.35,.3),(9.6,.2),(9.9,1),(10.4,.2)])
    B(dad,"head",-3+7*turn+3*lean-5*you+5*dish+j1*.5,tw(t,[(.6,0),(1.15,-20),(1.95,0)])+j2*.5,tw(t,[(6.5,0),(7.0,5),(8.0,3),(8.3,-3),(9.6,-3),(9.95,4)]))
    ar=tw(t,[(7.75,0),(8.25,1),(9.5,.9),(10.1,.15)]);bt=dish*6
    B(dad,"uarm.R",-10*(1-turn)-32*ar+j1*.6,-10*ar,-7-4*ar);B(dad,"larm.R",-14-48*ar-bt*ar,18*ar,0);B(dad,"hand.R",12*ar*dish,0,0)
    B(dad,"uarm.L",12*lean+j1*.6,0,10+3*lean);B(dad,"larm.L",-26-10*lean,-10,0)
    for sd,q in((".L",1),(".R",-1)):step=tw(t,[(1.0,0),(1.4,1),(1.9,0)]) if q>0 else 0;B(dad,"uleg"+sd,-6*step,0,q*2);B(dad,"lleg"+sd,10*step);B(dad,"foot"+sd,-4*step)
    ang=tw(t,[(2.8,0),(3.8,.35),(5.3,.35),(5.8,.8),(6.6,.8),(7.0,.95)])
    m=mouth("dad",t);m["open"]*=1.05
    F(dad,browAngry=ang,browUp=.25*(1-turn)+.35*you*(1-dish),blink=max(blink(t,[1.1,2.9,5.5,7.55,10.45]),.12+.16*lean),squint=.35*ang,lookD=.35*lean+.2*turn,smile=1.2*(1-turn),open=.35*(1-turn)*(1+.4*math.sin(t*16))+m.pop("open"),frown=.55*ang,**m)
    # ---- Jace, smug by the table
    k1,k2,k3=idle(jace,t,5);jace.arm.location=(7.0,3.2,0);jace.arm.rotation_euler[2]=r(-62)
    B(jace,"hips",0,0,3+k3);B(jace,"chest",-2+k1,0,-3);B(jace,"head",-4+k1*.5,-6+k2,tw(t,[(7.0,0),(7.8,6)]));B(jace,"uarm.R",-16,0,-6);B(jace,"larm.R",-72+k1,38,0);B(jace,"uarm.L",-16,0,6);B(jace,"larm.L",-66-k1,-38,0)
    F(jace,smile=.9,browAngry=.35,browUp=.35,blink=max(.1,blink(t,[1.9,5,8.0,11])),lookR=.6)
    # ---- guests: chatting, then all turn to look
    for i,c in enumerate(G):
        p=i*1.7;w1,w2,w3=idle(c,t,p);v=c.arm.location;d=math.atan2(-v.y,.2-v.x)+math.pi/2;h=(d-c.rz+math.pi)%(2*math.pi)-math.pi;h=max(-62,min(62,math.degrees(h)));q=tw(t,[(.7+.13*(i%7),0),(1.35+.13*(i%7),1)])
        B(c,"hips");B(c,"chest",3+w1,h*.22*q+w2,w3);B(c,"head",2-w1*.5+math.sin(t*2.3+p)*3*(1-q),h*.7*q+w2*2+(1-q)*14*math.sin(p),w3*1.5)
        for sd,g in((".L",1),(".R",-1)):B(c,"uleg"+sd,-88,0,g*3);B(c,"lleg"+sd,86);B(c,"uarm"+sd,-34-4*math.sin(p),0,g*4);B(c,"larm"+sd,-48+(4*math.sin(t*3+p) if g>0 else 0)*(1-q)+w1,-g*16)
        talk=(1-q)*(.5+.5*math.sin(t*11+p))*(i%2);F(c,smile=.8*(1-q),open=.5*talk,browUp=.55*q,round=.25*q*(i%3==0),blink=blink(t,[1.1+.31*(i%5),3.3+.4*(i%4),5.6+.23*(i%6),8.1+.35*(i%5),10.9+.2*(i%4)]))
    # ---- cameras
    c=s.camera;k=next(i for i in range(len(CUT)-1) if t<CUT[i+1] or i==len(CUT)-2);u=(t-CUT[k])/(CUT[k+1]-CUT[k]);e=u*u*(3-2*u)
    wob=Vector((math.sin(t*.9)*.012,math.sin(t*1.2+1)*.012,math.sin(t*.7+2)*.012))
    if k==0:loc,tgt,ln,fo,fs=Vector((-.4+.5*e,-13.2+.9*e,4.7)),Vector((-.6+.45*e,0,3.35)),42,None,2.2
    if k==1:loc,tgt,ln,fo,fs=Vector((5.3-.6*e,-2.75+.1*e,5.35-.1*e)),Vector((-1.35,.42,3.95)),50,Vector((-1.2,0,4.5)),1.1
    if k==2:loc,tgt,ln,fo,fs=Vector((-4.7+.5*e,-3.35+.1*e,4.55-.1*e)),Vector((1.35,.35,4.5-.12*e)),44,Vector((1.2,-.1,4.9)),1.1
    if k==3:loc,tgt,ln,fo,fs=Vector((2.35-.4*e,-4.3+.3*e,4.1)),Vector((-.75,.0,4.25-.1*e)),46,Vector((-.95,-.3,4.35)),1.1
    c.location=loc+wob;c.rotation_euler=(tgt-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=ln;c.data.dof.use_dof=True;c.data.dof.focus_distance=((fo or tgt)-c.location).length;c.data.dof.aperture_fstop=fs*.8
    for n,o in enumerate(RIG):
        P=LT[k][n];o.location=P[0];o.data.energy=P[1];o.rotation_euler=(Vector((P[2] if len(P)>2 else(0,0,4)))-o.location).to_track_quat('-Z','Y').to_euler()
s=bpy.context.scene;w=bpy.data.worlds.new("w");s.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.20,.17,.18,1);w.node_tree.nodes["Background"].inputs[1].default_value=.5
cd=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",cd);s.collection.objects.link(co);s.camera=co
RIG=[]
for col,z in(((1,.84,.66),2.6),((.70,.80,1),4.5),((1,.70,.42),2.2)):
    l=bpy.data.lights.new("k",'AREA');l.color=col;l.size=z;o=bpy.data.objects.new("k",l);s.collection.objects.link(o);RIG.append(o)
LT=[[((-5,-8,9.5),850),((8,-9,6),260),((1,6.5,10),620)],[((1.2,-5.5,7.6),420,(-1.6,0,4.3)),((2.5,5.5,5.5),110,(-1.6,0,4.3)),((-5.5,3.8,8.6),620,(-1.6,0,4.3))],[((-2.4,-5.6,6.6),430,(1.8,0,4.8)),((-3.5,5,5),90,(1.8,0,4.6)),((6.2,3.6,9.4),720,(1.8,0,4.8))],[((1.2,-5.5,7.2),380,(-1.6,0,4.3)),((2.5,5.5,5.5),90,(-1.6,0,4.3)),((-5.5,3.8,8.6),560,(-1.6,0,4.3))]]
for o in RIG:o.visible_camera=False
out,W,H,spp=sys.argv[1],*map(int,sys.argv[2:5]);R=s.render;R.engine='CYCLES';cy=s.cycles;cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoising_prefilter='FAST';cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transparent_max_bounces=6;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=4;cy.use_light_tree=False
R.use_persistent_data=True;R.threads_mode='FIXED';R.threads=int(os.environ.get("TH","4"));R.resolution_x,R.resolution_y=W,H;s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.4;R.image_settings.file_format='PNG'
import time
for a in sys.argv[5:]:
    fr=range(*map(int,a.split(":"))) if ":" in a else[int(a)]
    for f in fr:
        p=f"{out}/f{f:04d}.png"
        if os.path.exists(p) and os.path.getsize(p)>1000:continue
        q=time.time();pose(f/FPS);R.filepath=p;bpy.ops.render.render(write_still=True);print("FRAME",f,round(time.time()-q,1),flush=True)
