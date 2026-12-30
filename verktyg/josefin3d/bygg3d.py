"""Bygger 3D-turen: Josefins rom med ferdig utregnet lys (dag, kveld) per hjørne, i ett lett nett for telefon.
python bygg3d.py <stikkprøver> [maks]"""
import json,os,sys,math,time
B='/home/claude/kopi/blender'; sys.path[:0]=[B,'/home/claude/tur']
import bpy,numpy as np
import josefin,material,scen as S,josefin_mobler as M
from mathutils import Vector
from mathutils.bvhtree import BVHTree
SPP=int(sys.argv[1]); T0=time.time()
def si(*a): print('TUR',round(time.time()-T0),*a,flush=True)
C=json.load(open('/home/claude/design/scen.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/design/hus.glb')
for n,p in C['material'].items(): material.skapa(n,p)
sc=bpy.context.scene; S.cycles(sc,dict(bredd=480,sampel=64,troskel=.01,studsar=6)); him=S.Himmel(sc); S.portaler(C['portaler']); arm=S.armaturer(C['armaturer']); josefin.inred(); __import__("lett").lett()
bpy.context.view_layer.update()
UT_=('Innerdörrar',)                                             # dørblad: borte, så man kan gå mellom rommene
obs=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Portal') and not o.hide_render]
def nett(o):
    me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); n=len(me.loop_triangles)
    if not n: return None
    v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); W=np.array(o.matrix_world); v=v.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    t=np.empty(n*3,np.int64); me.loop_triangles.foreach_get('vertices',t); mi=np.empty(n,np.int32); me.loop_triangles.foreach_get('material_index',mi)
    sm=np.empty(n,bool); me.loop_triangles.foreach_get('use_smooth',sm)
    return v,t.reshape(-1,3),mi,sm
SKJULT={'Elrör','Läkt','C24','OSB','S355','Tätningslist','Fogmassa','Distansregel','GL30c','GL30h','Förankringsbeslag','Betongbult','Hårdboard','Plywood','Cellplast','Cellplast S200','Cellplast S300','Isolering','Fyllning','Utegips','Bräda','Lättbetong','Kalciumsilikat'}
for i_,(x0,x1,y0,y1) in enumerate(josefin.GOLV):
    me=bpy.data.meshes.new('golv'); me.from_pydata([(x0,y0,.0008),(x1,y0,.0008),(x1,y1,.0008),(x0,y1,.0008)],[],[(0,1,2,3)]); me.materials.append(bpy.data.materials['Eikplank']); o=bpy.data.objects.new('golv',me); sc.collection.objects.link(o); obs.append(o)
bpy.context.view_layer.update(); N=[]
for o in obs:
    sv=o.get('sokvag','')
    if o.name.startswith('KA_lukket') and not o.name.startswith('KA_lukketr'): continue
    if any(k in sv for k in UT_) and any(s.material and s.material.name=='Ask' for s in o.material_slots) : continue
    if o.name.split('.')[0]=='gu': continue                       # gulvbordene erstattes av flater med bilde
    if o.material_slots and all(q.material and q.material.name in SKJULT for q in o.material_slots): continue
    r=nett(o)
    if r is None: continue
    N.append((o,)+r)
si('objekter',len(N),'trekanter',sum(len(q[2]) for q in N))
mname=lambda o,i:(o.material_slots[min(i,len(o.material_slots)-1)].material.name if o.material_slots and o.material_slots[min(i,len(o.material_slots)-1)].material else 'Vit')
# ---- hva synes innenfra (stråler gjennom glass)
V=np.concatenate([q[1] for q in N]); off=np.cumsum([0]+[len(q[1]) for q in N]); F=np.concatenate([q[2]+off[i] for i,q in enumerate(N)]); FO=np.concatenate([np.full(len(q[2]),i) for i,q in enumerate(N)])
glas=np.array([any(k in mname(q[0],0).lower() for k in('glas',)) for q in N])
trad=BVHTree.FromPolygons(V.tolist(),F.tolist(),all_triangles=True); si('søketre')
rs=np.random.default_rng(3); sett=np.zeros(len(N),bool); PKT=[]
for x in np.arange(.4,13.6,.75):
    for y in np.arange(.4,15.6,.75):
        h=trad.ray_cast(Vector((x,y,1.0)),Vector((0,0,-1)),1.6)
        t=trad.ray_cast(Vector((x,y,1.0)),Vector((0,0,1)),6)
        if h[0] is not None and h[0].z>-.05 and t[0] is not None and t[0].z>2: PKT+=[(x,y,1.6),(x,y,.5)]
si('punkter',len(PKT))
D=rs.normal(size=(700,3)); D/=np.linalg.norm(D,axis=1)[:,None]
for p in PKT:
    for d in D:
        o=Vector(p); d=Vector(d)
        for _k in range(16):
            q,_n,i,_d=trad.ray_cast(o,d)
            if q is None: break
            j=FO[i]; sett[j]=True
            if not glas[j]: break
            o=q+d*.002
si('synlige',sett.sum())
# ---- del opp etter lys: fine ruter i vardagsrummet og ved solkanter
sol=Vector(C['ljus']['dag']['riktning']).normalized()
ug=BVHTree.FromPolygons(V.tolist(),F[~glas[FO]].tolist(),all_triangles=True)
def rom(P): return (P[:,0]>.0)&(P[:,0]<4.45)&(P[:,1]>10.9)&(P[:,1]<15.95)&(P[:,2]>-.1)
def inne(P): return (P[:,0]>-.2)&(P[:,0]<14.1)&(P[:,1]>-.2)&(P[:,1]<15.95)&(P[:,2]>-.3)&(P[:,2]<4.5)
def del_(v,t,merk):                                            # merk(ei,ej,lengde)->bool per kant, samme svar for samme kant
    a,b,c=t.T; K=[(a,b),(b,c),(c,a)]; E=np.stack([np.sort(np.stack(k,1),1) for k in K],1).reshape(-1,2)
    u,inv=np.unique(E,axis=0,return_inverse=True); inv=inv.reshape(-1); m=merk(v[u[:,0]],v[u[:,1]],u); 
    if not m.any(): return v,t,False
    ny=np.full(len(u),-1); ny[m]=len(v)+np.arange(m.sum()); v2=np.concatenate([v,(v[u[m,0]]+v[u[m,1]])/2]); q=ny[inv].reshape(-1,3); ut=[]
    s=(q>=0).sum(1); ut.append(t[s==0]); k=s==3
    if k.any(): A,Bb,Cc=t[k].T; x,y,z=q[k].T; ut+=[np.stack(r,1) for r in((A,x,z),(x,Bb,y),(z,y,Cc),(x,y,z))]
    for r in range(3):                                         # roter slik at kant r er delt
        tr=np.roll(t,-r,1); qr=np.roll(q,-r,1); k=(s==1)&(qr[:,0]>=0)
        if k.any(): A,Bb,Cc=tr[k].T; x=qr[k,0]; ut+=[np.stack((A,x,Cc),1),np.stack((x,Bb,Cc),1)]
        k=(s==2)&(qr[:,2]<0)
        if k.any(): A,Bb,Cc=tr[k].T; x=qr[k,0]; y=qr[k,1]; ut+=[np.stack((x,Bb,y),1),np.stack((A,x,y),1),np.stack((A,y,Cc),1)]
    return v2,np.concatenate(ut),True
ALLE=[]
def biter(n,a):
    l=np.arange(n)
    while True:
        m=l[a].min(1); g=l.copy(); np.minimum.at(g,a.reshape(-1),np.repeat(m,3)); g=g[g]
        if (g==l).all(): break
        l=g
    u,l=np.unique(l,return_inverse=True); return len(u),l.reshape(-1)
def vend(v,t):
    """Alle flater utover: lukkede deler etter volumet, åpne flater mot den siden med mest luft."""
    key=np.round(v,5); _,w=np.unique(key,axis=0,return_inverse=True); w=w.reshape(-1); a=w[t]; n=w.max()+1
    k,l=biter(n,a); lt=l[a[:,0]]; t=t.copy(); snu=0
    for c in range(k):
        m=lt==c
        if not m.any(): continue
        p=v[t[m]]; o=p.reshape(-1,3).mean(0); q=p-o; vol=np.einsum('ij,ij->i',q[:,0],np.cross(q[:,1],q[:,2])).sum()/6; e=np.sort(np.ptp(p.reshape(-1,3),axis=0)); ar=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)
        if abs(vol)>1e-3*ar.sum()*max(e[0],1e-4) and e[0]>1e-4: f=vol<0
        else:
            i=ar.argmax(); fn=np.cross(q[i,1]-q[i,0],q[i,2]-q[i,0]); fn/=max(np.linalg.norm(fn),1e-12); c0=p[i].mean(0); L=[]
            for sg in(1,-1):
                h=trad.ray_cast(Vector(c0+sg*fn*.0004),Vector(sg*fn)); L.append(99. if h[0] is None else h[3])
            f=L[0]<L[1]
        if f: t[m]=t[m][:,::-1]; snu+=1
    return t,snu
SNU=0
for i,(o,v,t,mi,sm) in enumerate(N):
    if not sett[i]: continue
    if not o.get('sokvag','') and o.name.split('.')[0] not in('Terreng','Hav','Krone','Stamme','Oy'): t,_s=vend(v,t); SNU+=_s
    for q in np.unique(mi):
        tt=t[mi==q]; ss=sm[mi==q]; mn=mname(o,q)
        for glatt in (False,True):
            k=tt[ss==glatt]
            if not len(k): continue
            # flate deler: del hjørner per normal; glatte: del ikke
            tri=v[k]; n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); L=np.linalg.norm(n,axis=1); k=k[L>1e-12]; n=(n/np.maximum(L,1e-12)[:,None])[L>1e-12]
            if not len(k): continue
            if glatt: u,inv=np.unique(k.reshape(-1),return_inverse=True); vv=v[u]; k=inv.reshape(-1,3)
            else:
                key=np.concatenate([np.round(v[k].reshape(-1,3),5),np.round(np.repeat(n,3,0),2)],1); u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); vv=v[k].reshape(-1,3)[ix]; k=inv.reshape(-1,3)
            if not glatt and not glas[i]:                          # flater som ligger tett mot noe annet synes ikke
                tr=vv[k]; fn=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0]); fn/=np.maximum(np.linalg.norm(fn,axis=1),1e-12)[:,None]; beh=np.zeros(len(k),bool)
                for w in ((1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)):
                    P_=(tr*np.array(w)[None,:,None]).sum(1)+fn*.0006
                    for q_ in np.where(~beh)[0]: beh[q_]=trad.ray_cast(Vector(P_[q_]),Vector(fn[q_]),.025)[0] is None
                if not beh.all():
                    k=k[beh]
                    if not len(k): continue
                    u,inv=np.unique(k.reshape(-1),return_inverse=True); vv=vv[u]; k=inv.reshape(-1,3)
            smal=np.sort(np.ptp(vv,axis=0))[1]<.12                      # tynne deler trenger ikke fine ruter
            if not glas[i]:
                def m1(a,b,_):
                    l=np.linalg.norm(a-b,axis=1); c=(a+b)/2; g=np.where(rom(c),.22,np.where(inne(c),.45,4. if o.get('sokvag','') else 1e9))*(2.5 if smal else 1); return l>g
                for _k in range(12):
                    vv,k,e=del_(vv,k,m1)
                    if not e: break
                if (not glatt) and (not smal) and rom(vv).any() and mn!='Glas':
                    nn=np.zeros_like(vv); tr=vv[k]; fn=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0]); fn/=np.maximum(np.linalg.norm(fn,axis=1),1e-12)[:,None]
                    for r in range(3): nn[k[:,r]]=fn
                    lys=np.full(len(vv),-1)
                    def lysv(P,Nn): return 1 if (Nn@np.array(sol))>0.02 and ug.ray_cast(Vector(P+Nn*.004),sol)[0] is None else 0
                    for runde in range(3):
                        if len(lys)<len(vv):                       # nye punkter arver normalen
                            tr=vv[k]; fn=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0]); fn/=np.maximum(np.linalg.norm(fn,axis=1),1e-12)[:,None]; nn=np.zeros_like(vv)
                            for r in range(3): nn[k[:,r]]=fn
                            lys=np.concatenate([lys,np.full(len(vv)-len(lys),-1)])
                        R=rom(vv)
                        for w in np.where((lys<0)&R)[0]: lys[w]=lysv(vv[w],nn[w])
                        def m2(a,b,u): return (lys[u[:,0]]!=lys[u[:,1]])&(np.linalg.norm(a-b,axis=1)>.05)&rom((a+b)/2)
                        vv,k,e=del_(vv,k,m2)
                        if not e: break
            ALLE.append((mn,o.get('sokvag',''),o.name,vv,k,glatt,glas[i]))
si('vendt',SNU); si('deler',len(ALLE),'hjørner',sum(len(a[3]) for a in ALLE),'trekanter',sum(len(a[4]) for a in ALLE))
import pickle; pickle.dump(ALLE,open('/home/claude/tur/deler.pkl','wb'))
