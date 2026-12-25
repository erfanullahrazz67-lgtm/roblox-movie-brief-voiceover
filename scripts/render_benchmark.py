import bpy,time,sys,random,math
out=sys.argv[1]
print("Blender",bpy.app.version_string)
s=bpy.context.scene
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-1))
for i in range(40):
    bpy.ops.mesh.primitive_monkey_add(location=(random.uniform(-6,6),random.uniform(-3,8),random.uniform(0,3)))
    o=bpy.context.object; m=o.modifiers.new("s","SUBSURF"); m.render_levels=2
    mt=bpy.data.materials.new("m"); mt.use_nodes=True
    b=mt.node_tree.nodes.get("Principled BSDF")
    if b: b.inputs["Base Color"].default_value=(random.random(),random.random(),random.random(),1)
    o.data.materials.append(mt)
for loc,e in(((4,-6,7),800),((-6,-4,4),300),((0,9,6),600)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=e; l.data.size=3
    l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(0,-13,3),rotation=(math.radians(82),0,0)); s.camera=bpy.context.object
s.camera.data.dof.use_dof=True; s.camera.data.dof.focus_distance=12; s.camera.data.dof.aperture_fstop=1.8
s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=1920,1080,100
s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_adaptive_sampling=True
for n in (32,64):
    s.cycles.samples=n; s.cycles.use_denoising=True
    s.render.filepath=f"{out}/cy{n}.png"; t=time.time(); bpy.ops.render.render(write_still=True); print("CYCLES",n,"spp sec",round(time.time()-t,1),flush=True)
