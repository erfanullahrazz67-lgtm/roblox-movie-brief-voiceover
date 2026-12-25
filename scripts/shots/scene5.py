"""Shots 5-8: Jace shows off the dish, the critic loves it, the crowd cheers, Milo watches from the kitchen door."""
from film import *
import kitchen
from cast import mat
voices([("jace","shot05_jace_take2",.35),("critic","shot06_critic_take2",7.6),("dad","shot07_dad_take3",11.75),("milo","shot08_milo_take2",16.0)])
CUT=[0,2.5,5.0,8.35,11.7,13.6,15.2,19.4];DUR=CUT[-1]
D,G=dining_room();K=kitchen.Kitchen(D);critic=G[2];jace,dad,milo=cast.jace(),cast.dad(),cast.milo()
def food():
    D.lathe((0,0,0),[(0,.012),(.34,.012),(.56,.07),(.58,.085),(.55,.08),(.34,.035),(0,.035)],D.PL,40);D.lathe((0,0,.075),[(.575,.008),(.583,.014),(.575,.018)],D.G,40)
    D.c.ball((0,0,.16),.26,mat("7A3514",.25,"noise",18,.35,.35,coat=.6),"set",(1.1,.85,.5),24);D.c.ball((0,0,.245),.16,mat("C8481E",.12,"noise",9,.1,coat=1),"set",(1.25,.95,.35),20)
    for j in range(7):a=j*.9;D.c.ball((.36*math.cos(a),.36*math.sin(a),.09),.065,mat(["4F8A35","E2A63A","C23B2A"][j%3],.35,coat=.4),"set",(1,1,.85),12)
    for j in range(5):a=j*1.257;D.c.ball((.07*math.cos(a),.07*math.sin(a),.32),.05,mat("3F8A36",.6),"set",(1.5,.7,.35),10)
plate=Prop(D,food)
def fk():
    S=mat("D5D8DD",.15,metal=1);D.c.tube([(0,0,-.35),(0,.01,0),(0,-.01,.22)],.022,S,"set")
    for q in(-1.5,-.5,.5,1.5):D.c.tube([(q*.018,-.01,.21),(q*.026,-.03,.28),(q*.024,0,.42)],.010,S,"set")
    D.c.ball((0,-.01,.40),.075,mat("7A3514",.25,"noise",18,.35,.35,coat=.6),"set",(1.1,.8,.8),12)
fork=Prop(D,fk);bite=max(fork.e.children,key=lambda o:len(o.data.polygons));S=Stage();steam=[]
cz=critic.scale
def pose(t):
    k,e=cut(t,CUT);i1,i2,i3=idle(t,.5)
    # Jace: struts forward, sweeps the plate high, bows it down to the critic, smug
    up=tw(t,[(.1,.35),(1.1,1),(3.9,1),(4.9,.0)]);w=max(0,min(1,t/2.0));trv=1-(1-w)**1.7;x0,y0=.3,7.6;x1,y1=.45,3.6;d=trv*4.0;n=max(0,min(1,(1.9-t)/.4))
    rz=tw(t,[(2.6,0),(3.4,-14),(4.3,-14),(5.0,48)]);at(jace,x0+(x1-x0)*trv,y0-(y0-y1)*trv,legs(jace,(d/1.7,.85,n)),rz)
    lp=tw(t,[(.5,0),(1.2,1),(2.4,.6),(3.0,1),(4.6,.4),(11.8,.4),(12.4,1)])
    B(jace,"hips",0,0,2+i3);B(jace,"chest",-6*lp+i1+tw(t,[(4.0,0),(5,10),(6.2,2)]),tw(t,[(.4,-8),(1.4,7),(2.6,-6),(3.6,8),(4.8,0)]),-4*lp);B(jace,"head",-5*lp+i1*.4,tw(t,[(.3,0),(1.0,18),(1.9,-20),(2.8,10),(3.6,0)])+i2*.6,tw(t,[(.8,0),(1.4,5),(3,-5)]))
    arm(jace,"R",-24-128*up,0,10+6*up,-20-24*up-46*(1-up)*(t>3.9),14*(1-up));sw=tw(t,[(.2,0),(.9,1),(2.0,.25),(2.7,.2),(3.2,1),(4.2,.6),(5,0)]);arm(jace,"L",-22-38*sw,-30*sw,12+30*sw,-26-10*sw,-10,0,0,14*sw)
    F(jace,smile=1.0,browUp=.45+.4*lp,browAngry=.3*(t>12),blink=max(.06,autoblink(t,2)),**mouth("jace",t,1.35))
    if t<5.0:plate.held(jace,"R",(0,-.02,-.36) if up<.5 else (0,-.02,-.40),level=t*10);plate.e.location=bone(jace,"hand.R")@Vector((0,-.05,-.36-.33*up))+Vector((0,0,.03+.10*(1-up)))
    tb=Vector((*TB[1],2.03));cp=critic.p0+critic.d*-.95
    if t>=5.0:plate.free(cp.x,cp.y,2.04)
    # crowd
    ch=tw(t,[(11.62,0),(12.2,1)]);sh=tw(t,[(7.0,0),(7.5,1),(9.0,.7),(10,.1)])
    for c in G:
        if c is critic:continue
        dl=.09*(c.i%6);u=tw(t-dl,[(11.6,0),(12.15,1)]);sit(c,max(0,u));tx,ty=(jace.arm.location.x,jace.arm.location.y) if t<5.2 else((critic.p0.x,critic.p0.y) if t<11.6 else(.5,3.5));guest_idle(c,t,1,tx,ty,joy=.5,cheer=max(0,u),shock=.0 if t<5 else .35*sh)
    # Critic: doubtful, bite, freeze, eyes wide, melts
    sit(critic,0);bt=tw(t,[(5.05,0),(5.5,.15),(6.15,1),(6.55,1),(7.2,.35),(8.2,.2)]);fr=tw(t,[(6.75,0),(6.95,1),(7.9,1),(8.4,.4)]);w1,w2,w3=idle(t,1.2,1-fr*.9);am=tw(t,[(8.0,0),(8.5,1)]);cw=max(0,1-abs(t-6.75)/.3)
    B(critic,"hips");B(critic,"chest",4+w1+7*bt*(t<6.6)-9*fr-3*am,look(critic,-1,2,.12*am)+w2,w3);B(critic,"head",10-6*bt-10*fr-tw(t,[(9.2,0),(9.6,8),(10.6,2)])+w1*.4,w2+look(critic,*((jace.arm.location.x,jace.arm.location.y) if t<5 else(-.2,3.0)),.55*am+(1 if t<5 else 0)*.7),tw(t,[(5,3),(6.9,0),(8.6,-5),(9.6,4)]))
    arm(critic,"L",-36,0,4,-62+20*fr*0,20,0);gs=tw(t,[(8.3,0),(8.9,1),(10.2,.8),(11.2,.3)]);arm(critic,"R",-26-40*gs,0,6+8*gs,-66+24*gs,18-30*gs,0)
    if 5.0<=t<7.9:
        M=bone(critic,"head");mo=M@Vector((0,-.70,.19));q=bt if t<6.6 else tw(t,[(6.6,1),(7.5,.4)]);lo=cp+Vector((0,0,2.75));side=Vector((-critic.d.y,critic.d.x,0));T=lo.lerp(mo,q)-side*.52-critic.d*.42+Vector((0,0,-.12))
        e_=reach(critic,"L",T);h=bone(critic,"hand.L")@Vector((0,-.05,-.28));tip=lo.lerp(mo,q)+(Vector((0,0,-.05)) if t<6.55 else Vector((0,0,0)));z=(tip-h).normalized();fork.e.matrix_world=Matrix.Translation(tip-z*.40)@z.to_track_quat('Z','Y').to_matrix().to_4x4()
        fork.e.scale=(1,1,1)
    else:fork.free(cp.x+.7,cp.y-.1,2.06,90)
    bite.hide_render=t>6.5
    m=mouth("critic",t,1.25)
    if t<7.6:m["open"]=max(m["open"],.75*max(0,min(1,(t-5.95)/.2))*(t<6.42)*1.0)
    F(critic,browAngry=.55*(1-tw(t,[(6.5,0),(6.9,1)])),browUp=max(fr,.75*am)*1.15,squint=.35*(t<6.6),lookD=tw(t,[(5,.7),(6.2,.1)]) if t<6.6 else 0,blink=0 if 6.75<t<8.15 else autoblink(t,4),smile=.95*am,round=max(m.pop("round"),.25*fr*(t<8)),**m)
    # Dad: watches, then bursts with pride
    at(dad,-3.3,3.1,0,tw(t,[(4.6,52),(5.2,62),(11.55,62),(12.0,24)]));j1,j2,j3=idle(t,2.2);pr=tw(t,[(11.45,0),(11.62,-.18),(12.0,1),(13.4,.85),(14.6,.6),(15.5,.6)]);pu=math.sin(t*9)*max(0,min(1,(t-12)/.3))*(t<15.2)
    legs(dad);dad.arm.location.z=.10*abs(math.sin((t-11.9)*6))*(11.9<t<14.5);B(dad,"hips",0,0,j3);B(dad,"chest",-9*pr+j1,j2*.5,j3+2*pu*pr);B(dad,"head",-11*pr+j1*.4+3,j2,3*math.sin(t*3)*pr)
    for sd in("L","R"):arm(dad,sd,-14-142*pr+6*pu*(1 if sd=="L" else -1),0,8+17*pr,-20-14*pr+7*pu,10*(1-pr))
    F(dad,browAngry=.35,smile=.7+.5*pr,browUp=.3+.3*max(0,pr),blink=max(.1*(1-pr),autoblink(t,5)),**{q:v+(.55*pr*(q=="open")*(t>13.3)) for q,v in mouth("dad",t,1.7).items()})
    # Milo pushes the kitchen door open a little, hopeful smile fades
    dr=tw(t,[(11.9,0),(12.9,1)]);D.door[1].rotation_euler[2]=r(-80*dr);D.door[-1].rotation_euler[2]=r(80*dr)
    fd=tw(t,[(16.0,0),(17.0,.75),(18.2,1)]);k1,k2,k3=idle(t,3.1);at(milo,.1,15.2-2.9*tw(t,[(12.1,0),(13.7,1)]),0,tw(t,[(12,0),(15.3,-3)]));legs(milo)
    B(milo,"hips",0,0,k3*.7);B(milo,"chest",k1-3*(1-fd)+8*fd,0,k3);B(milo,"head",-4*(1-fd)+k1*.5+tw(t,[(15.2,0),(16.4,2),(17.6,3),(18.3,13)]),look(milo,*jace.arm.location.xy,.5)+k2*.5,tw(t,[(15.8,0),(17,4)]))
    arm(milo,"L",-20-6*k1*.1,-10,4,-58,-26);arm(milo,"R",-50+22*fd,0,10,-52+14*fd,4)
    F(milo,smile=.95*(1-fd)*(1-.0),browUp=.6*(1-fd),browSad=1.05*fd,frown=.7*fd,lookD=tw(t,[(17.7,0),(18.3,.9)]),blink=max(.04,blink(t,[15.7,17.1,18.35]),.12*fd),lookR=.35*(1-tw(t,[(17.7,0),(18.3,1)])),**mouth("milo",t))
    L=[lambda:S.shot(t,(-.2-.5*e,-7.2+1.5*e,4.9),(.25,5.0-.8*e,3.9),32,[((-5,-6,9.5),900),((8,-7,6),260),((1,10,10),500)],(.4,4,4.5),3),
       lambda:S.shot(t,(-2.3+.7*e,-2.3,4.3-.15*e),(.45,3.7,4.95-.45*e),34,[((-4.2,-2.4,7.6),520),((5,-1,5.5),120),((3,8.2,9),620)],(.45,3.4,4.7),1.5,(.4,3.6,4.6)),
       lambda:S.shot(t,(6.75-.35*e,5.0+.05*e,4.15),(critic.p0.x+.55,critic.p0.y+.2,3.55+.1*e),32,[((7.0,2.4,7.2),430),((-1,3,5),110),((.2,10.2,8.5),560)],critic.p0+Vector((.3,-.2,3.9)),1.4,critic.p0+Vector((0,0,3.8))),
       lambda:S.shot(t,(6.0-.45*e,5.5+.05*e,4.05),(critic.p0.x+.15,critic.p0.y+.1,3.88),42,[((7.0,2.6,7.2),400),((-1,3,5),100),((.2,10.2,8.5),560)],critic.p0+Vector((.3,-.3,3.95)),1.3,critic.p0+Vector((0,0,3.9))),
       lambda:S.shot(t,(1.6-.6*e,-7.4+.6*e,3.2),(-.4,5,4.5),30,[((-5,-6,9.5),950),((8,-7,6),280),((1,10,10),520)],(-1.5,3,4.6),3,wob=.05),
       lambda:S.shot(t,(-2.0-.2*e,-2.7+.35*e,3.4),(-3.2,3.2,4.85),34,[((-5.5,-2.5,8),520),((4,-1,5),150),((-1,8,9),600)],(-3.3,2.7,5),1.6,(-3.3,3.1,4.8),wob=.03),
       lambda:S.shot(t,(.95-.3*e,5.2+1.6*e,4.35),(.1,12.1,4.15),46,[((-2.6,7.4,7.4),330),((4.2,8.5,5),80),((1.5,15.4,7.6),520)],(.1,11.9,4.4),1.3,(.1,12.2,4.3))][k];L()
if __name__=="__main__":main(pose)
