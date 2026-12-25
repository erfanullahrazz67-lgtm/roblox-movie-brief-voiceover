"""Test pictures of the town. Usage: town_still.py OUT.png time W H samples engine camx,y,z tgtx,y,z lens"""
import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
import town
out,tm,W,H,spp,eng,cam,tgt,lens=sys.argv[1:10];q=time.time();T=town.Town(tm);sc=bpy.context.scene;R=sc.render;c=bpy.data.cameras.new("c");o=bpy.data.objects.new("c",c);sc.collection.objects.link(o);sc.camera=o;c.lens=float(lens);c.clip_end=900;o.location=eval(cam);o.rotation_euler=(Vector(eval(tgt))-o.location).to_track_quat('-Z','Y').to_euler()
R.resolution_x,R.resolution_y=int(W),int(H);R.image_settings.file_format='PNG';print("build",round(time.time()-q,1),"faces",sum(len(x.data.polygons) for x in T.col.objects if x.type=="MESH"),flush=True)
if eng=="cycles":R.engine='CYCLES';k=sc.cycles;k.samples=int(spp);k.use_denoising=True;k.denoising_prefilter='FAST';k.max_bounces=3;k.diffuse_bounces=1;k.glossy_bounces=1;k.caustics_reflective=k.caustics_refractive=False;R.use_persistent_data=True
else:R.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=int(spp)
for i in range(2):q=time.time();o.location.y+=.01;R.filepath=out;bpy.ops.render.render(write_still=True);print(eng,"frame",round(time.time()-q,1),"s",flush=True)
