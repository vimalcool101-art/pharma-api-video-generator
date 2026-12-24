import bpy, math, os
from mathutils import Vector
# Clean scene
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    pass
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.film_transparent=False
scene.world.color=(0.055,0.065,0.075)
scene.view_settings.view_transform='AgX'
def mat(name,color,metal=0,rough=.35):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    return m
steel=mat('Brushed SS316L stainless steel',(0.56,.62,.66),.92,.28)
polished=mat('Polished stainless highlights',(.82,.87,.9),.96,.18)
dark=mat('Machinery graphite',(.045,.07,.095),.72,.28)
blue=mat('Utility pipe blue',(.035,.22,.48),.55,.27)
teal=mat('Utility pipe teal',(.025,.42,.38),.5,.25)
amber=mat('Safety brass',(.8,.39,.08),.65,.24)
glass=mat('Sight glass',(.025,.16,.2),.25,.12)
floor=mat('Cleanroom epoxy floor',(.12,.14,.15),.18,.38)
def assign(obj,material): obj.data.materials.append(material); return obj
def cyl(name,loc,r,depth,material,vertices=96,bevel=.035):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=r, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; assign(o,material)
    if bevel:
        mod=o.modifiers.new('Machined edge bevel','BEVEL'); mod.width=bevel; mod.segments=3
        o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return o
def uv(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; assign(o,material)
    bpy.ops.object.shade_smooth(); return o
def torus(name,loc,major,minor,material,rot=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,major_segments=96,minor_segments=16,location=loc,rotation=rot or (0,0,0))
    o=bpy.context.object; o.name=name; assign(o,material); bpy.ops.object.shade_smooth(); return o
def rod(name,a,b,r,material):
    mid=(Vector(a)+Vector(b))/2; vec=Vector(b)-Vector(a)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=vec.length,location=mid)
    o=bpy.context.object; o.name=name; o.rotation_mode='QUATERNION'; o.rotation_quaternion=vec.to_track_quat('Z','Y'); assign(o,material)
    bevel=o.modifiers.new('Edge finish','BEVEL'); bevel.width=.012; bevel.segments=2
    o.modifiers.new('Normals','WEIGHTED_NORMAL'); return o
def pipe(name,points,r,material):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4
    s=c.splines.new('POLY'); s.points.add(len(points)-1)
    for p,co in zip(s.points,points): p.co=(*co,1)
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); assign(o,material); return o
# Main vessel body, dished heads and outer thermal jacket
cyl('Main SS316L vessel shell',(0,0,3.55),1.55,3.65,steel,128,.07)
uv('Upper dished head',(0,0,5.38),(1.54,1.54,.55),steel)
uv('Lower dished head',(0,0,1.72),(1.54,1.54,.5),steel)
# jacket represented by outer shell bands and top/bottom rings
# Segmented thermal jacket panels preserve visibility of the vessel shell
for ang in (0,math.pi/2,math.pi,3*math.pi/2):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.56*math.cos(ang),1.56*math.sin(ang),3.48))
    panel=bpy.context.object; panel.name='Segmented thermal jacket panel'
    panel.dimensions=(.10,1.42,2.28) if ang in (0,math.pi) else (1.42,.10,2.28)
    panel.rotation_euler[2]=ang
    assign(panel,polished)
    bevel=panel.modifiers.new('Jacket panel edge radius','BEVEL'); bevel.width=.035; bevel.segments=3
    panel.modifiers.new('Jacket panel normals','WEIGHTED_NORMAL')
# inner visual vessel rim rings
for z in (2.28,4.68): torus('Jacket perimeter weld seam',(0,0,z),1.57,.025,polished)
for z in (1.78,5.34): torus('Head rolled rim',(0,0,z),1.50,.045,polished)
# top flange, gearbox, motor and shaft
cyl('Top mounting flange',(0,0,5.82),.72,.18,polished,96,.035)
cyl('Gearbox housing',(0,0,6.12),.48,.48,dark,64,.06)
cyl('Drive motor',(0,0,6.72),.38,.78,dark,64,.06)
torus('Motor cooling rim',(0,0,6.42),.37,.035,polished)
cyl('Motor top cap',(0,0,7.13),.4,.12,steel,64,.025)
rod('Agitator shaft',(0,0,5.75),(0,0,2.15),.075,polished)
# two impeller levels, four blades each
for z in (2.65,3.75):
    cyl('Impeller hub',(0,0,z),.18,.28,amber,48,.02)
    for ang in (0,math.pi/2,math.pi,3*math.pi/2):
        # radial flat blade
        o=cyl('Agitator blade',(0,0,z),.075,.78,polished,32,.018)
        o.rotation_euler[2]=ang; o.location=(.42*math.cos(ang),.42*math.sin(ang),z)
# four internal baffles
for ang in (0,math.pi/2,math.pi,3*math.pi/2):
    x=1.28*math.cos(ang); y=1.28*math.sin(ang)
    o=cyl('Internal anti-swirl baffle',(x,y,3.55),.055,2.5,steel,32,.012)
# nozzles, manway, vents and instrument stubs
cyl('Manway neck',(0,-.25,5.78),.43,.32,steel,64,.025)
torus('Manway bolted rim',(0,-.25,5.96),.42,.055,polished)
cyl('Manway cover',(0,-.25,6.02),.38,.12,dark,64,.02)
for x,y,z,r,h in [(-.85,0,5.8,.16,.38),(.85,0,5.8,.14,.34),(0,.9,5.82,.12,.4),(-1.45,0,4.8,.12,.34),(1.45,0,4.25,.12,.34)]:
    cyl('Process nozzle',(x,y,z),r,h,polished,48,.02)
# sight glass and level gauge on front
cyl('Sight glass body',(0,-1.58,3.55),.14,.1,glass,48,.01)
for z in (2.7,4.35):
    cyl('Level gauge port',(0,-1.59,z),.105,.11,amber,40,.01)
rod('Level gauge tube',(0,-1.66,2.72),(0,-1.66,4.32),.035,glass)
# utility jacket inlet/outlet piping, valves, flanges
pipe('Blue utility inlet',[(-2.2,-.3,2.45),(-1.85,-.3,2.45),(-1.65,-.3,2.65),(-1.65,-.3,3.0)],.085,blue)
pipe('Teal utility return',[(1.65,.25,4.0),(1.85,.25,4.35),(2.25,.25,4.35),(2.55,.25,4.35)],.085,teal)
for loc in [(-1.65,-.3,2.55),(1.85,.25,4.35)]:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.18,location=loc)
    assign(bpy.context.object,amber); bpy.context.object.name='Utility isolation valve'
# support legs and base frame
for x in (-1.05,1.05):
  for y in (-.95,.95):
    rod('Support leg',(x,y,1.45),(x,y,.25),.095,dark)
    cyl('Foot plate',(x,y,.16),.18,.09,steel,48,.02)
cyl('Bottom drain valve',(0,-.35,1.22),.13,.45,amber,48,.02)
pipe('Drain outlet',[(0,-.35,1.0),(0,-.35,.55),(0,-.75,.55)],.07,steel)
# instrumentation: pressure gauge and temperature probe
rod('Temperature thermowell',(-1.55,-.2,4.5),(-1.05,-.2,4.5),.045,amber)
cyl('Pressure gauge stem',(1.48,-.2,5.3),.06,.42,steel,32,.015)
cyl('Pressure gauge dial',(1.48,-.2,5.55),.22,.09,polished,48,.02)
uv('Gauge glass',(1.48,-.255,5.55),(.18,.035,.18),glass)
# floor and discreet plant backdrop
cyl('Equipment plinth',(0,0,.03),3.3,.12,dark,96,.04)
# ground plane
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.08)); assign(bpy.context.object,floor)
# camera and lighting
def point(obj,target): obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,color,size,target):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.name=name; o.data.energy=power; o.data.color=color; o.data.shape='DISK'; o.data.size=size; point(o,target)
area('Large cool softbox', (1,-7,10),2600,(.82,.9,1),7,(0,0,3.5))
area('Cool rim light', (5,3,7),2800,(.72,.82,1),5,(0,0,3.5))
area('Top strip light',(-4,1,8),1500,(1,.72,.46),4,(0,0,4))
# camera shots
shots=[
 ('01_hero',(8,-12,7.2),(0,0,3.5),52),
 ('02_drive',(4,-8,8.5),(0,0,5.7),55),
 ('03_jacket',(8,-9,4.5),(0,0,3.5),58),
 ('04_instrumentation',(6,-8,5.5),(0,0,4.6),62),
 ('05_utilities',(7,-8,3.0),(0,0,2.9),58),
 ('06_overhead',(5,-7,12),(0,0,3.5),54),
 ('07_front',(0,-13,4.8),(0,0,3.5),58),
 ('08_rear',(0,12,4.8),(0,0,3.5),58),
 ('09_left',(-12,-3,4.8),(0,0,3.5),58),
 ('10_right',(12,-3,4.8),(0,0,3.5),58),
 ('11_motor_macro',(2,-5,7.8),(0,0,6.55),72),
 ('12_manway_macro',(2,-5,6.6),(0,-.25,5.9),78),
 ('13_gauge_macro',(3,-5,5.9),(1.48,-.2,5.55),85),
 ('14_drain_macro',(2,-5,2.0),(0,-.35,1.0),78),
 ('15_inlet_macro',(-4,-5,3.0),(-1.65,-.3,2.6),78),
 ('16_return_macro',(4,-4,5.2),(1.85,.25,4.35),78),
 ('17_impeller',(4,-6,3.6),(0,0,3.2),70),
 ('18_top_detail',(1,-4,9),(0,0,5.8),65)
]
camdata=bpy.data.cameras.new('Cinematic camera'); cam=bpy.data.objects.new('Cinematic camera',camdata); bpy.context.collection.objects.link(cam); scene.camera=cam
camdata.lens=52
for name,loc,target,lens in shots:
    cam.location=loc; camdata.lens=lens; point(cam,target)
    scene.render.filepath=os.path.abspath(os.path.join('output','3d_'+name+'.png'))
    bpy.ops.render.render(write_still=True)
print('Rendered eighteen industrial reactor views')
