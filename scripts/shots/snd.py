"""Sound kit: every effect and music note is made from scratch, so there is nothing to license."""
import numpy as np,subprocess,wave,math,os
SR=48000
VOICE=os.environ.get("VOICES","/home/user/roblox-movie-brief-voiceover/audio/voices/ep1/")
def band(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(lo/np.maximum(f,1e-3))**4)/(1+(f/hi)**4),len(x))
class Mix:
    def __init__(s,T,seed=3):s.T=T;s.N=int(SR*T);s.t=np.arange(s.N)/SR;s.rng=np.random.default_rng(seed);s.vo=np.zeros((2,s.N));s.fx=np.zeros((2,s.N));s.mu=np.zeros((2,s.N))
    def put(s,b,x,at,g=1,pan=0):
        i=int(at*SR);j=max(0,-i);i=max(0,i);x=x[j:j+max(0,s.N-i)]
        b[0,i:i+len(x)]+=x*g*math.sqrt((1-pan)/2)*1.2;b[1,i:i+len(x)]+=x*g*math.sqrt((1+pan)/2)*1.2
    def voice(s,f,at,peak=.75,pan=0):
        b=subprocess.run(["ffmpeg","-v","error","-i",VOICE+f+".mp3","-af","highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True).stdout;x=np.frombuffer(b,np.float32).astype(float)
        a=x[np.abs(x)>.02];x=x*min(peak/np.abs(x).max(),.17/np.sqrt((a**2).mean()));s.put(s.vo,x,at,1,pan)
    def env(s,K):return np.interp(s.t,[k[0] for k in K],[k[1] for k in K])
    def rev(s,x,sec=.9,wet=.2,seed=1):
        g=np.random.default_rng(seed);n=int(sec*SR);ir=g.normal(size=(2,n))*np.exp(-np.arange(n)/SR*7/sec);ir=np.array([band(i,200,4200) for i in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));M=2**int(np.ceil(np.log2(x.shape[1]+n)))
        return x+wet*np.array([np.fft.irfft(np.fft.rfft(x[c],M)*np.fft.rfft(ir[c],M),M)[:x.shape[1]] for c in(0,1)])
    def crowd(s,K,n=14,pitch=1.0,rate=.19,bright=1.0,seed=0):
        """many mumbling people; K=[(time,loudness)]"""
        ch=np.zeros((2,s.N));t=s.t;R=np.random.default_rng(seed+9)
        for k in range(n):
            g=np.arange(0,s.T+.4,.16);f0=R.uniform(95,230)*pitch*(1+.10*np.interp(t,g,R.normal(size=len(g))));bz=2*((np.cumsum(f0)/SR)%1)-1
            g=np.arange(0,s.T+.4,rate);en=np.interp(t,g,np.clip(R.normal(.35,.5,len(g)),0,1.2));a,b=R.uniform(380,650)*bright,R.uniform(1000,1800)*bright;s.put(ch,(band(bz,a*.8,a*1.2)+.5*band(bz,b*.85,b*1.15))*en,0,1,R.uniform(-.8,.8))
        ch=np.array([band(c,200,1700*bright) for c in ch]);ch/=np.abs(ch).max();s.fx+=s.rev(ch,1.4,.8)*s.env(K)
    def cheer(s,a,b,g=.12):
        """a big "yeaaah" plus clapping"""
        n=int((b-a)*SR);t=np.arange(n)/SR;e=np.interp(t,[0,.25,(b-a)*.55,b-a],[0,1,.75,0]);ch=np.zeros((2,n));R=np.random.default_rng(5)
        for k in range(26):
            f0=R.uniform(170,430)*np.interp(t,[0,.35,b-a],[.85,1.15,.9])*(1+.02*np.sin(t*R.uniform(25,38)+k));bz=2*((np.cumsum(f0)/SR)%1)-1;x=band(bz,700,1100)+.7*band(bz,1700,2500)+.3*band(R.normal(size=n),900,3000);p=R.uniform(-.8,.8);d=int(R.uniform(0,.25)*SR);x=np.roll(x,d);x[:d]=0;ch[0]+=x*math.sqrt((1-p)/2);ch[1]+=x*math.sqrt((1+p)/2)
        for k in range(12):
            q=R.uniform(0,.3);p=R.uniform(-.9,.9)
            while q<b-a-.1:
                m=int(.03*SR);c=band(R.normal(size=m),700,3800)*np.exp(-np.arange(m)/SR*170);i=int(q*SR);ch[0,i:i+m]+=c*4*(1-p);ch[1,i:i+m]+=c*4*(1+p);q+=R.uniform(.16,.24)
        ch/=np.abs(ch).max();i=int(a*SR);y=np.zeros((2,s.N));m=min(n,s.N-i);y[:,i:i+m]=(ch*e)[:,:m];s.fx+=s.rev(y,1.3,.7)*g
    def laugh(s,a,b,g=.09,seed=2):
        n=int((b-a)*SR);t=np.arange(n)/SR;ch=np.zeros((2,n));R=np.random.default_rng(seed)
        for k in range(16):
            rate=R.uniform(4.6,6.2);ph=R.uniform(0,1);u=(t*rate+ph)%1;en=np.exp(-u*5)*np.minimum(1,u*30);f0=R.uniform(130,340)*(1.12-.25*u);bz=2*((np.cumsum(f0)/SR)%1)-1;x=(band(bz,600,1100)+.5*band(bz,1500,2400)+.25*band(R.normal(size=n),800,2600))*en*np.clip(np.sin(t*R.uniform(1,2)+k)+.7,0,1);p=R.uniform(-.8,.8);ch[0]+=x*math.sqrt((1-p)/2);ch[1]+=x*math.sqrt((1+p)/2)
        ch/=np.abs(ch).max();i=int(a*SR);y=np.zeros((2,s.N));m=min(n,s.N-i);y[:,i:i+m]=(ch*np.interp(t,[0,.3,(b-a)*.6,b-a],[0,1,.8,0]))[:,:m];s.fx+=s.rev(y,1.2,.6)*g
    def clink(s,at,g=.022,pan=0,f=1):
        n=int(.4*SR);u=np.arange(n)/SR;s.put(s.fx,sum(np.sin(2*np.pi*q*f*u)*np.exp(-u*d) for q,d in((3120,20),(4870,30),(7230,45)))/3,at,g,pan)
    def thump(s,at,g=.15,low=95,pan=0):
        n=int(.25*SR);u=np.arange(n)/SR;s.put(s.fx,np.sin(2*np.pi*low*u*(1-.6*u))*np.exp(-u*32)+.5*band(s.rng.normal(size=n),150,1400)*np.exp(-u*45),at,g,pan)
    def cloth(s,at,l=.6,g=.02,pan=0):n=int(l*SR);s.put(s.fx,band(s.rng.normal(size=n),900,5200)*np.sin(np.pi*np.arange(n)/n)**2,at,g,pan)
    def door(s,at,g=.05):
        n=int(1.0*SR);u=np.arange(n)/SR;f=230+90*np.sin(u*7);x=band(2*((np.cumsum(f)/SR)%1)-1,500,1800)*np.sin(np.pi*u)**2*(.5+.5*np.sin(u*60));s.put(s.fx,x,at,g)
    def tone(s,g=.010):s.fx+=np.array([band(s.rng.normal(size=s.N),60,500) for _ in(0,1)])*g
    # ---- music
    def note(s,kind,m,at,l,g=.1,pan=0):
        f=440*2**((m-69)/12);n=int((l+1.2)*SR);u=np.arange(n)/SR
        if kind=="piano":x=sum(np.sin(2*np.pi*f*k*u*(1+.0004*k*k))*a*np.exp(-u*(1.6+.9*k)) for k,a in((1,1),(2,.45),(3,.22),(4,.12),(5,.06)))*np.minimum(1,u*400)*np.where(u<l,1,np.exp(-(u-l)*7))
        elif kind=="bass":x=sum(np.sin(2*np.pi*f*k*u)*a*np.exp(-u*(3+k)) for k,a in((1,1),(2,.5),(3,.2)))*np.minimum(1,u*200)*np.where(u<l,1,np.exp(-(u-l)*20))
        elif kind=="vibes":x=(np.sin(2*np.pi*f*u)+.25*np.sin(2*np.pi*4*f*u)*np.exp(-u*9))*np.exp(-u*2.6)*(1+.25*np.sin(2*np.pi*5.5*u))*np.minimum(1,u*500)
        else:
            v=1+.004*np.sin(2*np.pi*5.2*u);p=np.cumsum(f*v)/SR;x=sum(np.sin(2*np.pi*k*p*d)/k**1.4 for k in range(1,7) for d in(.9985,1.0015))*.4*np.minimum(1,u/(.35*min(1,l)))*np.where(u<l,1,np.exp(-(u-l)*3.5))
        s.put(s.mu,x,at,g,pan)
    def ride(s,at,g=.02,l=.25):n=int(l*SR);u=np.arange(n)/SR;s.put(s.mu,band(s.rng.normal(size=n),6000,13000)*np.exp(-u*22),at,g,.3)
    def jazz(s,a,b,g=1,bpm=138):
        """swinging walking bass, ride and vibes: ii-V-I in F"""
        q=60/bpm;CH=[(43,[53,58,62,65]),(48,[52,58,62,64]),(41,[52,57,60,64]),(38,[54,60,63,66])];R=np.random.default_rng(11);i=0
        while a+i*q<b:
            r,ch=CH[(i//4)%4];n0=CH[(i//4+1)%4][0];w=[r,r+4,r+7,n0+(1 if i%8<4 else -1)][i%4];at=a+i*q;s.note("bass",w,at,q*.85,.085*g);s.ride(at,.026*g);s.ride(at+q*.66,.014*g) if i%2 else 0
            if i%4==1 or i%8==6:[s.note("piano",c,at+(q*.66 if i%8==6 else 0),.16,.020*g,-.3) for c in ch]
            if R.random()<.62:s.note("vibes",ch[R.integers(0,4)]+12,at+(q*.66 if R.random()<.5 else 0),q*.7,.030*g,.25)
            i+=1
    def out(s,path,tail=.05):
        d=np.abs(s.vo).max(0);w=int(.12*SR);k=np.convolve(d,np.ones(w)/w,"same");duck=1-.62*np.clip(k/.05,0,1);mix=s.rev(s.vo,.7,.09,5)+s.fx*(1-.45*np.clip(k/.05,0,1))+s.rev(s.mu,1.1,.25,7)*duck;mix*=np.interp(s.t,[0,.03,s.T-tail,s.T],[0,1,1,0]);pk=np.abs(mix).max();mix*=min(1,.89/pk)
        m=k>.05;print("voice/background dB",round(20*math.log10(np.sqrt((s.vo[:,m]**2).mean())/np.sqrt(((mix-s.vo)[:,m]**2).mean()+1e-12)),1),"peak",round(pk,2));o=wave.open(path,"wb");o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix.T*32767).astype("<i2").tobytes());o.close()
def _sizzle(s,K,seed=8):
    R=np.random.default_rng(seed);x=band(R.normal(size=s.N),2500,9000)*(.6+.4*np.interp(s.t,np.arange(0,s.T+.3,.11),R.random(len(np.arange(0,s.T+.3,.11)))));p=np.zeros(s.N);i=R.integers(0,s.N-400,int(s.T*22));u=np.arange(400)
    for q in i:p[q:q+400]+=R.normal(size=400)*np.exp(-u/60)*R.random()
    x=(x*.35+band(p,1500,8000)*1.2);x/=np.abs(x).max();s.fx+=np.array([x,np.roll(x,900)])*s.env(K)
def _bubble(s,a,b,g=.02):
    R=np.random.default_rng(4);t=a
    while t<b:n=int(.07*SR);u=np.arange(n)/SR;f=R.uniform(280,620);s.put(s.fx,np.sin(2*np.pi*(f*u+f*4*u*u))*np.sin(np.pi*np.arange(n)/n)**2,t,g*R.random(),R.uniform(-.6,.6));t+=R.exponential(.11)
def _hit(s,at,g=.4):
    n=int(3.2*SR);u=np.arange(n)/SR;x=np.sin(2*np.pi*(38*u+22*np.exp(-u*5)*.2))*np.exp(-u*1.5)+.35*band(s.rng.normal(size=n),40,900)*np.exp(-u*5)+.12*band(s.rng.normal(size=n),900,6000)*np.exp(-u*3);s.put(s.mu,x,at,g)
def _riser(s,a,b,g=.05):n=int((b-a)*SR);u=np.arange(n)/n;s.put(s.mu,band(s.rng.normal(size=n),700,7000)*u**3,a,g)
Mix.sizzle,Mix.bubble,Mix.hit,Mix.riser=_sizzle,_bubble,_hit,_riser
