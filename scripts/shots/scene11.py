"""Shots 11-12: Dad points at the kitchen and shouts, the guests laugh, one tear."""
from film import *
from cast import mat
voices([("dad","shot11_dad_take1",.35)])
CUT=[0,1.55,3.0,4.7,11.0];D,G=dining_room();jace,dad,milo=cast.jace(),cast.dad(),cast.milo();S=Stage()
W=mat("DDF1FF",.03,coat=1,emit=.25);tear=Prop(D,lambda:(D.c.ball((0,0,0),.034,W,"set",(1,.6,1.25),16),D.c.ball((0,0,.045),.018,W,"set",(1,.6,1.6),12)))
def facept(c,x,z,off):return bone(c,"head")@(c.front(x,z,off)-c.J["head"])
def pose(t):
    k,e=cut(t,CUT)
    # Dad: pulls back, then throws his arm at the kitchen door
    pt=tw(t,[(.05,0),(.35,-.12),(.62,1),(4.6,1),(5.6,.0)]);j1,j2,j3=idle(t,2.2);yell=tw(t,[(.2,0),(.6,1),(2.2,1),(2.8,.35)]);at(dad,1.85,0,legs(dad)*1,-90+tw(t,[(.1,0),(.6,-9),(4.6,-9),(5.6,-4)]))
    B(dad,"hips",0,0,j3*.5);B(dad,"chest",12-6*pt+4*yell+j1,-6*pt,j3*.5-4*pt);B(dad,"head",10-5*yell+j1*.5+1.5*yell*math.sin(t*17),tw(t,[(.2,0),(.6,-6),(1.1,-16),(1.5,2),(4,4)])+j2*.4,3*pt)
    arm(dad,"R",-12-10*pt,-14*pt,8+76*pt,-46*(1-pt)-5,14*(1-pt));arm(dad,"L",10,0,12+6*yell,-32-12*yell,-10)
    m=mouth("dad",t,1.7);sp=max(0,min(1,(t-.6)/.08,(2.06-t)/.12));m["open"]+=.42*sp;m["wide"]+=.25*sp;F(dad,browAngry=1.1,squint=.35-.2*yell,lookD=.3,blink=max(.10,autoblink(t,5)),frown=.4*(1-sp),**m)
    # Milo flinches, looks at the laughing guests, turns away, hangs his head, one tear
    fl=tw(t,[(.45,0),(.7,1),(1.6,.5),(3,.3)]);tn=tw(t,[(4.4,0),(5.6,1)]);dn=tw(t,[(5.0,0),(6.3,.45),(8.4,.6),(9.6,1)]);i1,i2,i3=idle(t,.4,.8);sob=.8*math.sin(t*5.5)*max(0,min(1,(t-6.5)/.8))
    at(milo,-1.72-.16*fl,0,0,90-62*tn);legs(milo);B(milo,"hips",0,0,i3*.5);B(milo,"chest",4-9*fl+8*dn+i1+sob,0,i3*.5);B(milo,"head",-8+3*fl+14*dn+i1*.5+sob*.8,tw(t,[(3.0,0),(3.5,38),(4.0,38),(4.5,-14),(5.6,0)])+i2*.5,3*dn)
    h=1-.55*dn
    for sd,q in(("L",1),("R",-1)):arm(milo,sd,-14*h-12*fl+i1*.4,0,3,-52*h-14*fl+4*dn*q,-24*h)
    td=max(0,min(1,(t-7.5)/1.9));F(milo,browSad=.8+.35*dn,browUp=.7*fl*(t<4),frown=.45+.55*dn,open=.22*fl*(t<2.2),lookU=.8*(1-tn),lookD=.8*tw(t,[(5,0),(6.3,.5),(8.4,.4),(9.6,1)]),lookL=.8*(3.0<t<4.4),squint=.4*dn,blink=max(blink(t,[.62,2.9,4.45,5.9,7.42,9.9]),.18*dn),press=.3*max(0,math.sin(t*4))*dn)
    if t>7.35:
        z=4.415-.23*td**1.5-(0 if t<9.4 else (t-9.4)**2*4);x=.262+.02*td;p=facept(milo,x,max(z,4.10),.028);
        if z<4.10:p=p+Vector((0,0,(z-4.10)))
        tear.free(p.x,p.y,p.z,0,0,math.degrees(milo.arm.rotation_euler[2]));tear.e.scale=(min(1,(t-7.35)/.35),)*3
    else:tear.free(0,0,-9)
    # everyone laughs, Jace smirks
    lg=tw(t,[(2.3,0),(3.1,1),(9,1),(10.5,.7)])
    for c in G:sit(c,0);guest_idle(c,t,1,-1.6,0,joy=.0,laugh=lg*(.75+.25*math.sin(c.i)),shock=.7*(1-lg)*(t>.5))
    k1,k2,k3=idle(t,5);at(jace,6.2,3.4,0,-58);legs(jace);lj=lg*math.sin(t*14);B(jace,"hips",0,0,3);B(jace,"chest",-3*lg+k1+lj,0,-3);B(jace,"head",-6*lg+k1*.5,k2,5);arm(jace,"R",-16,0,6,-72+k1,-38);arm(jace,"L",-16,0,6,-66-k1,-38);F(jace,smile=1.1,open=.35*lg*(.6+.4*math.sin(t*14)),browAngry=.35,browUp=.3,squint=.4*lg,blink=max(.12,autoblink(t,8)))
    L=[lambda:S.shot(t,(-1.75+.2*e,5.3-.15*e,3.95),(1.25,.55,4.5),31,[((-3.6,3.2,7.6),520),((3.4,5.6,5),130),((5.2,-4.0,9.0),760)],(1.6,.3,4.9),1.6,(1.8,0,4.8),.03),
       lambda:S.shot(t,(.3+.1*e,-9.5+.3*e,4.6),(.1,2,4.1),32,[((-5,-8,9.5),950),((8,-9,6),280),((1,6.5,10),650)],(0,0,4.3),3),
       lambda:S.shot(t,(-2.3,2.1+.3*e,4.25),(-4.45,7.4,3.5),32,[((-1,1.5,8),420),((2,6,6),130),((-7,10.4,9),420)],(-4.6,6.5,3.8),2,(-4.6,7.2,3.6),.03),
       lambda:S.shot(t,(.15-1.0*e,-6.6+3.2*e,4.15-.15*e),(-1.55+.02*e,0,4.15-.12*e),50,[((-4.6,-5.0,7.4),430-130*e),((3.2,-3.5,5),100),((-3.6,4.6,8.4),640)],(-1.7,-.55,4.3),1.0,(-1.7,0,4.2))][k];L()
if __name__=="__main__":main(pose)
