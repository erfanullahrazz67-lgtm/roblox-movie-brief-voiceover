"""Contact sheets. Usage: check.py OUT.png story[:shot] ... (middle and late moment of every shot)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage,bpy,subprocess,time,shutil,tempfile
out=sys.argv[1];W,H=int(os.environ.get("W",216)),int(os.environ.get("H",384));F=[float(x) for x in os.environ.get("AT","0.35,0.88").split(",")];S=stage.Stage();stage.load();stage.setup(S,W,H,os.environ.get("ENG","preview"),8);D=tempfile.mkdtemp();n=0;q=time.time()
for a in sys.argv[2:]:
    st,_,only=a.partition(":");st=int(st);sh,dur=stage.timing(st);E=sh+[dur]
    for k in range(len(sh)):
        if only and str(k) not in only.split(","):continue
        for f in F:
            t=(E[k+1]-E[k])*f
            try:S.draw(st,k,t,E[k+1]-E[k])
            except Exception as e:
                import traceback;print("FAIL",st,k,repr(e),traceback.format_exc().splitlines()[-3:]);continue
            S.sc.render.filepath=f"{D}/{n:04d}.png";bpy.ops.render.render(write_still=True);n+=1
c=int(os.environ.get("COLS",8));subprocess.run(["ffmpeg","-v","error","-y","-i",D+"/%04d.png","-vf",f"tile={c}x{-(-n//c)}","-frames:v","1",out]);shutil.rmtree(D);print("frames",n,"sec",round(time.time()-q))
