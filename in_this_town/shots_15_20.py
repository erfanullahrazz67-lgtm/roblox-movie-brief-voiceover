"""Animation for stories 15-20."""
from stage import *
from shots_01_07 import spark,num
sin=math.sin;cos=math.cos;pi=math.pi
# ============ 15 Under the Mattress
def tape(s,y=-4.2,w=9,z=2.0):
    for i in range(int(w)):s.p("tape",-w/2+.5+i,y,z+.05*sin(i+s.t*2),sc=(1.02,1,1.3))
    for q in(-1,1):s.p("stilt",q*w/2,y,z/2,sc=(.25,.25,z+.5))
@shot(15,0,"click@1 click@1.5","night")
def _(s):
    s.crane((0,-24,9),(0,20,4))
    for i in range(8):q=(-1)**i;s.p("mattress",q*6.4,-12+(i//2)*11,1.4,rz=q*75,ry=0,rx=-24,sc=.8);s.p("tape",q*6.0,-15+(i//2)*11,2.4,rz=q*20,sc=(5,1,1.3))
    for i in range(3):s.a(f"E{i}",-2.4+i*2.4,i*4-2,0,"sleep",hy=4*sin(s.t*2+i))
@shot(15,1,"tick@.4 tick@1 pop@2.6")
def _(s):
    w="night" if s.u<.55 else "sunset" if s.u<.72 else "day"
    if s.town.time!=w:s.town.light(w)
    s.place("yard");s.home.scale=(1,1,1);s.p("mattress",0,0,0,rz=90,sc=(1.1,1.1,1));q=step(s.u,.74,.8);q<1 and s.p("sofa",0,0,1.1,sc=(1,1,1-.98*q));q>0 and s.u<.92 and spark(s,0,-1,2.8,14,2.6);s.view(0,0,2.8,16,el=9,push=.9)
@shot(15,2,"snore@.3","night")
def _(s):s.p("stilt",0,.9,5,sc=(.5,.5,10));f=s.a("Mayor",0,0,0,"sleep",oL=0,oR=0);[s.on(f,"chest","tapeband",(0,0,z)) for z in(.5,1.3)];s.on(f,"head","mayorhat",(0,0,1.2));s.text("Z",1.2+.3*sin(s.t*2),0,5.6+(s.t*.9)%1.6,.7);s.text("Z",1.9,0,5.9+(s.t*.9+.8)%1.6,.5);s.light(2,-6,8,900);s.view(0,0,3.7,12,el=2,push=.86)
@shot(15,3,"squeak@.7","night")
def _(s):s.place("blueroom");s.p("tub",0,0,0);f=s.a("Mom",0,.6,0,"lie sleep",hx=-52,nx=26,z=.1,lL=40,lR=40);s.on(f,"head","showercap",(0,.1,.85));s.p("rubberduck",.7,-1.7,2.2+.08*sin(s.t*3),rz=30+20*sin(s.t),sc=1.3);s.light(0,-4,8,900);s.view(0,-.1,2.4,11,el=44,push=.85,roll=5)
@shot(15,4,"snore@.4 hit@2")
def _(s):s.place("bigyard");s.p("horse",0,0,0);s.a("Grandpa",0,.9,0,"sleep",z=3.0,lL=70,lR=70,sL=40,sR=40,kL=60,kR=60,cx=14);s.view(0,-2.4,5.0,13,el=1,push=.6)
@shot(15,5,"ding@.7","night")
def _(s):s.place("yard");s.home.scale=(1,1,1);tape(s,-2.6,8,2.6);s.p("mattress",0,2.2,.6,rx=0);s.a("Leo",0,-1.6,0,"grin",z=-2.0+2.0*pop(s.t,.25,.4),lx=1.2*sin(s.t*3)*(s.t<1));s.light(0,-7,6,900);s.view(0,-2,3.2,9.5,el=-4,push=.68,crash=.35,snap=.9)
@shot(15,6,"splat@.8 splat@2 splat@3.3","night")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);s.p("mattress",0,0,0,rz=0);k=min(2,int(s.u*3));L=["papers","broccoli","handsign"];s.light(0,-6,8,1200)
    for i in range(k+1):
        h=0 if i<k else 6*max(0,1-(s.u*3-k)*2.4)**2
        x,y=(-1.4,1.3,0)[i],(1.0,.6,-1.6)[i]
        if i==0:s.p("papers",x,y,1.1+h,sc=(1,1,.6),rz=h*30)
        elif i==1:s.p("broccoli",x,y,1.1+h,sc=1.7,rz=h*40)
        else:s.p("paper",x,y,1.25+h,rx=-80,sc=1.3);s.text("F",x,y-.1,1.45+h,.9,"E63946",rx=10)
    s.a("Leo",3.0,-.4,-60,"front laugh");s.view(.4,0,2.6,14,az=(-14,12,0)[k],el=(16,20,34)[k],push=.9)
@shot(15,7,"cheer@.6")
def _(s):s.place("yard");s.home.scale=(1,1,1);s.p("mattress",0,2.2,0,rz=90);s.a("Leo",0,-1.8,0,"dance laugh");spark(s,0,2,2.4,10,3);s.view(0,0,2.8,13,az=-24,orb=48,el=6)
@shot(15,8,"creak@.4")
def _(s):s.place("yard");s.home.scale=(1,1,1);q=step(s.t,.3,1.6);s.p("mattress",0,2.6,.1+1.0*q,rx=-34*q);s.a("Leo",0,-1.9,180,"front headdown",fL=40+40*q,fR=40+40*q,cx=30-20*q);s.light(0,2,1,300,"FF6B4A");s.view(0,-.4,2.4,12,az=155,el=6,push=.8) if 0 else s.view(.6,0,2.6,13,az=52,el=8,push=.82)
@shot(15,9,"paper@.3")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);f=s.a("Leo",0,-1,0,"hold headdown",nx=16);s.p("note",0,-2.6,2.75,rx=-14,sc=1.5);s.text("THANKS FOR",0,-2.72,3.05,.32,"22242C",rx=76);s.text("THE FOOD",0,-2.88,2.5,.32,"22242C",rx=76);s.view(0,-1,3.4,8.5,el=4,push=.8)
@shot(15,10,"growl@1.2 hit@2")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);q=step(s.t,.9,2.0);s.p("mattress",0,1.6,0);s.p("bigmouth",0,1.6,0,sc=(1,1,max(.02,q)));s.p("mattresstop",0,1.8,1.05+1.7*q,rx=20*q,sc=(1,1,.8));s.p("tongue",0,1.4-1.0*q,.9);s.p("eyes",0,-1.9,3.0+1.5*q,sc=(3.2,1,2.4*q+.001))
    f=s.a("Leo",0,-1.6 if 0 else -.6,0,"sit hold "+("flat" if s.t<1.4 else "shock"),z=2.3+1.5*q);s.on(f,"chest","note",(0,-1.3,.8),(-20,0,0));s.view(0,0,3.3,10,el=6,push=1.5)
# ============ 16 Thirty Days of Rain
@shot(16,0,"thunder@2")
def _(s):
    w="day" if s.u<.68 else "storm"
    if s.town.time!=w:s.town.light(w)
    s.crane((0,-24,8),(0,20,6))
    for i in range(7):s.p("dust",-24+i*8,55-26*s.u,52-26*s.u+(i%3)*2,sc=(12,9,6))
    crowd(s,5,-6,6,-2,9,"happy walk" if s.u<.68 else "shock look-up",0)
@shot(16,1,"click@.4 tick@.8 tick@1.1 tick@1.4 tick@1.7")
def _(s):
    s.place("diner");s.p("tv",0,1,1.4,sc=1.2)
    for i in range(min(30,int(s.t*14))):s.p("raincloud",-2.25+(i%6)*.68,.1,5.25-(i//6)*.58,sc=.95)
    s.text("30 DAYS",0,.4,7.5,.95,"3DA5F4");s.view(0,1,4.3,15,el=1,push=.6,crash=.4,snap=.2)
@shot(16,2,"thump@.3 thump@.8 thump@1.3 whoosh@1.8","storm")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);[s.p("plank",2.7,5.6,3.0+i*.9,ry=(6,-8,5)[i]) for i in range(3)];f=s.a("Mom",2.4,3.9,180,"point",fR=95+30*abs(sin(s.t*7)));s.on(f,"handR","hammer",(0,-.4,-.2),(-70,0,0),1.1);x=-8+s.t*4.6;g=s.a("Mayor",x,-1,90,"run scared");[s.p("suitcase",x-.8-(i%3)*1.0,-.7,1.9+(i//3)*1.5,rz=90,sc=.8) for i in range(6)];s.p("plane",-3+s.t*2,40,26,rz=60,ry=-14,sc=1.2);s.view(.6,1,3.4,16,az=0,el=4)
@shot(16,3,"growl@.8","storm")
def _(s):s.p("mailbox",0,0,0,sc=1.25);s.p("whiteeyes",0,-1.6,2.78,sc=(1.35,1,1.35*(1-.9*float(1.0<s.t<1.1))));rain(s);s.view(0,0,2.6,11,el=2,push=.62)
@shot(16,4,"thump@.2 thump@.5","storm")
def _(s):
    f=s.a("Officer",0,0,0,"dead",ny=6);R_=random.Random(3)
    for i in range(12):s.on(f,"chest","stamp",(R_.uniform(-.8,.8),-.58,R_.uniform(.1,1.8)),(0,R_.uniform(-25,25),0),1.0)
    s.on(f,"head","stamp",(.1,-.68,1.0),(0,14,0),.8);s.p("mailbox",-3.2,2.4,0,sc=1.1);rain(s);s.view(0,0,3.9,10,el=1,push=.6,crash=.3,snap=.15)
@shot(16,5,"splash@.45 growl@1","storm")
def _(s):
    s.p("puddle",0,0,.1);z=5*(1-s.t/.45);s.t<.45 and s.p("sweat",0,0,z,sc=(3,3,4));s.t>.45 and [s.p("ripple",0,0,.12+.01*i,sc=((((s.t-.45)*1.3+i*.5)%1.4)*1.1+.1,)*2+(1,)) for i in range(2)];s.view(0,0,.5,7,el=26,push=.8,shake=.05*(s.t>1))
@shot(16,6,"click@.2 click@.5 click@.8 click@1.1 growl@1.3","storm")
def _(s):
    k=int(s.t*3.5)
    if s.u>.5 and s.town.time!="night":s.town.light("night")
    rain(s,0,-10,110,20,18)
    for i in range(7):q=pop(s.t,.7+i*.09,.25);z=(6,7,6.5,9,8,12,10)[i];s.p("eyes",(-4.4,4.6,-.4,-7,6.8,-2.6,3.4)[i],(12,16,26,34,40,52,62)[i],z*.72,sc=(4.6,5,6,8,8.5,12,13)[i]*q+.001)
    s.view(0,0,5.5,24,el=4,push=.9)
@shot(16,7,"creak@.4","storm")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);rain(s,0,-4);s.a("Mia",-2.6,3.4,0,"tense look-up");s.a("Monster",2.1,-4.6,165,"",cx=14,size=.95);s.light(-2.6,1,4,900,"FFC46B");s.view(-.9,0,4.4,19,az=-14,el=1,push=.9)
def umb(s):
    s.place("yard");s.home.scale=(1,1,1);rain(s)
@shot(16,8,"pop@.7","storm")
def _(s):umb(s);q=pop(s.t,.4,.4);f=s.a("Mia",0,0,0,"look-up happy",fR=165*min(1,q),eR=4);p=f.J["handR"].translation-s.O;s.p("umbrella",p.x,p.y,p.z-.2,sc=(q+.01,q+.01,1));s.view(0,0,4.2,11.5,el=-4,push=.76)
def mon(s,do,**k):
    umb(s);f=s.a("Mia",-2.0,-.6,28,"look-up happy",fR=0,oL=0,fL=168,eL=4);p=f.J["handL"].translation-s.O;s.p("umbrella",.2,.1,5.6,ry=0,sc=(1.35,1.35,.8));link(s,"rope",f.J["handL"].translation,s.O+Vector((.2,.1,6.4)));return s.a("Monster",1.7,.8,-24,do,size=.9,dz=-.5,lL=60,kL=88,lR=60,kR=88,fL=50,fR=50,eL=95,eR=95,tL=-50,tR=-50,**k)
@shot(16,9,"thump@.4 squeak@1.6","storm")
def _(s):
    q=step(s.t,1.2,1.8);mon(s,"angry" if q<.5 else "scared");s.view(.2,0,4.0,17,az=-4,el=2,push=.88)
@shot(16,10,"","storm")
def _(s):
    mon(s,"sad talk",blink=0);s.view(.9,0,4.6,13,az=-8,el=1,push=.8)
@shot(16,11,"growl@.2 hit@.7","storm")
def _(s):
    s.crane;s.cars(False);rain(s,0,0,120,22,20);f=s.a("Mia",-1.4,0,20,"look-up");s.a("Monster",2.0,.6,-10,"look-up scared",size=1.35,dz=-.6,lL=60,kL=88,lR=60,kR=88);s.p("umbrella",-.2,.1,4.6,sc=1.3);s.p("colossus",0,104,-46+46*ease(s.t/1.4),sc=1.35);s.view(0,2,3.4,13,el=-4,to=(0,0,9),push=1.7,rise=6,lens=26)
# ============ 17 Perfect zero
def nn(s,f,n,c="FFFFFF",size=.9,dz=0):s.tag(f,str(n),c,size,dz)
@shot(17,0,"ding@1.2 ding@2.2")
def _(s):
    s.crane((0,-24,8),(0,20,5))
    for i in range(8):nn(s,s.a(f"E{i}",-7+i*2.1,-2+(i%3)*4,(-1)**i*30,"talk",tt=i),(3,0,17,5,1,42,8,2)[i],("FFD23F","6CFF6C","FF5E5B","FFD23F","FFD23F","FF5E5B","FFD23F","FFD23F")[i],1.3)
@shot(17,1,"whisper@.4 ding@1.7")
def _(s):z=s.t>1.6;f=s.a("E1",-1.0,0,62,"talk",cx=16,fR=60,eR=100);g=s.a("E2",1.5,0,-20,"shock" if z else "look-side");nn(s,f,4 if z else 3,"FF5E5B" if z else "FFD23F",.9*(1+.5*max(0,1-abs(s.t-1.75)*4)));nn(s,g,0,"6CFF6C");h=s.a("E4",3.6,4.5,0,"happy");s.view(.2,0,4.0,14,el=3,push=.85)
@shot(17,2,"card@.8 card@1.1 card@1.4 card@1.7")
def _(s):
    s.place("diner");s.p("table",0,-1.2,0);f=s.a("Grandpa",0,1,0,"happy" if s.t<1.3 else "grin",fL=60,eL=60,fR=62,eR=30);nn(s,f,2,"FFD23F")
    for i in range(3):s.on(f,"handL","card",(-.4+i*.35,-.3-.02*i,-.1),(0,-15+i*15,0),1.1)
    for i in range(9):q=max(0,s.t-.7-i*.16);q>0 and s.p("card",-1.2-.18*(i%4)+.1*sin(i*5),-1.0-.3*(i%3),max(2.2+.03*i,3.3-q*q*8),rx=0 if q<.4 else -88,ry=i*37+q*0,sc=1.2)
    s.view(0,0,3.9,11.5,el=7,push=.88)
@shot(17,3)
def _(s):y=-s.t*1.8;f=s.a("Mayor",0,y,0,"walk grin");s.on(f,"head","tallhat",(0,0,1.15),(0,3*sin(s.t*5),0));s.view(0,y,4.6,13,az=-12,el=-10,push=.95)
@shot(17,4,"whoosh@.2 hit@.6")
def _(s):q=ease((s.t-.2)/.6);f=s.a("Mayor",0,0,0,"shock up" if s.t>.4 else "grin");o=s._o("tallhat",lambda:s._new("tallhat"),s.pr);o.matrix_world=f.J["head"]@T((3*q,1,1.15+5*q))@R(0,70*q,0);s.t>.3 and nn(s,f,412,"FF5E5B",2.0*pop(s.t,.3)+.01,.5);s.view(0,0,5.3,13,el=-3,push=.78,crash=.3,snap=.3)
@shot(17,5,"ding@.5")
def _(s):f=s.a("Leo",0,0,0,"hips happy");nn(s,f,0,"FFD23F",1.6,.3);spark(s,0,-.2,5.8,8,1.6);s.view(0,0,3.5,11,el=-8,push=.8)
@shot(17,6,"whisper@.3 whisper@1 whisper@1.7")
def _(s):
    f=s.a("Leo",0,0,0,"happy nod");nn(s,f,0,"FFD23F",1.0)
    for i in range(5):s.a(f"E{i}",1.95+i*2.1,.2+i*.9,-88,"talk" if i==0 else "look-side",cx=18 if i==0 else 0,tt=i)
    s.a("E6",-1.95,.2,88,"talk",cx=18);[s.a(f"E{6+i}",-1.95-i*2.1,.2+i*.9,88,"talk") for i in range(1,4)];s.view(0,0,3.5,14,az=-26,orb=52,el=5)
def zero(s,wipe=0):
    s.text("0",0,-.1,5.9,2.6,"FFD23F",emit=1);wipe<1 and [s.p("smudge",-1.35-i*.42,-.12,5.9+.12*sin(i*3),sc=(1.3*(1-wipe),1,1.7),ry=i*16) for i in range(2)]
@shot(17,7,"ding@1.6")
def _(s):s.a("Leo",0,0,0,"happy",lz=1);zero(s);s.a("Mia",-2.4,.4,60,"look-up chin");s.view(-.6,0,5.0,11,el=1,push=.62)
@shot(17,8,"squeak@.5 squeak@.9 squeak@1.3")
def _(s):q=step(s.t,.3,s.d);s.a("Leo",.3,0,0,"happy" if s.t<.9 else "flat");zero(s,q);q>.5 and s.text(",0",-1.5,-.1,5.9,1.6*q,"FFD23F",emit=1) if 0 else 0;s.a("Mia",-2.5,.3,40,"look-up",oR=0,fL=0,oL=150+16*sin(s.t*12),eL=8);s.view(-.7,0,4.6,12,el=1,push=.9)
@shot(17,9,"hit@.4")
def _(s):s.a("Leo",0,0,0,"dead",blink=0,smile=1.0*(1-step(s.t,.3,.9)));s.view(0,0,3.8,6,el=0,push=.68)
@shot(17,10,"tick@.2 tick@.4 tick@.6 tick@.8 tick@1 tick@1.2 hit@1.5")
def _(s):
    s.a("Leo",0,0,0,"smirk cross");s.a("Mia",-2.6,.4,30,"shock");full="1,000,000";k=min(9,1+int(s.t*6.5))
    s.text(full[-k:],0,1.0,7.4,1.9,"FFD23F",emit=1);s.view(0,0,4.9,11,el=0,push=1.75,crash=1.3)
@shot(17,11,"ding@.7 hit@1.6")
def _(s):f=s.a("Mia",-1.6,.6,10,"look-up shock" if s.t<1.5 else "scared",blink=0);z=s.t>.6;nn(s,f,1 if z else 0,"FF5E5B" if z else "6CFF6C",1.1*(1+.6*max(0,1-abs(s.t-.75)*4)));s.a("Leo",1.4,-.6,-12*(s.t<1.5),"smirk" if s.t>1.4 else "happy",fR=62*step(s.t,1.4,1.8),eR=112*step(s.t,1.4,1.8),tR=-38*step(s.t,1.4,1.8),blink=0);s.view(0,0,4.0,13,el=1,push=.8,crash=.35,snap=1.4)
# ============ 18 Ten Minutes
def poster(s,x,y,z,rz=0,sc=1,face=True,rx=0):
    s.p("poster",x,y,z,rz,sc,rx=rx);s.p("posterface" if face else "silhouette",x,y,z,rz,sc,rx=rx)
def pole(s,x=0,y=.45):s.p("stilt",x,y,7,sc=(.6,.6,14))
def clockt(s,x,y,z,m,sec,size=.62,c="E63946"):s.text(f"{m}:{sec:02d}",x,y,z,size,c)
@shot(18,0)
def _(s):
    s.crane((0,-24,8),(0,20,5))
    for i in range(10):q=(-1)**i;s.p("stilt",q*8.2,-16+(i//2)*13,7,sc=(.5,.5,14));poster(s,q*8.0,-16.5+(i//2)*13,6,rz=-q*14,sc=1.15)
    crowd(s,4,-4,4,0,10,"walk happy")
@shot(18,1,"tick@.4 tick@1.4 tick@2.4 hit@.2")
def _(s):pole(s);poster(s,0,0,4.6,sc=1.4);v=600-int(s.t);clockt(s,0,-.18,3.15,v//60,v%60,.8);s.text("REMEMBER ME?",0,-.18,6.4,.32,"22242C");s.view(0,0,4.6,17,el=1,push=.45,crash=.45,snap=.1)
@shot(18,2,"laugh@.4 paper@1")
def _(s):pole(s,1.6,1.2);f=s.a("Baker",-1.0,0,-15,"laugh",fR=0,fL=80,eL=20);s.t<.9 and poster(s,1.6,.7,4.6);s.t>=.9 and s.on(f,"handL","paper",(0,-.3,-.4),(0,30*sin(s.t*9),0));clockt(s,1.6,.5,7.0,-1 if 0 else 0,0,.7);s.view(.2,0,3.9,13,el=2,push=.88)
@shot(18,3,"creak@.4 sad@1")
def _(s):s.place("pinkroom");s.p("bigdoor",3,5.8,0);s.a("Baker",-1.5,1.4,60,"sad shrug");s.a("Mom#w",1.7,1.4,-40,"pointback happy",fR=0,oL=70);s.text("SIR?",.9,0,6.5,.75*pop(s.t,.5)+.001);s.view(0,1,4.0,13,el=3,push=.72,crash=.3,snap=.15)
@shot(18,4,"honk@.3 sad@1.4")
def _(s):x=4-s.t*5.2;s.p("car3",x,2,0,rz=-90);s.a("Mayor",x+.3,2,-90,"sit cry",z=.9,size=.85);s.p("tumbleweed",-4+s.t*2.2,-2,.75+.3*abs(sin(s.t*5)),ry=s.t*200);s.view(0,0,3,15,el=5)
@shot(18,5,"hit@.5")
def _(s):pole(s,1.5,3);poster(s,1.5,2.5,4.6,sc=1.2);s.text("MIA",1.5,2.3,6.0,.5,"F2699C");s.a("Mia",-1.0,-.4,(150 if s.t<.8 else 150),"tense");s.view(.3,1,3.9,12,el=1,lens=30+22*s.u,push=1.55)
@shot(18,6,"thump@.2 thump@.5 thump@.8 thump@1.1")
def _(s):y=-s.t*9;v=int(547-s.t*14);f=s.a("Mia",0,y,0,"run scared");s.tag(f,f"{v//60}:{v%60:02d}","FF5E5B",1.1);s.view(0,y,3.3,12,az=18,orb=-32,el=4)
@shot(18,7,"squeak@.8")
def _(s):
    s.place("square");x=5-7*step(s.t,0,.8) if s.t<.9 else -2+8*ease((s.t-1.2)/1.2);s.O=s.O+Vector((0,6,0));f=s.a("Mia",x,0,-90 if s.t<1.1 else 90,"run tense");[s.p("dust",x+1+i*.7,0,.4,sc=.7-.15*i) for i in range(3)];s.view(0,0,1.6,19,el=32)
@shot(18,8,"thump@.4 buzz@.9")
def _(s):s.place("shop");s.p("copier",0,0,0);s.text("COPY SHOP",0,6.4,9.8,1.0,"E63946");s.p("papers",0,-.3,3.3+2*max(0,1-s.t/.4)**2,sc=(1,1,.7));s.a("Mia",-.1,2.2,0,"front angry" if s.t>.3 else "up",z=1.2);s.p("paper",2.2+((s.t*2)%1)*1.4,-.4,2.2,rx=80);s.view(0,0,4.0,14,el=6,push=.62,crash=.35,snap=.3)
@shot(18,9,"paper@.2 paper@.5 paper@.8 paper@1.1 paper@1.4")
def _(s):
    R_=random.Random(6)
    for i in range(int(4+26*s.u)):
        q=(-1)**i;y=3+(i//6)*4.5;poster(s,q*(4.6+.1*(i%3)),y,2.0+(i%6)//2*3.3,rz=-q*50,sc=.95)
    for q in(-1,1):s.p("stilt",q*5.2,16,5.5,sc=(.4,30,11))
    s.a("Mia",2.8*sin(s.t*3.4),3+cos(s.t*3),90 if cos(s.t*3.4)>0 else -90,"run offer");f=s.a("Dog#2",0,-1.2,0,"flat");s.on(f,"chest","poster",(0,-.62,.95),(0,0,0),.5);s.on(f,"chest","posterface",(0,-.66,.95),(0,0,0),.5);s.view(0,0,3.6,15,az=-10,orb=20,el=5)
@shot(18,10,"hello@.4 hello@1.2 hello@2")
def _(s):
    for i in range(3):x=-3.6+i*3.6;s.a(f"E{i*2}",x-1.0,(i%2)*2.4,70,"offer happy talk",tt=i);s.a(f"E{i*2+1}",x+1.0,(i%2)*2.4,-70,"offer shrug talk" if i else "offer happy",tt=i)
    for i in range(3):s.text("HI, I'M...?",-3.4+i*3.4,(i%2)*2.4,6.3+.4*(i%2),.62*pop((s.t+i*.4)%1.5,.1),"E63946")
    s.view(0,0,3.6,18,el=5,push=.86)
@shot(18,11,"tick@.5")
def _(s):pole(s);s.p("poster",0,0,4.4,rz=180,sc=1.4);s.view(0,0,4.4,12,el=1,push=.7)
@shot(18,12,"whoosh@.1 hit@.35 tick@.9")
def _(s):
    q=ease((s.t-.05)/.3);pole(s);s.p("poster",0,-.1,4.4,rz=180-180*q,sc=1.4);q>.6 and(s.p("silhouette",0,-.1,4.4,sc=1.4),s.text("YOU",0,-.3,4.95,.8,"FFFFFF"),clockt(s,0,-.3,3.0,10,0,.85));s.view(0,0,3.3,12,el=0,push=.8,crash=.35,snap=.2)
# ============ 19 Sleep in a jar
@shot(19,0,"ding@1.4 ding@2.4","night")
def _(s):
    s.crane((0,-24,8),(0,20,4))
    for i in range(14):q=(-1)**i;s.p("bigjar",q*(7.0+.3*(i%3)),-16+(i//2)*7,.3,sc=1.1)
    for i in range(4):f=s.a(f"E{i}",-3.5+i*2.4,-1+i*3,0,"walk sleep");s.on(f,"handR","jar",(0,-.3,-.6),sc=1.3)
@shot(19,1,"hit@.5","night")
def _(s):
    s.place("rich");f=s.a("RichGuy",0,0,0,"hips",eye=2.1,blink=0,smile=-.2,brow=.5);s.on(f,"chest","robe",(0,0,.75));[s.on(f,"head","blush",(q*.29,-.645,.42),sc=(1.2,1,.6)) for q in(-1,1)];s.light(0,-6,6,900);s.view(0,0,4.4,12,el=-5,push=.5,crash=.4,snap=.9)
@shot(19,2,"pour@.3 honk@1.7")
def _(s):
    s.place("yard");s.home.scale=(1,1,1);f=s.a("Mom",-1.4,-.5,10,"sleep" if s.t<1.5 else "up laugh",ny=26 if s.t<1.5 else 0,oR=0);s.p("jar",-3.2,-1,2.6 if 0 else 2.2,sc=1.4);s.p("stilt",-3.2,-1,1.1,sc=(1.2,1.2,2.2));H=f.J["head"]@Vector((-.65,0,.6))-s.O
    if s.t<1.5:
        for i in range(8):q=(s.t*1.2+i/8)%1;s.p("glow",H.x+(-3.2-H.x)*q,H.y+(-1-H.y)*q,H.z+(3.6-H.z)*q+.8*sin(q*pi),sc=.8)
    s.t>1.4 and s.p("car0",2.8,3.5+4*(1-pop(s.t,1.4)),0,rz=20);s.view(0,0,3.3,15,el=4,push=.92)
@shot(19,3,"tick@.5 buzz@1.5")
def _(s):s.place("blueroom");s.a("Grandpa",-1.7,0,62,"point angry talk",nz=8*sin(s.t*9),fR=80+14*sin(s.t*8));s.p("floorlamp",2.0,0,0,ry=3*sin(s.t*2)*(s.t>1.5));s.light(2,-1,5,300);s.view(.1,0,3.7,13,el=3,push=.86)
@shot(19,4,"thump@.5 thump@.9 creak@1.8","night")
def _(s):s.place("bigyard");q=step(s.t,1.8,s.d);s.p("hugedoor",0,4,0);q>0 and s.p("glow",0,3.4,8,sc=(1+8*q,.2,25));s.a("Leo",0,-1.5,180,"look-up" if s.t>1.2 else "",fR=95+20*sin(s.t*14)*(s.t<1.2) if s.t<1.2 else 0);s.light(0,1,6,900);s.view(0,0,2.8,14,el=-6,to=(0,0,7.5),push=1.5,lens=24)
@shot(19,5,"ding@.4","night")
def _(s):s.place("rich");s.a("Leo",0,-1,180,"look-up",nz=14*sin(s.t*1.4));s.light(0,2,6,1400,"6FC3FF");s.free((0,-13,4),(0,-14,9),(0,2,4),(0,6,9.5),26)
@shot(19,6,"","night")
def _(s):s.place("rich");s.a("Leo",0,0,0,"wide-eyes happy",lx=1.2*sin(s.t*1.5),lz=1);s.light(-3+s.t*3,-5,5,900,"6FC3FF");s.view(0,0,3.8,6.2,el=0,push=.8)
@shot(19,7,"ding@.4","night")
def _(s):s.place("rich");f=s.a("Leo",-1.8,0,55,"talk",fL=100,eL=10);s.on(f,"handL","jar",(0,-.3,-.7),(100,0,0),1.2) if 0 else s.p("jar",.0,-.9,3.5,sc=1.3);g=s.a("RichGuy",2.0,.4,-50,"flat",eye=2.0,blink=0);s.on(g,"chest","robe",(0,0,.75));s.light(0,-5,6,900,"9FD4FF");s.view(0,0,3.9,13,el=2,push=.88)
@shot(19,8,"creak@.4","night")
def _(s):s.place("rich");g=s.a("RichGuy",0,-1.2*s.u,0,"flat",eye=2.2,blink=0,cx=12*s.u,nx=-10*s.u);s.on(g,"chest","robe",(0,0,.75));s.light(0,-5,2.5,500,"9FD4FF");s.view(0,-.6,4.6,5,el=0,push=.62)
@shot(19,9,"creak@1 crack@1.8 hit@2.8","night")
def _(s):
    s.place("rich");s.a("Leo",-1.9,3.2,20,"shock" if s.t>2 else "scared");g=s.a("RichGuy",1.9,3.6,-14,"flat",eye=2.1,blink=0);s.on(g,"chest","robe",(0,0,.75));s.p("table",0,0,0,sc=(.6,.7,1));s.p("bigjar",0,-.3,2.15,sc=.85);q=step(s.t,1.6,2.4);q>0 and s.p("crack",.25,-1.13,3.6,sc=(1.2,1,1.2*q));z=pop(s.t,2.6,.3);z>.01 and s.p("disco",0,-1.0,2.95,sc=(.42,.12,.42*z)) and s.p("smudge",0,-1.16,2.95,sc=(.45,1,.6*z));s.light(0,-4,4,600,"6FC3FF");s.view(0,0,3.3,6.5,el=2,push=1.55)
# ============ 20 Power Off
def glowup(s,f,seed=0,col="aura",n=8,r=1.5,sc=1):
    for i in range(n):a=i*2.4+s.t*4+seed;s.p(col,f.at.x-s.O.x+r*cos(a),f.at.y-s.O.y+r*.6*sin(a),f.at.z-s.O.z+.5+((i*.7+s.t*2.2)%5),sc=sc)
def villain(s,x,y,rz=0,do="",on=True,**k):
    f=s.a("Villain",x,y,rz,do,**k);on and glowup(s,f,0,n=10,r=1.9,sc=1.3);on and s.on(f,"chest","cape",(0,0,.6));return f
@shot(20,0,"zap@1 whoosh@1.6")
def _(s):
    s.crane((0,-22,7),(0,20,5));f=s.a("Leo",0,-6,0,"flat");s.on(f,"handR","sandwich",(0,-.3,-.2),sc=1.4)
    for i in range(3):g=s.a(f"E{i}",-12+((s.t*7+i*9)%26),8+i*8,90,"fly",z=9+i*3)
    for i in range(3,6):g=s.a(f"E{i}",(-5.5,5.5,-3.8)[i-3],(1,2,8)[i-3],0,"up grin",z=1+.5*sin(s.t*3+i));glowup(s,g,i,"sparkle",6,1.6,1.2)
@shot(20,1,"thunder@.1 zap@.4 thump@.35")
def _(s):z=16*max(0,1-s.t/.35)**2;villain(s,0,2,0,"laugh hips",z=z);s.t>.3 and [s.p("bolt",3.4*cos(i*1.26),2+2.6*sin(i*1.26),0,rz=i*50+int(s.t*12)*40,sc=1.3) for i in range(5)];s.light(0,-3,3,900,"B57BFF");s.view(0,2,4.6,13,el=-13,push=.85,shake=.15*max(0,1-abs(s.t-.4)*3))
@shot(20,2,"powerdown@.6")
def _(s):
    z=s.t<.7;f=s.a("Leo",0,-1.5,0,"scared",fR=0,oR=168*step(s.t,.2,.6),eR=4);G=[s.a(f"E{i+3}",(-3.4,3.4,-2.2,2.4)[i],(2,2.4,5,5.4)[i],0,"shock up" if z else "shock",z=.9*(1-ease((s.t-.7)/.25))) for i in range(4)]
    if z:[glowup(s,g,i,"sparkle",6,1.4,1.3) for i,g in enumerate(G)]
    s.view(0,0,3.6,13,el=1,push=.72,crash=.3)
@shot(20,3,"whoosh@.4 zap@1.8 ding@2.8")
def _(s):
    if s.u<.42:x=-6+s.t*5.5;f=s.a("Mom",x,1,90,"fly",z=4,hx=78);s.p("bag",x-.4,.8,3.0,sc=1.1);s.view(x*.8,0,5.0,16,el=2)
    else:
        s.place("diner");s.p("counter",0,-1.8,0,sc=(.8,.8,.85));f=s.a("Grandpa",0,1,0,"angry headdown",nx=20);[s.p("toast",q*.9,-1.9,3.1+.25*abs(sin(s.t*9))*(s.u>.85)) for q in(-1,1)]
        if s.u<.85:[link(s,"laser",f.J["head"]@Vector((q*.29,-.66,.72)),s.O+Vector((q*.9,-1.9,3.3))) for q in(-1,1)]
        s.view(0,0,3.9,11,el=6,push=.85)
@shot(20,4,"sad@.8")
def _(s):f=s.a("Leo",0,0,0,"flat hold",fL=30,eL=20,fR=70,eR=50);s.p("trophy",0,-1.6,2.15,sc=.7);f.J;s.view(0,0,3.3,9,el=1,push=.6)
@shot(20,5,"rise@.1 honk@.7")
def _(s):s.place("square");s.O=s.O+Vector((0,-6,0));villain(s,-2.6,4,20,"front angry");q=ease(max(0,s.t-.4)/(s.d-.4));s.p("bus",1.2*(1-q),2-5.5*q,5.5+2.5*sin(q*pi)-1.2*q,rx=s.t*50,ry=s.t*35,sc=.72);s.view(0,2,4.4,17,el=1,roll=12,push=.92)
@shot(20,6)
def _(s):s.a("Leo",0,0,0,"front scared",fL=100,fR=100,blink=step(s.t,.1,.3));s.view(0,0,3.2,8.5,el=-8,push=.8)
@shot(20,7,"powerdown@.05 crash@.85 honk@1.2")
def _(s):z=6.2 if s.t<.6 else max(0,6.2-(s.t-.6)**2*60);s.p("bus",0,3.4,z,90,sc=(.8,.8,.8 if z>0 else .66+.14*step(s.t,.95,1.3)));s.a("Leo",0,-2.4,180,"front" if s.t<.9 else "shrug");s.t>.92 and [s.p("dust",-6+i*2.4,1.6,.4,sc=max(.01,1.5-(s.t-.9)*1.6)) for i in range(6)];s.view(0,0,3.8,19,el=5,shake=.2*max(0,1-abs(s.t-.95)*4))
@shot(20,8,"sad@.6 squeak@1.2")
def _(s):z=s.t<.8;f=villain(s,0,0,0,"hold shock" if s.t<1.4 else "scared",on=z,fL=52 if s.t<1.4 else 30,fR=52 if s.t<1.4 else 30,tL=-16 if s.t<1.4 else -60,tR=-16 if s.t<1.4 else -60);s.view(0,0,4.0,13,az=-20,orb=36,el=3,push=.82)
@shot(20,9,"cheer@.1")
def _(s):
    for i in range(6):s.a(f"E{i}",-3.1+(i%3)*3.1,(i//3)*2.2-.4,0,"up laugh jump",tt=0,dz=.25*abs(sin(s.t*6)))
    s.a("Leo",0,.7,0,"up laugh",z=5.0+.5*abs(sin(s.t*6)));s.a("E7",-5.6,3,30,"jump laugh");s.a("E8",5.6,3,-30,"clap laugh");s.view(0,0,5.4,17,el=1,push=.9)
@shot(20,10,"scream@.3")
def _(s):s.a("Leo",0,0,0,"laugh up" if s.t<.35 else "wide-eyes look-up",blink=0);s.view(0,0,3.6,7,el=0,push=.62,crash=.3,snap=.3)
@shot(20,11,"scream@0")
def _(s):s.O=Vector((0,24,46-s.t*18));s.a("Mom",0,0,0,"flail shock",rx=-70,rz=0) if 0 else s.a("Mom",0,0,s.t*60,"flail shock",rx=-60);[s.p(n,x,y,z+s.t*2,rx=s.t*200,ry=i*50,sc=1.2) for i,(n,x,y,z) in enumerate((("apple",-2,0,3),("milk",2,1,4),("cereal",-1.6,1,-1),("can",2.4,0,1.5),("bread",.6,1.4,5)))];s.view(0,0,2,13,el=62)
@shot(20,12,"splash@.5 gasp@1.1 bubble@3")
def _(s):
    s.place("bigyard");s.p("pool",0,3,0);s.t<.5 and s.a("Mom",-1,3,0,"flail shock",rx=-60,z=14*(1-s.t/.5));q=(s.t-.45)/.9;0<q<1 and s.p("splash",-1,3,.6+1.5*sin(q*pi),sc=(1+1.5*q,1+1.5*q,1.6*sin(q*pi)+.01))
    if s.t>1.0:f=s.a("Mom",-1,2.4,-28*step(s.t,1.4,1.7),"angry point" if s.t>1.6 else "dead",z=-3.4+2.7*ease((s.t-1)/.4),fR=0,fL=0 if s.t<1.6 else 88,eL=2);[s.on(f,"head","sweat",(q*.4,-.6,.3-((s.t+q)*.7)%.8),sc=1.5) for q in(-1,1)]
    s.a("Leo",2.4,-3.2,150 if s.t<2.2 else 20,"shock" if s.t<1.6 else "scared shrug");z=1.3-.25*max(0,s.t-2.5);s.t>1.2 and s.p("trophy",1.7,1.2,max(.6,z),ry=20,sc=1.5);s.view(1.0,0,3.0,18,el=9,push=.92)
