import sys
W,H=map(int,sys.argv[1:3]);f=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
L=[(3.10,3.75,"Dad..."),(4.95,6.35,"I made that dish."),(6.85,7.75,"You?"),(8.12,10.55,"You wash the dishes, Milo.")]
print(f"""[Script Info]
PlayResX: {W}
PlayResY: {H}
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: S,Inter Black,{int(H/11.5)},&H00FFFFFF,&H00000000,&H80000000,-1,1,{H/130:.1f},{H/700:.1f},2,40,40,{H//22}
[Events]
Format: Start,End,Style,Text""")
for a,b,x in L:print(f"Dialogue: {f(a)},{f(b)},S,{x}")
