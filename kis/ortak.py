# Blender kar sahnesi: ortak malzeme, ışık ve çıktı
import bpy,numpy as np,math
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mesh(ad,V,F):
    m=bpy.data.meshes.new(ad);m.vertices.add(len(V));m.vertices.foreach_set('co',V.astype(np.float32).ravel());m.loops.add(len(F)*3);m.loops.foreach_set('vertex_index',F.astype(np.int32).ravel());m.polygons.add(len(F));m.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32));m.polygons.foreach_set('loop_total',np.full(len(F),3,np.int32));m.update(calc_edges=True);m.validate();m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
    o=bpy.data.objects.new(ad,m);bpy.context.collection.objects.link(o);return o
def kar_malzeme(olcek=1.,tane=.35):
    m=bpy.data.materials.new('kar');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(.90,.945,1,1);b.inputs['Roughness'].default_value=.55;b.inputs['Subsurface Weight'].default_value=.85;b.inputs['Subsurface Radius'].default_value=(.25,.55,1.0);b.inputs['Subsurface Scale'].default_value=.10*olcek;b.inputs['Specular IOR Level'].default_value=.35;b.inputs['Sheen Weight'].default_value=.25
    t=n.nodes.new('ShaderNodeTexCoord');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=16/olcek;z.inputs['Detail'].default_value=5;z.inputs['Roughness'].default_value=.62
    u=n.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=tane;u.inputs['Distance'].default_value=.05*olcek
    n.links.new(t.outputs['Object'],z.inputs['Vector']);n.links.new(z.outputs['Fac'],u.inputs['Height']);n.links.new(u.outputs['Normal'],b.inputs['Normal']);return m
def isik(gunes=4.2,gok=(.36,.55,1.0),gokg=.75,yon=(-38,0,-32)):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*gok,1);b.inputs[1].default_value=gokg
    l=bpy.data.lights.new('g','SUN');l.energy=gunes;l.angle=math.radians(6);l.color=(1,.93,.82);o=bpy.data.objects.new('g',l);bpy.context.collection.objects.link(o);o.rotation_euler=[math.radians(a) for a in yon];return o
def kamera(gen,w,h,konum,donus):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=gen;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=konum;o.rotation_euler=[math.radians(a) for a in donus];s=bpy.context.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;return o
def ciz(yol,ornek=48,is_=2):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=ornek;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=is_;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=yol;bpy.ops.render.render(write_still=True)
