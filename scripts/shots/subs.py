"""subs.py W H "start|end|text" ...  -> subtitle file"""
import sys
W,H=map(int,sys.argv[1:3]);f=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
print(f"[Script Info]\nPlayResX: {W}\nPlayResY: {H}\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: S,Inter Black,{int(H/11.5)},&H00FFFFFF,&H00000000,&H80000000,-1,1,{H/130:.1f},{H/700:.1f},2,{W//12},{W//12},{H//22}\n[Events]\nFormat: Start,End,Style,Text")
for x in sys.argv[3:]:a,b,s=x.split("|");print(f"Dialogue: {f(float(a))},{f(float(b))},S,{s}")
