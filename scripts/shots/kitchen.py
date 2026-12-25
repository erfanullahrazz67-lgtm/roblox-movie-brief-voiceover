"""The Golden Pan kitchen, behind the swinging doors (runs from y=12.2 to y=24)."""
import math
from mathutils import Vector
import dining
from cast import mat,srgb
def tiles(name,a,b,g,w,h,off=0,rough=.25):
    m,t,p,N,L=dining.nodes(name);co=N("ShaderNodeTexCoord");br=N("ShaderNodeTexBrick");br.inputs["Scale"].default_value=1;br.inputs["Brick Width"].default_value=w;br.inputs["Row Height"].default_value=h;br.offset=off;br.inputs["Mortar Size"].default_value=.018
    for k,c in(("Color1",a),("Color2",b),("Mortar",g)):br.inputs[k].default_value=srgb(c)
    L(co.outputs["UV"],br.inputs["Vector"]);L(br.outputs["Color"],p.inputs["Base Color"]);p.inputs["Roughness"].default_value=rough
    bp=N("ShaderNodeBump");bp.invert=True;bp.inputs["Strength"].default_value=.5;bp.inputs["Distance"].default_value=.02;L(br.outputs["Fac"],bp.inputs["Height"]);L(bp.outputs[0],p.inputs["Normal"]);return m
class Kitchen:
    def __init__(k,D):
        k.D=D;b=D.box;S=mat("A9AEB4",.32,"noise",6,.03,.06,metal=.9);DK=mat("2A2C30",.45,metal=.6);k.S,k.DK=S,DK;W=tiles("tile","E9E4DA","DDD6C8","A79F92",.9,.45,.5);Fl=tiles("floor","3B3A3C","D8D2C6","6E675E",1.1,1.1,0,.35)
        X,Y0,Y1,H=9.5,12.25,24,9
        D.c.obj([(-X,Y0,0),(X,Y0,0),(X,Y1,0),(-X,Y1,0)],[(0,1,2,3)],Fl,"set",uv=[(0,0),(2*X,0),(2*X,Y1-Y0),(0,Y1-Y0)],smooth=False)
        for a,c in(((-X,Y1),(X,Y1)),((-X,Y0),(-X,Y1)),((X,Y1),(X,Y0)),((-X,Y0),(-2.1,Y0)),((2.1,Y0),(X,Y0))):D.wall(a,c,H,W)
        D.c.obj([(-2.1,Y0,6.85),(2.1,Y0,6.85),(2.1,Y0,H),(-2.1,Y0,H)],[(0,1,2,3)],W,"set",uv=[(0,6.85),(4.2,6.85),(4.2,H),(0,H)],smooth=False);b((0,18.1,H+.1),(2*X,12,.2),mat("CFC8BB",.9),0)
        def counter(x,y,w,d,top=2.55):
            b((x,y,top-.07),(w,d,.14),S,.035);b((x,y,top/2+.05),(w-.12,d-.14,top-.4),DK,.02)
            n=max(1,int(w/1.7))
            for i in range(n):
                cx=x-w/2+(i+.5)*w/n
                for q in(-1,1):b((cx,y+q*(d/2-.05),top/2+.05),(w/n-.12,.06,top-.62),S,.03);b((cx,y+q*(d/2+.02),top-.55),(w/n*.55,.06,.07),S,.02)
        k.counter=counter;counter(0,17.2,7.2,2.0);counter(-2.5,22.9,8.6,2.0);counter(5.2,22.9,6.2,2.0)
        # stove with flames, pans and a hood
        F=mat("4FA3FF",.5,emit=9)
        for i,x in enumerate((-4.6,-2.6,-.6)):
            D.lathe((x,22.8,2.56),[(.42,0),(.46,.05),(.42,.09),(.36,.05)],DK);
            for j in range(12):a=j*math.pi/6;D.c.ball((x+.27*math.cos(a),22.8+.27*math.sin(a),2.64),.035,F,"set",(1,1,1.8),6)
            h=(.75,.34,.62)[i];r=(.52,.6,.5)[i];D.lathe((x,22.8,2.68),[(0,0),(r-.06,0),(r,.05),(r,h),(r+.03,h+.02),(r-.03,h),(r-.04,.08),(0,.08)],[S,DK,mat("B5622E",.3,metal=.9)][i]);D.c.tube([(x,22.8-r,2.68+h*.8),(x+.05,22.8-r-.45,2.74+h*.8),(x+.05,22.8-r-.95,2.76+h*.8)],.055,DK,"set")
            D.lathe((x,22.8,2.68+h*.72),[(0,0),(r-.05,0)],mat(["B8391F","C98A3A","7A4A22"][i],.3,"noise",9,.3,.4))
        V=[(-6.2,24,5.8),(1,24,5.8),(1,21.4,5.8),(-6.2,21.4,5.8),(-4.4,24,7.6),(-.8,24,7.6),(-.8,22.9,7.6),(-4.4,22.9,7.6)];D.c.obj(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],S,"set",smooth=False);b((-2.6,22.7,5.7),(7.3,2.7,.22),S,.03);b((-2.6,23.4,8.3),(2.2,1.2,1.6),S,.03)
        # hanging rail with pans, shelves with jars and plates, fridge, sink
        D.c.tube([(-3.2,17.2,6.9),(3.2,17.2,6.9)],.05,S,"set")
        for q in(-3,3):D.c.tube([(q,17.2,6.9),(q,17.2,9)],.03,S,"set")
        for i in range(7):
            x=-2.7+.9*i;r=.24+.05*(i%3);D.c.tube([(x,17.2,6.9),(x,17.2,6.2)],.03,DK,"set");m=[mat("B5622E",.28,metal=.95),S,DK][i%3];o=D.lathe((0,0,0),[(0,.10),(r-.02,.10),(r,0),(r+.02,0),(r,.13),(0,.13)],m,24);o.rotation_euler=(math.pi/2,0,.3);o.location=(x,17.2,6.2-r)
        for z in(4.6,6.0):
            b((5.2,23.6,z),(6,.75,.1),D.WL,.02)
            for i in range(9):
                x=2.6+.65*i
                if (i+int(z))%3==0:
                    for j in range(5):D.lathe((x,23.55,z+.06+.05*j),[(0,.0),(.18,0),(.29,.045),(.27,.045),(0,.02)],D.PL,20)
                else:D.lathe((x,23.55,z+.05),[(.17,0),(.19,.04),(.19,.38),(.14,.46),(.16,.47),(.16,.56),(0,.57)],mat(["B8391F","D9A441","5C7F3A","7A4A2A"][i%4],.3,coat=.6),16)
        b((-8.2,22.4,3.4),(2.4,2.6,6.8),S,.10);b((-8.2,21.06,4.6),(2.2,.1,4),S,.06);b((-8.2,21.06,1.35),(2.2,.1,2.2),S,.06);D.c.tube([(-7.35,20.95,3.2),(-7.35,20.85,3.4),(-7.35,20.85,5.2),(-7.35,20.95,5.4)],.05,DK,"set")
        b((6.4,22.7,2.62),(2.0,1.2,.05),DK,.02);D.c.tube([(6.4,23.5,2.5),(6.4,23.5,3.7),(6.4,23.2,4.0),(6.4,22.9,3.8),(6.4,22.88,3.5)],.06,S,"set")
        D.pendant(-2,17.2,7.4,60) if False else None
        # chopping board, vegetables, bottles on the island
        b((-2.4,17.0,2.62),(1.3,.85,.12),D.WL,.03)
        for i in range(3):D.c.ball((-2.7+.32*i,17.05+.08*(i%2),2.82),.15,mat("C22B1E",.25,coat=.5),"set",(1,1,.9),16);D.c.ball((-2.7+.32*i,17.05+.08*(i%2),2.95),.05,mat("3F7A2E",.6),"set",(1.4,1.4,.5),8)
        for i,(x,m) in enumerate(((2.4,"5E7A2A"),(2.75,"7A2A1A"),(3.05,"C9963A"))):D.lathe((x,17.5,2.55),[(.12,0),(.13,.03),(.13,.5),(.05,.68),(.05,.9),(.065,.9),(.065,.97),(0,.97)],mat(m,.15,coat=.8),18)
        k.lights()
    def lights(k):
        import bpy;k.L=[]
        for x,y,e in((-3,15.5,330),(3,15.5,330),(0,20.4,420)):
            l=bpy.data.lights.new("kl",'AREA');l.energy=e;l.color=(1,.90,.76);l.shape='RECTANGLE';l.size,l.size_y=3.2,.5;o=bpy.data.objects.new("kl",l);o.location=(x,y,8.8);k.D.c.col.objects.link(o);k.L.append((l,e));k.D.box((x,y,8.95),(3.4,.6,.1),mat("FFF3DC",.5,emit=4),.02)
    def power(k,v,col=(1,.90,.76)):
        """dim or switch off the kitchen ceiling lights"""
        for l,e in k.L:l.energy=e*v;l.color=col
        mat("FFF3DC",.5,emit=4).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=4*v
