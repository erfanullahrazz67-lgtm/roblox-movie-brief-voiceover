"""Animation for stories 1-7. t = seconds into the shot, u = 0..1 through the shot."""
from stage import *
pi=math.pi;sin=math.sin;cos=math.cos
# ============ 1 The Shoebox Mayor
@shot(1,0,"pop@1.6 pop@2.2 pop@2.8 pop@3.4 pop@4 pop@4.5")
def _(s):
    s.crane((0,-34,11));crowd(s,6,-12,12,-14,30,"talk/shrug/phone/wave")
    for i in range(12):q=pop(s.t,1.5+((i*5)%12)*.27,.3);s.house(i,1-.42*q,1-.10*q)
@shot(1,1,"boing@.4 squeak@1.2")
def _(s):
    s.place("bigyard");q=pop(s.t,.25,.4);s.p("shoebox",0,0,0,sc=1.25);s.a("Mayor",0,.2,0,"wave grin",z=-3.4+q*2.1,size=.72);s.p("lid",2.9,-.8,.9,ry=62,rz=15);s.view(0,0,2.0,16,el=4,push=.55,crash=.45)
@shot(1,2,"splash@.2")
def _(s):
    s.place("yard");s.a("Grandpa",0,0,0,"wide grin talk");s.on(s.figs["Grandpa"],"head","flathat",(0,0,1.2));s.p("bucket",2.3,-1,0,sc=1.2);s.p("fish",2.3,-1,1.5+.3*abs(sin(s.t*9)),ry=sin(s.t*20)*30,sc=.7);s.home.scale=(1,1,1);s.view(0,0,2.6,12,el=2,rise=4,to=(.5,0,.5))
@shot(1,3,"thump@.35 squeak@.6")
def _(s):
    s.place("yard");q=pop(s.t,.3,.3);s.home.scale=(1,1,1-.2*q);f=s.a("Grandpa",-2.6,4.6,0,"dead" if s.t>.35 else "grin",blink=float(.8<s.t%1.2<.95),nx=10*q);s.on(f,"head","flathat",(0,0,1.2),sc=(1+.4*q,1+.4*q,1-.8*q));s.view(-2.6,4.6,3.9,17,el=1,push=.5,crash=.3,snap=.45,shake=.12*max(0,1-abs(s.t-.45)*4))
@shot(1,4,"honk@2.2 pop@1.6")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);q=pop(s.t,1.5,.5);f=s.a("Mom",-1.7,-1,15,"call grin");s.on(f,"handR","phone",(0,-.2,0));s.on(f,"head","showercap",(0,.1,.85));s.p("bigdoor",4.0,6,0,sc=(1.5-.9*q,1,1-.5*q));s.p("car0",3.4,9-10*step(s.t,1.6,2.3),0,sc=(1-.35*step(s.t,1.5,1.7)+.35*step(s.t,2.1,2.4),1,1));s.view(.8,0,3.4,17,az=-6,orb=12,el=5,push=.92)
@shot(1,5,"rise@.2 ding@2.6")
def _(s):
    s.place("yard");s.home.scale=(1.5,1.2,1+2.6*step(s.t,.3,2.6));s.a("Leo",0,-4,0,"cross smirk");s.view(0,-4,2.6,8,el=-3,rise=-6,to=(0,0,6.5),push=1.9,lens=22)
@shot(1,6)
def _(s):
    s.place("yard");s.home.scale=(1.5,1.2,3);f=s.a("Mayor",0,-10.5,180,"look-up shrug",size=.85);s.on(f,"head","lid",(0,0,1.45),sc=.55);s.a("Leo",-.9,-6,0,"cross happy",nx=16);s.view(0,-8.5,2.9,8.5,az=162,el=20,push=.9)
@shot(1,7)
def _(s):
    s.place("yard");s.home.scale=(1.6,1.2,3);s.a("Leo",0,0,0,"shrug grin talk");s.view(0,0,3.2,6.2,el=2,push=.62)
@shot(1,8,"thump@.6")
def _(s):
    s.place("yard");q=pop(s.t,.55,.25);s.home.scale=(1.6,1.2,1.6-.16*q);s.a("Leo",0,-3,0,"flat" if s.t>.7 else "grin",eye=1.5 if s.t>.7 else 1);s.view(0,4,9.5,38,el=2,push=.95,shake=.2*max(0,1-abs(s.t-.62)*6),shift=-.04)
@shot(1,9,"creak@.5 growl@1.6 hit@2.7","night")
def _(s):
    s.place("yard");s.home.scale=(1.6,1.2,1.5);q=pop(s.t,1.0,.2);z=24.1;s.p("eyes",0,4.75,z,sc=(1.9,1,2.2*q*(1-.9*float(1.9<s.t<2.0))));s.view(0,5,z-.4,26,el=-7,push=.22);s.light(0,-2,z,500,"9FB4FF")
# ============ 2 Autocorrect
@shot(2,0,"pop@1.2 pop@2 ding@.6")
def _(s):
    s.crane((0,-24,9),(0,20,4));A=["phone","type","phone","type","phone"] if s.t<2.2 else["ballet","flap","twerk","dance","jump"]
    for i in range(5):f=s.a(f"E{i}",-7+i*3.5,-2+(i%2)*5,0,A[i],tt=i);s.t<2.2 and s.on(f,"handR","phone",(0,-.2,0))
@shot(2,1,"thump@.9")
def _(s):
    f=s.a("Officer",0,0,0,"hold angry",eL=52-30*float(s.t<.9),eR=52-30*float(s.t<.9));s.on(f,"chest","book",(0,-1.6,.55),(0,0,0),.95);s.view(0,0,3.9,11,el=-10,push=.6,crash=.35,snap=.7,shake=.1*max(0,1-abs(s.t-1)*5))
@shot(2,2,"click@.4 click@.8")
def _(s):
    s.place("diner");s.p("bigphone",0,0,5);s.p("bubble",0,-.4,6.8);s.text("I'M BAKING A CAKE",0,-.5,6.8,.42);s.view(0,0,5.4,13,az=12,orb=-10,el=3)
@shot(2,3,"pop@.1 buzz@.3 squeak@1.3")
def _(s):
    s.place("diner");q=pop(s.t,.05);s.p("table",0,0,0);s.p("plate",0,-.2,2.15,sc=1.7);s.p("snake",0,-.2,2.2,rz=sin(s.t*4)*22,sc=q);s.a("Leo",-3.5,.3,60,"shock offer",cx=-14);s.a("Mom",3.4,1,-40,"hold grin");s.text("SNAKE",0,3,8.2,1.6*q,"FF5E5B");s.view(0,0,4.2,15,el=7,roll=9,push=.85)
@shot(2,4,"click@2.2 buzz@2.8")
def _(s):
    w="WORK" if s.t<s.d*.72 else "TWERK";f=s.a("Officer",0,0,0,"phone "+("shock" if w=="TWERK" else "happy"));s.on(f,"handR","phone",(0,-.2,0));s.p("bubble" if w=="WORK" else "bubble2",0,-1.4,6.1,sc=.95);s.text("ON MY WAY TO "+w,0,-1.55,6.1,.36);s.view(0,0,4.6,9,el=0,push=.8)
@shot(2,5,"honk@.5 honk@1.2 ding@1.6")
def _(s):
    w="day" if s.u<.38 else "sunset" if s.u<.7 else "night"
    if s.town.time!=w:s.town.light(w)
    f=s.a("Officer",0,0,155,"twerk cry");s.p("car0",-4.3,8,0,0);s.p("car1",4.3,11,0,0);s.view(0,0,2.4,11,el=5,orb=22);s.light(0,-5,7,900 if w=="night" else 0)
@shot(2,6,"click@1.7 ding@1.8")
def _(s):
    on=step(s.t,1.5,1.7);s.place("pinkroom");s.p("switch",0,-1.5,6.1,sc=.8);s.p("knob",1.1-2.2*on,-1.9,6.1,sc=.8);s.text("AUTOCORRECT",0,-1.7,7.7,.55);s.text("OFF" if on>.5 else "ON",1.0 if on>.5 else -1.0,-2.1,6.1,.75,"FF4D4D" if on>.5 else "2E9E4F");s.a("Mia",0,0,0,"grin up" if on>.5 else "happy point",fR=130);s.view(0,0,4.6,12,el=3,push=.88)
@shot(2,7)
def _(s):
    f=s.a("Mia",0,0,0,"walk type happy");s.on(f,"handR","phone",(0,-.2,0))
    for i,a in enumerate(("twerk","flap","ballet","dance","jump")):s.a(f"E{i}",(-5,5,-6.5,6.5,-3.5)[i],(1,3,6,8,9)[i],0,a+" cry",tt=i)
    s.view(0,0,2.6,11,az=-25,orb=55,el=8)
@shot(2,8,"click@.7 click@1 click@1.3")
def _(s):
    f=s.a("Mia",0,0,20,"type happy",nx=0,nz=-24);s.on(f,"handR","phone",(0,-.2,0));s.view(0,0,3.3,6,el=2,push=.7)
@shot(2,9,"click@.6")
def _(s):f=s.a("Mia",0,0,20,"type happy",nx=0,nz=-24);s.on(f,"handR","phone",(0,-.2,0));s.view(0,0,3.2,4.2,el=2,push=.9)
@shot(2,10,"hit@.2")
def _(s):s.place("pinkroom");s.p("bigphone",0,0,5);s.p("bubble",0,-.4,6.2,sc=1.05);s.text("SEE YOU MOON",0,-.55,6.2,.5);s.view(0,0,5.6,15,el=0,push=.6,crash=.25,snap=.1,roll=-5)
@shot(2,11,"tick@.1 tick@.6 rise@.2")
def _(s):
    s.place("hall");s.a("Mia",0,-3,0,"shock headdown",nx=20);s.p("rocket",0,-1.7,.8,sc=1.15);s.a("Officer",2.9,-1.6,-60,"offer twerk smirk");s.view(.7,-3,3.2,13,el=-6,push=.85,shift=-.05)
@shot(2,12,"crash@.1 whoosh@.3")
def _(s):
    z=95*ease(s.u)**1.4;s.cars();s.a("Mia",0,40,0,"flail",z=z);s.p("rocket",0,41,z+.8,sc=1.15);s.p("flame",0,41,z+.7,sc=(1,1,1+.4*sin(s.t*40)));s.free((0,14,6),(0,-16,60),(0,40,5),(0,40,72),26)
# ============ 3 One hundred words
def num(s,f,n,**k):s.tag(f,str(int(max(0,n))),"FF4D4D" if n<10 else "FFFFFF",**k)
@shot(3,0,"tick@.8 tick@1.4 tick@2 tick@2.6")
def _(s):
    s.crane((0,-24,8),(0,20,5))
    for i in range(7):num(s,s.a(f"E{i}",-7.5+i*2.6,-3+(i%3)*4,(-1)**i*35,"talk",tt=i),(98,71,45,63,88,30,54)[i]-s.t*6,size=1)
@shot(3,1,"tick@.3 tick@.8 tick@1.3 pop@1.75")
def _(s):
    n=4-int(s.t/.5);z=n<=0;num(s,s.a("E3",0,0,0,"shock nomouth" if z else "talk happy"),n,size=.9);s.view(0,0,4.8,9.5,el=0,push=.62,crash=.35,snap=1.6)
@shot(3,2,"tick@.2 tick@.5 tick@.8 tick@1.1 tick@1.4")
def _(s):s.place("diner");s.p("counter",0,-2,0,sc=(1,.8,.8));num(s,s.a("Mayor",0,0,0,"talk wide",tt=s.t),100-99*step(s.t,0,s.d*.9));s.view(0,-1,4.3,9,el=4)
@shot(3,3,"pop@.7 sad@1")
def _(s):s.place("diner");s.p("counter",0,-2,0,sc=(1,.8,.8));z=s.t>.7;s.p("pancakes",0,-2.2,2.35);num(s,s.a("Mayor",0,0,0,"wide-eyes nomouth headdown" if z else "happy talk",nx=8),0 if z else 1);s.view(0,-1,4.6,7,el=4,push=.72,crash=.3,snap=.7)
@shot(3,4,"pop@1.7 squeak@2.3")
def _(s):
    z=s.t>1.6;num(s,s.a("Grandpa",0,0,-10,"wide shock nomouth" if z else "wide talk grin"),0 if z else 40-20*s.t)
    for i in(0,1):q=max(0,s.t-2);s.p("duck",-3+i*1.5-q*2.4,-1.8+i*.5,.12+abs(sin(s.t*11+i))*.12*(q>0),rz=-90 if q else 120,sc=1.2)
    s.view(-.6,0,2.7,11,el=5,orb=14)
@shot(3,5,"click@.6 ding@1")
def _(s):num(s,s.a("Leo",0,0,0,"smirk",fR=88,eR=100,tR=-70+90*step(s.t,.3,.9),nomouth=float(s.t>.9)),100,size=.9);s.view(0,0,3.5,8,el=-3,push=.7)
@shot(3,6,"pop@.9 pop@1.8")
def _(s):
    s.place("shop");s.p("counter",0,2,0,sc=(1,.8,.85));s.p("bread",-2,1.8,2.6);s.a("Cashier",1.4,4,0,"shrug");p=min(2,int(s.t/s.d*3));f=s.a("Leo",0 if p<2 else -3+6*(s.u*3-2),-1.4,(200,0,s.t*300)[p],("pointL","hold","ballet")[p]+" happy nomouth",dz=.6*abs(sin(s.t*8)) if p==2 else 0);num(s,f,100)
    if p==1:s.on(f,"chest","handsign",(0,-1.5,1.4));s.text("BREAD?",0,-2.75,2.95,.6,"22242C")
    s.view(0,0,3,11,az=-14,orb=30,el=7)
@shot(3,7,"bell@.2","night")
def _(s):
    s.place("hall");num(s,s.a("Leo",0,-9,0,"tense",nomouth=1),100,size=.9,dz=-.2);s.p("clock",0,16.6,19.3,sc=1.75);s.p("hand",0,15.9,19.3,ry=-1,sc=(2.4,1,1.2));s.p("hand",0,15.7,19.3,ry=-6,sc=(1.8,1,1.8));s.view(0,-8,4.6,13,el=-15,lens=26,push=.92);s.light(0,-14,6,900)
@shot(3,8,"thump@.3 thump@.7 thump@1.1 thump@1.5","night")
def _(s):y=-s.t*7;num(s,s.a("Leo",0,y,0,"run",nomouth=1),100,size=.9);s.view(0,y,2.8,9.5,az=22,el=4,orb=-20);s.light(2,y-6,6,900)
@shot(3,9,"creak@.4 thump@1 thump@1.6","night")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);s.p("ladder",-3,4.4,0,rx=-8);z=5.6*ease(s.u);f=s.a("Leo",-3,3.3+z*.12,180,"climb",z=z);s.on(f,"handR","flowers",(0,-.3,0));num(s,f,100);s.view(-3,4,2.5,11,az=30,el=5,to=(0,0,5));s.light(-6,-5,8,1300)
@shot(3,10,"creak@.2","night")
def _(s):
    s.place("pinkroom");q=step(s.t,.1,.8);f=s.a("Mia",0,0,0,"wide-eyes nomouth" if s.t<1.2 else "nomouth tilt",brow=1);num(s,f,0)
    for d in(-1,1):s.p("cloth",d*(1.2+2.8*q),-1.2,4,sc=(4,1,11))
    s.view(0,0,3.6,7,el=1,push=.72);s.light(0,-5,6,500)
@shot(3,11,"bell@.4 bell@1.4 ding@2","night")
def _(s):
    s.place("pinkroom");z=s.t>s.d*.55;R_=random.Random(3)
    for i in range(26):x,y=-7+(i%7)*2.3+R_.uniform(-.3,.3),2+(i//7)*1.8;s.p("note",x,6.0,y,ry=R_.uniform(-14,14));s.text("LEO",x,5.95,y,.5,"E63946",M=T(s.O+Vector((x,5.92,y)))@R(90))
    f=s.a("Mia",1.7,1,-60,"wave happy" if z else "nomouth happy");g=s.a("Leo",-1.9,1,60,"offer happy" if z else "offer shock nomouth");s.on(g,"handR","flowers",(0,-.3,0));num(s,f,100 if z else 0,size=.6);num(s,g,100,size=.6);z and s.p("heart",0,1,5.2+.2*sin(s.t*6),sc=1.2*pop(s.t,s.d*.55));s.view(0,1,3.4,12,el=4,push=.8);s.light(0,-5,7,900)
# ============ 4 Balloons
BAL=["balloonR","balloonB","balloonY","balloonG","balloonP"]
def lift(s,f,n=1,h=2.6,i0=0):
    H=f.J["head"]@Vector((0,-.2,.6))
    for i in range(n):a=i*2.4;p=H+Vector((math.cos(a)*(.0 if n==1 else 1.0),math.sin(a)*(.0 if n==1 else .8),h+(i%3)*.8+.1*math.sin(s.t*2+i)));o=s._o(BAL[(i+i0)%5],lambda:s._new(BAL[(i+i0)%5]),s.pr);o.matrix_world=T(p);link(s,"rope",H,p-Vector((0,0,1.2)))
@shot(4,0,"pop@.6 pop@1.3 pop@2 pop@2.7 pop@3.4 squeak@3.9")
def _(s):
    s.crane((0,-26,10),(0,30,12))
    for i in range(9):lift(s,s.a(f"E{i}",-9+i*2.3,-6+(i%3)*9,(-1)**i*20,"hang shock",z=max(0,(s.t-i*.35))*3.4,tt=i),1+i%2,i0=i)
@shot(4,1,"whoosh@.2")
def _(s):
    z=1.0+s.t*2.6;lift(s,s.a("E2",0,0,0,"hang shock",z=z),1);s.view(0,0,3.4,9,el=-14,to=(0,0,4.0),lens=26)
@shot(4,2,"squeak@1.2 pop@2.2")
def _(s):
    s.place("hall");q=step(s.t,1.0,s.d-.2);f=s.a("Mayor",0,-13,0,"talk hold" if s.t<1 else "shock",open=.8 if s.t>1 else .3);s.p("podium",0,-14.8,-1.3,sc=.9);H=f.J["head"]@Vector((0,-1.0-q*.6,.4+q*1.2));o=s._o("balloonR",lambda:s._new("balloonR"),s.pr);o.matrix_world=T(H)@Matrix.Scale(max(.02,q*1.2),4);s.view(0,-13,3.4,10,el=2,push=.72)
@shot(4,3,"honk@.7 honk@1.1")
def _(s):
    s.place("sky");f=s.a("Mayor",0,0,0,"hang talk",fR=60,eR=70);lift(s,f,1);s.on(f,"handR","paper",(0,-.4,0),sc=.7);x=-9+s.t*5;s.p("goose",x,1.5,2.4,rz=90);s.p("wing",x,1.5,2.7,rz=90,ry=sin(s.t*14)*40);s.p("wing",x,1.5,2.7,rz=270,ry=sin(s.t*14)*40);s.view(0,0,3.4,17,el=14,orb=22)
@shot(4,4,"creak@.5")
def _(s):
    s.O=Vector((0,30,30));s.p("roofslab",0,0,0);s.p("desk",-1.7,-1,0);s.a("Teacher",-1.7,.8,0,"sit write",z=.3);f=s.a("E4",2.0,0,-40,"hang talk",z=2.8+.4*sin(s.t*2));lift(s,f,1);link(s,"rope",f.J["hips"].translation,s.O+Vector((.2,-.4,2.5)));s.view(.1,0,3.9,15,el=16,orb=-16)
@shot(4,5)
def _(s):
    y=-s.t*3;f=s.a("Mia",0,y,0,"walk flat",z=0)
    for i in range(5):lift(s,s.a(f"E{i}",(-4.5,4.6,-6,6,-3.5)[i],4+i*2+y,0,"hang shock",z=1+s.t*1.6+i*.5,tt=i),1,i0=i)
    s.view(0,y,3,10,el=4,push=.9)
@shot(4,6,"thump@.3 thump@.9")
def _(s):y=-s.t*2.2;s.a("Mia",0,y,0,"walk");s.view(0,y,.9,5.2,az=35,el=6,shift=-.05)
def bridge(s):
    s.O=Vector((-1500,-700,30))
    if not hasattr(s,"_br"):
        s._br=1;g=Mesh();g.box((0,0,-30),(300,300,1),mat("3FA7E0",.2,coat=.5),.02)
        for q in(-1,1):g.box((q*24,10,-17),(18,90,33),mat("7BC950",.9,var=.1,scale=.2),1.5)
        for i in range(16):g.box((-90+i*12,70,-14),(14,20,30+(i*7)%12),mat("8FD16A",.95),3,top=.6)
        g.make("Canyon",s.col,s.O)
    s.p("bridge",0,0,0)
@shot(4,7,"gasp@.2 creak@.3")
def _(s):
    bridge(s);q=ease(s.u)**2;s.a("Leo",0,-2.4-1.4*q,0,"flail shock",z=-3.4*q,rx=60*q);s.view(0,-3,3.0,12,el=2,roll=14,push=.8,crash=.5,snap=.3,to=(0,0,-2.2))
@shot(4,8,"pop@1.4 pop@1.7 pop@2 pop@2.3 pop@2.6 whoosh@2.6")
def _(s):
    bridge(s);n=max(0,min(9,int((s.t-1.2)/.26)));f=s.a("Mia",0,0,0,("look-up" if s.t<1.2 else "talk"),z=max(0,s.t-2.3)**2*5,fat=1+.14*step(s.t,.2,1.1)*(s.t<1.3),open=.2 if s.t<1.2 else .4+.5*abs(sin(s.t*12)));lift(s,f,n,2.4);s.view(0,0,3.4,11,el=-8,orb=26,push=1.1,to=(0,0,2.5))
@shot(4,9,"thump@.25")
def _(s):
    bridge(s);s.O=s.O+Vector((0,-14,-6));f=s.a("Mia",.5,0,0,"hang happy",fR=0,oR=8,eR=0,z=2.5);lift(s,f,9,2.4);s.a("Leo",-.85,-.1,0,"hangup "+("shock" if s.t<.5 else "happy"),z=-1.95);s.view(-.1,0,3.4,14,el=-3,push=.85)
@shot(4,10,"pop@1.1 pop@1.7")
def _(s):
    bridge(s);s.O=s.O+Vector((0,-14,-6));f=s.a("Mia",1.2,0,-35,"hang "+("happy" if s.t<1.6 else "wide-eyes"));lift(s,f,9,2.4);g=s.a("Leo",-1.2,0,35,"hang "+("talk" if s.t<1.6 else "shock"));lift(s,g,min(2,max(0,int((s.t-.6)/.6))),2.6,3)
    for q in(-1,1):s.on(g,"head","blush",(q*.42,-.62,.42))
    s.view(0,0,3.7,7.5,el=0,push=.85)
@shot(4,11,"rise@.1")
def _(s):
    s.place("street");s.cars();z=14+s.t*13;f=s.a("Mia",1.2,30,-35,"hang laugh",z=z);lift(s,f,9,2.4);g=s.a("Leo",-1.2,30,35,"hang scared",z=z);lift(s,g,3,2.6,3);s.free((0,8,14),(0,-60,40),(0,30,16),(0,34,38),30)
# ============ 5 Dogs
def leash(s,dog,man):link(s,"leash",dog.J["handR"].translation,man.J["chest"]@Vector((0,-.5,1.9)));s.on(man,"head","collar",(0,0,-.05))
def walkdog(s,d,m,x,y,do="walk",rz=0,cup=True):
    a=s.a(d,x,y,rz,do+" happy",fR=45);b=s.a(m,x+1.9,y-1.5,rz,do+" sad",cx=16);leash(s,a,b)
    if cup:s.on(a,"handL","coffee",(0,-.1,-.2))
@shot(5,0)
def _(s):
    s.crane((0,-24,8),(0,20,4))
    for i in range(4):walkdog(s,f"Dog#{i}",f"E{i}",(-6,-.5,4,-3)[i],(0,3,-3,10)[i]-s.t*1.6)
@shot(5,1)
def _(s):
    s.place("bigyard");x=-3+s.t*2
    for i in range(4):f=s.a(f"E{i}",x-i*3.2+3,-.6,90,"walk sad",cx=20);d=s.a(f"Dog#{i}",x-i*3.2+1.6,2.4,90,"walk happy",fR=60);leash(s,d,f)
    for i in range(9):s.p("bowl",-9+i*2.4,-3.4,0,sc=1.1)
    s.view(1,0,2.6,14,az=-20,el=5,to=(2,0,0))
@shot(5,2,"honk@.3 sad@1.9")
def _(s):
    if s.u<.6:y=-s.t*9;s.p("mailtruck",-1.2,y-7,0,0);s.a("Grandpa",1.0,y+2.5,0,"run angry laugh");s.view(0,y-1,3,17,az=38,el=7,orb=-14)
    else:s.place("blueroom");s.a("Grandpa",6.4,4.6,215,"headdown");s.a("Dog#1",2.4,2.6,100,"hips angry");s.view(4.4,2.5,3,14,az=-6,el=5)
@shot(5,3,"squeak@.8 squeak@1.6")
def _(s):
    s.place("diner");s.p("table",0,.6,0,sc=(.7,1,1));s.p("pancakes",.2,.3,2.15);d=s.a("Dog#1",-2.6,.6,58,"sit flat",z=.45,fL=60,fR=60,eL=40,eR=40);s.on(d,"chest","newspaper",(0,-1.8,.7),(0,0,0),.8);z=-2.2+1.5*step(s.t,.5,1.2)+.08*sin(s.t*9);s.a("Mayor",2.3,.2,-50,"cry beg",z=z+.9);s.view(0,0,3.2,13,el=7,push=.88)
@shot(5,4,"sad@1.2")
def _(s):
    s.place("blueroom");f=s.a("Mom",0,0,0,"cross-sit sad",nx=4);s.on(f,"head","cone",(0,-.1,-.25),(-14,0,0));s.p("slipper",-2.4,-1.4,0,rz=30)
    for i in range(6):s.p("scrap",-2.6+i*.9,-2-(i%2)*.7,0,rz=i*50)
    s.view(0,0,2.4,8,el=3,push=.62)
@shot(5,5,"rise@.2","sunset")
def _(s):s.place("bigyard");q=step(s.t,1.4,2.2);d=s.a("Biscuit",-1.6,0,55,"kneel" if q>.5 else "",nz=(sin(s.t*4.2)*50 if s.t<1.4 else 0),brow=1);m=s.a("Leo",1.5,0,-55,"sad");s.on(m,"head","collar",(0,0,-.05));link(s,"leash",d.J["handR"].translation,m.J["chest"]@Vector((0,-.5,1.9)));s.view(0,0,2.8,9.5,el=-3,push=.85)
@shot(5,6,"click@.5 thump@1.0","sunset")
def _(s):s.place("bigyard");z=max(.1,3.2-max(0,s.t-.5)**2*16);m=s.a("Leo",0,0,0,"wide-eyes");s.t<.5 and s.on(m,"head","collar",(0,0,-.05));s.t>=.5 and s.p("collar",0,-1.1,z,rx=s.t*0+10);s.view(0,0,2.6,6,el=4,push=.9)
@shot(5,7,"","sunset")
def _(s):
    s.place("bigyard");d=s.a("Biscuit",0,0,0,"sad talk nod");s.on(d,"head","tear",(.3,-.7,.5-(s.t*.35)%.6),sc=1.4);s.view(0,0,4.1,5.6,el=0,push=.75)
@shot(5,8,"cheer@.3","sunset")
def _(s):s.place("bigyard");x=-10+s.t*6;s.a("Leo",x,0,90,"run laugh",tt=-s.t*.45);s.view(x,0,2.4,10,az=12,el=3,orb=-20)
@shot(5,9,"hit@.4 growl@1.4","sunset")
def _(s):
    s.place("bigyard");s.a("Leo",0,-4,180,"tense");s.p("bigsign",0,4,0,sc=.9);s.text("NEXT TOWN",0,3.7,6.4,1.1);s.text("RUN BY CATS",0,3.7,4.8,1.1,"FFD23F")
    for i in range(7):x=-15+i*5;h=(1.5,1.0,1.7,2.1,1.6,1.1,1.5)[i];s.p("cathouse",x,14,0,sc=(1,1,h));s.p("eyes",x,11.4,5.6*h,sc=1.9*pop(s.t,1.2+i*.12))
    s.view(0,0,2.8,15,el=-2,to=(0,0,4.2),push=1.4,lens=28)
@shot(5,10,"click@.9","sunset")
def _(s):s.place("bigyard");m=s.a("Leo",0,0,0,"dead",fR=60 if s.t<1 else 0,eR=115 if s.t<1 else 5);s.t>.8 and s.on(m,"head","collar",(0,0,-.05));s.t>.8 and link(s,"leash",m.J["chest"]@Vector((0,-.5,1.9)),m.J["chest"]@Vector((-1.6,-.9,0)));s.view(0,0,3.5,9,el=0,push=.5,crash=.3,snap=.75)
# ============ 6 Compliments
def store(s,meter=0,cash="flat",apron=True,who="Cashier"):
    s.place("shop");s.p("counter",0,0,0,sc=(1,1,.9));s.p("register",3,0,2.65);f=s.a(who,0,2.1,0,cash,z=.3 if who=="Cashier" else 1.0)
    if apron:s.on(f,"chest","apron",(0,0,.6))
    s.p("meter",-2.7,4.2,3);s.p("fill",-2.7,4.05,3,sc=(1.05,1.05,max(.05,5.0*meter)));s.text("BLUSH",-2.7,3.8,9.0,.75,"E63946");return f
@shot(6,0,"bell@2.4")
def _(s):
    if s.t<2.2:s.crane((0,-20,7),(0,20,4));s.free((0,-88,46),(8,8,5),(0,60,4),(24,14,4),30,2.2)
    else:
        store(s);crowd(s,5,-6,6,-9,-3,"sad/look-side/flat",180)
        s.free((0,-15,9),(0,-8,6),(0,0,4),(0,2,5),28,2.4)
@shot(6,1,"buzz@.7")
def _(s):store(s,0,"dead");s.view(0,2,5.0,10,el=0,push=.45,crash=.4,snap=.2)
@shot(6,2)
def _(s):
    store(s);f=s.a("Mayor",-2.4,-2.6,150,"point talk scared");s.p("soup",.9,-.4,2.65,sc=1.2);s.on(f,"head","sweat",(-.62,.1,.7-(s.t*.5)%.5));s.view(-.6,0,4.0,14,az=20,el=8,push=.9)
@shot(6,3,"buzz@.4 sad@1.4")
def _(s):
    store(s,0,"serve dead");s.a("Mayor",-1.7,-2.4,135,"cry");s.p("soup",.9+3.2*step(s.t,.7,1.8),-.4,2.65,sc=1.2);s.view(-.2,0,4.1,15,az=10,el=6,push=.88,crash=.35,snap=.2)
@shot(6,4,"yawn@1.2")
def _(s):
    store(s,0,"flat" if s.t<1.4 else "",True);s.figs["Cashier"].on;f=s.a("Grandpa",0,-3.2,180,"kneel wide talk");s.p("scroll",-1.2,-3.6,3.6,rz=20);s.p("paperroll",-1.2,-3.6,.1);s.t>1.3 and s.a("Cashier",0,2.1,0,"sleep",open=.9,z=.3,nx=-18);s.view(0,-1,3.6,11,az=-30,el=9,roll=8,orb=12)
@shot(6,5,"growl@.8")
def _(s):
    store(s);s.a("Leo",.9,-3,-35,"sad",fat=.62,hy=sin(s.t*5)*7);s.view(.4,-1,3.6,12,az=-14,el=-1,push=.88)
@shot(6,6)
def _(s):
    store(s);s.a("Leo",1.1,-3,0,"sad",fat=.62,open=.45*step(s.t,.5,.9)*(1-step(s.t,1.3,1.7)),blink=0);s.view(.9,-3,3.4,7.5,el=1,push=.62)
@shot(6,7,"ding@3")
def _(s):store(s,.12*step(s.t,2,3),"wide-eyes" if s.u>.6 else "flat");s.a("Leo",0,-2.7,180,"tilt talk",fat=.8,fR=30);s.view(0,0,4.2,11,az=-50,orb=38,el=6,push=.85)
@shot(6,8,"rise@.1 pop@1.4 crash@2.0")
def _(s):
    q=step(s.t,.3,s.d-.3);f=store(s,.1+1.7*q,"scared grin",True)
    for d in(-1,1):s.on(f,"head","blush",(d*.42,-.64,.42),sc=(.6+1.5*q,1,.6+2.2*q))
    s.view(0,2,5.1,7.5,el=1,push=.62,shake=.06*q)
@shot(6,9,"cheer@.1 crash@0")
def _(s):
    store(s,1.8,"up laugh");crowd(s,6,-7,7,-5,-3,"jump/up laugh/clap",180);R_=random.Random(4);L=["apple","can","cereal","milk","bread","can","apple","cereal"]
    for i in range(40):v=s.t*.8;x,y=R_.uniform(-9,9),R_.uniform(-4,3);z=(R_.uniform(6,12)-v*3.2-R_.uniform(0,6))%11;s.p(L[i%8],x,y,z,rx=s.t*70+i*40,ry=i*33+s.t*50,sc=1.1)
    s.view(0,-1,4.6,20,az=10,el=11,orb=-18)
@shot(6,10,"bell@1.6")
def _(s):
    store(s,0,"offer happy" if s.u<.5 else "walk happy",s.u<.0);f=s.a("Leo",1.8 if s.u>.5 else 1.6,-2.8 if s.u<.5 else 2.1,180 if s.u<.5 else 0,"offer happy" if s.u<.5 else "wide-eyes",z=0 if s.u<.5 else 1);s.u>.5 and s.on(f,"chest","apron",(0,0,.6));s.u<.5 and s.p("apron",.6,-.6,3.6);s.view(.8,0,4,11.5,az=-18,el=7,push=.9)
@shot(6,11,"buzz@.9 hit@1.2")
def _(s):
    f=store(s,0,"dead" if s.t>.6 else "grin",True,"Leo");s.a("Mayor",-1.9,-2.3,150,"point talk grin");s.view(-.2,2,4.4,15,az=8,el=3,push=.92,crash=.45,snap=.5)
# ============ 7 Pepper
def spark(s,x,y,z,n=8,w=2,seed=1):
    R_=random.Random(seed)
    for i in range(n):q=(s.t*1.7+R_.random())%1;s.p("sparkle",x+R_.uniform(-w,w),y+R_.uniform(-.8,.8),z+R_.uniform(-w,w),sc=1.3*sin(q*pi))
@shot(7,0,"sneeze@.5 zap@1.2 sneeze@2.2 whoosh@2.8")
def _(s):
    s.crane((0,-24,9),(0,24,8));s.a("E0",-6+s.t*4,14,90,"fly",z=13);s.a("E1",8-s.t*3,24,-90,"fly",z=17);s.a("E2",-4.5,-2,0,"sneeze",tt=-(s.t//1.3)*1.3);s.a("E3",0,3,0,"up",size=1.6);s.a("E4",4.5,-1,-30,"wide-eyes tense");spark(s,4.5,-1.6,3,8,1.6);s.p("car1",0,3,8.4,90,1);s.a("E5",-2+s.t*9%14,9,90,"run")
@shot(7,1,"click@.4 click@.7 click@1 click@1.3")
def _(s):
    for i in range(4):q=pop(s.t,.3+i*.28,.25);f=s.a(f"E{i}",-4.6+i*3.1,(i%2)*.8,0,"smirk",fR=70*q,eR=30*q,oR=4);s.on(f,"handR","pepper",(0,-.1,-.4),sc=1.6*q)
    s.view(0,0,3.6,20,az=-14,orb=24,el=2,push=.88)
@shot(7,2,"sneeze@.2 zap@1")
def _(s):
    s.place("pinkroom");f=s.a("Mom",0,0,0,"sneeze" if s.t<.9 else "tense grin",tt=-.05)
    if s.t>.9:s.on(f,"head","eyes",(0,-.68,.72),sc=1.2);spark(s,0,-.6,4,8,1.8)
    s.view(0,0,4.6,6.5,el=1,push=.75)
@shot(7,3,"whoosh@.2 whoosh@.7 whoosh@1.2 whoosh@1.7 ding@2.4")
def _(s):
    s.place("pinkroom");e=s.d-.9
    if s.t<e:
        for g in range(5):tt=s.t-g*.035;x,y=6.5*sin(tt*9.7),1+3.6*sin(tt*13.1);s.a(["Mom","Mom#1","Mom#2","Mom#3","Mom#4"][g],x,y,90 if cos(tt*9.7)>0 else -90,"run grin")
        for i in range(8):s.p("dust",6*sin(i*2.1+s.t*6),2*cos(i*1.7),.5+i%3*.5,sc=.6*(1-s.t/e)+.1)
    else:s.a("Mom",0,0,0,"hips grin")
    s.p("sofa",-4.5,4.6,0);s.p("table",4.5,3.6,0);s.p("flowers",4.5,3.6,2.6,sc=1.6);s.t>e and spark(s,0,2,4.5,16,6);s.view(0,1,3.2,15,el=8)
@shot(7,4,"sneeze@.2 thump@2.6 crash@2.7 ding@4.2")
def _(s):
    g=2.6;y=max(0,s.t-g);s.a("Mayor",-1.3,0,70,"sneeze" if s.t<.9 else "offer grin" if s.t<g+.5 else "offer shock",tt=-.05 if s.t<.9 else 0)
    f=s.a("E6",1.8+y*4,y*46,-70+y*900,"offer happy" if y==0 else "flail",z=y*16);y>1.4 and s.p("sparkle",7.2,62,24,sc=9*max(0,1-abs(s.t-g-1.75)*3));s.view(0,0,3.2,10,az=-8,el=5,push=1.6,crash=.5,snap=g,shake=.14*max(0,1-abs(s.t-g)*4))
@shot(7,5,"sneeze@.2 pop@.7 squeak@2")
def _(s):
    s.place("diner");s.p("table",0,0,0);[s.p("plate",x,-.1,2.15,sc=.7) for x in(-1.6,0,1.6)];s.a("Mom",-3.6,.4,65,"write talk");s.a("Leo",3.6,.4,-65,"write happy")
    if s.t<.75:f=s.a("Grandpa",0,2.6,0,"sneeze",tt=-.05);s.on(f,"head","flathat",(0,0,1.2))
    else:
        s.p("flathat",sin(s.t*3)*.6,2.6,5.3+.25*sin(s.t*6),ry=sin(s.t*5)*16)
        for q in(-1,1):s.p("fork" if q>0 else "spoon",q*(1.6+.2*sin(s.t*8)),2.0,4.6+.9*abs(sin(s.t*8)),ry=q*20)
    s.view(0,.5,3.8,15,el=8)
@shot(7,6,"cough@.6")
def _(s):y=-s.t*1.7;f=s.a("Leo",0,y,0,"walk scared");s.on(f,"head","blush",(0,-.7,.52),sc=(.9,1,1.3));s.on(f,"head","collar",(0,0,-.1),sc=(1.15,1.15,2.2));s.p("flowerstand",3.6,-3,0,rz=-20);s.view(0,y,2.8,9.5,az=-16,el=3)
@shot(7,7,"rise@.1")
def _(s):
    q=min(1,s.t/(s.d*.72));f=s.a("Leo",0,0,0,"wide-eyes tense",eye=1+.9*q);H=f.J["head"]@Vector((0,-.78,.55));o=s._o("petal",lambda:s._new("petal"),s.pr);o.matrix_world=T(H+Vector((sin(s.t*4)*1.3*(1-q),-.2*(1-q),2.3*(1-q))))@R(s.t*100*(1-q),20,s.t*60*(1-q));s.view(0,0,3.6,5,el=2,push=.72)
@shot(7,8,"sneeze@.1 whoosh@.4")
def _(s):z=max(0,s.t-.4)**2*26;s.a("Leo",0,0,0,"sneeze" if s.t<.45 else "fly shock",hx=0 if s.t>.45 else 0,z=z);s.view(0,0,3,10,el=-10,to=(0,0,12),lens=28)
@shot(7,9,"sneeze@0 zap@.4 zap@.8")
def _(s):
    s.place("sky");f=s.a("Leo",0,0,0,"tense angry",nx=-8);s.p("mattress",0,-0,0,sc=.001)
    if s.t>.3:
        for q in(-1,1):link(s,"laser",f.J["head"]@Vector((q*.29,-.66,.72)),f.J["head"]@Vector((q*.6+2,-24,7+3*sin(s.t*5))))
    s.view(0,-1,3.8,8,az=28,el=2,push=.85)
@shot(7,10,"sneeze@0 rise@.2 thump@.8")
def _(s):s.cars();z=1+7*pop(s.t,.25,.5);s.a("Leo",0,24,0,"hips shock" if s.t<.8 else "hips grin",size=z);s.view(0,6,9,26,el=-14,lens=24,to=(0,0,6),shake=.1*max(0,1-abs(s.t-.8)*3))
@shot(7,11,"cheer@.2")
def _(s):
    f=s.a("Leo",0,0,0,"grin",oR=165,eR=4);s.on(f,"chest","cape",(0,0,.6));s.p("train",0,.8,5.0,rz=90,rx=0,sc=.7);crowd(s,7,-8,8,4,8,"jump/clap/up laugh",0);s.view(0,0,4.6,17,az=-18,orb=36,el=-3,lens=30)
@shot(7,12,"gasp@.9 rise@.2")
def _(s):crowd(s,6,-5,5,3,5,"shock front");s.a("Leo",0,0,0,"scared" if s.t<.6 else "tense",nx=-16*step(s.t,.5,s.d),open=.6*step(s.t,.5,s.d),blink=.5*step(s.t,.8,s.d));s.view(0,0,3.6,6.5,el=1,push=.62)
@shot(7,13,"sneeze@.05 rewind@.4")
def _(s):
    s.cars();q=ease(max(0,s.t-.35)/(s.d-.35));A=Vector((0,-5,4)).lerp(Vector((0,-88,46)),q);s.free(A,A,Vector((0,20,4)).lerp(Vector((0,60,4)),q),(0,60,4),30);s.a("Leo",0,0,0,"sneeze",tt=-.05);b=-s.t*2.2
    crowd(s,6,-7,7,4+b*0,9,"up/flail/jump")
    for i in range(12):s.p("clock",14*sin(i*1.9+s.t*5)*(.4+q),(-20*q)+6*cos(i*2.3),8+20*q+6*sin(i*1.3+s.t*4),rz=0,sc=1.6*(s.t>.35));s.p("hand",0,0,-90)
