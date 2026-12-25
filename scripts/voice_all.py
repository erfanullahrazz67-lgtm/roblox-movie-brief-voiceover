"""Records 3 takes of every Episode 1 line. Acting directions go in [tags], which are never spoken."""
import json,subprocess,base64,os,time
from concurrent.futures import ThreadPoolExecutor as T
O="/home/user/roblox-movie-brief-voiceover/audio/voices/ep1/"
V=dict(milo="TX3LPaxmHKxFdv7VOQHJ",dad="nPczCjzI2devNBz1zQrb",jace="iP95p4xoKVk53GoZ742B",critic="pFZP5JQG7iQjIQuC4Bku",ray="pqHfZKP75CvOlQylNhV4")
L=[(1,"milo","[proud, quietly] One more drop of sauce... [satisfied] perfect."),(2,"jace","[rushed] Is it done? The food critic is here!"),(3,"milo","[hopeful] Tell them I made it this time. You promised."),(4,"jace","[sweetly] Of course, little bro. I promise."),
(5,"jace","[loud, like a showman] Ladies and gentlemen... MY new creation!"),(6,"critic","[amazed] This is the best food in the whole city!"),(7,"dad","[bursting with pride, shouting] THAT'S my son!"),(8,"milo","[crushed, quietly] That was my recipe..."),
(11,"dad","[shouting angrily] Get back in the kitchen!"),(15,"milo","[hurt] You promised me, Jace."),(16,"jace","[laughs] And you believed me? [mocking] That's so cute."),(17,"milo","[firm, standing up for himself] Every recipe is in here. In my handwriting. I'm showing Dad tomorrow."),
(18,"jace","[ice cold, quietly] ...Tomorrow, huh."),(20,"milo","[sleepy, mumbling] What's that smell?"),(21,"milo","[screaming, panicked] FIRE! DAD! JACE! WAKE UP!"),(24,"dad","[furious, shouting] WHAT DID YOU DO?!"),(25,"milo","[out of breath] I put it out! I heard it and I..."),
(26,"jace","[fake sad] Dad... he said he'd make you sorry. I heard him."),(27,"milo","[shocked] What? I never said that!"),(29,"dad","[bitter] Twenty years I built this place. You burned it in one night."),(30,"milo","[begging, voice breaking] Dad, please. Just look at the notebook."),
(31,"dad","[flat, cold] What notebook?"),(32,"milo","[panicking] No... no, no, no."),(33,"dad","[quiet, final] I only have one son."),(37,"ray","[gruff] Hey! Who's under my truck?"),(38,"milo","[scared, shivering] Sorry, sir. I'll go. I just needed somewhere dry."),
(39,"ray","[softer, warm] ...Kid. Can you cook?"),(40,"milo","[small smile, relieved] Yeah. I can cook."),(41,"jace","[whispers, afraid] Oh no. What did he write?")]
def run(j):
    s,w,x,t=j;f=f"{O}shot{s:02d}_{w}_take{t}"
    if os.path.exists(f+".mp3"):return "have",f[-22:]
    for k in range(3):
        d=json.loads(subprocess.run(["curl","-s","-m","90","-X","POST",f"https://api.elevenlabs.io/v1/text-to-speech/{V[w]}/with-timestamps","-H","content-type: application/json","-d",json.dumps({"text":x,"model_id":"eleven_v3","seed":100+t})],capture_output=True,text=True).stdout or "{}")
        if "audio_base64" in d:open(f+".mp3","wb").write(base64.b64decode(d["audio_base64"]));json.dump(d["alignment"],open(f+".json","w"));return "ok",f[-22:],d["alignment"]["character_end_times_seconds"][-1]
        if "quota" in str(d):return "QUOTA",str(d)[:300]
        time.sleep(3)
    return "FAIL",f[-22:],str(d)[:300]
with T(2) as p:
    for r in p.map(run,[(s,w,x,t) for t in(1,2,3) for s,w,x in L]):
        print(*r,flush=True)
        if r[0]=="QUOTA":p.shutdown(wait=False,cancel_futures=True);break
