import bpy,sys,math
from mathutils import Vector
b,out,ang,loc,tgt,lens,W,H,spp=sys.argv[1:10]
bpy.ops.wm.open_mainfile(filepath=b);s=bpy.context.scene
bpy.data.objects["Milo"].rotation_euler[2]=math.radians(float(ang))
c=s.camera;c.location=eval(loc);c.data.lens=float(lens);c.rotation_euler=(Vector(eval(tgt))-c.location).to_track_quat('-Z','Y').to_euler()
s.render.resolution_x,s.render.resolution_y=int(W),int(H);s.cycles.samples=int(spp);s.render.filepath=out;bpy.ops.render.render(write_still=True)
