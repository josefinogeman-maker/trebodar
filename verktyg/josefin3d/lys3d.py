import json,os,sys,time,pickle
B='/home/claude/kopi/blender'; sys.path[:0]=[B,'/home/claude/tur']
import bpy,numpy as np
import josefin;from mathutils import Vector;from mathutils.bvhtree import BVHTree;import material,scen as S,josefin_mobler as M
SPP=int(sys.argv[1]); T0=time.time()
def si(*a): print('TUR',round(time.time()-T0),*a,flush=True)
C=json.load(open('/home/claude/design/scen.json')); A=pickle.load(open('/home/claude/tur/deler.pkl','rb'))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/design/hus.glb')
for n,p in C['material'].items(): material.skapa(n,p)
sc=bpy.context.scene; S.cycles(sc,dict(bredd=480,sampel=64,troskel=.01,studsar=6)); him=S.Himmel(sc); S.portaler(C['portaler']); arm=S.armaturer(C['armaturer']); josefin.inred()
n0=len(bpy.data.objects); __import__("lett").lett(); print('TUR landskap',len(bpy.data.objects)-n0,[ (o.name,o.hide_render) for o in list(bpy.data.objects)[-3:]])
F_={k:v.get('farg') for k,v in C['material'].items() if isinstance(v.get('farg'),str)}
E_={'Eikplank':'#dccdb3','Bjørk l':'#e9dcc2','Eik l':'#caa97c','Ask':'#cfb78f','Ask stående':'#cfb78f','Björk':'#e0cda8','Björkplywood':'#e0cda8','Björk ':'#e0cda8','Furu':'#d9b888','Eva ram':'#6b4a30','Dörrblad':'#cfb78f','Fönsterträ':'#cfb78f','Karm':'#d8c5a2','Bågprofil':'#d8c5a2','Glaslist':'#d8c5a2','Tröskel':'#cfb78f','Gips':'#efede5','Betong':'#b9b6af','Mark':'#8f9a72','Kalkputs':'#e6e1d6','Bänkskiva':'#c9c2b4','Kakel':'#cfc8ba','Klinker':'#cfc8ba','Krom':'#c4c6c8','Rostfritt':'#b9bbbd','Mässing':'#c39a55','Råmässing':'#a8834a','Spegel':'#c9d2d4','Kamin':'#2b2b2c','Hällglas':'#151617','Linnegjord':'#cbb994','Löpare':'#bba98a','Sängkläder':'#e9e5dc','Porslin':'#f3f2ee','Badkar':'#f3f2ee','Vit front':'#eeece5','Vit skiva':'#eeece5','Vitvara':'#e9e9e7','Köksfläkt':'#e9e9e7','Skåpstomme':'#e0cda8','Ljusblå front':'#a9bdc9','Våtrumsfärg':'#eceae3','Armatur':'#efeeea','Apparat':'#f2f1ed','Eldosa':'#f2f1ed','Brandvarnare':'#f2f1ed','Armatur svart':'#1c1c1d','Textilsladd vit':'#eeeeea','Textilsladd svart':'#1c1c1d','Panel järnvitriol':'#8c857a','Panel falu rödfärg':'#7c2f25','Takplåt':'#3b3d40','Tvsort':'#0d0e0f',
 'Naal':'#4a5a3a','Bark':'#8a6248','monstera':'#3f6a3c','blad':'#7c8a5c','ker0':'#8b8f7b','ker1':'#e6ddcc','ker2':'#ab8570','lampesort':'#161616','leseskjerm':'#cdbb9d','skjerm':'#dcc8a6','lin':'#ece5d6','passepartout2':'#f4f1ea','potte':'#c9beac','pute1':'#ab8570','pute2':'#e6dfd0','sand':'#cbb99c','ramme':'#ece8df','resotekst':'#2a211a','sider':'#efe9dc','skinnehvit':'#f2f1e8','stolin':'#d3c7b0','teppe':'#d2c7b2','tvsort':'#0b0c0d','tyrol':'#828793','bjorkfiner':'#e2c59a','kjerne':'#ffd9a8'}
def farge(n):
    if n.startswith('Panel ') and 'röd' not in n and 'järn' not in n: return '#f1f0ea'
    if n in E_: return E_[n]
    if '#' in n: return '#'+n.split('#')[1]
    return F_.get(n,'#bdb9b0')
LYSER={'Opalglas','Armaturlins','Frostat glas','kjerne','bjorkfiner','skjerm'}
UTE={'Terreng','Hav','Krone','Stamme','Oy'}; utenom=lambda a:(not a[1]) and a[2].split('.')[0] in UTE; bake=[a for a in A if not a[6] and a[0] not in LYSER and not utenom(a)]
bort={a[2] for a in bake}
for o in [o for o in bpy.data.objects if o.type=='MESH']:
    if o.name in bort or o.name.split('.')[0] in('gu','golv'): bpy.data.objects.remove(o)
V=np.concatenate([a[3] for a in bake]); off=np.cumsum([0]+[len(a[3]) for a in bake]); T=np.concatenate([a[4]+off[i] for i,a in enumerate(bake)])
mats=sorted({a[0] for a in bake}); mi=np.concatenate([np.full(len(a[4]),mats.index(a[0])) for a in bake]); gl=np.concatenate([np.full(len(a[4]),a[5]) for a in bake])
me=bpy.data.meshes.new('alt'); me.from_pydata(V.tolist(),[],T.tolist())
for n in mats:
    m=bpy.data.materials.new('b_'+n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); d=t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=M.lin(farge(n)); u=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(d.outputs[0],u.inputs[0]); me.materials.append(m)
me.polygons.foreach_set('material_index',mi.astype(np.int32)); me.polygons.foreach_set('use_smooth',gl)
ob=bpy.data.objects.new('alt',me); sc.collection.objects.link(ob); at=me.color_attributes.new('Lys','FLOAT_COLOR','POINT'); me.color_attributes.active_color=at
me.update(); assert len(me.polygons)==len(T); nrm=np.empty(len(V)*3,np.float32); me.vertices.foreach_get('normal',nrm)
for q in bpy.context.selected_objects: q.select_set(False)
bpy.context.view_layer.objects.active=ob; ob.select_set(True)
sc.cycles.samples=SPP; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=10; sc.render.threads_mode='AUTO'
sc.render.bake.target='VERTEX_COLORS'; sc.render.bake.use_pass_direct=True; sc.render.bake.use_pass_indirect=True; sc.render.bake.use_pass_color=False
np.savez('/home/claude/tur/nett.npz',V=V,T=T,mi=mi,n=nrm.reshape(-1,3)); json.dump(dict(mats=mats,farger={n:farge(n) for n in {a[0] for a in A}}),open('/home/claude/tur/mats.json','w')); si('klar',len(V))
niva={'VR-L09':1521/806,'VR-L10':1521/1055,'VR-L11':572/470}
sol=Vector(C['ljus']['dag']['riktning']).normalized(); bt=BVHTree.FromPolygons(V.tolist(),T.tolist(),all_triangles=True); nn=nrm.reshape(-1,3); fc=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); mid=np.zeros_like(V); ant=np.zeros(len(V))
for r_ in range(3): np.add.at(mid,T[:,r_],V[T].mean(1)); np.add.at(ant,T[:,r_],1)
mid/=ant[:,None]; P_=V+(mid-V)*.02+nn*.004; cs=nn@np.array(sol); lit=np.zeros(len(V),bool)
for w in np.where(cs>.02)[0]: lit[w]=bt.ray_cast(Vector(P_[w]),sol)[0] is None
np.save('/home/claude/tur/sol.npy',lit); si('sol',lit.mean())
def steg(navn,lj,tand):
    him.stall_in(C['ljus'][lj],C['hojd'])
    for a in arm:
        k=next((f for q,f in niva.items() if a.ljus.name.startswith(q)),1.); a.tand_till(tand.get(a.tand,0)*k)
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.name.split('.')[0] in('reso','fi','lese'): o.hide_render=(lj=='dag')
    sc.cycles.sample_clamp_indirect=6. if lj=='dag' else .25; sc.cycles.use_light_tree=True
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS')
    L=np.empty(len(V)*4,np.float32); at.data.foreach_get('color',L); L=L.reshape(-1,4)[:,:3]; np.save(f'/home/claude/tur/lys_{navn}.npy',L); si(navn,'median',np.median(L,0),'maks',L.max(),'null',(L.sum(1)<=0).mean())
steg('dag','dag',{})
steg('kveld','skymning',{'VR-T3':1.,'AL-T3':1.,'KO-T3':1.,'SV-T1':1.,'GR-T1':1.,'KL-T1':1.,'GA-T1':.4,'KT-T1':.4,'SL-T1':.4,'BA-T1':.5,'BA-T2':1.,'HA-T1':.5,'KO-T1':.4})
