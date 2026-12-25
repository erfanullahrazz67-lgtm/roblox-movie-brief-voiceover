"""Shots 14-19: the mountain of plates, the broken promise, the red notebook, Jace alone in the dark."""
from film import *
import dining,kitchen
from cast import mat
VO=[("milo","shot15_milo_take2",7.2),("jace","shot16_jace_take2",9.75),("milo","shot17_milo_take2",13.35),("jace","shot18_jace_take2",20.0)]
voices(VO);CUT=[0,2.7,5.2,7.0,9.7,12.9,15.6,18.9,22.3,27.5]
D=dining.Set();D.build();K=kitchen.Kitchen(D);milo,jace=cast.milo(),cast.jace();S=Stage((.13,.15,.22),.45,.15,cols=((1,.86,.70),(.55,.70,1),(.75,.85,1)),sizes=(2.4,4.5,2.4))
R=__import__("random").Random(6)
def stack(x,y,n,z=2.55):
    for i in range(n):
        a,b=R.uniform(-.05,.05),R.uniform(-.05,.05);D.lathe((x+a,y+b,z+.085*i),[(0,.0),(.30,.0),(.52,.06),(.54,.075),(.51,.07),(.30,.025),(0,.02)],D.PL,30)
        if R.random()<.5:D.c.ball((x+a+R.uniform(-.35,.35),y+b-.35,z+.085*i+.05),.05,mat("9A4A22",.4),"set",(1.4,1,.4),8)
for x,y,n in((3.0,22.6,17),(4.05,22.9,24),(3.6,22.0,9),(4.8,22.35,6)):stack(x,y,n)
FO=mat("F7FAFF",.25,coat=.8,sss=.3)
for i in range(60):a=R.random()*6.28;q=R.random()**.5;D.c.ball((6.3+.78*q*math.cos(a),22.55+.42*q*math.sin(a),2.72+.10*R.random()),R.uniform(.05,.13),FO,"set",n=10)
G_=mat("E0A33A",.16,metal=1,coat=.4)
def cup():
    D.lathe((0,0,-.42),[(0,0),(.27,0),(.27,.12),(.22,.14)],mat("1E1614",.35,coat=.5),24);D.lathe((0,0,-.28),[(.20,0),(.10,.05),(.05,.12),(.05,.2),(.12,.26),(.26,.42),(.33,.66),(.34,.78),(.31,.78),(.28,.62),(.10,.32),(0,.30)],G_,32)
    for q in(-1,1):D.c.tube([(q*.30,0,.38),(q*.50,0,.40),(q*.50,0,.18),(q*.25,0,.08)],.035,G_,"set")
trophy=Prop(D,cup);RED=mat("9E1B22",.75,"noise",22,.5,.35);PG=mat("EADFC4",.9,"diag",60,.3)
def book():
    D.box((0,0,0),(.62,.13,.84),PG,.01);D.box((0,-.08,0),(.70,.035,.92),RED,.02);D.box((0,.08,0),(.70,.035,.92),RED,.02);D.box((-.34,0,0),(.05,.19,.92),RED,.02);D.box((.22,0,0),(.05,.21,.94),mat("4A2A1A",.7),.01);D.box((-.02,-.105,.12),(.36,.012,.22),PG,.005)
    for i,w in enumerate((.26,.20)):D.box((-.02,-.115,.16-.08*i),(w,.006,.018),mat("2A1A14",.8),0)
note=Prop(D,book);plate=Prop(D,lambda:D.lathe((0,0,0),[(0,.0),(.30,.0),(.50,.06),(.52,.075),(.49,.07),(.30,.025),(0,.02)],D.PL,34));sponge=Prop(D,lambda:(D.box((0,0,0),(.34,.12,.22),mat("E8C63A",.9,"noise",50,.6),.03),D.box((0,.075,0),(.34,.04,.22),mat("3F7A4A",.95,"noise",70,.6),.01)))
def pose(t):
    k,e=cut(t,CUT);i1,i2,i3=idle(t,.4);j1,j2,j3=idle(t,5)
    off=24.55;lt=.62 if t<off else 0;K.power(lt,(1,.88,.70))
    # ---- Milo at the sink, turns, notebook, leaves
    tn=tw(t,[(5.6,0),(6.9,1)]);wk=ss((t-9.7)/.01);bk=tw(t,[(13.0,0),(14.0,1)]);wt=max(0,min(1,(t-22.0)/2.15))
    if t<22.0:
        x,y,rz=(5.7,21.05,180-0*tn-150*tn);pos=(x-2.2*wk*1,y-2.9*wk);at(milo,pos[0],pos[1],0,rz if wk<1 else 18);legs(milo)
    else:
        A,Bp=Vector((2.6,18.6)),Vector((-1.35,13.3));q=wt;p=A.lerp(Bp,q);d=(Bp-A).length*q;n=max(0,min(1,(t-22.0)/.3,(24.15-t)/.3));b=legs(milo,(d/1.7,.85,n)) if n>0 else legs(milo);at(milo,p.x,p.y,b,-36+tw(t,[(24.0,0),(24.4,-14)]))
        if t>24.75:lv=min(1,(t-24.75)/1.2);b=legs(milo,(2.6*lv/1.7,.85,max(0,min(1,(t-24.75)/.2,(26-t)/.2))));at(milo,-1.35+.55*lv,13.3-3.4*lv,b,-10)
    sc=(1-tn)*(t<6);cir=t*7.2;brave=tw(t,[(13.2,0),(14.2,1)]);hurt=1-brave
    B(milo,"hips",0,0,i3*.6);B(milo,"chest",15*sc+6*hurt*tn+i1+sc*math.sin(cir)*1.5-3*brave,0,i3*.5+sc*math.cos(cir)*1.2);B(milo,"head",16*sc+tw(t,[(7.0,2),(7.6,-6),(9.4,0),(13.0,6),(13.9,8),(14.5,-6),(18,-5),(22,-2),(22.8,9)])*(1-sc)+i1*.5+(brave>.5)*(t<18.5)*2.2*math.sin(t*5.1),i2*.6,(1-sc)*tw(t,[(7,0),(8,5),(12,0),(14,-3),(18,2)]))
    if t<5.9:
        c0=Vector((5.75,22.28,3.10+.03*math.sin(t*3)));reach(milo,"L",c0+Vector((-.42,-.1,0)));plate.free(c0.x,c0.y,c0.z,62,0,0);reach(milo,"R",c0+Vector((.10+.17*math.cos(cir),-.30,.02+.15*math.sin(cir))));sponge.free(c0.x+.10+.17*math.cos(cir),c0.y-.10,c0.z+.02+.15*math.sin(cir),-10,0,0)
    else:
        plate.free(6.3,22.4,2.72,20);sponge.free(5.3,22.2,2.62,90)
        sw=math.sin((t-22)*5)*(22<t<24.1);arm(milo,"R",-12-30*(1-brave)*(t<13)-16*sw,0,3,-26-22*(1-brave),-14);arm(milo,"L",-12-26*(1-brave)+16*sw,0,3,-26-20*(1-brave),-14)
    if 13.0<t<21.9:
        up=tw(t,[(13.0,0),(13.9,1),(14.8,.75),(15.6,1),(20.6,.9),(21.6,.25)]);F0=milo.arm.matrix_world@Vector((-.55,-.62,2.3));F1=milo.arm.matrix_world@Vector((-.38,-1.28,3.45));reach(milo,"R",F0.lerp(F1,up));H=bone(milo,"hand.R")@Vector((0,-.05,-.28));note.free(H.x,H.y-.02,H.z+.34,-6,0,18+4*math.sin(t*2));tap=tw(t,[(15.8,0),(16.2,1),(17.0,1),(17.5,0)])
        if tap>0:reach(milo,"L",(milo.arm.matrix_world@Vector((.75,-.5,2.6))).lerp(Vector((H.x+.18,H.y-.20,H.z+.36+.03*math.sin(t*14))),tap))
    elif t<=13.0:note.free(0,0,-9)
    elif t<24.7:note.held(milo,"R",(0,-.05,-.40))
    else:note.held(milo,"R",(0,-.05,-.40))
    if 24.0<t<24.75:reach(milo,"L",(milo.arm.matrix_world@Vector((.9,-.4,2.5))).lerp(Vector((-2.45,12.55,4.0)),tw(t,[(24.05,0),(24.4,1),(24.75,.3)])))
    ey=.5*max(0,math.sin(t*3));F(milo,browSad=.95*hurt+.25*brave*(t<20)+.6*(t>22),browAngry=.55*brave*(t<22),browUp=.15*brave,frown=.7*hurt*(t<7 or 8.9<t<13)+.45*(t>22),lookD=sc*.75,lookU=.25*(1-sc)*(t<13),blink=max(sc*.22,autoblink(t,1.4)),**mouth("milo",t,1.1))
    # ---- Jace in the doorway tossing the trophy
    st=tw(t,[(18.75,0),(18.95,1)]);cold=tw(t,[(19.0,0),(19.7,1)]);la=max(0,min(1,(t-9.75)/.15,(11.1-t)/.3));lj=la*math.sin(t*22)
    ent=tw(t,[(21.6,0),(22.4,1)]);at(jace,1.05-.0*ent,12.75+1.45*ent,0,192-14*ent);legs(jace);D.door[1].rotation_euler[2]=r(-84);D.door[-1].rotation_euler[2]=r(84) if t<25.9 else r(84*(1-ss((t-25.9)/.8))+10*math.exp(-(t-25.9)*1.5)*math.sin((t-25.9)*6))
    B(jace,"hips",0,0,-5*(1-ent)+j3*.4);B(jace,"chest",-3-6*la+j1+2*lj+5*cold,0,-6*(1-ent));B(jace,"head",-2-9*la+1.5*lj+j1*.5+tw(t,[(19.2,0),(20.4,9)])+tw(t,[(11.2,0),(11.7,5),(12.4,-2)]),j2+tw(t,[(5.2,0),(6.0,8),(7,0),(11.3,0),(11.9,12),(12.6,8)]),8*(1-ent)*(1-cold)+4*lj)
    P=.86;tt=min(t,18.86);f=(tt/P)%1;s=int(tt/P)%2;ha=jace.arm.matrix_world@Vector((.62,-1.02,2.75));hb=jace.arm.matrix_world@Vector((-.62,-1.02,2.75));a,b=(ha,hb) if s else(hb,ha);air=max(0,min(1,(f-.18)/.64));p=a.lerp(b,ss(air)*.6+air*.4)+Vector((0,0,1.05*4*air*(1-air)))
    dp=.16*math.sin(min(1,f/.18)*math.pi)*(f<.18)
    if t<23:
        gr=st;reach(jace,"L",ha+Vector((0,0,-.18-dp*(1 if s else 0)))+Vector((0,0,-.1*gr)));reach(jace,"R",hb+Vector((0,0,-.18-dp*(0 if s else 1)))+Vector((0,0,-.1*gr)));trophy.free(p.x,p.y,p.z+.42-dp,0,(1 if s else -1)*360*ss(air)*(t<18.86),192)
    else:
        g=tw(t,[(23,0),(24,1)]);reach(jace,"L",ha.lerp(jace.arm.matrix_world@Vector((1.05,-.5,2.1)),g));reach(jace,"R",hb+Vector((0,0,-.28)));trophy.free(p.x,p.y,p.z+.42,0,0,192)
    F(jace,smile=1.1*(1-cold)*(1-.3*la),open=.0 if t>11.2 else .35*la*(.6+.4*math.sin(t*22)),browUp=.45*(1-cold),browAngry=.25*(1-cold)+1.0*cold,squint=.5*la+.45*cold,frown=.35*cold*(t>21.6),lookD=.0,blink=max(.10+.12*cold,autoblink(t,2.3) if not 19<t<21.5 else 0),**{q:v for q,v in mouth("jace",t,1.1).items() if q!="open"},) if la==0 else F(jace,smile=.9,browUp=.5,browAngry=.2,squint=.6*la,blink=max(.12,autoblink(t,2.3)),**{q:v+(.3*la*(.5+.5*math.sin(t*22)) if q=="open" else 0) for q,v in mouth("jace",t,1.2).items()})
    if la==0:
        for o in jace.face:
            q=o.data.shape_keys.key_blocks
            if "open" in q:q["open"].value=mouth("jace",t,1.1)["open"]
    m0=milo.arm.location;cool=((-3,16.5,7),150)
    L=[lambda:S.shot(t,(.9+.5*e,15.4+.5*e,5.3-.1*e),(4.9,21.6,3.2),32,[((6.2,22.0,8.4),420),((-4,15,7),160),((1.5,23.0,7),200)],(5.5,21.2,3.8),2.8,(5.4,21.6,3)),
       lambda:S.shot(t,(3.05+.25*e,20.1+.05*e,4.3),(5.75,21.55,3.55),40,[((4.2,19.8,7.4),330),((2.6,23.2,5),110),((7.6,20.2,8.2),380)],(5.5,21.2,4.0),1.5,(5.7,21.2,3.9)),
       lambda:S.shot(t,(-.9+.2*e,17.3-.25*e,4.2),(1.0,12.9,3.9),42,[((-2.2,16.2,7.4),400),((3.6,15.8,5),110),((2.4,10.4,7.6),420)],(1.0,12.5,4.4),1.7,(1,12.8,4.2)),
       lambda:S.shot(t,(3.55+.1*e,17.2+.35*e,4.4),(5.6,21.0,4.0),42,[((3.0,17.6,7.4),360),((8.2,18.2,5.5),120),((4.0,23.2,8),380)],(5.8,20.7,4.5),1.5,(5.7,21,4.2)),
       lambda:S.shot(t,(-.2+.15*e,16.7-.5*e,4.6),(1.05,12.75,4.45),54,[((-2.0,15.8,7.2),360),((3.4,15.4,5),100),((2.4,10.4,7.6),420)],(1.0,12.3,4.7),1.3,(1,12.8,4.4)),
       lambda:S.shot(t,(1.5+.1*e,14.2+.2*e,4.2),(m0.x,m0.y,3.75),38,[((.9,14.8,7.4),380),((6.2,15.5,5.5),120),((2.2,21.6,8.2),420)],(m0.x,m0.y-.9,4.0),1.8,(m0.x,m0.y,4)),
       lambda:S.shot(t,(2.0+.35*e,14.9+.55*e,4.3),(m0.x-.05,m0.y,4.1),50,[((.9,14.8,7.4),360),((6.2,15.5,5.5),110),((2.2,21.6,8.2),420)],(m0.x-.1,m0.y-.9,4.3),1.4,(m0.x,m0.y,4.1)),
       lambda:S.shot(t,(.3+.15*e,16.3-1.0*e,4.35),(1.05,12.75,4.3),50,[((-2.2,15.4,7.0),300),((3.6,15.0,5),70),((2.4,10.4,7.6),460)],(1.0,12.3,4.6),1.3,(1,12.8,4.4)),
       lambda:S.shot(t,(.55+.1*e,19.0-1.5*e,4.4-.05*e),(.55+.35*e,13.9,4.2+.1*e),44,[((-2.6,16.2,7.2),330 if t<off else 9),((4.6,15.0,5.6),90 if t<off else 170),((2.8,11.2,7.4),420 if t<off else 260)],(1.0,13.5,4.6),1.6,(1,14.2,4.3))][k];L()
    if t>=off:S.rig[1].data.color=(.35,.52,1);S.rig[2].data.color=(1,.62,.35)
    else:S.rig[1].data.color=(.55,.70,1);S.rig[2].data.color=(.75,.85,1)
if __name__=="__main__":main(pose)
