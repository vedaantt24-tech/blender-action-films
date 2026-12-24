"""Shared render setup."""
from cast import *
import os,sys,json
for o in list(D.objects): D.objects.remove(o)
S=bpy.context.scene
# ---------- render ----------
S.render.engine='BLENDER_EEVEE'; S.render.resolution_x=720; S.render.resolution_y=1280; S.render.fps=30
S.eevee.taa_render_samples=16; S.render.resolution_percentage=150; S.eevee.use_raytracing=False; S.eevee.use_fast_gi=False; S.eevee.shadow_ray_count=1; S.eevee.light_threshold=.02
S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
g=D.node_groups.new('C','CompositorNodeTree'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
rl=g.nodes.new('CompositorNodeRLayers'); gl=g.nodes.new('CompositorNodeGlare'); go=g.nodes.new('NodeGroupOutput')
gl.inputs['Type'].default_value='Bloom'; gl.inputs['Threshold'].default_value=.95; gl.inputs['Strength'].default_value=.55; gl.inputs['Size'].default_value=.55; gl.inputs['Maximum'].default_value=12; gl.inputs['Clamp'].default_value=True
g.links.new(rl.outputs['Image'],gl.inputs['Image']); g.links.new(gl.outputs['Image'],go.inputs[0]); S.compositing_node_group=g; S.render.use_compositing=True
try: S.render.compositor_device='GPU'
except Exception: pass
def brickmat(name,c1,c2,mortar,bw,rh,ms,emis=None,off=.5,rough=.6,bias=0):
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    t=nt.nodes.new('ShaderNodeTexBrick'); u=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(u.outputs['UV'],t.inputs['Vector'])
    for k,v in dict(Color1=(*c1,1),Color2=(*c2,1),Mortar=(*mortar,1),Scale=1).items(): t.inputs[k].default_value=v
    t.inputs['Brick Width'].default_value=bw; t.inputs['Row Height'].default_value=rh; t.inputs['Mortar Size'].default_value=ms; t.inputs['Bias'].default_value=bias; t.offset=off
    nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if emis: 
        nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emis
    return m
