"""Writes SCRIPTS.md (all 20 scripts and shot lists with real times) and caption files (2-3 words at a time)."""
import json,re,os
from stories import S
H=os.path.dirname(os.path.abspath(__file__));M=["# In This Town: 20 scripts and shot lists","","Times are in seconds and come from the recorded narration in `voice/`. Captions are 2-3 words at a time in `voice/*.srt`.",""]
def chunks(W):
    out=[];c=[]
    for w in W:
        c.append(w)
        if len(c)==3 or w[0].rstrip("'\"")[-1] in ".!?,—" or sum(len(x[0]) for x in c)>13:out.append(c);c=[]
    if c:out.append(c)
    i=1
    while i<len(out): # no lonely single words when the neighbor has room
        if len(out[i])==1 and len(out[i-1])<=2 and out[i-1][-1][0].rstrip("'")[-1] not in ".!?" and sum(len(x[0]) for x in out[i-1]+out[i])<=17:out[i-1]+=out.pop(i)
        else:i+=1
    return out
ts=lambda t:f"{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{int(t*1000)%1000:03d}"
for s in S:
    j=json.load(open(f"{H}/voice/story{s['n']:02d}.json"));W=j["words"];C=chunks(W);T=j["duration"];sh=j["shots"]+[T]
    with open(f"{H}/voice/story{s['n']:02d}.srt","w") as f:
        for i,c in enumerate(C):e=C[i+1][0][1] if i+1<len(C) else c[-1][2]+.4;f.write(f"{i+1}\n{ts(c[0][1])} --> {ts(min(e,c[-1][2]+.35))}\n{' '.join(x[0] for x in c).upper()}\n\n")
    full=" ".join(re.sub(r"\{([^|]*)\|[^}]*\}",r"\1",l).replace("|","").replace("  "," ") for l,_ in s["lines"]);n=len(full.replace("—"," ").split())
    M+=[f"## {s['n']}. {s['title']}","",f"{T:.1f} seconds, {n} words. On screen: {', '.join(s['cast'])}.","",f"> {full}","","| Time | Camera | What we see | Narrator |","| --- | --- | --- | --- |"];k=0
    for line,shots in s["lines"]:
        t=re.sub(r"\{([^|]*)\|[^}]*\}",r"\1",line).split("|")
        for (cam,see),v in zip(shots,t):M.append(f"| {sh[k]:.1f}-{sh[k+1]:.1f} | {cam} | {see} | {v.strip()} |");k+=1
    M.append("")
open(H+"/SCRIPTS.md","w").write("\n".join(M))
