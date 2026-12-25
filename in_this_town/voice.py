"""Narration for all 20 stories, with exact word and camera-cut times.
Usage: voice.py KOKORO_FOLDER OUT_FOLDER [story numbers]
KOKORO_FOLDER holds kokoro-v1.0.onnx and voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx (Apache 2.0)."""
import sys,os,re,json,subprocess,numpy as np,onnx,onnxruntime as ort,soundfile as sf
from kokoro_onnx.tokenizer import Tokenizer
from stories import S
K,OUT=sys.argv[1:3];ONLY=set(map(int,sys.argv[3:]));VOICE=os.environ.get("NARRATOR","am_michael");SR=24000;MIN,MAX,GAP=28.2,31.2,.14
P=K+"/timed.onnx"
if not os.path.exists(P): # also return how long each sound lasts
    m=onnx.load(K+"/kokoro-v1.0.onnx");d=onnx.ValueInfoProto();d.name="/encoder/Clip_output_0";m.graph.output.append(d);onnx.save(m,P)
net=ort.InferenceSession(P,providers=["CPUExecutionProvider"]);style=np.load(K+"/voices-v1.0.bin")[VOICE];tok=Tokenizer()
def parse(line):
    """-> spoken text, [(shown word, spoken words)], index of the first word of every shot"""
    line=re.sub(r"\{([^|}]*)\|([^}]*)\}",lambda m:m[1].replace(" ","_")+"\x01"+m[2].replace(" ","\x02"),line).replace("—"," — ");W=[];cuts=[0]
    for part in re.split(r"(\|)",line):
        if part=="|":cuts.append(len(W));continue
        for w in part.split():
            if w=="—":W and W.__setitem__(-1,(W[-1][0],W[-1][1]+" —"));continue
            if "\x01" in w:
                a,b=w.split("\x01");tail=re.search(r"[.,!?']*$",b)[0];W.append((a.replace("_"," ")+tail,b.replace("\x02"," ")))
            else:W.append((w,w))
    return " ".join(b for _,b in W),W,cuts
def speak(line,speed):
    text,W,cuts=parse(line);ph=tok.phonemize(text.replace("'I'm","I'm").replace(" '"," ").replace("' "," ").strip("'"),"en-us");ids=tok.tokenize(ph)
    a,dur=net.run(None,{"tokens":np.array([[0,*ids,0]],np.int64),"style":style[len(ids)].reshape(1,256).astype(np.float32),"speed":np.array([speed],np.float32)});a=np.asarray(a).reshape(-1);dur=np.asarray(dur).reshape(-1)
    tk=[c for c in ph if c in tok.vocab];assert len(tk)==len(dur)-2,(len(tk),len(dur));e=np.cumsum(dur)*len(a)/dur.sum()/SR
    snd=[(e[i],e[i+1]) for i,c in enumerate(tk) if c not in ' .,!?;:—…"“”()'] # start and end of every real sound
    n=[max(1,len([c for c in tok.phonemize(b.strip("'—. "),"en-us") if c in tok.vocab and c not in ' .,!?;:—…"“”()'])) for _,b in W];c=np.concatenate([[0],np.cumsum(n)])*len(snd)/sum(n)
    st=[snd[min(len(snd)-1,int(round(x)))][0] for x in c[:-1]];en=[snd[max(0,int(round(x))-1)][1] for x in c[1:]]
    loud=np.where(np.abs(a)>.012)[0];lo,hi=max(0,loud[0]-240),min(len(a),loud[-1]+720);a=a[lo:hi];o=lo/SR
    return a,[[w[0],round(float(max(0,s-o)),3),round(float(min(hi/SR,t)-o),3)] for w,s,t in zip(W,st,en)],cuts
def snap(a,W):
    """Move the first word of every sentence onto the moment its sound really starts (after at least 90 ms of quiet)."""
    e=np.sqrt(np.convolve(a**2,np.ones(240)/240,"same"))>.02;q=int(.09*SR);on=[k for k in np.where(e[1:]&~e[:-1])[0]+1 if k>q and not e[k-q:k].any()]
    for i in range(1,len(W)):
        if W[i-1][0].rstrip("'")[-1] in ".!?" and on:
            k=min(on,key=lambda k:abs(k/SR-W[i][1]))/SR
            if abs(k-W[i][1])<.42 and W[i-1][1]+.05<k<W[i][2]+.3:W[i][1]=round(k,3);W[i][2]=max(W[i][2],round(k+.12,3));W[i-1][2]=min(W[i-1][2],W[i][1])
    return W
def build(s,speed):
    A=[];t=.05;words=[];shots=[];A.append(np.zeros(int(.05*SR)))
    for line,sh in s["lines"]:
        a,w,cuts=speak(line,speed);w=snap(a,w);shots+=[round(t+w[c][1]-(.06 if i else .04),3) for i,c in enumerate(cuts)];words+=[[x,round(t+p,3),round(t+q,3)] for x,p,q in w];g=np.zeros(int(GAP*SR));A+=[a,g];t+=(len(a)+len(g))/SR
    tail=.9;A.append(np.zeros(int(tail*SR)));shots[0]=0;return np.concatenate(A),words,shots
os.makedirs(OUT,exist_ok=True)
for s in S:
    if ONLY and s["n"] not in ONLY:continue
    sp=1.0
    for _ in range(4):
        a,w,sh=build(s,sp);T=len(a)/SR
        if MIN<=T<=MAX:break
        sp=float(np.clip(sp*T/(29.8 if T>MAX else 29.0),.85,1.3))
    f=f"{OUT}/story{s['n']:02d}";sf.write(f+".wav",a/np.abs(a).max()*.9,SR);subprocess.run(["ffmpeg","-v","error","-y","-i",f+".wav","-b:a","128k",f+".mp3"],check=True);os.remove(f+".wav")
    json.dump(dict(duration=round(T,3),speed=round(sp,3),shots=sh,words=w),open(f+".json","w"));d=np.diff(sh+[T]);print(s["n"],"len",round(T,1),"speed",round(sp,2),"shots",len(sh),"shortest",round(min(d),2),"longest",round(max(d),2),"hook",round(sh[len(s["lines"][0][1])],1),flush=True)
