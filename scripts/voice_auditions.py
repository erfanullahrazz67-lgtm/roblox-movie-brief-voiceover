import json,subprocess,os
O=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"audio","voices","auditions")
C={
"milo":("[nervous] Dad... [softly] I made that dish. [hurt] That was my recipe...",{"A_liam":"TX3LPaxmHKxFdv7VOQHJ","B_will":"bIHbv24MWmeRgasZH58o","C_charlie":"IKne3meq5aSn9XLyUdCD"}),
"jace":("[warmly] Of course, little bro. I promise. [laughs] [mocking] And you believed me? That's so cute.",{"A_chris":"iP95p4xoKVk53GoZ742B","B_harry":"SOYHLrjzK2X1ezoPC6cr","C_eric":"cjVigY5qzO86Huf0OWal"}),
"dad":("[low, cold] You? You wash the dishes, Milo. [shouting] Get back in the kitchen!",{"A_adam":"pNInz6obpgDQGcFmaJgB","B_brian":"nPczCjzI2devNBz1zQrb"}),
"ray":("[gruff] Hey! Who's under my truck? [softer] ...Kid. Can you cook?",{"A_bill":"pqHfZKP75CvOlQylNhV4","B_callum":"N2lVS1w4EtoT3dr4eOWO"}),
"critic":("[amazed, dramatic] This is the best food in the whole city!",{"A_lily":"pFZP5JQG7iQjIQuC4Bku","B_alice":"Xb7hH8MSUJpSbSDYk0k2"})}
for ch,(t,vs) in C.items():
  ok=[]
  for n,i in vs.items():
    f=f"{O}/{ch}_{n}.mp3"
    r=subprocess.run(["curl","-s","-m","90","-o",f,"-w","%{http_code}","-X","POST",f"https://api.elevenlabs.io/v1/text-to-speech/{i}","-H","content-type: application/json","-d",json.dumps({"text":t,"model_id":"eleven_v3"})],capture_output=True,text=True).stdout
    if r!="200": print(ch,n,r,open(f,errors="replace").read()[:250]); os.remove(f); continue
    d=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
    v=[l.split("max_volume:")[1] for l in subprocess.run(["ffmpeg","-i",f,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr.splitlines() if "max_volume" in l]
    print(ch,n,d,v); ok.append(f)
  if ok:
    a=[]; [a.extend(["-i",f]) for f in ok]
    fc="".join(f"[{k}:a]loudnorm=I=-16,aresample=44100,apad=pad_dur=1.5[a{k}];" for k in range(len(ok)))+"".join(f"[a{k}]" for k in range(len(ok)))+f"concat=n={len(ok)}:v=0:a=1"
    print(ch,"reel",subprocess.run(["ffmpeg","-y","-v","error",*a,"-filter_complex",fc,"-b:a","192k",f"{O}/REEL_{ch}.mp3"],capture_output=True,text=True).stderr)
