import numpy as np,json,pickle,sys
sys.path.insert(0,'/home/claude/kopi/blender')
from josefin_kart import kart
from PIL import Image,ImageFilter
rs=np.random.default_rng(5); S='/home/claude/tur/side/'
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def stoy(h,w,sy,sx):
    a=rs.random((max(2,int(h/sy)+2),max(2,int(w/sx)+2))); im=np.asarray(Image.fromarray((a*255).astype('u1')).resize((w,h),3))/255.; return im-im.mean()
def lagre(a,n,q=86): Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(S+n,quality=q)
# panel: 8 planker, 0.7656 x 2.4 m
W,H=1024,2048; a=np.full((H,W,3),.93); pw=W/8
for i in range(8):
    x0,x1=int(i*pw),int((i+1)*pw); a[:,x0:x1]*=1+rs.uniform(-.022,.016); a[:,x0:x1]+=(stoy(H,x1-x0,300,6)*.05)[...,None]
    for _ in range(rs.integers(1,4)):
        cy,cx,r=rs.integers(60,H-60),rs.integers(x0+22,x1-22),rs.uniform(6,12); y,x=np.ogrid[:H,:W]; d=np.hypot((y-cy)/1.5,x-cx)/r; a-=(np.exp(-d**2)*.10)[...,None]*np.array([.7,.9,1.2])
    a[:,x0:x0+4]*=.60; a[:,x0+4:x0+6]*=.88
lagre(a,'panel.jpg')
# eikgulv: 6 bord, 1.11 x 2.2 m
W,H=1024,2048; a=np.ones((H,W,3))*np.array([.905,.855,.77]); pw=W/6
for i in range(6):
    x0,x1=int(i*pw),int((i+1)*pw); j=rs.integers(0,H); f=rs.uniform(.94,1.04,2); m=np.arange(H)<j
    a[:,x0:x1]*=np.where(m,f[0],f[1])[:,None,None]; a[:,x0:x1]+=(stoy(H,x1-x0,260,5)*.13+stoy(H,x1-x0,500,30)*.10)[...,None]*np.array([.8,1,1.2]); a[:,x0:x0+2]*=.72; a[j:j+3,x0:x1]*=.72
lagre(a,'eik.jpg')
a=np.full((1024,512),.86)+stoy(1024,512,240,5)*.20+stoy(1024,512,500,40)*.16; lagre(np.repeat(a[...,None],3,2),'tre.jpg')
y,x=np.mgrid[:512,:512]; a=.86+.05*np.sin(x*np.pi/4)*np.sin(y*np.pi/4)+stoy(512,512,3,3)*.22+stoy(512,512,60,60)*.10; lagre(np.repeat(a[...,None],3,2),'vev.jpg')
k=kart(); P=np.array([hx(c) for c in['#2f4f9b','#4f7fc0','#7fb0dc','#3c8a4a','#9cc04b','#e9c23c','#8a5233','#fafafa']]); im=np.kron(P[k],np.ones((8,8,1))); y,x=np.mgrid[:8,:8]; st=np.ones((8,8)); st[(y==7)|(x==7)]=.80; d=np.hypot(y-3.2,x-3.2); st[d<2.6]=1.06; st[(d>=2.6)&(d<3.4)&(y+x>6)]=.86; im*=np.tile(st,k.shape)[...,None]; Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(S+'kart.png')
gj={n:lin(np.asarray(Image.open(S+n).convert('RGB'))/255.).reshape(-1,3).mean(0).tolist() for n in('panel.jpg','eik.jpg','tre.jpg','vev.jpg')}
A=pickle.load(open('deler.pkl','rb')); J=json.load(open('mats.json')); Z=np.load('nett.npz'); V=Z['V'].astype('f4'); T=Z['T']; mi=Z['mi']; N=Z['n']; mats=J['mats']
Ld,Lk=np.load('lys_dag.npy').astype('f8'),np.load('lys_kveld.npy').astype('f8')
LY={'Opalglas','Armaturlins','Frostat glas','kjerne','bjorkfiner','skjerm'}; UTE={'Terreng','Hav','Krone','Stamme','Oy'}; utenom=lambda a:(not a[1]) and a[2].split('.')[0] in UTE; bake=[a for a in A if not a[6] and a[0] not in LY and not utenom(a)]; SOL=np.load('sol.npy')
RUNDER,BRED=9,.75
def glatt(L,dag):                                                   # fyll skjulte hjørner fra naboene og jevn ut støy
    E=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); lum=L.sum(1)
    key=np.round(V*500).astype(np.int64); _,w=np.unique(np.concatenate([key,np.round(N*2).astype(np.int64)],1),axis=0,return_inverse=True); w=w.reshape(-1); n=w.max()+1
    def felles(X): s=np.zeros((n,3)); c=np.zeros(n); np.add.at(s,w,X); np.add.at(c,w,1); return (s/c[:,None])[w]
    L=felles(L)
    for _ in range(6):
        g=L.sum(1)>1e-7; s=np.zeros_like(L); c=np.zeros(len(L)); m=g[E[:,1]]; np.add.at(s,E[m,0],L[E[m,1]]); np.add.at(c,E[m,0],1); h=(~g)&(c>0); L[h]=s[h]/c[h,None]
    kl=np.zeros(n); np.add.at(kl,w,SOL*1.); kl=(kl[w]>0) if dag else np.zeros(len(L),bool); E2=np.stack([w[E[:,0]],w[E[:,1]]],1); le=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1); nd=(N[E[:,0]]*N[E[:,1]]).sum(1)>.8
    for _ in range(RUNDER):
        L=felles(L); lg=np.log(L.sum(1)+1e-6); wt=np.exp(-((lg[E[:,0]]-lg[E[:,1]])/BRED)**2)*(kl[E[:,0]]==kl[E[:,1]])*nd; s=L*1.; c=np.ones(len(L)); np.add.at(s,E[:,0],L[E[:,1]]*wt[:,None]); np.add.at(c,E[:,0],wt); L=s/c[:,None]
    # mørke kanter der hjørnet ligger inne i noe annet
    s=np.zeros(len(L)); c=np.zeros(len(L)); q=np.log(L.sum(1)+1e-6); np.add.at(s,E[:,0],q[E[:,1]]); np.add.at(c,E[:,0],1); mn=s/np.maximum(c,1); h=q<mn-1.; f=np.exp(np.clip(mn-q-.6,0,6)); L[h]*=f[h,None]
    return L
GL=np.concatenate([np.full(len(a[3]),a[5]) for a in bake]); SOL=SOL&~GL
def lanl(L):                                                    # deler som bare er målt på baksiden låner lys fra nærmeste synlige flate
    ok=L.sum(1)>1e-6; o=0; tre=[]
    for a in bake:
        n=len(a[3]); s_=slice(o,o+n)
        if not a[1] and (~ok[s_]).mean()>.5: tre.append((o,n))
        o+=n
    laan=np.zeros(len(L),bool)
    for o,n in tre: laan[o:o+n]=True
    inn=(V[:,0]>.13)&(V[:,0]<4.2)&(V[:,1]>11.07)&(V[:,1]<15.77)&(V[:,2]>-.01); K=np.where(ok&~laan&inn)[0]; P=V[K]
    for o,n in tre:
        c=V[o:o+n]; steg=max(1,n//60); q=c[::steg]; d=np.array([np.median(L[K[np.argpartition(((P-x)**2).sum(1),24)[:24]]],0) for x in q]); L[o:o+n]=np.repeat(d,steg,0)[:n]
    print('lånt',len(tre)); return L
Ld,Lk=lanl(Ld),lanl(Lk); Ld,Lk=glatt(Ld,True),glatt(Lk,False)
ute=~((V[:,0]>-.02)&(V[:,0]<13.9)&(V[:,1]>-.02)&(V[:,1]<15.9)&(V[:,2]>-.4)); ute|=(V[:,0]>4.55)&(V[:,1]>11.02)&(V[:,0]<9.35)|(V[:,1]>12.6)&(V[:,0]>4.55)
stue=(~ute)&(V[:,0]<4.2)&(V[:,1]>11.1)&(V[:,2]>.8)
for navn,L,ch in(('dag',Ld,.88),('kveld',Lk,.74)):
    m=np.median(L[stue],0); g=m.mean(); L/=g; L*= (g/m)**ch; print(navn,'nivå',g,'ute median',np.median(L[ute],0),'inne 5/50/95',np.percentile(L[~ute].mean(1),[5,50,95]))
f=.45+.55*np.clip(N[ute]@np.array([-.4024,.6239,.6699]),0,1); Ld[ute]=f[:,None]*np.array([.80,.79,.77]); Lk[ute]=(.06+.05*np.clip(N[ute][:,2],0,1))[:,None]*np.array([.62,.8,1.2])
l=Lk[~ute].mean(1,keepdims=True); blaa=np.clip((Lk[~ute][:,2:]/np.maximum(Lk[~ute][:,:1],1e-6)-1.)/.5,0,1); Lk[~ute]=Lk[~ute]*(1-.72*blaa)+l*np.array([1.02,1.,.97])*.72*blaa
# ---- bilde og retning per del
G=['ren','panel','eik','tre','vev']; TRE={'Ask','Ask stående','Björk','Björkplywood','Bjørk l','Eik l','Furu','Eva ram','Dörrblad','Fönsterträ','Karm','Bågprofil','Glaslist','Tröskel','Skåpstomme','Bark'}; VEV={'tyrol','stolin','sand','pute1','pute2','lin','teppe','Löpare','Sängkläder','Linnegjord'}
uv=np.zeros((len(V),2),'f4'); gr=np.zeros(len(V),'u1'); alb=np.zeros((len(V),3)); o=0
for a in bake:
    n=len(a[3]); s=slice(o,o+n); v,nn=V[s],np.abs(N[s]); m=a[0]; alb[s]=lin(hx(J['farger'][m])); d=nn.argmax(1); g=0
    if m.startswith('Panel ') and 'röd' not in m and 'järn' not in m:
        g=1; alb[s]=lin(hx('#f3f2ec')); gav=m=='Panel gavel'; uv[s,0]=(v[:,0]-.14) if gav else (v[:,1]-11.073); uv[s,1]=v[:,2] if gav or 'yx' in m else v[:,0]/.866; uv[s,0]/=.7656; uv[s,1]/=2.4
    elif m=='Eikplank': g=2; uv[s,0]=v[:,0]/1.11; uv[s,1]=v[:,1]/2.2
    elif m in TRE:
        g=3; e=np.ptp(v,axis=0); l=e.argmax(); q=[i for i in range(3) if i!=l]; r=rs.random(2); uv[s,1]=v[:,l]/1.2+r[0]; uv[s,0]=(v[:,q[0]]+v[:,q[1]])/.3+r[1]
    elif m in VEV:
        g=4; t=.10 if m=='teppe' else .06; uv[s,0]=np.where(d==0,v[:,1],v[:,0])/t; uv[s,1]=np.where(d==2,v[:,1],v[:,2])/t
    gr[s]=g; o+=n
# ---- lysende deler og glass
EX=[]; 
for a in A:
    if a[6] and a[0]!='Hällglas' and a[0] not in LY: EX.append(('glass',a)); continue
    if utenom(a): EX.append(('ute',a)); continue
    if a[0] in LY: EX.append(('lys',a))
def pakk(v,t,u,al,ld,lk):
    n=len(v); b=np.zeros(n,dtype=[('p','<f4',3),('u','<f4',2),('a','u1',4),('d','u1',4),('k','u1',4)]); b['p']=v; b['u']=u; q=lambda L,mx:np.clip(np.sqrt(np.clip(L/mx,0,1))*255+.5,0,255).astype('u1'); b['a'][:,:3]=q(al,1.); b['d'][:,:3]=q(ld,8.); b['k'][:,:3]=q(lk,8.); return b
buf=[]; idx=[]; meta=[]; nv=ni=0
def legg(navn,b,t):
    global nv,ni
    buf.append(b); idx.append((t+0).astype('<u4')); meta.append(dict(n=navn,v0=nv,nv=len(b),i0=ni,ni=t.size)); nv+=len(b); ni+=t.size
tg=gr[T[:,0]]
for g,navn in enumerate(G):
    t=T[tg==g]; u,i=np.unique(t.reshape(-1),return_inverse=True); legg(navn,pakk(V[u],i.reshape(-1,3),uv[u],alb[u],Ld[u],Lk[u]),i.reshape(-1,3))
FL={'Opalglas':('#fdfaf3',1.05,5.5),'Armaturlins':('#f4f1ea',.7,2.5),'Frostat glas':('#f1efe8',.7,1.6),'kjerne':('#ffdba8',.7,4.5),'bjorkfiner':('#e2b27a',.7,1.9),'skjerm':('#d8bd92',.75,1.9)}
SO=np.array([-.4024,.6239,.6699])
for slag in('lys','glass','ute'):
    vv=[];tt=[];al=[];d=[];k=[];n=0
    for q,a in EX:
        if q!=slag: continue
        v=a[3]; vv.append(v); tt.append(a[4]+n); n+=len(v); f=FL.get(a[0],('#cfe0e4',1,1)); al.append(np.repeat(lin(hx(f[0]))[None],len(v),0)); w=1.
        if slag=='ute':
            fn=np.cross(v[a[4][:,1]]-v[a[4][:,0]],v[a[4][:,2]]-v[a[4][:,0]]); q2=np.zeros_like(v)
            for r_ in range(3): np.add.at(q2,a[4][:,r_],fn)
            q2/=np.maximum(np.linalg.norm(q2,axis=1),1e-9)[:,None]; q2*=np.where(q2[:,2:]<0,-1,1) if a[2][:3] in('Ter','Oy.','Oy','Kro','Hav') else 1; m_=a[0]; al[-1]=np.repeat(lin(hx({'Naal':'#54653f','Bark':'#8a6248','Hav':'#6f8fa3'}.get(m_,'#8f8f72')))[None],len(v),0)
            if m_=='Berg ute': f1=.5+.5*np.sin(v[:,0]*.9+2.1*np.sin(v[:,1]*.55))*np.cos(v[:,1]*.8+1.7*np.sin(v[:,0]*.4)); f1=np.clip((f1-.35)/.3,0,1)[:,None]; al[-1]=lin(hx('#7b8458'))*(1-f1)+lin(hx('#b0a698'))*f1
            sh=.32+.75*np.clip(q2@SO,0,1); d.append(sh[:,None]*np.array([1.05,1.,.93])); k.append(np.repeat(np.array([[.035,.05,.085]]),len(v),0)*1.); continue
        if slag=='lys' and a[0]=='Opalglas': c=v.mean(0); w=1.; r=np.abs(v[:,2]-c[2])/max(np.ptp(v[:,2])/2,.01); w=(1.05-.35*r**2)[:,None]
        d.append(np.full((len(v),3),f[1])*w); k.append(np.full((len(v),3),f[2])*w*np.array([1.,.84,.62]))
    vv=np.concatenate(vv); legg(slag,pakk(vv,None,np.zeros((len(vv),2)),np.concatenate(al),np.concatenate(d),np.concatenate(k)),np.concatenate(tt))
q=np.array([[2.0-.114,11.073+.082,.765],[.334,11.155,.765],[.334,11.155,1.547],[1.886,11.155,1.547]],'f4')  # LEGO-kartet: vest til høyre i rommets x
i=[int(np.argmin(np.linalg.norm(np.where(stue[:,None],V,1e6)-p,axis=1))) for p in q]; legg('kart',pakk(q,None,np.array([[0,0],[1,0],[1,1],[0,1]],'f4'),np.ones((4,3)),np.repeat(Ld[i].mean(0)[None],4,0),np.repeat(Lk[i].mean(0)[None],4,0)),np.array([[0,1,2],[0,2,3]]))
np.concatenate(buf).tofile(S+'hjorner.bin'); np.concatenate([x.reshape(-1) for x in idx]).tofile(S+'flater.bin')
# ---- hvor man kan gå: 5 cm ruter
CX,CY,c=-.5,-.5,.05; nx,ny=300,330; R=np.zeros((ny,nx),bool)
alle=[(a[3],a[4]) for a in A if not(a[0] in('lin',))]
for v,t in alle:
    tr=v[t]; z=tr[...,2]; m=(z.max(1)>.16)&(z.min(1)<1.62); tr=tr[m]
    if not len(tr): continue
    l=np.maximum(np.linalg.norm(tr[:,1]-tr[:,0],axis=1),np.maximum(np.linalg.norm(tr[:,2]-tr[:,0],axis=1),np.linalg.norm(tr[:,2]-tr[:,1],axis=1))); 
    for lo,hi in((0,.05),(.05,.15),(.15,.5),(.5,1.5),(1.5,12)):
        w=tr[(l>=lo)&(l<hi)]
        if not len(w): continue
        n=int(np.ceil(hi/.03)); n=min(n,260); a_,b_=np.meshgrid(np.arange(n+1)/n,np.arange(n+1)/n); k_=a_+b_<=1.0001; a_,b_=a_[k_],b_[k_]
        for w_ in np.array_split(w,max(1,len(w)*len(a_)//4000000+1)):
            p=(w_[:,None,0]*(1-a_-b_)[None,:,None]+w_[:,None,1]*a_[None,:,None]+w_[:,None,2]*b_[None,:,None]).reshape(-1,3); p=p[(p[:,2]>.16)&(p[:,2]<1.62)]; ix=((p[:,0]-CX)/c).astype(int); iy=((p[:,1]-CY)/c).astype(int); g=(ix>=0)&(iy>=0)&(ix<nx)&(iy<ny); R[iy[g],ix[g]]=True
r=4; yy,xx=np.mgrid[-r:r+1,-r:r+1]; D=R.copy()
for dy,dx in zip(yy[yy**2+xx**2<=12],xx[yy**2+xx**2<=12]): D|=np.roll(np.roll(R,dy,0),dx,1)
D[int((4.9-CY)/c):int((6.0-CY)/c),int((7.45-CX)/c):int((9.5-CX)/c)]=True   # trappen ned
from collections import deque
s=(int((11.75-CY)/c),int((2.9-CX)/c)); print('start fri',not D[s]); F=np.zeros_like(D); F[s]=True; Q=deque([s])
while Q:
    y,x=Q.popleft()
    for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
        a,b=y+dy,x+dx
        if 0<=a<ny and 0<=b<nx and not D[a,b] and not F[a,b]: F[a,b]=True; Q.append((a,b))
rom={'Vardagsrum':(2.9,11.75),'Hall':(2.9,9.9),'Allrum':(5.2,9.9),'Kök':(10.2,9.9),'Sovrum':(5.2,4.3),'Badrum':(2.6,6.6),'Gang':(10.3,4.6),'Litet sovrum':(10.6,2.3),'Gästrum':(12.0,5.3),'Kontor':(8.0,1.6),'Litet kontor':(12.0,3.7)}
print({k:bool(F[int((y-CY)/c)-6:int((y-CY)/c)+7,int((x-CX)/c)-6:int((x-CX)/c)+7].any()) for k,(x,y) in rom.items()}); Image.fromarray(np.where(F,255,np.where(D,60,130)).astype('u1')[::-1]).resize((600,660),0).save('gang.png')
json.dump(dict(deler=meta,gj=gj,rute=dict(x=CX,y=CY,c=c,nx=nx,ny=ny,d=np.packbits(~F).tobytes().hex())),open(S+'tur.json','w'))
import os; print({f:os.path.getsize(S+f)//1024 for f in os.listdir(S)},'hjørner',nv,'trekanter',ni//3)
