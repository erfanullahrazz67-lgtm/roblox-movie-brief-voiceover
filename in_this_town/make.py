"""Render finished shorts. Usage: make.py [preview|final] STORY ... (several stories run one after another)
Frames are kept while rendering, so a stopped render continues where it left off."""
import sys,os,subprocess,time,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import stage,json
mode=sys.argv[1];W,H,FPS,ENG,SPP=(540,960,15,"preview",1) if mode=="preview" else (1080,1920,30,os.environ.get("ENG","eevee"),int(os.environ.get("SPP",8)))
OUT=os.environ.get("OUT",HERE+"/"+("previews" if mode=="preview" else "final"));TMP=os.environ.get("TMP_FRAMES","/tmp/itt_frames");os.makedirs(OUT,exist_ok=True)
def ass(n,f):
    """bold centred captions, 1-3 words at a time, in the lower middle"""
    ts=lambda x:f"{int(x//3600)}:{int(x//60)%60:02d}:{x%60:05.2f}";L=[]
    for b in open(f"{HERE}/voice/story{n:02d}.srt",encoding="utf8").read().strip().split("\n\n"):
        _,tm,tx=b.split("\n",2);a,e=[sum(float(p)*m for p,m in zip(x.replace(",",".").split(":"),(3600,60,1))) for x in tm.split(" --> ")];tx=tx.replace("\n"," ");fs=118 if len(tx)<15 else 100 if len(tx)<19 else min(84,int(1720/len(tx)))
        L.append(f"Dialogue: 0,{ts(a)},{ts(e)},C,,0,0,0,,{{\\an5\\pos(540,1370)\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{tx}")
    open(f,"w",encoding="utf8").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: C,Inter Display Black,110,&H00FFFFFF,&H00FFFFFF,&H00101014,&H80000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,40,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+"\n".join(L)+"\n")
S=stage.Stage();stage.load();stage.setup(S,W,H,ENG,SPP);import bpy
def fresh(left):
    """The software renderer leaks memory mappings every frame and Linux kills the process at 65,530 of them, so start over in a new process well before that"""
    if sum(1 for _ in open("/proc/self/maps"))>40000:os.execv(sys.executable,[sys.executable,os.path.abspath(__file__),mode,*left])
for j,n in enumerate(map(int,sys.argv[2:])):
    q=time.time();sh,T=stage.timing(n);D=f"{TMP}/{mode}{n:02d}";os.makedirs(D,exist_ok=True);N=int(T*FPS)
    for i in range(N):
        f=f"{D}/{i:05d}.png"
        if os.path.exists(f):continue
        stage.frame(S,n,i/FPS);S.sc.render.filepath=D+"/part.png";bpy.ops.render.render(write_still=True);os.replace(D+"/part.png",f)
        if i%5==0 and os.path.exists("/proc/self/maps"):fresh(sys.argv[2+j:])
    subprocess.run([sys.executable,HERE+"/sound.py",str(n),D+"/a.wav"],check=True);ass(n,D+"/c.ass")
    out=f"{OUT}/story{n:02d}.mp4";subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",D+"/%05d.png","-i",D+"/a.wav","-vf",f"ass={D}/c.ass","-c:v","libx264","-crf","22" if mode=="preview" else "17","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart","-t",str(T),out],check=True)
    shutil.rmtree(D);print("done",n,N,"frames",round(time.time()-q),"s",flush=True)
