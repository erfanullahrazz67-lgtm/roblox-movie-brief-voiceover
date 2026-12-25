"""Title cards: gold 3D letters over drifting embers. title.py OUT W H SPP frames... (TITLE=main|tbc)"""
from film import *
from cast import mat
import random
KIND=os.environ.get("TITLE","main");c=cast.Char("T",1);S=Stage((.004,.003,.004),1,.2,((1,.72,.42),(.45,.6,1),(1,.35,.12)),(4,5,3));GO=mat("F0AE33",.38,metal=.55,emit=.22);WH=mat("F6EFE2",.35,coat=.6);T=[]
def text(b,z,size,m):
    cu=bpy.data.curves.new("t",'FONT');cu.body=b;cu.font=bpy.data.fonts.load(os.environ.get("FONT","/usr/share/fonts/opentype/inter/Inter-Black.otf"),check_existing=True);cu.size=size;cu.space_character=1.07;cu.extrude=.10;cu.bevel_depth=.022;cu.bevel_resolution=3;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(m);o=bpy.data.objects.new("t",cu);o.rotation_euler=(math.pi/2,0,0);o.location=(0,0,z);bpy.context.scene.collection.objects.link(o);T.append(o)
if KIND=="main":text("THEY KICKED HIM OUT,",.62,1.05,WH);text("THEN THEY NEEDED HIM",-.72,1.05,GO)
else:text("TO BE CONTINUED...",0,1.15,GO)
R=random.Random(3);E=[]
for i in range(90):
    o=c.ball((0,0,0),R.uniform(.012,.04),mat("FF7A22",.5,emit=7),"set",n=8);E.append((o,R.uniform(-9,9),R.uniform(-3,2.5),R.uniform(0,9),R.uniform(.25,.8),R.uniform(0,6)))
F_=[mat("120C0B",.35,"noise",3,.2)];c.obj([(-30,-10,-2.2),(30,-10,-2.2),(30,14,-2.2),(-30,14,-2.2)],[(0,1,2,3)],F_[0],"set")
def pose(t):
    for i,o in enumerate(T):q=ss((t-.12-.45*i)/.55);o.scale=(1.35-.35*q,)*3 if q<1 else (1,1,1);o.location.y=-3.0*(1-q);o.hide_render=t<.12+.45*i
    for o,x,y,p,v,s in E:z=(p+v*t)%9-2.6;o.location=(x+.35*math.sin(t*.9+s),y,z)
    S.shot(t,(0,-15.5+.35*t,.35),(0,0,-.05),40,[((-6,-9,5),1500+500*math.sin(t*2.1)*.3),((8,-9,3),900),((0,6,3.5),700+260*math.sin(t*7)+140*math.sin(t*13))],(0,0,0),2.2,(0,0,0))
if __name__=="__main__":main(pose)
