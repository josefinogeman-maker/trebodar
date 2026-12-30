import json,os,sys,math,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np
import josefin,material,scen as S
from mathutils import Vector
C=json.load(open('/home/claude/design/scen.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/design/hus.glb')
for n,p in C['material'].items(): material.skapa(n,p)
sc=bpy.context.scene; S.cycles(sc,dict(bredd=480,sampel=64,troskel=.01,studsar=10)); arm=S.armaturer(C['armaturer']); josefin.inred()
sc.world=bpy.data.worlds.new('mork'); sc.world.use_nodes=True
for n in sc.world.node_tree.nodes:
    if n.type=='BACKGROUND': n.inputs[0].default_value=(0,0,0,1); n.inputs[1].default_value=0
pos={}
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.name.split('.')[0] in('reso','fi'): pos[o.data.name.split('.')[0]]=o.matrix_world.translation.copy(); o.hide_render=True
bpy.data.materials['kjerne'].node_tree.nodes['Emission'].inputs[1].default_value=0
print('POS',pos)
def kule(n,p,lm,r):
    me=bpy.data.meshes.new(n); import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=r); b.to_mesh(me); b.free()
    A=sum(q.area for q in me.polygons); m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,1,1,1); e.inputs[1].default_value=lm/683/(math.pi*A); u=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],u.inputs[0]); me.materials.append(m); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.location=p; o.hide_render=True; return o
G={'oslo':kule('L oslo',pos['reso'],806,.03),'hylle':kule('L hylle',pos['fi'],300,.018),
   'test':kule('L test',Vector((2.1,13.4,1.75)),1000,.03),        # kontroll: fritt punkt
   'gulv2':kule('L gulv2',Vector((.42,12.02,1.45)),806,.05),      # ny lampe mellom soffa og TV
   'opp':kule('L opp',Vector((1.1,11.35,.62)),1000,.03)}
for a in arm: a.tand_till(0)
# spredt lys: ingen tidlig stopp
sc.cycles.use_adaptive_sampling=False; sc.cycles.use_denoising=False; sc.cycles.samples=1200; sc.cycles.sample_clamp_indirect=0; sc.cycles.sample_clamp_direct=0
sc.view_settings.exposure=0
def mal(navn,z,direkt=False):
    m=dict(omrade=(150,4170,11080,15760),z=z,cell=120,direkt=direkt); f=f'/home/claude/kopi/ut/lux-{navn}-{z}'; S.matyta(sc,m,f); L=np.load(f+'.npy'); print('LUX',navn,z,L.shape,'snitt',round(L.mean(),1),'min',round(L.min(),1),'maks',round(L.max(),1),flush=True)
def grp():
    for a in arm:
        i=getattr(a,'ljus').name
        yield a,i
A={}
for a,i in grp():
    for k in('VR-L09','VR-L10','VR-L11'):
        if i.startswith(k): A[k]=[a]
A['spot']=[a for a in arm if a.tand in('VR-T1','VR-T2')]
print('GR',{k:len(v) for k,v in A.items()})
t=time.time()
for k,v in A.items():
    for a in v: a.tand_till(1.)
    mal(k,750)
    if k=='spot' : mal(k,0+20)
    for a in v: a.tand_till(0)
for k,o in G.items():
    o.hide_render=False
    mal(k,750); 
    if k=='test': mal('testd',750,True)
    o.hide_render=True
print('TID',time.time()-t)
