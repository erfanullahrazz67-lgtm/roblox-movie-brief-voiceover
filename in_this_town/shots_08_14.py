"""Animation for stories 8-14."""
from stage import *
from shots_01_07 import spark
sin=math.sin;cos=math.cos;pi=math.pi
# ============ 8 One Bar
def bars(s,f,k="barsG",sc=1.0):o=s._o(k,lambda:s._new(k),s.pr);h=f.J["head"]@Vector((0,0,1.65));o.matrix_world=T(h)@Matrix.Scale(sc,4)
@shot(8,0,"honk@1 honk@2")
def _(s):
    s.crane((0,-24,8),(0,20,4))
    for i in range(7):v=(i%2)*2-1;bars(s,s.a(f"E{i}",-7+i*2.4,(-2+(i%3)*5)-v*0+((s.t*6+i*4)%20-10)*(-v),0 if v>0 else 180,"run",tt=i),"barsG" if i%3 else "barsG2",1.3)
@shot(8,1,"tick@.4 tick@1.4")
def _(s):
    bars(s,s.a("E1",0,-.1*s.t,0,"slow shock"),"barsR",1.1)
    for i in range(4):x=(-9,9,-12,11)[i]+(1 if i%2==0 else -1)*s.t*9;s.a(f"E{i+3}",x,2.5+i*1.3,90 if i%2==0 else -90,"run")
    s.view(0,0,3.1,12,el=3,push=.8)
@shot(8,2,"ding@.2")
def _(s):
    s.place("office");s.p("elevframe",0,4,0,sc=1.05)
    for q in(-1,1):s.p("elevdoor",q*(2.5-1.0*s.u),4.1,0)
    bars(s,s.a("Mayor",0,2.4-.5*s.u,0,"slow grin",fR=40,lR=30*s.u,z=0),"barsR");s.a("E3",-3.9,3,20,"flat cross");s.view(-.4,3,3.7,14,el=4)
@shot(8,3,"tick@.3 tick@.7 tick@1.1 ding@1.3")
def _(s):
    s.place("office");s.p("elevframe",0,4,0,sc=1.05)
    for q in(-1,1):s.p("elevdoor",q*1.5,4.1,0)
    k=min(3,int(s.u*4.4));f=s.a("Mayor",0,1.9,0,"slow grin",fR=40,lR=34);bars(s,f,"barsR");s.on(f,"chest","web",(1.25,-.4,1.9),(0,0,0),1.1);s.on(f,"head","web",(-.7,-.3,1.0),(0,0,0),.8);s.a("E3",-3.9,3,20,"sleep sit");s.p("calendar",2.4,1.6,7.9,sc=.8);s.text(["MON","TUE","WED","THU"][k],2.4,1.45,7.7,.75,"22242C");s.view(-.2,3,3.9,14.5,el=4,push=.9)
@shot(8,4,"tick@.5 splash@2.3")
def _(s):
    s.place("diner");s.p("counter",0,2.4,0,sc=(.8,.8,.85));s.p("mug",-1.9,-.6,2.9-.5*s.u,rx=40+20*s.u,sc=1.4)
    for i in range(6):s.p("sweat",-1.9+.5*cos(i*1.9),-1.2-.12*i,3.1+.25*sin(i*2)-.4*s.u,sc=1.6)
    f=s.a("Grandpa",.6,0,0,"flat" if s.u<.55 else "happy",fR=62+30*step(s.u,.55,.8),eR=60+50*step(s.u,.55,.8),tR=-20);s.on(f,"handR","mug",(0,-.35,-.05),(-90*0,0,0),1.2);bars(s,f,"barsG2");s.view(-.4,0,3.5,12,az=-22,orb=44,el=5)
@shot(8,5,"whoosh@.3 whoosh@1.1 ding@2.2")
def _(s):
    y=-s.t*8;f=s.a("Mom",0,y,0,"run grin");s.on(f,"chest","backpack",(0,.95,1.0));s.on(f,"chest","router",(0,1.0,2.1));bars(s,f)
    for i in range(6):bars(s,s.a(f"E{i}",(-4.9,5.0)[i%2],-4-i*6,0,"slow",tt=i),"barsG2")
    for i in range(5):s.p("dust",sin(i*3)*1.2,y+2+i*1.1,.5+(i%2)*.4,sc=.7-.1*i)
    s.view(0,y,3.2,14,az=16,el=5,orb=-30)
@shot(8,6,"buzz@.7")
def _(s):f=s.a("Leo",0,0,0,"phone sad",tt=-s.t*.9);s.on(f,"handR","phone",(0,-.2,0));bars(s,f,"barsR",.8);s.view(0,0,3.7,8,el=2,push=.8)
@shot(8,7,"honk@.1 honk@.7 honk@1.3 hit@.2")
def _(s):s.a("Leo",0,-2,195,"phone",tt=-s.t*.9);s.p("bus",0,58-34*s.u,0,0,1);s.cam;s.view(0,0,3.0,12,el=-3,lens=30+30*s.u,push=1.7,shake=.03)
@shot(8,8,"tick@.4 tick@1")
def _(s):s.p("bus",0,17-3*s.u,0);bars(s,s.a("Leo",0,0,0,"scared",tt=-s.t*.85,eye=1+.9*s.u,blink=0),"barsR",.01);s.view(0,0,3.7,5.6,el=1,push=.75)
def router(s,plug):
    s.p("bigrouter",-3.4,2.2,0,sc=.95);s.text("TOWN WI-FI",-3.4,.95,2.05,.5,"FFFFFF");s.p("socket",3.7,-1,1.4);s.p("plug",3.0-1.6*plug if plug<=1 else 1.4,-1,1.4 if plug==0 else 1.4-.8*min(1,plug),rz=180,ry=0);link(s,"cable",(-1.4,1.6,.4),(1.6,-.4,.3));link(s,"cable",(1.6,-.4,.3),(2.45-1.6*plug,-1,1.4-.8*plug))
@shot(8,9,"tick@.4 tick@.9 tick@1.4 zap@2.7")
def _(s):
    q=step(s.t,s.d*.78,s.d);router(s,q);r_=1.5*s.u;f=s.a("Leo",.6+.8*min(1,s.u*1.2),-.6,60,"slow scared",fR=30+40*s.u,cx=26,eR=0,tt=-s.t*.9);bars(s,f,"barsR",.8);s.p("bus",0,24-6*s.u,0);s.view(.4,-.5,2.3,12,az=-12,el=7,push=.85)
@shot(8,10,"zap@.05 hit@.2")
def _(s):
    t0=s.t;s.t=.4;s.a("Leo",0,-2.2,195,"shock",fR=60);s.p("bus",0,8.0,0)
    for i,m in enumerate(("run","walk","jump","wave","dance","run")):s.a(f"E{i}",(-5,5.2,-6.5,6.8,-4.6,4.5)[i],(1,3,6,8,12,15)[i],(-1)**i*60,m+" shock",tt=i)
    s.p("duck",-3,-1.2,2.4,rx=30);s.p("coffee",3.4,-.4,3,ry=50);s.t=t0;s.view(0,0,3,15,az=-28,orb=20,el=9)
@shot(8,11,"tick@.8 tick@1.6 tick@2.4 creak@1.2")
def _(s):
    t0=s.t;router(s,1);s.t=.2;s.a("Leo",.1,-.7,60,"scared",cx=40,fR=62,eR=0,lx=1.6*sin(t0*2.6),lz=-.5,blink=0);s.a("Mayor",-4.6,5,30,"run shock");s.p("bus",3,22,0);s.t=t0;s.view(1.9,-1,1.9,12,az=-10,el=8,push=.74)
# ============ 9 I'm Bored
def sink(s,n,x,y,q,do="",rz=0,**k):s.p("hole",x,y,.12,sc=1.15*min(1,q*6+.001));return s.a(n,x,y,rz,do,z=.05-4.9*max(0,q)*(.8 if n in("Mia",) or n[0]=="S" else 1),**k)
@shot(9,0,"bubble@1 bubble@1.7 bubble@2.4")
def _(s):
    s.crane((0,-24,9),(0,20,2))
    for i in range(8):sink(s,f"E{i}",-7.5+i*2.2,-4+(i%3)*5,max(0,min(1,(s.t-.9-i*.25)/1.4)),"shrug flat" if i%2 else "up shock",tt=i)
@shot(9,1,"bubble@.3 bubble@1.2")
def _(s):q=.25+.5*s.u;f=sink(s,"S1",0,0,q,"phone dead");s.on(f,"handR","phone",(0,-.2,0));s.view(0,0,1.6,9,el=52,push=.85)
@shot(9,2,"bubble@.5 bubble@.8 bubble@1.1 bubble@1.4 bubble@1.7 bubble@2")
def _(s):
    s.place("class");s.a("Teacher",3,6.6,180,"write",fR=120);s.text("2 + 2 =",3,8.2,6,1.1)
    for i in range(11):x,y=-6+(i%4)*3.9+(i//4)*.3,3.2-(i//4)*3.4;q=max(0,min(1,(s.t-.4-i*.17)/.8));q<.98 and s.p("schooldesk",x,y,0);sink(s,f"S{i}",x,y+.8,q,"sit dead" if q<=0 else "up dead",180 if 0 else 180)
    s.view(0,2,2.6,18,az=8,el=22,push=.92)
@shot(9,3,"bubble@1.4")
def _(s):s.place("square");s.p("podium",0,-1.7,0,sc=.95);q=step(s.t,1.2,s.d+.3);f=sink(s,"Mayor",0,0,q,"talk" if s.t<.8 else "dead shrug");s.on(f,"head","mayorhat",(0,0,1.2));s.view(0,0,3.6,12,el=3,push=.85)
@shot(9,4,"cheer@.2 bell@.4")
def _(s):
    s.place("square");s.p("podium",0,-1.7,0,sc=.95);f=s.a("Dog#0",0,0,0,"happy wave",z=.7);s.on(f,"head","mayorhat",(0,0,1.2));crowd(s,5,-6,6,2.4,4,"clap/up happy",0);s.view(0,0,4.2,12,el=2,push=.72,crash=.3,snap=.1)
@shot(9,5,"bubble@.6 bubble@1.8 boing@2.5")
def _(s):
    s.O=Vector((-900,-700,0));s.p("cutfloor",0,2,0);s.p("sofa",0,1.2,-7.1);s.p("floorlamp",4,2,-7.1);s.p("floorlamp",-4,2,0);q=step(s.t,.4,s.d*.8);z=-6.4*q;s.p("hole",0,-.2,.05,sc=1.2*(1-step(s.t,2.6,3)));s.p("lawnchair",0,0,z,sc=1.05);f=s.a("Grandpa",0,0,0,"sit happy",z=z+.1);s.on(f,"handR","drink",(0,-.3,.2),sc=1.3);s.view(0,-2,.8-3.2*q,17,el=3)
@shot(9,6)
def _(s):
    f=s.a("Mia",0,0,-10,"headdown",cx=26,fR=66,eR=20);s.on(f,"handR","lens",(0,-.6,.3),(0,0,0),.9)
    for i in range(5):s.p("hole",-3+i*1.6,-2.4-(i%2)*1.1,.12,sc=.9)
    s.view(0,-.6,2.4,11,az=-30,orb=55,el=12)
@shot(9,7,"rise@.3 bubble@1.5")
def _(s):q=max(0,(s.t-s.d*.7)/2.2);sink(s,"Mia",0,0,q,"smirk talk" if s.u<.7 else "grin");s.view(0,0,3.6,6.5,el=2,push=.62)
@shot(9,8,"whoosh@.2 whoosh@.8")
def _(s):
    s.noblob=True;s.O=Vector((-900,-900,0));v=s.t*16;R_=random.Random(2)
    for i in range(8):z=((i*8+v)%64)-32;s.p("soil" if i%2 else "soil2",0,5,z)
    for i in range(22):s.p("gem",R_.uniform(-7,7),4.2,((R_.uniform(0,40)+v)%40)-20,ry=i*31,sc=R_.uniform(.6,1.4))
    s.a("Mia",0,0,s.t*70,"flail laugh",rx=sin(s.t*3)*25);s.light(0,-6,3,900);s.view(0,0,2.6,11,el=2,push=.9)
def cave(s):
    s.place("cave");s.O=s.O+Vector((0,-2,0));B=abs(sin(s.t*7))
    for i,(x,z,n) in enumerate(((-9,6,"neonP"),(-4.5,7,"neonB"),(4.5,7,"neonG"),(9,6,"neonP"))):s.p(n,x,11,z,ry=25*sin(s.t*2+i))
    s.p("disco",0,5,11.5,rz=s.t*90,sc=1.4+.1*B)
    for x in(-6.5,6.5):s.p("speaker",x,7,0,sc=1.3+.07*B)
    s.light(0,-2,9,2600,("FF5CCB","5CD9FF","A5FF5C")[int(s.t*2.4)%3])
@shot(9,9,"cheer@.3")
def _(s):
    cave(s);R_=random.Random(8)
    for i in range(11):s.a(f"S{i}",-5.6+(i%4)*3.6+(i//4)*.5,4.5-(i//4)*2.9,R_.uniform(-30,30),"dance",tt=i*.4)
    f=s.a("Mia",0,-4.4,0,"dance laugh");s.on(f,"handL","pizza",(0,-.3,-.3),(0,0,0),.7);s.view(0,0,3.6,18,az=-12,orb=24,el=9,push=.9)
@shot(9,10,"record@.1")
def _(s):
    s.place("cave");s.light(0,-6,8,1800);s.a("Mia",-3.2,1.5,55,"shock");s.a("S1",3.2,1.7,-55,"shock");s.a("S2",-1.9,4,20,"shock");s.a("S3",2.0,4,-20,"shock");f=s.a("Mayor",0,0,0,"sleep" if s.t>.4 else "dead",oL=130*step(s.t,.3,.9),oR=130*step(s.t,.3,.9),open=1.0*step(s.t,.3,.7),nx=-16);s.on(f,"head","mayorhat",(0,0,1.2));s.view(0,0,4,14,el=3,push=.7,crash=.35,snap=.15)
@shot(9,11,"bubble@.5 gasp@.6 hit@.9")
def _(s):
    s.place("cave");s.light(0,-2,12,2400);q=max(0,(s.t-.8)/2.4);f=sink(s,"Mayor",0,0,q,"dead shrug");s.on(f,"head","mayorhat",(0,0,1.2))
    for i in range(9):a=i*2*pi/9;sink(s,"Mia" if i==0 else f"S{i}",4.0*sin(a),4.0*cos(a),max(0,q-.06*i),"flail shock",tt=i)
    s.p("hole",0,0,.03,sc=3.4*step(s.t,.5,1.2)+.001);s.view(0,0,1,12,el=48,push=1.35,crash=.7,snap=.4)
# ============ 10 Swap Monday
@shot(10,0,"zap@1.2 zap@1.8 zap@2.4","sunset")
def _(s):
    s.crane((0,-24,9),(0,20,5))
    for i in range(12):q=(s.t-.8-i*.22)/.5;0<q<1 and s.p("disco",(-14 if i%2 else 14),-14+(i//2)*17,9,sc=4.5*sin(q*pi))
    for i in range(3):s.a(f"E{i}",-3+i*3,-1+i*2,0,"flail shock",size=.8);s.a(f"S{i}",-1.6+i*3,-1+i*2,0,"hips flat")
@shot(10,1,"thump@.4 bell@.6")
def _(s):s.place("office");s.p("desk",0,-.4,0,sc=(1.15,1,1));s.p("chair",0,2.0,.6,sc=1.6);s.a("Principal",0,1.6,0,"front angry",z=1.65,fL=50,fR=50,eL=50,eR=50);s.text("PRINCIPAL",0,-1.75,1.4,.6,"FFC83D");s.view(0,.5,3.7,12,el=-1,push=.62,crash=.35,snap=.2)
@shot(10,2,"thump@.5 thump@1 thump@1.5")
def _(s):
    s.place("office");s.p("desk",0,-.4,0,sc=(1.15,1,1));s.p("papers",-.9,-.6,2.45);s.p("papers",1.0,-.6,2.45);q=abs(sin(s.t*pi*2/1.0));f=s.a("Principal",0,1.6,0,"angry talk",z=2.2,fR=60+50*q,eR=40);s.on(f,"handR","stampbig",(0,-.2,-.9),(0,0,0),1.0);s.text("BANNED",0,-1.75,1.5,.9,"FF4D4D");s.view(0,.2,3.8,11,el=6,push=.85)
@shot(10,3,"bell@.1 creak@.8 creak@1.6")
def _(s):
    s.place("bigyard");s.p("slide",5.5,5,0);s.p("swing",-3.6,5,0)
    for i in range(4):f=s.a(f"E{i}",-4.2+i*2.8,(i%2)*1.2,0,"scared");s.on(f,"chest","collar",(0,-.0,1.7),sc=(1.2,1.0,.6));s.on(f,"handL","bag",(0,0,-1.0),sc=.8)
    s.a("Principal",0,-3,180,"point angry",fR=100);s.view(0,0,3,18,el=6,push=.88)
@shot(10,4,"tick@.6")
def _(s):
    s.place("class");s.p("schooldesk",0,-.6,0,sc=1.25);f=s.a("Leo",0,.2,0,"sit happy",z=.35,fL=35,eL=80,fR=62,eR=88,tR=-25);s.on(f,"handR","teacup",(0,-.35,0),sc=1.3);s.text("DETENTION",2.2,8.2,6,.9);s.a("Teacher",5.2,5,-20,"shrug");s.text("(MOM)",0,-2.9,4.95,.001);s.view(.5,0,3.5,14.5,az=4,el=5,push=.85,roll=4)
@shot(10,5,"squeak@.4 squeak@1")
def _(s):s.place("office");s.p("desk",0,-1.6,0);s.p("chair",0,1,0,sc=1.4);s.a("Mom",0,.8,s.t*260,"sit laugh up",z=.5);s.view(0,0,3.6,12,el=8,push=.9)
@shot(10,6,"sad@.1")
def _(s):s.place("office");s.p("desk",0,-1.0,0);s.p("piechart",1.9,3.4,7.0,sc=.9);f=s.a("Mom",-.6,1,0,"cry sit",z=.6,cx=16);[s.on(f,"head","tear",(q*.35,-.7,.5-((s.t*1.4+k*.3)%.9)),sc=1.5) for q in(-1,1) for k in(0,1)];s.view(.2,0,4.3,12,el=4,push=.8,crash=.3)
@shot(10,7,"bell@.2")
def _(s):
    s.place("pinkroom");s.p("bed",0,-1,0);s.p("blanket",0,-1.6,.1);f=s.a("Mia",0,-.7,0,"lie",hx=-90,dz=0,nx=12,z=.45,blink=1-step(s.t,.5,.6),eye=1.4);s.view(0,.6,2.2,9.5,el=60,push=.8,roll=6)
@shot(10,8)
def _(s):
    s.place("pinkroom");s.p("mirror",.6,5.2,0);s.a("Mia",-1.7,1.6,150,"chin");s.a("Mia#m",.6,5.05,0,"chin",size=.78);s.view(-.3,3.5,3.4,13.5,az=6,el=4,push=.78)
@shot(10,9,"hit@.3")
def _(s):s.place("pinkroom");s.p("bigmonday",0,5.6,5.4,sc=1.1);s.text("MONDAY",0,5.3,4.8,1.15,"E63946");s.a("Mia",2.6,1.6,150,"tense");s.view(0,5,5.0,15,el=2,push=.62,crash=.3,snap=.4)
@shot(10,10,"creak@.3")
def _(s):s.place("pinkroom");s.p("bigdoor",0,6,0);s.a("Mom",0,4.6,0,"flat",blink=0);s.a("Mia",-1.9,-1.4,165,"tense");s.view(-.4,2,3.7,14,az=8,el=3,push=.78)
@shot(10,11,"creak@.8 hit@2")
def _(s):
    s.place("pinkroom");s.p("frame",0,5.8,5,sc=1.5);q=step(s.t,.9,2.2)
    for x,h in((-.75,"9B5DE5"),):pass
    s.a("Mom#p",-.75,5.6,0,"happy",z=3.6,size=.36);s.a("S5" if q>.35 else "Mia#p",.75,5.6,0,"happy",z=3.6,size=.33);s.p("paper",.75+1.2*q,5.3-.3*q,4.55-2.2*q*q,ry=30*q,rz=-50*q,sc=(.75,1,.95) if q>.01 else .001);s.a("Mia",-1.6,2.2,160,"shock");s.view(0,5,4.6,11,az=6,el=2,push=.58)
# ============ 11 Don't Let Them Know
def blind(s,n,x,y,rz=0,do="",**k):f=s.a(n,x,y,rz,do,**k);s.on(f,"head","glasses");return f
@shot(11,0,"thump@1.5 thump@2.5")
def _(s):
    s.crane((0,-22,7),(0,20,4))
    for i in range(8):blind(s,f"E{i}",-5.4+(i%4)*3.6,-1+(i//4)*6-s.t*1.2,0,"walk flat",tt=0)
    s.a("Leo",.1,-7.5-s.t*.6,0,"walk smirk",tt=0)
@shot(11,1,"click@1.4")
def _(s):
    q=step(s.t,.9,1.4);f=s.a("Leo",0,0,0,"scared" if q<.9 else "flat",fR=100*min(1,q*1.3)*(1-step(s.t,1.6,2)),eR=70*(1-step(s.t,1.6,2)),lx=1.4*sin(s.t*8)*(1-q));o=s._o("glasses",lambda:s._new("glasses"),s.pr);o.matrix_world=f.J["head"]@T((0,-.9*(1-q),-1.6*(1-q)));s.view(0,0,3.6,6,el=1,push=.8)
@shot(11,2,"thump@.55 thump@1.5 thump@2.45")
def _(s):
    c=s.t%.95;q=1-abs(c-.55)/.4 if c>.15 else 0;s.p("wall",2.2,0,0,rz=90);x=-1.6+3.0*ease(min(1,c/.55))-(.9*ease((c-.55)/.4) if c>.55 else 0);f=blind(s,"Leo",x,0,90,"walk flat" if c<.55 else "dead",cx=-14 if c>.55 else 4,nx=-18 if .55<c<.8 else 0);.55<c<.75 and spark(s,1.5,-.4,3.6,5,.7);s.view(0,0,2.9,11,el=4,push=.9)
@shot(11,3,"squeak@.5 squeak@1.1 squeak@1.7")
def _(s):
    x=-6+s.t*3.0;f=blind(s,"Mayor",x,3,90,"walk smirk",cx=0,fL=62,fR=62,eL=30,eR=30,size=1)
    for i in range(5):s.on(f,"chest","pie",(0,-1.9+.1*sin(s.t*6+i),1.0+i*.42),sc=1.25)
    blind(s,"Leo",-1.4,-2.6,0,"flat",lx=0,neck=.03);s.view(0,0,3.3,12,az=-10,el=5)
@shot(11,4,"cluck@.4 cluck@1.2 cluck@2")
def _(s):
    f=s.a("Grandpa",sin(s.t*1.3)*2.6+1,3.4,20*sin(s.t*2),"flap grin");s.on(f,"head","chickenhead");s.on(f,"chest","chickenbody");blind(s,"Leo",-.9,-2,0,"tense",open=.12+.1*sin(s.t*30),wide=1.5,smile=.5,hy=sin(s.t*33)*1.0);s.view(-.2,-1,3.4,11.5,el=4,push=.72)
@shot(11,5,"thump@.6 thump@1.6","night")
def _(s):s.a("Stranger",0,26-2.4*s.t,0,"walk",none=1,nomouth=1);s.on(s.figs["Stranger"],"head","flathat",(0,0,1.1),sc=1.2);s.p("dust",-5,16,1,sc=(9,4,1.4)) if 0 else 0;s.light(0,12,11,2600);s.view(0,12,3.2,18,el=-1,push=.88)
@shot(11,6,"tick@.5 tick@1.2","night")
def _(s):f=blind(s,"Leo",0,0,0,"flat",neck=0);s.on(f,"head","sweat",(.5,-.66,1.0-.9*s.u),sc=1.4);s.light(3,-6,6,700);s.view(0,0,3.8,4.6,el=0,push=.72)
def strange(s,q):
    f=s.a("Stranger",0,0,0,"front",none=1,nomouth=1,fL=20+46*q,fR=20+46*q,eL=40,eR=40);s.on(f,"head","flathat",(0,0,1.1),sc=1.2);z=1.0+2.6*q;s.p("handsign",0,-2.3,z,sc=1.05);s.text("BLINK IF YOU",0,-2.45,z+.45,.46,"22242C");s.text("CAN READ THIS",0,-2.45,z-.35,.43,"E63946")
@shot(11,7,"creak@.4","night")
def _(s):strange(s,step(s.t,.3,1.5));blind(s,"Leo",-3.0,-4.0,165,"flat");s.light(2,-7,8,1500);s.view(-.4,0,3.6,14,az=6,el=2,push=.85)
@shot(11,8,"hit@.6","night")
def _(s):strange(s,1);s.light(1,-8,7,1200);s.view(0,-2,3.7,9.5,el=0,push=.62)
@shot(11,9,"click@1.1 hit@1.2","night")
def _(s):
    b=float(1.05<s.t<1.25)
    for i in range(9):s.a(f"E{i}",-5.2+(i%5)*2.6+(i//5)*1.3,3.4+(i//5)*2.4,0,"wide-eyes",blink=b)
    blind(s,"Leo",0,-2,175*step(s.t,1.5,2.1),"tense" if s.t<1.5 else "shock");s.light(0,-5,9,1800);s.view(0,2,4,14,el=5,push=.68,crash=.3,snap=.9)
# ============ 12 Tomorrow's Mirror
def mirr(s,x=0,y=5.0):s.p("mirror",x,y,0)
@shot(12,0,"ding@1 ding@1.8 ding@2.6")
def _(s):
    s.crane((0,-24,9),(0,20,5))
    for i in range(10):q=(-1)**i;s.p("mirror",q*9.6,-14+(i//2)*13,.3,rz=-q*28,sc=1.1);s.p("sparkle",q*9.3,-14.6+(i//2)*13,5+sin(i),rz=-q*28,sc=3*abs(sin(s.t*3+i)))
    for i in range(3):s.a(f"E{i}",-4+i*4,i*3,0,"walk happy")
@shot(12,1,"hit@1.4")
def _(s):s.place("blueroom");mirr(s);s.a("Leo",-.6,1.0,180,"flat");s.view(0,4,3.4,14,az=16,el=5,push=.68)
@shot(12,2,"gasp@1.8")
def _(s):s.place("pinkroom");mirr(s);s.a("Mom",-2.4,2.2,130,"happy" if s.t<1.6 else "shock");g=s.a("Mom#m",0,4.85,-10,"shock",size=.86);s.on(g,"head","badhair");s.view(-.8,4,3.6,14,az=10,el=4,push=.85)
@shot(12,3,"click@.6")
def _(s):s.place("pinkroom");q=float(s.t>.6);f=s.a("Mom",0,0,0,"call shock" if not q else "hips flat");not q and s.on(f,"handR","phone",(0,-.2,0));q and s.p("phone",1.8+s.t*5,-.8,4-s.t*2+1.5,ry=s.t*600,sc=1.2);s.view(0,0,4.2,9,el=2,push=.7,crash=.3)
@shot(12,4,"whoosh@.7 whoosh@1.4 whoosh@2.1")
def _(s):
    k=min(3,int(s.u*4));f=s.a("Mayor",-1.6,0,70,"offer sad" if s.t%.8<.5 else "beg sad");s.on(f,"head","blackeye");s.on(f,"handR","flowers",(0,-.3,-.1),(90*0,0,0),1.5);s.a(f"E{k*2+1}",1.7,0,-70,("cross angry","shock","hips flat","happy")[k]);s.view(0,k*0,3.6,13,az=(-14,12,-6,16)[k],el=4,push=.85)
@shot(12,5,"hit@.5")
def _(s):s.place("blueroom");mirr(s);s.a("Leo",-.5,.8,180,"wave" if s.u<.5 else "jump");s.view(0,3.6,3.5,14,az=-15,orb=30,el=5,push=.85)
def bedroom(s):
    s.place("blueroom");s.p("bed",0,1,0);s.p("bigdoor",6,6,0)
    for i in range(9):s.p("lock",4.9+(i%3)*1.05,5.6,1.8+(i//3)*1.5,sc=1.1)
@shot(12,6,"click@.4 click@.6 click@.8 click@1","night")
def _(s):bedroom(s);s.p("blanketpile",0,0,1.7,sc=(1+.02*sin(s.t*40),1,1));s.p("whiteeyes",0,-1.35,2.9,sc=1.5*(1-.9*float(1.2<s.t<1.32)));s.light(-3,-5,8,700,"9FB4FF");s.view(1.6,1,2.8,17,az=-6,el=22,push=.85)
@shot(12,7,"tick@.1 tick@.6 tick@1.1","night")
def _(s):s.place("blueroom");s.p("clock",0,5.8,5.5,sc=1.6);s.p("hand",0,5.3,5.5,ry=-9+9*s.u,sc=(2,1,1.0));s.p("hand",0,5.2,5.5,ry=-60+60*s.u,sc=(1.6,1,1.6));s.light(0,-2,7,600);s.view(0,5,5.2,9,el=0,push=.8)
@shot(12,8,"bell@.1 cheer@.6","night")
def _(s):bedroom(s);z=pop(s.t,.35,.3);s.t<.4 and s.p("blanketpile",0,0,1.7);s.a("Leo",0,0,0,"jump laugh" if s.t>.3 else "",z=1.6);s.t>.4 and s.p("blanketpile",2.0*z,-1,2.2+2*z-s.t,ry=60*z,sc=.8);s.light(-3,-6,8,1100);s.view(0,0,5.0,14,el=4,push=.75,crash=.3,snap=.3)
@shot(12,9,"squeak@.3","night")
def _(s):s.place("blueroom");x=-5+7*ease(s.u);s.a("Leo",x,1.5,75,"happy",lL=24,lR=-16,oL=50,oR=60,cx=-10);[s.p("dust",x-1-i*.8,1.6,.3,sc=.5-.1*i) for i in range(4)];mirr(s,4.6,5);s.light(0,-5,8,1200);s.view(x*.6,1.5,3,13,el=4)
@shot(12,10,"hit@.4","night")
def _(s):s.place("blueroom");mirr(s);s.a("Leo",-.9,1.0,180,"shrug");s.light(-3,-5,7,1000);s.view(-.1,4,3.4,13,az=14,el=3,push=.82)
@shot(12,11,"creak@.4 thump@1.5 hit@1.9","night")
def _(s):
    s.place("blueroom");q=step(s.t,.8,1.5);s.a("Leo",-.5,-1,0,"flat" if s.t<1.6 else "scared",lx=1.4*(s.t>1.7),blink=0);s.a("Leo#m",.9,1.3,-10,"creepy",blink=0,size=.84,fR=84*q,eR=4);s.light(-3,-6,5,900,"AFC0FF");s.view(.2,0,3.7,9,az=0,el=1,push=.75)
# ============ 13 Eleven Votes
@shot(13,0,"click@1.4 click@2 click@2.6 growl@3","night")
def _(s):
    s.crane((0,-26,10),(0,30,7));q=pop(s.t,2.6);s.p("eyes",0,84,31,sc=(17*q+.001,1,15*q+.001))
    for i in range(5):s.a(f"E{i}",-5+i*2.4,-2+i*3,180,"run shock",z=0)
@shot(13,1,"thump@.4")
def _(s):s.place("square");z=2.1+3*max(0,1-s.t/.35)**2;s.p("table",0,0,0);s.p("ballotbox",0,0,z);s.text("VOTE",0,-.95,z+.95,.75);crowd(s,5,-5,5,2.6,4.2,"tense/scared/angry",0);s.view(0,0,3.4,13,el=-1,push=.85,shake=.12*max(0,1-abs(s.t-.4)*5))
def bye(s,n,do,*props):
    s.place("square");crowd(s,6,-6,6,3.2,5,"point angry/point shock",0);f=s.a(n,0,0,0,do);return f
@shot(13,2,"gasp@1.2")
def _(s):f=bye(s,"Baker","grin tilt");s.on(f,"head","teeth",sc=1.25*pop(s.t,.9)+.001);s.view(0,0,4.1,11,el=1,push=.72)
@shot(13,3,"drill@.5")
def _(s):f=bye(s,"Dentist","shrug happy",);s.on(f,"handR","drill",(0,-.3,.2),(-60,0,0),1.3);s.on(f,"head","teeth",(0,0,0),sc=.001);s.view(0,0,4.1,11,el=1,push=.72)
@shot(13,4,"cheer@.4")
def _(s):f=bye(s,"Grandpa","dance laugh");s.p("suitcase",2.0,-.5,0,sc=1.1);s.view(0,0,3.6,12,el=1,push=.85)
def board(s,left=10):
    s.place("office");s.p("corkboard",0,6.0,5.6)
    for i in range(10):x,z=-3.6+(i%5)*1.8,6.8-(i//5)*2.4;s.p("photo",x,5.8,z,sc=1.0);s.text("?" if i<left else "X",x,5.7,z+.1,.8,"22242C" if i<left else "E63946")
    for a,b in((0,6),(6,3),(3,8),(1,7)):link(s,"string",s.O+Vector((-3.6+(a%5)*1.8,5.65,6.8-(a//5)*2.4)),s.O+Vector((-3.6+(b%5)*1.8,5.65,6.8-(b//5)*2.4)))
@shot(13,5,"tick@.5","night")
def _(s):board(s,7);f=s.a("Mia",-1.2,2.6,150,"write");s.on(f,"handL","note",(0,-.3,0));s.p("table",2.6,3.4,0,sc=(.5,.8,1));s.p("candle",2.6,3,2.1,sc=1.2);s.light(2.6,2,4,500,"FFB45C");s.view(0,4,4.2,13,az=8,el=3,push=.85)
@shot(13,6,"thump@.9 thump@2 thump@3.1")
def _(s):
    k=min(2,int(s.u*3));s.place("square");s.p("table",0,-1.2,0);f=s.a("Mayor",0,1.2,0,("smirk","grin","creepy")[k]+" write",fat=1+.22*k);s.on(f,"head","mayorhat",(0,0,1.2));[s.p("slip",-1.4+i*.55,-1.6,2.16+.02*i,rz=i*23) for i in range(6)];crowd(s,(6,3,1)[k],-6,6,4,5.4,"scared",0);s.view(0,0,3.8,13,el=-3,push=.88)
@shot(13,7,"tick@.3 tick@.7 tick@1.1 hit@1.6")
def _(s):board(s,2);s.a("Mia",0,2,0,"headdown hold" if s.u<.6 else "shock hold");s.text(str(min(11,1+int(s.t*6))),1.75,1.5,5.0,1.3,"FFD23F");s.view(.5,2,4.0,10,el=2,push=.75,crash=.3,snap=s.d*.6)
@shot(13,8,"crunch@1.4")
def _(s):
    s.place("office");s.p("table",0,0,0)
    for i in range(11):x,y=-1.8+(i%4)*1.2,-.95+(i//4)*.85;s.p("slip",x,y,2.18,rz=(i*37)%30-15)
    s.p("bite",.6,.75,2.2,sc=1.3);s.text("11",0,2.2,4.3,2.0,"E63946");s.view(0,0,2.6,9.5,el=36,push=.72)
@shot(13,9,"creak@.4 creak@1")
def _(s):
    s.place("class");[s.p("chair",-4.8+(i%5)*2.4,4-(i//5)*2.8,0,rx=4*sin(s.t*5+i)*(1-s.u)) for i in range(15)];s.a("Mia",0,-5.5,180,"shock point" if s.u<.6 else "scared",fR=70*(1-step(s.u,.5,.7)));s.view(0,0,2.8,18,el=11,push=.9,az=20-20*step(s.t,0,.3))
@shot(13,10,"growl@.3 burp@1.2 hit@2")
def _(s):
    s.place("class");q=step(s.t,1.0,1.7);f=s.a("Mayor",0,2,0,"creepy",fat=1.75,size=1.12,ny=6,fL=30,eL=70,fR=70,eR=6);s.on(f,"head","mayorhat",(0,0,1.2),sc=(.6,.6,1));s.on(f,"head","teeth",sc=(1.2,1,1));z=.2+3.0*q;s.p("handsign",0,-1.6,z,sc=.8);s.text("NEXT: MIA",0,-1.72,z,.5,"E63946");s.light(0,-6,2,700,"FF9A6B");s.view(0,1,4.2,15,el=-3,push=.72)
# ============ 14 Two Shadows
@shot(14,0,"","sunset")
def _(s):
    s.crane((0,-22,10),(0,20,2));A=["run","dance","flap","up","ballet","twerk"]
    for i in range(6):x,y=-5.5+i*2.2,-1+(i%3)*4.5;s.a(f"E{i}",x,y,0,"walk flat",tt=i);s.shadow(f"E{i}",x+.4,y-1.0,A[i],1.5,ang=180+20)
@shot(14,1,"thump@.4 thump@.9","sunset")
def _(s):s.a("E2",0,1,0,"wave happy");s.shadow("E2",.1,0,"flail stomp",1.25,ang=180);s.view(0,-1,2.0,14,el=36,push=.88)
@shot(14,2)
def _(s):s.place("diner");s.p("table",0,-1,0);s.p("soup",-.2,-1.3,2.1,sc=1.2);f=s.a("Mom",0,1.2,0,"grin",fR=50+30*sin(s.t*4),eR=80,tR=-25);s.on(f,"handR","spoon",(0,-.4,.1),(0,0,0),1.2);s.a("Leo",-3.6,-.6,70,"happy");s.view(-.6,0,3.9,13,el=4,push=.85)
@shot(14,3,"burp@.5 splash@.9")
def _(s):s.place("diner");s.a("Mom",-1.6,2.6,0,"grin");b=20+16*sin(s.t*7);s.shadow("Mom",1.7,6.15,"",1.15,wall=6.1,cz=0,nx=0,cy=34+b*.4,ny=26,fL=0,fR=0,oL=20,oR=20);s.p("bucketsick",4.0,5.6,0,sc=(1.1,.2,1.3));s.view(.6,4,4.0,14,el=3,push=.85)
@shot(14,4,"click@1.5","sunset")
def _(s):
    s.a("Mayor",-1.7,1,70,"offer grin");s.a("E4",1.7,1,-70,"offer happy");s.shadow("Mayor",-1.4,-.3,"",1.15,ang=180,oL=0,fL=0,oR=60+25*step(s.t,.5,1.3),eR=10);s.shadow("E4",1.7,-.3,"",1.15,ang=180);s.p("wallet",.2+.0*s.t,-3.2,.5,rz=0,rx=90,sc=1.3);s.view(0,-1,2.4,15,el=26,push=.88)
@shot(14,5,"bell@.4")
def _(s):s.place("office");f=s.a("Officer",-2.2,1.5,20,"write angry");s.on(f,"handL","ticket",(0,-.3,0),sc=1.6);q=s.t;s.shadow("Officer",1.8,6.15,"",1.45,wall=6.1,oL=150,oR=150,eL=40,eR=40,sR=34*abs(sin(q*3)),kR=0,cy=8*sin(q*3),dz=.25*abs(sin(q*6)));s.view(.3,4,4.4,15,el=0,push=.9)
def shad(s,q,x=0):s.shadow("Leo",x,.2,"",1.25,ang=180,oR=0+92*q,eR=0,oL=2)
@shot(14,6,"","sunset")
def _(s):s.a("Leo",0,1.2,0,"shrug");shad(s,0);s.view(0,-.6,2.2,13,el=24,push=.9)
@shot(14,7,"creak@.6 hit@1.6","sunset")
def _(s):s.a("Leo",0,1.2,0,"headdown");shad(s,step(s.t,.5,1.7));s.view(0,-1.4,1.2,11,el=42,push=.88)
@shot(14,8,"click@.1 click@.8 click@1.5","sunset")
def _(s):
    k=min(2,int(s.u*3));s.O=Vector(((0,0,0),(0,30,0),(0,86,0))[k]);s.a("Leo",0,1.2,0,("walk","phone","shrug")[k]+" flat");shad(s,1);s.view(0,-.8,1.8,12.5,el=30,az=(-12,10,0)[k])
@shot(14,9,"whoosh@.6","sunset")
def _(s):s.a("Leo",0,0,180*step(s.t,.4,1.1),"tense");s.view(0,0,2.9,12,az=10,orb=170,el=6)
@shot(14,10,"","sunset")
def _(s):s.a("Leo",0,1.2,0,"scared",nx=30*step(s.t,.4,1),lz=-1);shad(s,0);s.view(0,.6,3.2,8,el=8,to=(0,-1,-1.2),push=1.1)
@shot(14,11,"hit@.3 growl@1","sunset")
def _(s):s.a("Leo",0,2.4,0,"scared headdown");s.shadow("Leo",-.6,1.4,"",1.2,ang=180);w=step(s.t,.9,1.5);s.shadow("Stranger",1.7,1.4,"",2.0,ang=180,oR=4,oL=4+(140+18*sin(s.t*9))*w,eL=14*w);s.view(.3,-1.2,.6,15,el=56,push=1.12)
