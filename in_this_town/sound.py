"""Sound for one story: narration, a playful music bed, and the effects named in the shots. Everything is synthesised, nothing to license.
Usage: sound.py N OUT.wav"""
import os,sys,math
HERE=os.path.dirname(os.path.abspath(__file__));os.environ["VOICES"]=HERE+"/voice/";sys.path[:0]=[HERE,HERE+"/../scripts/shots"]
import numpy as np
import snd;from snd import Mix,band,SR
def u_(l):n=int(l*SR);return np.arange(n)/SR
def noise(l,lo,hi,seed=1):return band(np.random.default_rng(seed).normal(size=int(l*SR)),lo,hi)
def sweep(l,F):u=u_(l);f=np.interp(u/l,np.linspace(0,1,len(F)),F);return np.cumsum(f)/SR
def saw(p):return 2*(p%1)-1
def sine(p):return np.sin(2*np.pi*p)
def fade(l,a=.01,k=6):u=u_(l);return np.minimum(1,u/a)*np.exp(-u*k/l)
def hump(l):u=u_(l);return np.sin(np.pi*u/l)**1.5
def voicey(l,F,a,b,seed=1,rough=0):
    p=sweep(l,F);x=saw(p*(1+0));x=band(x,a*.8,a*1.2)*2+band(x,b*.85,b*1.15)*1.6
    return x*(1-rough+rough*np.sin(2*np.pi*31*u_(l))) if rough else x
def fx(m,n,t):
    P=lambda x,g=.1,d=0,pan=0:m.put(m.fx,x/max(1e-6,np.abs(x).max()),t+d,g,pan)
    if n=="tick":P(noise(.05,2200,6000)*fade(.05,.001,8),.09);P(sine(sweep(.05,[1500,1200]))*fade(.05,.001,8),.05)
    elif n=="click":P(noise(.04,1500,7000)*fade(.04,.001,8),.12);P(noise(.03,800,4000,2)*fade(.03,.001,8),.08,.05)
    elif n=="thump":m.thump(t,.24)
    elif n=="pop":P(sine(sweep(.09,[380,1150]))*fade(.09,.002,3),.17)
    elif n=="hit":P(sine(sweep(.9,[120,46,38]))*fade(.9,.002,5),.36);P(noise(.35,120,2400)*fade(.35,.002,7),.17)
    elif n=="ding":[P(sine(sweep(.9,[f,f]))*fade(.9,.002,5),g) for f,g in((1318,.09),(1976,.06),(2637,.03))]
    elif n=="bell":[P(sine(sweep(1.1,[f,f]))*fade(1.1,.002,5)*(1+.3*np.sin(2*np.pi*13*u_(1.1))),g) for f,g in((880,.08),(1760,.05),(2390,.03))]
    elif n=="whoosh":x=noise(.42,300,5000);P(x*hump(.42),.13)
    elif n=="squeak":P(sine(sweep(.16,[900,1500,1250]))*hump(.16)+.3*saw(sweep(.16,[900,1500,1250]))*hump(.16),.055)
    elif n=="creak":P(band(saw(sweep(.8,[70,120,60,110])),400,1900)*hump(.8),.08)
    elif n=="bubble":[P(sine(sweep(.08,[260+70*i,620+90*i]))*hump(.08),.11,.07*i,(-.3,.3,0)[i%3]) for i in range(5)]
    elif n=="honk":[P(band(saw(sweep(.32,[f,f])),250,2600)*np.minimum(1,12*hump(.32)),.06) for f in(349,440)]
    elif n=="zap":P(band(saw(sweep(.4,[1900,300,900,140])),300,7000)*fade(.4,.002,4),.11);P(noise(.4,1800,8000)*fade(.4,.002,5),.07)
    elif n=="growl":P(voicey(1.0,[62,78,52],320,760,rough=.45)*hump(1.0),.20)
    elif n=="rise":P(sine(sweep(.9,[260,900]))*hump(.9),.07);P(noise(.9,600,6000)*u_(.9)**2,.05)
    elif n=="sneeze":P(voicey(.38,[200,330],600,1300)*hump(.38),.09);P(noise(.38,900,8000)*fade(.38,.004,6),.24,.40);P(voicey(.25,[420,220],700,1500)*fade(.25),.12,.40)
    elif n=="sad":[P(band(saw(sweep(l,[f,f*(.94 if i==3 else 1)])*(1+0)),180,1500)*np.minimum(1,8*hump(l)),.075,d) for i,(f,d,l) in enumerate(((311,0,.28),(294,.28,.28),(277,.56,.28),(262,.84,.8)))]
    elif n=="cheer":m.cheer(t,min(m.T-.05,t+2.0),.12) if t<m.T-.6 else 0
    elif n=="laugh":m.laugh(t,min(m.T-.05,t+1.6),.10) if t<m.T-.6 else 0
    elif n=="buzz":P(band(saw(sweep(.45,[125,125])),100,2200)*np.minimum(1,10*hump(.45)),.10)
    elif n in("paper","card"):P(noise(.18,1800,8500,int(t*100))*hump(.18),.09)
    elif n=="gasp":[P(noise(.32,900,4200,i+3)*u_(.32)*hump(.32),.10,.03*i,(-.5,.5,0)[i]) for i in range(3)]
    elif n=="splash":P(noise(1.1,350,6500)*fade(1.1,.02,5),.24);P(sine(sweep(.3,[160,60]))*fade(.3),.18)
    elif n=="crash":P(noise(1.0,90,7000)*fade(1.0,.002,6),.28);[P(noise(.12,900,6000,i)*fade(.12),.13,.12+.11*i,(-.5,.4,0,.6)[i]) for i in range(4)]
    elif n=="whisper":P(noise(.5,2200,7500,int(t*50))*hump(.5)*(.55+.45*np.sin(2*np.pi*8*u_(.5))),.05)
    elif n=="splat":P(noise(.22,150,2300)*fade(.22,.002,6),.24);P(sine(sweep(.12,[230,80]))*fade(.12),.16)
    elif n=="hello":[P(voicey(.17,F,500,1500)*hump(.17),.06,d) for F,d in(([230,250],0),([300,210],.17))]
    elif n=="cluck":[P(voicey(.09,[420,620],900,2100)*hump(.09),.08,d) for d in(0,.13,.26)];P(voicey(.3,[520,900,600],1000,2300)*hump(.3),.10,.40)
    elif n=="thunder":P(noise(2.2,30,420)*fade(2.2,.03,4),.34);P(noise(.4,300,5000)*fade(.4,.002,8),.16)
    elif n=="snore":P(voicey(.9,[70,95],350,900,rough=.4)*hump(.9),.11);P(noise(.7,900,3500)*hump(.7),.03,1.0)
    elif n=="scream":P(voicey(1.6,[980,860,480],1000,2500)*hump(1.6),.08)
    elif n=="powerdown":P(band(saw(sweep(.8,[700,60])),120,3000)*fade(.8,.004,3),.12)
    elif n=="burp":P(voicey(.5,[95,120,80],420,900,rough=.35)*hump(.5),.15)
    elif n=="boing":u=u_(.6);P(sine(sweep(.6,[180,420,300])+.02*np.sin(2*np.pi*17*u)*(1-u/.6)*8)*fade(.6,.002,4),.14)
    elif n=="yawn":P(voicey(1.2,[190,300,150],650,1150)*hump(1.2),.09)
    elif n=="rewind":P(sine(sweep(.7,[500,2400,700,2900]))*hump(.7),.05);P(noise(.7,1000,7000)*hump(.7),.06)
    elif n=="record":P(noise(.5,700,5500)*np.abs(np.sin(2*np.pi*(5*u_(.5)-3*u_(.5)**2)))*fade(.5,.002,2),.20);m.stopat.append(t)
    elif n=="pour":P(noise(1.1,500,3200)*hump(1.1)*(.7+.3*np.sin(2*np.pi*23*u_(1.1))),.07)
    elif n=="drill":P(band(saw(sweep(.9,[300,720,690,680,350])),400,6000)*np.minimum(1,8*hump(.9)),.07)
    elif n=="crunch":[P(noise(.06,700,6000,i)*fade(.06,.001,5),.15,.07*i) for i in range(4)]
    elif n=="crack":[P(noise(.05,2000,9000,i)*fade(.05,.001,6),.2,.09*i*i) for i in range(4)]
    elif n=="cough":[P(noise(.14,350,2600,i)*fade(.14,.004,5),.14,.25*i) for i in range(2)]
    else:raise SystemExit("unknown sound "+n)
def pluck(m,k,at,l,g,pan=0):
    f=440*2**((k-69)/12);u=u_(.55);x=sum(np.sin(2*np.pi*f*h*u)*a*np.exp(-u*(9+4*h)) for h,a in((1,1),(2,.5),(3,.28),(4,.12)))*np.minimum(1,u*500);m.put(m.mu,x,at,g,pan)
MOOD={1:"m",2:"b",3:"m",4:"b",5:"b",6:"b",7:"b",8:"b",9:"m",10:"b",11:"s",12:"s",13:"s",14:"s",15:"s",16:"s",17:"b",18:"s",19:"s",20:"b"} # bouncy, medium, sneaky
def bed(m,mood,cut,seed):
    """pizzicato and soft bass, in the dry comic style; stops for the last line, then one button hit"""
    bpm={"b":126,"m":116,"s":104}[mood];q=60/bpm;root={"b":60,"m":57,"s":55}[mood]+(seed%3);maj=mood=="b"
    CH=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)] if maj else [(0,3,7),(0,3,8),(5,8,12),(7,11,14)];R=np.random.default_rng(seed);i=0;PAT=[[0,2,1,2],[0,1,2,1],[2,1,0,1]][seed%3]
    while i*q/2<cut-.1:
        t=i*q/2;c=CH[(i//8)%4]
        if i%4==0:m.note("bass",root-24+c[0],t,q*.7,.085)
        if i%4==2:[pluck(m,root+k,t,.2,.030,-.25) for k in c]
        if i%2==0 or R.random()<.35:pluck(m,root+12+c[PAT[(i//2)%4]]+(12 if R.random()<.12 else 0),t,.2,.045,.25)
        if i%2:x=noise(.04,6000,13000,i%7)*fade(.04,.001,6);m.put(m.mu,x/np.abs(x).max(),t,.012,.3)
        i+=1
def build(n,out):
    import stage;stage.load();sh,T=stage.timing(n);m=Mix(T,n);m.stopat=[];m.voice(f"story{n:02d}",0)
    for k,a in enumerate(sh):
        if k:x=noise(.26,500,5200,k)*hump(.26);m.put(m.fx,x/np.abs(x).max(),a-.13,.05,(-.4,.4)[k%2])
        for w in stage.SFX[n,k].split():
            nm,at=w.split("@");at=a+float(at)
            if at<T-.05:fx(m,nm,at)
    cut=sh[-1];bed(m,MOOD[n],cut,n);m.hit(cut,.22);m.out(out)
if __name__=="__main__":build(int(sys.argv[1]),sys.argv[2])
