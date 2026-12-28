"""Aceitunas con física real (Blender, gratis, en el servidor): saltan de la caja de munición, chocan, caen y ruedan por la mesa.
  blender -b -P aceitunas.py -- <cam.json> <salida> <escala %> <muestras> [fotograma,fotograma…]
Sale con fondo transparente, con la cámara de la foto, sus sombras y desenfoque de movimiento."""
import bpy,json,sys,math,random
from mathutils import Matrix,Vector
a=sys.argv[sys.argv.index("--")+1:];C=json.load(open(a[0]));sal,esc,mu=a[1],int(a[2]),int(a[3]);solo=[int(x) for x in a[4].split(",")] if len(a)>4 else None
random.seed(7);W,D,H=C["W"],C["D"],C["H"];FR=60
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.frame_start,S.frame_end=1,FR;S.render.fps=30
S.gravity=(0,0,-46)   # 10 cm por unidad, algo más lento que lo real para que se lea
# cámara: la de la foto
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam"));S.collection.objects.link(cam);S.camera=cam
R=Matrix(C["R"]);t=Vector(C["t"]);M=(Matrix(((1,0,0),(0,-1,0),(0,0,-1)))@R).to_4x4();M.translation=Matrix(((1,0,0),(0,-1,0),(0,0,-1)))@t;cam.matrix_world=M.inverted()
cam.data.sensor_fit="VERTICAL";cam.data.sensor_height=24;cam.data.lens=C["f"]/1376*24
S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=1080,1935,esc
bpy.ops.rigidbody.world_add();RW=S.rigidbody_world;RW.substeps_per_frame=24;RW.solver_iterations=30;RW.point_cache.frame_end=FR
def cuerpo(o,tipo,forma,**k):
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.rigidbody.object_add(type=tipo);b=o.rigid_body;b.collision_shape=forma;b.use_margin=True;b.collision_margin=.004
    for q,v in k.items():setattr(b,q,v)
    o.select_set(False)
def caja(n,x0,x1,y0,y1,z0,z1,ve=True):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.name=n;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    cuerpo(o,"PASSIVE","BOX",friction=.7,restitution=.25);o.is_shadow_catcher=ve;o.hide_render=not ve;return o
caja("mesa",-14,14,-9,9,-.4,0);g=.07
caja("frente",0,W,0,g,0,H);caja("fondo",0,W,D-g,D,0,H);caja("izq",0,g,0,D,0,H);caja("der",W-g,W,0,D,0,H)
tapa=caja("tapa",0,W,0,.06,0,D*1.02);tapa.location=(W/2,D+.12,H+D*.5);tapa.rotation_euler=(-.2,0,0)
# el montón de la foto: relieve bajo del que salen
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=(W/2,D/2,H-.12));m=bpy.context.object;m.scale=(W*.47,D*.46,.36);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);cuerpo(m,"PASSIVE","CONVEX_HULL",friction=.6,restitution=.3);m.is_shadow_catcher=True
# material: piel de aceituna, brillo húmedo, tono distinto en cada una
mt=bpy.data.materials.new("piel");mt.use_nodes=True;N,L=mt.node_tree.nodes,mt.node_tree.links;P=N["Principled BSDF"];oi=N.new("ShaderNodeObjectInfo");cr=N.new("ShaderNodeValToRGB");no=N.new("ShaderNodeTexNoise");mx=N.new("ShaderNodeMix");mx.data_type="RGBA";mx.blend_type="MULTIPLY";mx.inputs[0].default_value=.45
E=cr.color_ramp.elements;E[0].color=(.22,.165,.006,1);E[1].color=(.47,.33,.012,1);L.new(oi.outputs["Random"],cr.inputs[0]);no.inputs["Scale"].default_value=9;no.inputs["Detail"].default_value=5;L.new(cr.outputs[0],mx.inputs[6]);L.new(no.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],P.inputs["Base Color"])
P.inputs["Roughness"].default_value=.24;P.inputs["Specular IOR Level"].default_value=.32
bu=N.new("ShaderNodeBump");bu.inputs["Strength"].default_value=.05;L.new(no.outputs[0],bu.inputs["Height"]);L.new(bu.outputs[0],P.inputs["Normal"])
osc=bpy.data.materials.new("hueso");osc.use_nodes=True;osc.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.05,.04,.008,1)
def malla(r):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=28,radius=1);o=bpy.context.object;o.data.materials.append(mt);o.data.materials.append(osc)
    for v in o.data.vertices:
        x,y,z=v.co;q=math.hypot(x,y);k=1+.05*z
        hu=.16*math.exp(-(q/.13)**2) if z>0 else 0   # el hoyito del rabo
        v.co=(x*r*.82*k,y*r*.80*k,(z*1.16-hu)*r)
    for f in o.data.polygons:
        f.use_smooth=True
        if f.center.z>0 and math.hypot(f.center.x,f.center.y)<.1*r:f.material_index=1
    return o
for i in range(26):
    r=random.uniform(.105,.135);o=malla(r);o.name=f"ac{i}";x=random.uniform(.25,W-.25);y=random.uniform(.25,D-.3);f0=3+int(i*.75)+random.randint(0,2)
    vx=(x-W/2)*2.0+random.uniform(-1.6,1.6);vy=random.uniform(-4.2,.4);vz=random.uniform(7.5,13.5);n=3;dt=1/30;z0=H-.15
    cuerpo(o,"ACTIVE","CONVEX_HULL",mass=.05,friction=.5,restitution=.42,linear_damping=.02,angular_damping=.25)
    ro=[random.uniform(-3,3) for _ in range(3)];w=[random.uniform(-9,9) for _ in range(3)]
    o.location=(x,y,z0);o.rotation_euler=ro;o.keyframe_insert("location",frame=1);o.keyframe_insert("rotation_euler",frame=1);o.keyframe_insert("location",frame=f0);o.keyframe_insert("rotation_euler",frame=f0)
    o.location=(x+vx*n*dt,y+vy*n*dt,z0+vz*n*dt);o.rotation_euler=[p+q*n*dt for p,q in zip(ro,w)];o.keyframe_insert("location",frame=f0+n);o.keyframe_insert("rotation_euler",frame=f0+n)
    for c in o.animation_data.action.fcurves:
        for k in c.keyframe_points:k.interpolation="LINEAR"
    b=o.rigid_body;b.kinematic=True;b.keyframe_insert("kinematic",frame=1);b.keyframe_insert("kinematic",frame=f0+n-1);b.kinematic=False;b.keyframe_insert("kinematic",frame=f0+n)
# luz de la foto: sol bajo y cálido por la izquierda, sala oscura
s=bpy.data.objects.new("sol",bpy.data.lights.new("sol","SUN"));S.collection.objects.link(s);s.data.energy=5.2;s.data.color=(1,.80,.52);s.data.angle=math.radians(4);s.rotation_euler=Vector((.80,.42,-.52)).to_track_quat("-Z","Y").to_euler()
v=bpy.data.objects.new("ventana",bpy.data.lights.new("ventana","AREA"));S.collection.objects.link(v);v.location=(-3.5,-4,4.5);v.rotation_euler=(Vector((1.1,.5,.6))-v.location).to_track_quat("-Z","Y").to_euler();v.data.energy=120;v.data.size=1.6;v.data.color=(1,.88,.7)
wo=bpy.data.worlds.new("w");S.world=wo;wo.use_nodes=True;wo.node_tree.nodes["Background"].inputs[0].default_value=(.055,.045,.036,1)
S.render.engine="CYCLES";S.cycles.device="CPU";S.cycles.samples=mu;S.cycles.use_denoising=True;S.cycles.denoising_quality='FAST';S.cycles.denoising_prefilter='NONE';S.cycles.max_bounces=2;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.06;S.cycles.adaptive_min_samples=4;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.render.film_transparent=True;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.5;S.view_settings.view_transform="Standard"
S.render.image_settings.file_format="PNG";S.render.image_settings.color_mode="RGBA";S.render.use_persistent_data=True
bpy.ops.ptcache.bake_all(bake=True)
for f in (solo or range(1,FR+1)):
    S.frame_set(f);S.render.filepath=f"{sal}/a{f:03d}.png";bpy.ops.render.render(write_still=True)
