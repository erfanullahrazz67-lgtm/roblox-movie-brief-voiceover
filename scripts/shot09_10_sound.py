"""Sound for shots 9-10, all made from scratch: room chatter that dies away, footsteps, cloth, low tension tone, voices on top."""
import numpy as np,subprocess,sys,wave,math
SR=48000;T=12.4;N=int(SR*T);rng=np.random.default_rng(3);t=np.arange(N)/SR
import os;A=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../audio/voices/ep1/");OUT=sys.argv[1]
def voice(f,peak):
    b=subprocess.run(["ffmpeg","-v","error","-i",A+f+".mp3","-af","highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,loudnorm=I=-17:TP=-2:LRA=9","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).astype(float);return x*peak/np.abs(x).max()
def band(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(lo/np.maximum(f,1e-3))**4)/(1+(f/hi)**4);return np.fft.irfft(F*g,len(x))
def rev(x,sec=.9,wet=.2,seed=1):
    r=np.random.default_rng(seed);n=int(sec*SR);ir=r.normal(size=(2,n))*np.exp(-np.arange(n)/SR*7/sec);ir=np.array([band(i,200,4200) for i in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));M=2**int(np.ceil(np.log2(len(x[0])+n)))
    return x+wet*np.array([np.fft.irfft(np.fft.rfft(x[c],M)*np.fft.rfft(ir[c],M),M)[:x.shape[1]] for c in(0,1)])
def put(b,x,at,g=1,pan=0):
    i=int(at*SR);x=x[:max(0,N-i)];b[0,i:i+len(x)]+=x*g*math.sqrt((1-pan)/2)*1.2;b[1,i:i+len(x)]+=x*g*math.sqrt((1+pan)/2)*1.2
vo=np.zeros((2,N));put(vo,voice("shot09_milo_take2",.72),2.3,1,-.08);put(vo,voice("shot10_dad_take2",.8),6.5,1,.08)
fx=np.zeros((2,N))
# room tone
fx+=np.array([band(rng.normal(size=N),60,500) for _ in(0,1)])*.010
# restaurant chatter: many mumbling voices (formant-filtered buzz with syllable rhythm), fading when Milo arrives
ch=np.zeros((2,N))
for k in range(14):
    f0=rng.uniform(95,230)*(1+.10*np.interp(t,np.arange(0,T+.2,.16),rng.normal(size=len(np.arange(0,T+.2,.16)))));buzz=2*((np.cumsum(f0)/SR)%1)-1
    g=np.arange(0,T+.2,.19);env=np.interp(t,g,np.clip(rng.normal(.35,.5,len(g)),0,1.2));F1,F2=rng.uniform(380,650),rng.uniform(1000,1800);p=rng.uniform(-.8,.8);x=(band(buzz,F1*.8,F1*1.2)+.5*band(buzz,F2*.85,F2*1.15))*env;put(ch,x,0,1,p)
ch=band(ch[0],200,1700),band(ch[1],200,1700);ch=np.array(ch);ch/=np.abs(ch).max();fx+=rev(ch,1.4,.8)*np.interp(t,[0,.7,2.3,3],[.075,.075,.006,0])
# cutlery clinks
for at,p in((.2,.6),(.75,-.7),(1.25,.4),(1.7,-.5)):
    n=int(.35*SR);u=np.arange(n)/SR;put(fx,sum(np.sin(2*np.pi*f*u)*np.exp(-u*d) for f,d in((3120,22),(4870,30),(7230,45)))/3,at,.022,p)
# footsteps on carpet, timed to the animation
def step(g,at,p,low=95):
    n=int(.22*SR);u=np.arange(n)/SR;put(fx,np.sin(2*np.pi*low*u*(1-.6*u))*np.exp(-u*38)+.5*band(rng.normal(size=n),150,1400)*np.exp(-u*45),at,g,p)
st=.80;x0,x1=-5.0,-1.62;last=None
for q in t[::48]:
    u=max(0,min(1,(q+.35)/2.35));d=(x1-x0)*(u if u<.6 else .6+.4*(1-(1-(u-.6)/.4)**1.6)) if u<1 else x1-x0;h=int(d/st)
    if last is not None and h!=last and q<2.0:step(.16,q,-.4+.1*h)
    last=h
step(.20,1.85,.15,70)
# cloth when they move
for at,l,g,p in((.6,.9,.016,-.3),(1.0,.9,.022,.2),(4.95,.4,.016,-.1),(6.9,.6,.022,.15),(8.1,.7,.026,.15),(10.8,.8,.014,-.1)):
    n=int(l*SR);put(fx,band(rng.normal(size=n),900,5200)*np.sin(np.pi*np.arange(n)/n)**2,at,g,p)
# tension under Dad: slow low drone, two heartbeat thumps at the end
e=np.interp(t,[5.2,7.2,10.4,12.4],[0,1,1,.35]);dr=sum(np.sin(2*np.pi*f*t+i)*(1+.25*np.sin(t*(.7+.2*i))) for i,f in enumerate((55,55.35,82.4,110.2)))/4+.12*band(rng.normal(size=N),70,240);fx+=np.array([dr,np.roll(dr,300)])*e*.055
for at in(10.75,10.98,11.65,11.88):
    n=int(.3*SR);u=np.arange(n)/SR;put(fx,np.sin(2*np.pi*52*u*(1-.5*u))*np.exp(-u*17),at,.14)
mix=rev(vo,.7,.10,5)+fx;mix*=np.interp(t,[0,.12,T-.3,T],[0,1,1,.0]);print("voice peak",np.abs(vo).max().round(2),"fx rms while talking",np.sqrt((fx[:,int(8*SR):int(10*SR)]**2).mean()).round(4),"voice rms",np.sqrt((vo[:,int(8.2*SR):int(10*SR)]**2).mean()).round(4));mix*=.89/max(.89,np.abs(mix).max())
w=wave.open(OUT,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix.T*32767).astype("<i2").tobytes());w.close()
