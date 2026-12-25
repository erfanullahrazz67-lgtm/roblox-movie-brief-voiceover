"""Shots 1-4: Milo's last drop of sauce, Jace rushes in, the fake promise, the smirk."""
from film import *
import dining,kitchen
from cast import mat
VO=[("milo","shot01_milo_take2",1.0),("jace","shot02_jace_take2",6.0),("milo","shot03_milo_take2",8.45),("jace","shot04_jace_take2",11.75)]
voices(VO);CUT=[0,2.35,5.75,8.35,11.65,14.1,17.0]
D=dining.Set();D.build();K=kitchen.Kitchen(D);milo,jace=cast.milo(),cast.jace()
for x,y in((-4.6,7.2),(4.9,7.4)):D.table(x,y);D.pendant(x,y,7.6,170)
S=Stage((.30,.28,.26),.32,-.05,sizes=(2.6,4.5,2.4))
def food():
    D.lathe((0,0,0),[(0,.012),(.34,.012),(.56,.07),(.58,.085),(.55,.08),(.34,.035),(0,.035)],D.PL,40);D.lathe((0,0,.075),[(.575,.008),(.583,.014),(.575,.018)],D.G,40)
    D.c.ball((0,0,.16),.26,mat("7A3514",.25,"noise",18,.35,.35,coat=.6),"set",(1.1,.85,.5),24);D.c.ball((0,0,.245),.16,mat("C8481E",.12,"noise",9,.1,coat=1),"set",(1.25,.95,.35),20)
    for j in range(7):a=j*.9;D.c.ball((.36*math.cos(a),.36*math.sin(a),.09),.065,mat(["4F8A35","E2A63A","C23B2A"][j%3],.35,coat=.4),"set",(1,1,.85),12)
    for j in range(5):a=j*1.257;D.c.ball((.07*math.cos(a),.07*math.sin(a),.32),.05,mat("3F8A36",.6),"set",(1.5,.7,.35),10)
plate=Prop(D,food);SA=mat("C8481E",.1,coat=1)
def sp():
    M=mat("D5D8DD",.15,metal=1);D.c.tube([(0,0,-.30),(0,.01,.05),(0,-.01,.36)],.024,M,"set");D.c.ball((0,-.02,.46),.10,M,"set",(.8,.35,1.1),16);D.c.ball((0,-.045,.46),.085,SA,"set",(.8,.3,1.05),14)
spoon=Prop(D,sp);drop=Prop(D,lambda:(D.c.ball((0,0,0),.045,SA,"set",(1,1,1.2),14),D.c.ball((0,0,.05),.022,SA,"set",(1,1,1.7),10)))
# soft steam cards
m,nt,b,N,L=dining.nodes("steam");nt.nodes.remove(b);co=N("ShaderNodeTexCoord");mp=N("ShaderNodeMapping");nz=N("ShaderNodeTexNoise");nz.inputs["Scale"].default_value=1.5;nz.inputs["Detail"].default_value=3;nz.inputs["Distortion"].default_value=1.0;L(co.outputs["UV"],mp.inputs[0]);L(mp.outputs[0],nz.inputs["Vector"])
rp=N("ShaderNodeValToRGB");rp.color_ramp.elements[0].position=.42;rp.color_ramp.elements[1].position=.78;L(nz.outputs[0],rp.inputs[0]);sx=N("ShaderNodeSeparateXYZ");L(co.outputs["UV"],sx.inputs[0])
def ma(op,a,b_=None):
    n=N("ShaderNodeMath");n.operation=op
    for i,x in enumerate((a,b_)):
        if x is None:continue
        if hasattr(x,"links") or hasattr(x,"is_output"):L(x,n.inputs[i])
        else:n.inputs[i].default_value=x
    return n.outputs[0]
fx=ma('SINE',ma('MULTIPLY',sx.outputs[0],math.pi));fy=ma('SINE',ma('MULTIPLY',ma('POWER',sx.outputs[1],.55),math.pi));al=ma('MULTIPLY',ma('MULTIPLY',ma('MULTIPLY',fx,fx),fy),ma('MULTIPLY',rp.outputs[0],.42))
df=N("ShaderNodeEmission");df.inputs[0].default_value=(1,.93,.85,1);df.inputs[1].default_value=.75;tr=N("ShaderNodeBsdfTransparent");mx=N("ShaderNodeMixShader");L(al,mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(df.outputs[0],mx.inputs[2]);L(mx.outputs[0],nt.nodes["Material Output"].inputs[0]);STEAM=mp
for x in(-4.6,-2.6,-.6):
    o=D.c.obj([(x-.75,22.4,3.2),(x+.75,22.4,3.2),(x+.95,22.4,6.0),(x-.95,22.4,6.0)],[(0,1,2,3)],m,"set",uv=[(x*.37%1*0,0),(1,0),(1,1),(0,1)],smooth=False);o.visible_shadow=False
o=D.c.obj([(-.35,-.05,.25),(.35,-.05,.25),(.42,-.05,1.35),(-.42,-.05,1.35)],[(0,1,2,3)],m,"set",uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False);o.parent=plate.e;o.visible_shadow=False
def pose(t):
    k,e=cut(t,CUT);STEAM.inputs["Location"].default_value=(.1*math.sin(t*.5),-t*.42,t*.12)
    # ---- Milo
    i1,i2,i3=idle(t,.4);dr=3.02;tilt=tw(t,[(2.3,0),(2.95,1),(3.35,1),(3.9,0)]);hap=tw(t,[(3.1,0),(3.8,1)]);see=tw(t,[(5.6,0),(6.0,1)]);hope=tw(t,[(8.3,0),(8.7,1)]);re=tw(t,[(12.9,0),(13.5,1)])
    at(milo,0,19.05,0,0);legs(milo);bn=tw(t,[(0,1),(3.3,1),(4.0,.15),(5.5,.35),(6,0)]);sg=tw(t,[(3.4,0),(3.8,1),(4.6,0)])
    B(milo,"hips",0,0,i3);B(milo,"chest",10*bn-3*sg+i1+3*hope*math.sin(t*2.6)*.4,0,i3*.6);B(milo,"head",14*bn-5*sg-3*see+i1*.5+tw(t,[(8.9,0),(9.2,4),(9.5,-3),(10.4,3),(10.7,-3)]),i2*.7,tw(t,[(3.4,0),(4.0,6),(5.4,3),(6,0),(8.5,0),(9.2,-5),(10.6,4)]))
    P0=Vector((.05,17.72,2.57));arm(milo,"L",-34,-6,6,-46+i1,-16);put=tw(t,[(4.6,0),(5.4,1)]);g=tw(t,[(8.5,0),(9.0,1),(10.3,.8),(11.2,.0)])
    if t<5.6:
        T=P0+Vector((-.62,.42,1.02+.07*math.sin(t*2)*(1-tilt)-.10*tilt))+Vector((-.2,.1,-.45))*put;reach(milo,"R",T);h=bone(milo,"hand.R")@Vector((0,-.05,-.28));tip=P0+Vector((-.05,-.02,.98-.12*tilt+.05*math.sin(t*2)*(1-tilt)))+Vector((-.45,.1,-.6))*put;z=(tip-h).normalized();spoon.e.matrix_world=Matrix.Translation(tip-z*.46)@z.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(r(20+70*tilt),4,'Z')
        u=t-dr
        if -.35<u<.0:drop.free(tip.x,tip.y,tip.z-.05-.06*(u+.35)/.35);drop.e.scale=((u+.35)/.35,)*3
        elif 0<=u<.36:drop.free(tip.x,tip.y,tip.z-.11-4.9*u*u)
        else:drop.free(0,0,-9)
    else:drop.free(0,0,-9);spoon.free(1.3,17.6,2.62,90,0,70);arm(milo,"R",-34-22*g,8,6+4*g,-46-20*g-i1,-16+40*g*math.sin(1.2)*.4)
    sm=.9*hap*(1-.35*see)+.35*hope;F(milo,smile=max(.12,sm)+.45*re,browUp=.25+.4*sg+.35*see*(t<8.3)+.5*re,browSad=.55*hope*(1-re),lookD=.85*bn,blink=max(.04,blink(t,[.7,3.75,5.9,8.35,10.1,12.7,15.0])),squint=.4*sg,**(mouth("milo",t) if t>3.2 or t<2.6 else {"press":.45}))
    # ---- Jace
    j1,j2,j3=idle(t,5);w=max(0,min(1,(t-5.6)/1.7));tv=1-(1-w)**1.6;d=5.6*tv;n=max(0,min(1,(7.15-t)/.35)) if t>5.6 else 0;sw=math.sin(d/1.7*2*math.pi)*n
    out=max(0,min(1,(t-15.35)/1.9));tn=tw(t,[(14.15,0),(15.1,1)]);od=1.0*out*out;n2=1 if out>0 else 0
    y=9.2+d-od;bob=legs(jace,((d if t<9 else od)/1.7,.85,max(n,n2*min(1,out*4))));at(jace,.15+.25*tn*0,y,bob,180+152*tn)
    dr_=tw(t,[(5.55,0),(5.95,1),(7.2,.95),(8.2,.0)]);D.door[1].rotation_euler[2]=r(-82*dr_);D.door[-1].rotation_euler[2]=r(82*dr_)
    fake=tw(t,[(11.4,0),(11.9,1),(14.3,1),(14.9,0)]);smk=tw(t,[(14.75,0),(15.5,1)]);urg=tw(t,[(5.7,1),(8.2,.6),(9.5,.1)])
    B(jace,"hips",0,sw*4,j3*.6);B(jace,"chest",3+5*urg+j1-3*fake,-sw*6,j3);B(jace,"head",-3+j1*.5+tw(t,[(6.2,0),(6.6,6),(6.9,-3),(7.6,5),(7.9,0),(12,0),(12.5,7),(13.0,0),(13.4,4),(13.8,0)])+9*smk*.6,j2+tw(t,[(6.6,0),(6.9,-14),(7.3,0)]),7*fake-5*smk)
    gr=tw(t,[(13.3,0),(13.9,1)]);arm(jace,"L",-14-sw*24-26*urg*(t>6),0,6,-34-28*urg,-10);arm(jace,"R",-14+sw*24,0,5,-26,-8)
    if t<13.65:plate.free(P0.x,P0.y,P0.z)
    if 13.0<t<14.4:
        q=tw(t,[(13.0,0),(13.65,1),(14.3,0)]);pc=P0+Vector((0,-.62,.02));rest=bone(jace,"hand.R")@Vector((0,-.05,-.28));reach(jace,"R",rest.lerp(pc,q))
    if t>=13.65:
        q=ss((t-13.65)/.75)
        if t>=14.4:arm(jace,"R",-30,0,4,-62,6)
        H=bone(jace,"hand.R")@Vector((0,-.10,-.52))+Vector((0,0,.06));p=P0.lerp(H,q);plate.free(p.x,p.y,p.z,0,0,40*q)
    F(jace,smile=max(1.15*fake,.0)+.0,browUp=.45*fake+.5*urg*(t<8.3),browAngry=.15*urg*(t<8.3)+.95*smk,browSad=.3*fake,squint=.45*fake+.55*smk,frown=0,lookD=.25*tw(t,[(5.9,0),(6.3,1),(7,.4),(12,0)]),lookL=.75*smk,blink=max(.10+.16*smk,blink(t,[6.4,8.2,9.8,11.6,13.95,14.75])),**{**mouth("jace",t,1.1),**({"wide":.35*smk} if t>14.6 else {})})
    if t>14.7:
        for o in jace.face:
            q=o.data.shape_keys.key_blocks
            if "smile" in q:q["smile"].value=max(q["smile"].value,.75*smk)
    warm=[((-4.6,14.4,7.6),430),((5.5,15.5,6),130),((2.2,22.6,8.2),420)]
    L=[lambda:S.shot(t,(2.9-.8*e,13.2+.7*e,5.0-.2*e),(-.15,19.0,3.45),30,warm,(0,18.6,3.9),2.6,(0,19,3.8)),
       lambda:S.shot(t,(-1.55+.25*e,14.75+.15*e,3.95),(.0,18.75,3.88),38,[((-3.6,14.6,7.2),360),((4.5,15.8,6),110),((2.2,22.4,8.2),420)],(0,18.2,3.6),1.7,(0,19,3.8)),
       lambda:S.shot(t,(-1.9+.25*e,18.55-.2*e,4.6),(.15,13.4,4.0),36,[((-3.6,18.6,7.6),420),((4.2,16.5,6),120),((.5,10.0,8),420)],(.1,14.2,4.6),1.8,(.1,14.2,4.2),.03),
       lambda:S.shot(t,(2.35-.3*e,12.75+.2*e,4.85),(.25,18.9,4.1),44,[((-3.8,14.6,7.2),400),((4.5,15.8,6),130),((2.2,22.6,8.2),440)],(0,18.6,4.5),1.3,(0,19,4.1)),
       lambda:S.shot(t,(-.75+.2*e,19.15-.45*e,4.5),(.12,14.9,4.55),54,[((-3.4,18.0,7.2),360),((4,17,6),110),((2.6,11.9,8.2),380)],(.1,14.3,4.7),1.3,(.1,14.8,4.5)),
       lambda:S.shot(t,(-3.2+.15*e,12.95+.05*e,4.3),(.0,15.9,4.2),31,[((-3.4,12.9,7.6),330),((2.8,12.9,5.2),90),((3.4,18.4,8.2),440)],(.0,14.6-1.0*out,4.6),1.2,(.1,14.6,4.5))][k];L()
if __name__=="__main__":main(pose)
