"""Josefins möbler (vardagsrummet)."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix
MAT={}
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1.,)
def tyg(namn,farg,farg2=None,skala=900,bump=.25,sheen=.25,rough=.95):
    """Vevd stoff: to toner i vevmønster + myk variasjon."""
    m=bpy.data.materials.get(namn) or bpy.data.materials.new(namn); m.use_nodes=True
    n=m.node_tree; n.nodes.clear(); N=n.nodes.new; L=n.links.new
    out=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); L(b.outputs[0],out.inputs[0])
    tc=N('ShaderNodeTexCoord'); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=skala/4; no.inputs['Detail'].default_value=2
    L(tc.outputs['Object'],no.inputs['Vector'])
    st=N('ShaderNodeTexNoise'); st.inputs['Scale'].default_value=6; L(tc.outputs['Object'],st.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
    r.color_ramp.elements[0].color=lin(farg2 or farg); r.color_ramp.elements[1].color=lin(farg); L(no.outputs[0],r.inputs[0])
    L(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    b.inputs['Sheen Weight'].default_value=sheen
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.002
    L(no.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); MAT[namn]=m; return m
def enkel(namn,farg,rough=.6,metal=0,trans=0):
    m=bpy.data.materials.get(namn) or bpy.data.materials.new(namn); m.use_nodes=True
    b=m.node_tree.nodes.get('Principled BSDF')
    if not b:
        m.node_tree.nodes.clear(); o=m.node_tree.nodes.new('ShaderNodeOutputMaterial'); b=m.node_tree.nodes.new('ShaderNodeBsdfPrincipled'); m.node_tree.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=lin(farg); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    MAT[namn]=m; return m
def gardinmat(namn,farg):
    m=bpy.data.materials.new(namn); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new
    o=N('ShaderNodeOutputMaterial'); d=N('ShaderNodeBsdfDiffuse'); t=N('ShaderNodeBsdfTranslucent'); x=N('ShaderNodeMixShader'); x.inputs[0].default_value=.45
    for s in(d,t): s.inputs[0].default_value=lin(farg)
    n.links.new(d.outputs[0],x.inputs[1]); n.links.new(t.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0]); return m
def obj(namn,v,f,mat,slett=True,loc=(0,0,0),rot=0):
    me=bpy.data.meshes.new(namn); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); me.validate(); me.update()
    if slett: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(namn,me); me.materials.append(mat); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(0,0,rot); o['mobel']=1; return o
def boks(namn,x0,x1,y0,y1,z0,z1,mat,r=.004):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); v=[Vector(p)-c for p in v]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=obj(namn,v,f,mat,False,c)
    if r: b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=4; b.limit_method='NONE'
    return o
def pute(namn,c,s,mat,e=.35,rot=(0,0,0),n=40,krok=0):
    """Superellipsoide: mykt polster. s = halve mål."""
    u=np.linspace(-math.pi/2,math.pi/2,n//2+1); w=np.linspace(-math.pi,math.pi,n+1)[:-1]
    sg=lambda t,p:np.sign(t)*np.abs(t)**p
    U,W=np.meshgrid(u,w,indexing='ij')
    X=s[0]*sg(np.cos(U),e*1.6)*sg(np.cos(W),e); Y=s[1]*sg(np.cos(U),e*1.6)*sg(np.sin(W),e); Z=s[2]*sg(np.sin(U),.9)
    Z=Z*(1+krok*(1-(X/s[0])**2-(Y/s[1])**2))
    m=len(w); v=np.stack([X,Y,Z],-1).reshape(-1,3)
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(u)-1) for j in range(m)]
    o=obj(namn,v,f,mat,True,c); o.rotation_euler=rot; return o
def dreid(namn,prof,mat,loc,n=48):
    v=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in prof for k in range(n)]
    f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]
    return obj(namn,v,f,mat,True,loc)
def stang(namn,a,b,r0,r1,mat,n=20):
    a,b=Vector(a),Vector(b); d=b-a; q=d.to_track_quat('Z','Y').to_matrix()
    v=[]; 
    for p,r in((a,r0),(b,r1)): v+=[p+q@Vector((r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),0)) for k in range(n)]
    f=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=obj(namn,v,f,mat); return o
def rad(namn,pts,r,mat,n=14):
    """Bøyd rundstav gjennom punkter."""
    c=bpy.data.curves.new(namn,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True; s.order_u=3; s.resolution_u=12
    o=bpy.data.objects.new(namn,c); c.materials.append(mat); bpy.context.scene.collection.objects.link(o); o['mobel']=1; return o
def stol(x,y,rot,tre,sete):
    """Spisestol: runde, svakt skrånende bein, bøyd rygg i ett stykke, flettet/polstret sete."""
    fore=set(bpy.data.objects)
    for sx in(-1,1):
        stang('st',(sx*.21,.20,0),(sx*.20,.185,.45),.013,.018,tre)
        rad('st',[(sx*.215,-.24,0),(sx*.205,-.20,.3),(sx*.21,-.19,.5),(sx*.235,-.20,.72)],.016,tre)
        stang('st',(sx*.2,-.19,.40),(sx*.2,.185,.40),.011,.011,tre)
    for yy in(-.19,.185): stang('st',(-.2,yy,.41),(.2,yy,.41),.012,.012,tre)
    rad('st',[(-.27,.02,.70),(-.275,-.12,.715),(-.2,-.235,.735),(0,-.275,.745),(.2,-.235,.735),(.275,-.12,.715),(.27,.02,.70)],.019,tre)
    pute('st',(0,0,.445),(.225,.215,.022),sete,e=.3)
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z')
    for o in set(bpy.data.objects)-fore: o.matrix_world=M@o.matrix_basis
def gruppe(fn,x,y,rot):
    fore=set(bpy.data.objects); fn(); M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z')
    for o in set(bpy.data.objects)-fore: o.matrix_world=M@o.matrix_basis
def sofa(b,stoff,tre,pp=()):
    """Rygg mot −y, front mot +y. b = bredde."""
    boks('so',-b/2,b/2,-.45,.45,.16,.24,tre,.008)
    for sx in(-1,1):
        for sy in(-.38,.38): stang('so',(sx*(b/2-.12),sy,0),(sx*(b/2-.12),sy,.17),.016,.022,tre)
    n=3 if b>2 else (1 if b<1.2 else 2); w=(b-.36)/n
    for i in range(n):
        xc=-b/2+.18+w*(i+.5)
        pute('so',(xc,.05,.345),(w/2+.004,.40,.105),stoff,e=.16,krok=.05)
        pute('so',(xc,-.27,.62),(w/2+.002,.115,.24),stoff,e=.22,rot=(.18,0,0))
    pute('so',(0,-.40,.45),(b/2,.07,.27),stoff,e=.12)
    for sx in(-1,1): pute('so',(sx*(b/2-.09),0,.40),(.095,.45,.20),stoff,e=.14)
    for (px,mat,rz,s) in pp: pute('so',(px,-.10,.63),(s,.075,s),mat,e=.5,rot=(.32,0,rz))
def teppe(x0,x1,y0,y1,mat,fr=None,rund=False,t=.012):
    if rund:
        cx,cy,r=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2
        return dreid('tp',[(0.001,t),(r-.01,t),(r,t*.5),(r,0)],mat,(cx,cy,.001),96)
    o=boks('tp',x0,x1,y0,y1,.001,t,mat,.004)
    return o
def gardin(x0,y0,x1,y1,z0,z1,mat,folder=14,amp=.035):
    a,b=np.array([x0,y0]),np.array([x1,y1]); L=np.linalg.norm(b-a); d=(b-a)/L; nn=np.array([-d[1],d[0]])
    n=folder*16; v=[];rs=random.Random(int(x0*100+y0*7))
    fas=np.cumsum([rs.uniform(.8,1.2) for _ in range(n+1)]); fas=fas/fas[-1]*folder*2*math.pi
    for iz,z in enumerate(np.linspace(z0,z1,8)):
        k=1-.35*iz/7
        for i in range(n+1):
            p=a+d*L*i/n+nn*amp*k*math.sin(fas[i]); v.append((p[0],p[1],z))
    f=[(r*(n+1)+i,r*(n+1)+i+1,(r+1)*(n+1)+i+1,(r+1)*(n+1)+i) for r in range(7) for i in range(n)]
    return obj('ga',v,f,mat)
def gardinlist(L,z,ask,metall,ga=(),gap=.033,b=.021,h=.040):
    """Viktors gardinlist (mail 2026-12-30): askprofil h høy med frest spor bak, skinne av metall i sporet, askestaver
    Ø10 mm inn i veggen hver 40. cm. Lokalt: x langs veggen, y ut fra veggen, z = profilens overkant. ga = der
    gardinene henger (x0, x1). gap (veggen til profilen) er ikke gitt av Viktor. Returnerer gardinens y og overkant."""
    zb=z-h; y0,y1=gap,gap+b; s0,s1,sd=zb+.007,zb+.026,.011
    P=[(y0,zb),(y1,zb),(y1,z),(y0,z),(y0,s1),(y0+sd,s1),(y0+sd,s0),(y0,s0)]; n=len(P)
    v=[(x,p,q) for x in(0,L) for p,q in P]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=obj('gardinlist',v,f,ask,False); m=o.modifiers.new('b','BEVEL'); m.width=.001; m.segments=2; m.limit_method='ANGLE'
    boks('gardinskinne',.004,L-.004,y0+.001,y0+sd-.0005,s0+.001,s1-.001,metall,0)
    k=max(1,int((L-.10)/.40)); a=(L-k*.40)/2
    for i in range(k+1): stang('gardinstav',(a+i*.40,-.004,z-.007),(a+i*.40,y0+.004,z-.007),.005,.005,ask)
    for x0,x1 in ga:
        for i in range(7):
            x=x0+(x1-x0)*(i+.5)/7; stang('gardinkrok',(x,y0-.003,s0+.008),(x,y0-.003,zb-.016),.0012,.0012,metall,8)
    return y0+.006,zb-.008
def vase(x,y,z,mat,h=.28,r=.09,t=0):
    pr=[[(.6,0),(1,.25),(1.05,.5),(.8,.8),(.35,.9),(.38,1),(.3,.99)],[(.55,0),(.8,.1),(.95,.55),(1,1),(.94,.99),(.88,.5),(.5,.08)],[(.7,0),(.72,.6),(.72,1),(.66,.99),(.6,.1)]][t]
    c=np.array(pr); s=np.linspace(0,len(c)-1,30); P=[(float(np.interp(q,range(len(c)),c[:,0]))*r,float(np.interp(q,range(len(c)),c[:,1]))*h) for q in s]
    return dreid('va',[(0.0005,0.0)]+P+[(0.0005,P[-1][1])],mat,(x,y,z))
def kvist(x,y,z,tre,blad,h=.7,n=5,seed=1):
    rs=random.Random(seed); V=[];F=[]
    for i in range(n):
        a=rs.uniform(0,6.28); s=rs.uniform(.12,.32)*h; pts=[Vector((x,y,z))]
        for k in range(1,6):
            q=k/5; pts.append(Vector((x+math.cos(a)*s*q**1.4+rs.uniform(-.01,.01),y+math.sin(a)*s*q**1.4+rs.uniform(-.01,.01),z+h*q*rs.uniform(.93,1.0))))
        rad('kv',pts,.0025,tre)
        for k in range(26):
            q=rs.uniform(.35,1)*4.99; j=int(q); p=pts[j].lerp(pts[j+1],q-j); d=Vector((rs.uniform(-1,1),rs.uniform(-1,1),rs.uniform(-.2,.8))).normalized(); w=d.cross(Vector((0,0,1))).normalized()*.011; l=rs.uniform(.035,.06)
            b=len(V); V+=[p,p+d*l*.5+w,p+d*l,p+d*l*.5-w]; F.append((b,b+1,b+2,b+3))
    obj('kv',V,F,blad)
def boker(x,y,z,lengde,akse,farger,seed=3,dyb=.2):
    rs=random.Random(seed); p=0
    while p<lengde:
        t=rs.uniform(.014,.04); h=rs.uniform(.17,.25); m=enkel('bok'+(c:=rs.choice(farger)),c,.8)
        if akse=='x': boks('bo',x+p,x+p+t-.001,y,y+dyb*rs.uniform(.75,.95),z,z+h,m,.001)
        else: boks('bo',x,x+dyb*rs.uniform(.75,.95),y+p,y+p+t-.001,z,z+h,m,.001)
        p+=t
def furu(V,F,Vs,Fs,x,y,z,h,rs):
    """Kystfuru: stamme og krone av nålekvaster."""
    b=len(Vs); n=8; r=.017*h; lx,ly=rs.uniform(-.06,.06)*h,rs.uniform(-.06,.06)*h
    for q in(0,.5,1):
        for k in range(n): Vs.append((x+lx*q**2+r*(1-.75*q)*math.cos(k*.7854),y+ly*q**2+r*(1-.75*q)*math.sin(k*.7854),z+h*.95*q))
    for i in range(2):
        for k in range(n): Fs.append((b+i*n+k,b+i*n+(k+1)%n,b+(i+1)*n+(k+1)%n,b+(i+1)*n+k))
    for _ in range(rs.randint(10,15)):
        q=rs.uniform(.5,1.02); a=rs.uniform(0,6.28); d=h*.24*rs.uniform(.15,1)*(1.35-q)*1.4
        c=(x+lx*q*q+d*math.cos(a),y+ly*q*q+d*math.sin(a),z+h*q); R=h*rs.uniform(.06,.11)
        for _ in range(260):
            u=rs.gauss(0,.5),rs.gauss(0,.5),rs.gauss(0,.24); p=Vector((c[0]+u[0]*R*1.3,c[1]+u[1]*R*1.3,c[2]+u[2]*R))
            e=Vector((rs.gauss(0,1),rs.gauss(0,1),rs.gauss(.5,.6))).normalized()*h*.03; w=e.orthogonal().normalized()*h*.008
            b=len(V); V+=[p-w,p+w,p+e]; F.append((b,b+1,b+2))
def landskap():
    rs=random.Random(11); g=bpy.data.materials.new('Berg ute'); g.use_nodes=True; n=g.node_tree; n.nodes.clear(); N=n.nodes.new; L=n.links.new
    o=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); L(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=.95
    tc=N('ShaderNodeTexCoord'); a=N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.16; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.62; L(tc.outputs['Object'],a.inputs['Vector'])
    f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=3.; f.inputs['Detail'].default_value=8; L(tc.outputs['Object'],f.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.46; r.color_ramp.elements[0].color=lin('#6d7350'); r.color_ramp.elements[1].position=.53; r.color_ramp.elements[1].color=lin('#a59a8d'); L(a.outputs[0],r.inputs[0])
    m=N('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=.7; L(r.outputs[0],m.inputs[6])
    r2=N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.3; r2.color_ramp.elements[0].color=(.35,.35,.33,1); r2.color_ramp.elements[1].position=.62; L(f.outputs[0],r2.inputs[0]); L(r2.outputs[0],m.inputs[7]); L(m.outputs[2],b.inputs['Base Color'])
    # terrenget: ring rundt huset
    X=np.concatenate([np.linspace(-320,-40,30),np.linspace(-38,50,150),np.linspace(54,330,30)]); G=np.zeros((len(X),len(X),3))
    def h(x,y):
        cx,cy=7,7; d=math.hypot(max(abs(x-cx)-8.5,0),max(abs(y-cy)-10.5,0)); k=min(d/22,1); k=k*k*(3-2*k)
        w=1.5*math.sin(x*.09+1)*math.cos(y*.075)+.8*math.sin(x*.21+y*.17)+.25*math.sin(x*.6+2*math.sin(y*.4))
        far=max(0,math.hypot(x-cx,y-cy)-75)/60
        return -.62-.0*d+k*(1.0+w)-min(far,1.)*9
    v=[(x,y,h(x,y)) for x in X for y in X]; m_=len(X)
    fc=[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(m_-1) for j in range(m_-1)
        if not(-1.<(X[i]+X[i+1])/2<15. and -3.5<(X[j]+X[j+1])/2<16.5)]
    obj('Terreng',v,fc,g)
    s=enkel('Hav','#5d7787',.12); obj('Hav',[(-3000,-3000,-3.6),(3000,-3000,-3.6),(3000,3000,-3.6),(-3000,3000,-3.6)],[(0,1,2,3)],s)
    V,F,Vs,Fs=[],[],[],[]; k=0
    while k<75:
        a=rs.uniform(0,6.28); d=rs.uniform(17,72); x,y=7+d*math.cos(a),7+d*math.sin(a)
        furu(V,F,Vs,Fs,x,y,h(x,y)-.2,rs.uniform(5.5,10),rs); k+=1
    obj('Krone',V,F,enkel('Naal','#4a5a3a',.9),False); obj('Stamme',Vs,Fs,enkel('Bark','#8a6248',.95))
    # øyer i horisonten
    for a in np.linspace(0,6.28,19)[:-1]:
        d=rs.uniform(600,1300); pute('Oy',(d*math.cos(a+rs.uniform(-.1,.1)),d*math.sin(a),-4),(rs.uniform(90,220),rs.uniform(90,220),rs.uniform(12,24)),g,e=.9)
def lego_kart(namn,xhoyre,y,zbunn,pal,ramme,filt=None):
    """Verdenskart i 8 mm klosser, 1.55 x .78 m, vendt mot +y (vest = størst x). Lokalt origo i underkant."""
    from josefin_kart import kart; k=kart(); H,W=k.shape; s=.008; V=[];F=[];C=[]
    hh=[.010,.010,.010,.0132,.0164,.0196,.026,.0196]; cc=[lin(c) for c in pal]
    rel=np.array(hh)[k]
    for j in range(H):
        for i in range(W):
            x0=xhoyre-.007-i*s; x1=x0-s+.0004; z1=zbunn+.006+(H-j)*s; z0=z1-s+.0004; d=y+rel[j,i]; b=len(V)
            V+=[(x0,d,z0),(x1,d,z0),(x1,d,z1),(x0,d,z1),(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
            for q in((0,3,2,1),(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5)): F.append(tuple(b+t for t in q)); C.append(cc[k[j,i]])
    m=bpy.data.materials.new(namn); m.use_nodes=True; n=m.node_tree; b=n.nodes.get('Principled BSDF')
    if not b:
        n.nodes.clear(); o_=n.nodes.new('ShaderNodeOutputMaterial'); b=n.nodes.new('ShaderNodeBsdfPrincipled'); n.links.new(b.outputs[0],o_.inputs[0])
    a=n.nodes.new('ShaderNodeAttribute'); a.attribute_name='Farge'; n.links.new(a.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.3
    me=bpy.data.meshes.new(namn); me.from_pydata(V,[],F); at=me.attributes.new('Farge','FLOAT_COLOR','CORNER')
    at.data.foreach_set('color',np.repeat(np.array(C,dtype=np.float32),4,axis=0).ravel()); me.materials.append(m)
    o=bpy.data.objects.new(namn,me); bpy.context.scene.collection.objects.link(o); L=[o]
    x1=xhoyre; x0=xhoyre-1.552; z1=zbunn+.782
    for q in((x0-.0,x1,zbunn,zbunn+.008),(x0,x1,z1-.008,z1),(x0,x0+.008,zbunn,z1),(x1-.008,x1,zbunn,z1)): L.append(boks(namn+'r',q[0],q[1],y-.004,y+.024,q[2],q[3],ramme,.001))
    return L
def spilesofa(tre,stoff,pp=()):
    """Tresofa 210x83x74 med åpne spiler. Front mot +y."""
    b,d=1.05,.415
    for sx in(-1,1):
        for y0,sp in((-.27,-.04),(.27,.03)): stang('ss',(sx*(b-.17),y0+sp,0),(sx*(b-.19),y0,.19),.015,.025,tre)
    boks('ss',-b,b,d-.03,d,.19,.29,tre,.006); boks('ss',-b,b,-d,-d+.03,.19,.29,tre,.006); boks('ss',-b+.03,b-.03,-d+.03,d-.03,.21,.235,tre,.003)
    for sx in(-1,1):
        x0,x1=sorted((sx*b,sx*(b-.03))); boks('ss',x0,x1,-d+.028,d-.028,.19,.29,tre,.005)   # mellom for- og baksarg, ellers ligger to flater oppå hverandre
        o=boks('ss',x0,x1,-d,d,.55,.60,tre,.006)
        for k in range(6): yy=-d+.03+k*(2*d-.06)/5; boks('ss',(x0+x1)/2-.011,(x0+x1)/2+.011,yy-.02,yy+.02,.28,.56,tre,.003)
    boks('ss',-b,b,-d,-d+.035,.69,.74,tre,.006)
    for k in range(21): xx=-b+.02+k*(2*b-.04)/20; boks('ss',xx-.019,xx+.019,-d+.006,-d+.026,.28,.70,tre,.003)
    for sx in(-1,1):
        pute('ss',(sx*.505,.045,.355),(.507,.365,.085),stoff,e=.13,krok=.04)
        pute('ss',(sx*.505,-.27,.60),(.50,.10,.20),stoff,e=.2,rot=(.15,0,0))
    for(px,mat,rz,s) in pp: pute('ss',(px,-.10,.62),(s,.07,s),mat,e=.42,rot=(.3,0,rz))
def spilestol(tre,stoff):
    """Høy lenestol med spilerygg, ca 72 x 80 x 112. Front mot +y."""
    for sx in(-1,1):
        stang('sl',(sx*.29,.32,0),(sx*.285,.30,.33),.016,.022,tre); stang('sl',(sx*.27,-.36,0),(sx*.265,-.24,.33),.016,.022,tre)
        rad('sl',[(sx*.265,-.20,.28),(sx*.285,-.29,.6),(sx*.32,-.40,1.10)],.016,tre)
        rad('sl',[(sx*.35,.26,.565),(sx*.355,.05,.575),(sx*.33,-.2,.585),(sx*.295,-.31,.60)],.018,tre); stang('sl',(sx*.29,.24,.33),(sx*.345,.20,.56),.013,.013,tre)
        boks('sl',sx*.285-.014,sx*.285+.014,-.25,.31,.27,.33,tre,.005)
    boks('sl',-.285,.285,.285,.315,.27,.33,tre,.005); boks('sl',-.27,.27,-.25,-.22,.27,.33,tre,.005)
    rad('sl',[(-.325,-.40,1.10),(-.16,-.435,1.115),(0,-.445,1.12),(.16,-.435,1.115),(.325,-.40,1.10)],.018,tre)
    for k in range(8): t=-1+2*(k+.5)/8; stang('sl',(t*.235,-.235,.32),(t*.29,-.435+.03*t*t,1.105),.007,.007,tre)
    pute('sl',(0,.04,.40),(.275,.29,.07),stoff,e=.2,krok=.05); pute('sl',(0,-.19,.66),(.235,.065,.19),stoff,e=.35,rot=(.25,0,0)); pute('sl',(0,-.335,.97),(.17,.04,.075),stoff,e=.35,rot=(.25,0,0))
def hvilestol(tre,stoff):
    """Lav, armløs hvilestol: ca 60 x 78 x 80. Front mot +y. Forenklet."""
    for sx in(-1,1):
        x=sx*.27
        stang('hs',(x,.36,0),(x,.34,.40),.015,.021,tre)
        rad('hs',[(x,.34,.37),(x,.1,.31),(x,-.14,.27),(x,-.36,.25)],.016,tre)
        stang('hs',(x,-.10,.26),(x,-.42,.80),.017,.015,tre)
        stang('hs',(x,-.40,0),(x,-.345,.66),.014,.018,tre)
    for y,z in((.34,.375),(-.12,.265),(-.36,.25)): stang('hs',(-.27,y,z),(.27,y,z),.013,.013,tre)
    boks('hs',-.29,.29,-.437,-.413,.755,.815,tre,.006)
    for k in range(6): xx=-.2+k*.08; stang('hs',(xx,-.12,.29),(xx,-.42,.77),.009,.009,tre)
    pute('hs',(0,.115,.375),(.285,.27,.05),stoff,e=.18,rot=(.24,0,0)); pute('hs',(0,-.19,.575),(.255,.062,.245),stoff,e=.22,rot=(.52,0,0))
def resolampe(x,y,tre,skjerm,tekstmat,rot=0,tekst='RESÖ'):
    """Trefots gulvlampe med tekstilskjerm og navn. Plassholder."""
    H=1.12
    for k in range(3):
        a=rot+k*2.0944+.5; stang('rl',(x+.27*math.cos(a),y+.27*math.sin(a),0),(x+.02*math.cos(a),y+.02*math.sin(a),H),.010,.013,tre)
    stang('rl',(x,y,H-.05),(x,y,H+.10),.016,.016,tre)
    z0,r0,r1,h=H+.06,.15,.175,.27
    dreid('rl',[(r0,0),(r1,h),(r1-.004,h),(r0-.004,0)],skjerm,(x,y,z0),72)
    l=bpy.data.lights.new('reso','POINT'); l.energy=.30; l.color=(1,.72,.45); l.shadow_soft_size=.045; o=bpy.data.objects.new('reso',l); o.location=(x,y,z0+.13); bpy.context.scene.collection.objects.link(o)
    c=bpy.data.curves.new('rt','FONT'); c.body=tekst; c.size=.105; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.0; c.space_character=1.12
    to=bpy.data.objects.new('rt',c); bpy.context.scene.collection.objects.link(to); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(to.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(to)
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=b.faces)
    bmesh.ops.subdivide_edges(b,edges=b.edges,cuts=3,use_grid_fill=True)
    for v in b.verts:
        zz=h/2+v.co.y; r=r0+(r1-r0)*zz/h+.0025; a=rot+v.co.x/r; v.co=(x+r*math.cos(a),y+r*math.sin(a),z0+zz)
    b.to_mesh(me); b.free(); me.materials.clear(); me.materials.append(tekstmat); o=bpy.data.objects.new('rt',me); bpy.context.scene.collection.objects.link(o)
def oslolampe(x,y,ben,skjerm,tekstmat,rot=0,tekst='RESÖ',tilt=.52):
    """Slank trefots gulvlampe, 165 cm, fot Ø55, skjerm Ø26 som kan vinkles. Forenklet."""
    import bmesh
    zt=1.40
    for k in range(3):
        a=rot+k*2.0944+1.05; stang('ol',(x+.27*math.cos(a),y+.27*math.sin(a),0),(x+.012*math.cos(a),y+.012*math.sin(a),zt),.0065,.0065,ben)
    dreid('ol',[(.0005,0),(.022,0),(.022,.03),(.0005,.03)],ben,(x,y,zt-.02))
    r0,r1,h=.082,.13,.255
    Mx=Matrix.Translation((x,y,zt+.02))@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt,4,'Y')
    s=dreid('ol',[(r0,0),(r1,h),(r1-.003,h),(r0-.003,0)],skjerm,(0,0,0),96); s.matrix_world=Mx
    l=bpy.data.lights.new('reso','POINT'); l.energy=.5; l.color=(1,.72,.45); l.shadow_soft_size=.035; o=bpy.data.objects.new('reso',l); bpy.context.scene.collection.objects.link(o); o.matrix_world=Mx@Matrix.Translation((0,0,.13))
    c=bpy.data.curves.new('rt','FONT'); c.body=tekst; c.size=.042; c.align_x='CENTER'; c.align_y='CENTER'; c.space_character=1.35
    to=bpy.data.objects.new('rt',c); bpy.context.scene.collection.objects.link(to); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(to.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(to)
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=b.faces); bmesh.ops.subdivide_edges(b,edges=b.edges,cuts=3,use_grid_fill=True)
    for v in b.verts:
        zz=h*.36+v.co.y; r=r0+(r1-r0)*zz/h+.0012; a=v.co.x/r+math.radians(38); v.co=(r*math.cos(a),r*math.sin(a),zz)
    b.to_mesh(me); b.free(); me.materials.clear(); me.materials.append(tekstmat); o=bpy.data.objects.new('rt',me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Mx

def bokhylle(x0,x1,yb,h,tre,bak,farger,ker,kv,bl,opal,sokkel,dyp=.28):
    """Åpen hylle mot vegg yb, front mot -y, med liten stemningslampe."""
    t=.022; yf=yb-dyp
    for a in(x0,x1-t): boks('bh',a,a+t,yf,yb,0,h,bak,.002)
    boks('bh',x0+t,x1-t,yb-.010,yb-.004,.06,h-t,bak,0)
    zz=[.06,.44,.80,1.14,1.48,1.82,h-t]
    for z in zz: boks('bh',x0+t,x1-t,yf+.002,yb-.01,z,z+t,tre,.0015)
    a,b=x0+t+.01,x1-t-.01; y=yf+.05; W=b-a
    boker(a,y,zz[0]+t,W*.95,'x',farger,3,.21); boker(a,y,zz[1]+t,W*.55,'x',farger,8,.2); vase(a+W*.8,yf+.14,zz[1]+t,ker[2],.20,.075,0)
    boker(a+W*.42,y,zz[2]+t,W*.55,'x',farger,12,.2); vase(a+W*.18,yf+.14,zz[2]+t,ker[1],.09,.10,1)
    boker(a,y,zz[4]+t,W*.62,'x',farger,21,.2); vase(a+W*.82,yf+.14,zz[4]+t,ker[0],.16,.06,0)
    vase(a+W*.25,yf+.14,zz[5]+t,ker[2],.12,.07,2); boker(a+W*.5,y,zz[5]+t,W*.48,'x',farger,33,.2)
    # stemningslampe: liten opalkule på trefot
    lx,ly,z=a+W*.30,yf+.13,zz[3]+t
    dreid('bl',[(.0005,0),(.045,0),(.045,.018),(.012,.026),(.011,.07),(.0005,.07)],sokkel,(lx,ly,z))
    g=pute('bl',(lx,ly,z+.128),(.068,.068,.062),opal,e=1.0,n=48)
    l=bpy.data.lights.new('stemning','POINT'); l.energy=.16; l.color=(1,.62,.32); l.shadow_soft_size=.06; o=bpy.data.objects.new('stemning',l); o.location=(lx,ly,z+.128); g.visible_shadow=False; bpy.context.scene.collection.objects.link(o)
    boker(a+W*.62,y,z,W*.34,'x',farger,40,.2)
def opalkule(x,y,z,opal,sokkel,r=.055,styrke=.10):
    dreid('ok',[(.0005,0),(.036,0),(.036,.014),(.0005,.014)],sokkel,(x,y,z)); g=pute('ok',(x,y,z+.012+r*.93),(r,r,r),opal,e=1.0,n=48)
    l=bpy.data.lights.new('st','POINT'); l.energy=styrke; l.color=(1,.62,.32); l.shadow_soft_size=r*.9; o=bpy.data.objects.new('st',l); o.location=(x,y,z+.012+r); g.visible_shadow=False; bpy.context.scene.collection.objects.link(o)
def tavle(xc,yb,z0,b,h,ramme,len_=0.):
    """Innrammet motiv: hav, svaberg og sol i enkle flater (eget motiv)."""
    fore=set(bpy.data.objects); f=.016; p=.045; y=-.022
    boks('tv_',-b/2,b/2,y+.006,-.001,0,h,enkel('passepartout','#f3efe6',.9),0)
    for q in((-b/2,b/2,0,f),(-b/2,b/2,h-f,h),(-b/2,-b/2+f,f,h-f),(b/2-f,b/2,f,h-f)): boks('tv_',q[0],q[1],y-.004,0,q[2],q[3],ramme,.0015)
    X0,X1,Z0,Z1=-b/2+f+p,b/2-f-p,f+p,h-f-p; W=X1-X0; H=Z1-Z0
    def flate(pts,c,k): obj('tv_',[(X0+u*W,y+.0055-k*.0004,Z0+v*H) for u,v in pts],[tuple(range(len(pts)))],enkel('m'+c,c,.9),False)
    flate([(0,0),(1,0),(1,1),(0,1)],'#e9dfcc',1); flate([(0,0),(1,0),(1,.52),(0,.52)],'#8d9aa5',2)
    flate([(.68+.085*math.cos(a*.2618),.74+.085*W/H*math.sin(a*.2618)) for a in range(24)],'#c08a6c',2)
    flate([(0,0),(1,0),(1,.16),(.86,.27),(.7,.30),(.55,.38),(.38,.40),(.22,.34),(.1,.37),(0,.33)],'#b7a08c',3); flate([(0,0),(.62,0),(.5,.12),(.33,.17),(.16,.15),(0,.20)],'#7f8570',4)
    M=Matrix.Translation((xc,yb,z0))@Matrix.Rotation(-len_,4,'X')
    for o in set(bpy.data.objects)-fore: o.matrix_world=M@o.matrix_basis
def hylle_stige(xc,yb,tv,tl,farger,ker,opal):
    """Vegghengt, uten rygg: to slanke stående lister og fire tynne hyller."""
    b=.27; d=.19
    for s in(-1,1): boks('hs_',xc+s*(b-.05)-.011,xc+s*(b-.05)+.011,yb-.020,yb,.88,2.12,tv,.004)
    Z=[.98,1.32,1.66,2.00]
    for z in Z: boks('hs_',xc-b,xc+b,yb-.02-d,yb-.02,z,z+.016,tl,.005)
    y=yb-.02-d+.02
    boker(xc-b+.03,y,Z[0]+.016,.24,'x',farger,5,.16); vase(xc+.16,yb-.115,Z[0]+.016,ker[1],.08,.07,1)
    opalkule(xc-.08,yb-.115,Z[1]+.016,opal,tl); boker(xc+.10,y,Z[1]+.016,.12,'x',farger,9,.16)
    boker(xc-b+.03,y,Z[2]+.016,.17,'x',farger,14,.16); vase(xc+.13,yb-.115,Z[3]+.016,ker[0],.13,.05,0)
def hylle_svev(xc,yb,tl,farger,ker,opal):
    """Tre svevende hyller i ulik lengde."""
    y=yb-.20
    for x0,x1,z in((xc-.30,xc+.16,1.02),(xc-.14,xc+.30,1.42),(xc-.30,xc+.06,1.82)): boks('hv_',x0,x1,yb-.21,yb,z,z+.030,tl,.006)
    boker(xc-.28,y,1.05,.22,'x',farger,6,.17); vase(xc+.07,yb-.11,1.05,ker[2],.10,.055,2)
    opalkule(xc-.03,yb-.11,1.45,opal,tl); boker(xc+.10,y,1.45,.15,'x',farger,11,.17); vase(xc-.13,yb-.11,1.85,ker[0],.17,.06,0)
def hylle_tarn(xc,yb,tv,tl,farger,ker,opal):
    """Smalt, gulvstående tårn med fire runde stolper og åpne sider."""
    b=.19;d=.13; yc=yb-d-.02
    for sx in(-1,1):
        for sy in(-1,1): stang('ht_',(xc+sx*b,yc+sy*d,0),(xc+sx*b,yc+sy*d,1.86),.012,.010,tv)
    Z=[.12,.50,.88,1.24,1.58,1.82]
    for z in Z: boks('ht_',xc-b-.005,xc+b+.005,yc-d-.005,yc+d+.005,z,z+.016,tl,.006)
    y=yc-d+.03
    boker(xc-b+.03,y,Z[0]+.016,.30,'x',farger,4,.19); boker(xc-b+.03,y,Z[1]+.016,.22,'x',farger,7,.19); boker(xc-b+.03,y,Z[2]+.016,.18,'x',farger,13,.18); vase(xc+.09,yc,Z[2]+.016,ker[1],.07,.06,1)
    opalkule(xc-.03,yc,Z[3]+.016,opal,tl); boker(xc-b+.03,y,Z[4]+.016,.16,'x',farger,17,.16); vase(xc+.02,yc,Z[5]+.016,ker[0],.15,.055,0)
def hylle_enkel(xc,yb,tl,ramme,farger,ker,kv,bl):
    """Én hylle med liggende og stående bøker, lent tavle og vase med kvist."""
    z=1.12; boks('he_',xc-.36,xc+.36,yb-.20,yb,z,z+.026,tl,.006)
    tavle(xc-.08,yb-.055,z+.026,.40,.52,ramme,.09)
    for k,(c,w) in enumerate(zip(farger,(.17,.155,.145))): boks('he_',xc+.01,xc+.01+w,yb-.19,yb-.07,z+.026+k*.024,z+.049+k*.024,enkel('lig'+c,c,.8),.002)
    vase(xc+.27,yb-.10,z+.026,ker[0],.17,.055,0); kvist(xc+.27,yb-.10,z+.17,kv,bl,.40,4,6)
def klarglass(namn='klarglass'):
    m=bpy.data.materials.get(namn) or bpy.data.materials.new(namn); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new
    o=N('ShaderNodeOutputMaterial'); t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.97,.985,.98,1); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.03; w=N('ShaderNodeLayerWeight'); w.inputs[0].default_value=.32; x=N('ShaderNodeMixShader')
    n.links.new(w.outputs['Facing'],x.inputs[0]); n.links.new(t.outputs[0],x.inputs[1]); n.links.new(g.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0]); return m
def fotogenlampe(x,y,z,messing,energi=.12):
    """Oljelampe i klart glass og messing, 35 x 10 cm. Forenklet."""
    gl=klarglass(); L=(x,y,z)
    dreid('fl',[(.0005,.002),(.046,.002),(.050,.008),(.050,.072),(.046,.088),(.034,.098),(.026,.101)],gl,L)
    dreid('fl',[(.0005,.004),(.046,.004),(.046,.045),(.0005,.045)],enkel('fotogen','#e9e2cf',.1),L)
    dreid('fl',[(.0005,.101),(.027,.101),(.027,.110),(.018,.114),(.020,.122),(.033,.132),(.034,.136),(.022,.139),(.023,.158),(.020,.158),(.0005,.140)],messing,L)
    rad('fl',[(x,y-.018,z+.118),(x,y-.045,z+.118)],.0022,messing); 
    d=dreid('fl',[(.0005,0),(.010,0),(.010,.004),(.0005,.004)],messing,(x,y-.045,z+.118),24); d.rotation_euler=(math.pi/2,0,0)
    dreid('fl',[(.0205,.150),(.0205,.182),(.0165,.192),(.0165,.350),(.0158,.350)],gl,L)
    f=bpy.data.materials.new('flamme'); f.use_nodes=True; n=f.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.50,.16,1); e.inputs[1].default_value=9; n.links.new(e.outputs[0],o.inputs[0])
    q=dreid('fl',[(.0005,.158),(.0075,.160),(.0085,.170),(.005,.186),(.0005,.200)],f,L); q.visible_shadow=False
    l=bpy.data.lights.new('fl','POINT'); l.energy=energi; l.color=(1,.55,.24); l.shadow_soft_size=.008; o=bpy.data.objects.new('fl',l); o.location=(x,y,z+.176); bpy.context.scene.collection.objects.link(o)
def hylle_e2(xc,yb,tl,ramme,farger,messing):
    z=1.12; boks('he_',xc-.33,xc+.33,yb-.20,yb,z,z+.026,tl,.006)
    tavle(xc-.125,yb-.055,z+.026,.40,.52,ramme,.09)
    for k,(c,w) in enumerate(zip(farger,(.17,.155,.145))): boks('he_',xc-.315,xc-.315+w,yb-.19,yb-.075,z+.026+k*.024,z+.049+k*.024,enkel('lig'+c,c,.8),.002)
    fotogenlampe(xc+.262,yb-.10,z+.026,messing)
def ravglass():
    m=bpy.data.materials.new('ravglass'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; L=n.links.new
    o=N('ShaderNodeOutputMaterial'); t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.93,.66,.36,1); g=N('ShaderNodeBsdfGlossy'); g.inputs[0].default_value=(1,.86,.66,1); g.inputs['Roughness'].default_value=.06
    tl=N('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.95,.60,.28,1); w=N('ShaderNodeLayerWeight'); w.inputs[0].default_value=.42
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=9; bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.02; L(no.outputs[0],bu.inputs['Height']); L(bu.outputs[0],g.inputs['Normal'])
    a=N('ShaderNodeMixShader'); a.inputs[0].default_value=.16; L(t.outputs[0],a.inputs[1]); L(tl.outputs[0],a.inputs[2])
    x=N('ShaderNodeMixShader'); L(w.outputs['Facing'],x.inputs[0]); L(a.outputs[0],x.inputs[1]); L(g.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
def ravlampe(x,y,z,messing,energi=.55,S=.30):
    """Skjev glassblokk i ravfarge, ca 30 x 30 x 30 cm, med pære. Forenklet, egen form."""
    rs=random.Random(4); c=[Vector((a,b,d)) for a in(-1,1) for b in(-1,1) for d in(-1,1)]
    c=[p*rs.uniform(.86,1.10) for p in c]; R=Matrix.Rotation(.5,3,'Z')@Matrix.Rotation(.62,3,'X')@Matrix.Rotation(.35,3,'Y'); c=[R@p for p in c]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    mn=[min(p[i] for p in c) for i in range(3)]; mx=[max(p[i] for p in c) for i in range(3)]; c=[Vector([(p[i]-(mn[i]+mx[i])/2)*S/(mx[i]-mn[i]) for i in range(3)]) for p in c]
    c=[Vector((p.x,p.y,max(p.z,-S*.5+.045)-.0)) for p in c]
    o=obj('rav',c,f,ravglass(),True,(x,y,z+S/2-.045)); b=o.modifiers.new('b','BEVEL'); b.width=.022; b.segments=4
    s=o.modifiers.new('s','SUBSURF'); s.subdivision_type='SIMPLE'; s.levels=s.render_levels=2
    stang('rav',(x,y,z+.005),(x,y,z+.075),.018,.016,messing); e=bpy.data.materials.new('paere'); e.use_nodes=True; n=e.node_tree; n.nodes.clear(); q=n.nodes.new('ShaderNodeOutputMaterial'); h=n.nodes.new('ShaderNodeEmission'); h.inputs[0].default_value=(1,.68,.36,1); h.inputs[1].default_value=5; n.links.new(h.outputs[0],q.inputs[0])
    p=pute('rav',(x,y,z+.112),(.028,.028,.036),e,e=1.,n=32); p.visible_shadow=False
    l=bpy.data.lights.new('rav','POINT'); l.energy=energi; l.color=(1,.62,.32); l.shadow_soft_size=.03; lo=bpy.data.objects.new('rav',l); lo.location=(x,y,z+.112); bpy.context.scene.collection.objects.link(lo)
def hylle_e3(xc,yb,tl,ramme,farger,messing):
    z=1.12; boks('he_',xc-.37,xc+.37,yb-.30,yb,z,z+.028,tl,.006)
    tavle(xc-.20,yb-.05,z+.028,.32,.42,ramme,.09)
    for k,(c,w) in enumerate(zip(farger,(.17,.155,.145))): boks('he_',xc-.35,xc-.35+w,yb-.25,yb-.13,z+.028+k*.022,z+.049+k*.022,enkel('lig'+c,c,.8),.002)
    ravlampe(xc+.195,yb-.155,z+.028,messing)
def bladmat():
    m=bpy.data.materials.new('monstera'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; L=n.links.new
    o=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.32; t=N('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=lin('#7d9a3c'); x=N('ShaderNodeMixShader'); x.inputs[0].default_value=.18
    i=N('ShaderNodeObjectInfo'); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=lin('#2f4d2c'); r.color_ramp.elements[1].color=lin('#54733a'); L(i.outputs['Random'],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); L(b.outputs[0],x.inputs[1]); L(t.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
def monstera(x,y,potte,jord,h=1.0,seed=5,ymax=9e9,xmin=-9e9):
    rs=random.Random(seed); bm=bladmat(); st=enkel('monsterastilk','#5c7a3e',.5)
    dreid('mo',[(.0005,.0),(.115,0),(.150,.26),(.153,.27),(.143,.27),(.138,.235),(.0005,.235)],potte,(x,y,.013)); dreid('mo',[(.0005,0),(.139,0)],jord,(x,y,.243))
    n=13
    for k in range(n):
        a=k*2.39996+.4; q=(k+.5)/n; ut=.10+.24*(1-q)**.6*rs.uniform(.8,1.1)+.03; zt=.45+(h-.52)*q+rs.uniform(-.03,.03); S=.30-.10*abs(q-.45)-rs.uniform(0,.05)
        p0=Vector((x+.03*math.cos(a),y+.03*math.sin(a),.25)); p2=Vector((x+ut*math.cos(a),y+ut*math.sin(a),zt)); p2.y=min(p2.y,ymax-.10); p2.x=max(p2.x,xmin+.10)
        p1=p0.lerp(p2,.5)+Vector((-.05*math.cos(a),-.05*math.sin(a),.10)); rad('mo',[p0,p1,p2],.0052,st)
        V=[];F=[];T=90; cut=[.20,.36,.52,.67,.81]
        def w(t): return .56*(math.sin(math.pi*min(1,t*.94+.08))**.62)*(1-.35*t)
        for s in(-1,1):
            b0=len(V)
            for i in range(T+1):
                t=i/T; W=w(t); d=min(abs(t-c-(.02 if s>0 else 0)) for c in cut); W*=.26+.74*min(1,(d/.030)**.8) if d<.030 else 1
                for j in range(7):
                    u=j/6; X=s*u*W; Y=t-.10*(1 if t<.12 else 0)*u+.16*u*(1-t)*.6; V.append((X*S,Y*S,(-.42*Y*Y-.30*X*X+.10*u*(1-u))*S))
            for i in range(T):
                for j in range(6):
                    q4=(b0+i*7+j,b0+i*7+j+1,b0+(i+1)*7+j+1,b0+(i+1)*7+j); F.append(q4 if s>0 else q4[::-1])
        o=obj('mo',V,F,bm,True); o.location=p2; o.rotation_euler=(rs.uniform(-.55,-.15)+.25*q,rs.uniform(-.25,.25),a-math.pi/2+rs.uniform(-.25,.25))
        bpy.context.view_layer.update(); Mw=o.matrix_world; my=max((Mw@Vector(v)).y for v in V[::5]); mxn=min((Mw@Vector(v)).x for v in V[::5]); mz=max((Mw@Vector(v)).z for v in V[::5])
        if my>ymax-.015: o.location.y-=my-ymax+.015
        if mxn<xmin+.015: o.location.x+=xmin+.015-mxn
        if mz>h+.02: o.location.z-=mz-h-.02
def finerlampe(x,y,z,energi=.17,R=.065,H=.13,n=18):
    """Liten lampe av foldede bjørkefinerstrimler rundt en hvit papirkjerne, Ø13 x 13 cm. Forenklet."""
    m=bpy.data.materials.new('bjorkfiner'); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); N=q.nodes.new; L=q.links.new
    o=N('ShaderNodeOutputMaterial'); d=N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=lin('#e2c59a'); t=N('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=lin('#e8b878'); s=N('ShaderNodeMixShader'); s.inputs[0].default_value=.42
    w=N('ShaderNodeTexWave'); w.inputs['Scale'].default_value=60; w.inputs['Distortion'].default_value=2.5; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=lin('#d3b182'); r.color_ramp.elements[1].color=lin('#ecd6b2'); tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],w.inputs['Vector']); L(w.outputs[0],r.inputs[0]); L(r.outputs[0],d.inputs[0])
    L(d.outputs[0],s.inputs[1]); L(t.outputs[0],s.inputs[2]); L(s.outputs[0],o.inputs[0])
    V=[];F=[];K=n*8;J=36
    for j in range(J+1):
        v=j/J; b=(math.sin(math.pi*(.13+.80*v))**.55); zz=.004+v*(H-.004)
        for k in range(K):
            f=2*math.pi*k/K; u=((k/8.+v*1.6)%1.); saw=(1-u)**.8; V.append((R*b*(.84+.16*saw)*math.cos(f),R*b*(.84+.16*saw)*math.sin(f),zz))
    for j in range(J):
        for k in range(K): F.append((j*K+k,j*K+(k+1)%K,(j+1)*K+(k+1)%K,(j+1)*K+k))
    obj('fi',V,F,m,True,(x,y,z)); g=bpy.data.materials.new('kjerne'); g.use_nodes=True; q=g.node_tree; q.nodes.clear(); o=q.nodes.new('ShaderNodeOutputMaterial'); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.72,.44,1); e.inputs[1].default_value=1.6; q.links.new(e.outputs[0],o.inputs[0])
    p=pute('fi',(x,y,z+H*.5),(.024,.024,.045),g,e=1.,n=32); p.visible_shadow=False
    l=bpy.data.lights.new('fi','POINT'); l.energy=energi; l.color=(1,.66,.38); l.shadow_soft_size=.022; lo=bpy.data.objects.new('fi',l); lo.location=(x,y,z+H*.5); bpy.context.scene.collection.objects.link(lo)
def hylle_e4(xc,yb,tl,ramme,farger):
    z=1.12; boks('he_',xc-.33,xc+.33,yb-.20,yb,z,z+.026,tl,.006)
    tavle(xc-.115,yb-.055,z+.026,.40,.52,ramme,.09)
    for k,(c,w) in enumerate(zip(farger,(.17,.155,.145))): boks('he_',xc-.315,xc-.315+w,yb-.19,yb-.075,z+.026+k*.024,z+.049+k*.024,enkel('lig'+c,c,.8),.002)
    finerlampe(xc+.225,yb-.105,z+.026)
def stortavle(b,h,ramme,nederst='#7d846d'):
    """Stor innrammet tavle, front mot -y, origo midt nede på veggen. Eget motiv: skjærgård i rolige flater."""
    f=.022; p=.075; y=-.030
    boks('st_',-b/2,b/2,y+.008,-.001,0,h,enkel('passepartout2','#f5f2ea',.9),0)
    for q in((-b/2,b/2,0,f),(-b/2,b/2,h-f,h),(-b/2,-b/2+f,f,h-f),(b/2-f,b/2,f,h-f)): boks('st_',q[0],q[1],y-.006,0,q[2],q[3],ramme,.002)
    X0,X1,Z0,Z1=-b/2+f+p,b/2-f-p,f+p,h-f-p; W=X1-X0; H=Z1-Z0
    def fl(pts,c,k): obj('st_',[(X0+u*W,y+.0075-k*.0006,Z0+v*H) for u,v in pts],[tuple(range(len(pts)))],enkel('n'+c,c,.9),False)
    kurve=lambda fn,n=60:[(0,0),(1,0)]+[(1-i/n,fn(1-i/n)) for i in range(n+1)]
    fl([(0,0),(1,0),(1,1),(0,1)],'#eae1d0',1); fl([(0,.44),(1,.44),(1,.62),(0,.62)],'#c9d0d1',2)
    fl(kurve(lambda u:.62+.035*math.sin(3.2*u+.6)+.018*math.sin(9*u)),'#a9b3b6',2.2)
    fl([(0,0),(1,0),(1,.60),(0,.60)],'#8795a2',3)
    fl(kurve(lambda u:.34+.13*math.exp(-((u-.74)/.26)**2)+.02*math.sin(7*u)),'#c3ab95',4)
    fl(kurve(lambda u:.20+.15*math.exp(-((u-.18)/.24)**2)+.015*math.sin(8*u+1)),'#a87f69',5)
    fl(kurve(lambda u:.09+.09*math.exp(-((u-.62)/.30)**2)),nederst,6)
    fl([(.30+.075*math.cos(a*.17453),.82+.075*W/H*math.sin(a*.17453)) for a in range(36)],'#c58e6f',3)
def hylle_e5(xc,yb,tl,farger):
    """Enkel hylle med noen få bøker og bjørkelampen."""
    z=1.12; boks('he_',xc-.33,xc+.33,yb-.20,yb,z,z+.026,tl,.006)
    boker(xc-.30,yb-.185,z+.026,.235,'x',farger,23,.17)
    for k,(c,w,dx) in enumerate((('#8b8f7b',.185,.0),('#e6dfd0',.17,.006),('#ab8570',.15,.012))): boks('he_',xc-.035+dx,xc-.035+dx+w,yb-.175,yb-.045,z+.026+k*.025,z+.050+k*.025,enkel('lig'+c,c,.8),.002)
    finerlampe(xc+.235,yb-.105,z+.026)
def _ligg(x,y,z,lst):
    for k,(c,w,dx,t) in enumerate(lst):
        boks('hy_',x+dx,x+dx+w,y-.128,y,z,z+t-.001,enkel('lig'+c,c,.8),.002); boks('hy_',x+dx+.003,x+dx+w-.003,y-.131,y-.120,z+.003,z+t-.004,enkel('sider','#efe8da',.9),0); z+=t
def hv_a(yb,t1):
    boks('hy_',-.30,.30,yb-.18,yb,1.14,1.160,t1,.004); _ligg(-.23,yb-.03,1.160,(('#6f7683',.20,0,.028),('#e6dfd0',.185,.01,.022),('#ab8570',.16,.004,.026))); finerlampe(.17,yb-.095,1.160)
def hv_b(yb,t1,far):
    boks('hy_',-.45,.45,yb-.17,yb,1.14,1.160,t1,.004); boker(-.40,yb-.165,1.160,.17,'x',far,31,.16); finerlampe(.33,yb-.09,1.160)
def hv_c(yb,t1,far):
    boks('hy_',-.36,.16,yb-.18,yb,1.50,1.520,t1,.004); boks('hy_',-.10,.40,yb-.18,yb,1.14,1.160,t1,.004)
    boker(-.31,yb-.17,1.520,.26,'x',far,45,.16); finerlampe(.27,yb-.095,1.160); _ligg(-.04,yb-.03,1.160,(('#8b8f7b',.18,0,.026),('#e6dfd0',.16,.01,.024)))
def hv_d(yb,t1):
    """Smal bokliste: tre bøker med forsiden ut."""
    boks('hy_',-.42,.42,yb-.095,yb,1.14,1.158,t1,.003); boks('hy_',-.42,.42,yb-.095,yb-.083,1.158,1.178,t1,.003)
    for x,w,h,c,d in((-.33,.17,.235,'#6f7683','#d9cfbc'),(-.09,.19,.26,'#e6dfd0','#ab8570'),(.17,.16,.22,'#8b8f7b','#ece5d6')):
        f0=set(bpy.data.objects); boks('hy_',0,w,-.022,0,0,h,enkel('om'+c,c,.75),.002); boks('hy_',w*.18,w*.82,-.0235,-.022,h*.70,h*.735,enkel('ti'+d,d,.8),0); boks('hy_',w*.18,w*.55,-.0235,-.022,h*.63,h*.65,enkel('ti'+d,d,.8),0)
        dreid('hy_',[(.0005,0),(w*.2,0)],enkel('ti'+d,d,.8),(w*.5,-.0232,h*.32),40).rotation_euler=(math.pi/2,0,0); bpy.context.view_layer.update()
        M_=Matrix.Translation((x,yb-.046,1.158))@Matrix.Rotation(-.15,4,'X')
        for o in set(bpy.data.objects)-f0: o.matrix_world=M_@o.matrix_basis
def hv_e(yb,t1,t2,far,ker):
    boks('hy_',-.36,.36,yb-.20,yb,1.14,1.162,t1,.004)
    boks('hy_',-.31,-.292,yb-.17,yb-.03,1.162,1.30,t2,.003); boker(-.29,yb-.18,1.162,.27,'x',far,52,.17); boks('hy_',.0,.018,yb-.17,yb-.03,1.162,1.28,t2,.003)
    vase(.115,yb-.10,1.162,ker,.055,.055,1); finerlampe(.265,yb-.105,1.162)
def flisbord(x,y,tre,ribbe,b=.57,l=.87,h=.56,fl=.15):
    """Brukerens eget bord: bøk, 3 x 5 mønstrede fliser, profilert kant, svungen sarg og utsvingte bein. Mål anslått fra foto."""
    fore=set(bpy.data.objects)
    m=bpy.data.materials.new('flis'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); p=n.nodes.new('ShaderNodeBsdfPrincipled'); i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load('//flis.png'); p.inputs['Roughness'].default_value=.33; n.links.new(i.outputs[0],p.inputs['Base Color']); n.links.new(p.outputs[0],o.inputs[0])
    fb,ll=3*fl,5*fl; boks('fb',-fb/2-.004,fb/2+.004,-ll/2-.004,ll/2+.004,h-.030,h-.0095,enkel('fuge','#4a453e',.9),0)
    for a in range(3):
        for c in range(5):
            x0=-fb/2+a*fl+.0012; y0=ll/2-(c+1)*fl+.0012; s=fl-.0024
            q=obj('fb',[(x0,y0,0),(x0+s,y0,0),(x0+s,y0+s,0),(x0,y0+s,0)],[(0,1,2,3)],m,False,(0,0,h-.008)); uv=q.data.uv_layers.new(name='UVMap')
            for k,w in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[k].uv=w
    # ramme med gjæring: profilert ytterkant
    B,Lg=b/2,l/2; ib,il=fb/2+.003,ll/2+.003
    prof=[(0,-.010),(0,-.001),(.18,.0025),(.62,.002),(.88,-.003),(1,-.014),(.96,-.024),(.90,-.029),(.955,-.034),(.965,-.043),(.90,-.052),(0,-.052)]
    for (dx,dy) in((1,0),(-1,0),(0,1),(0,-1)):
        V=[]
        for e in(-1,1):
            for t,z in prof:
                px=ib+(B-ib)*t; py=il+(Lg-il)*t; V.append((dx*px,e*py,h+z) if dx else (e*px,dy*py,h+z))
        N=len(prof); F=[(k,(k+1)%N,N+(k+1)%N,N+k) for k in range(N)]; ob=obj('fb',V,F,tre,True)
        if dx: ob.data.transform(Matrix()); 
        ed=ob.modifiers.new('e','EDGE_SPLIT'); ed.split_angle=.7
    # sarg med svungen underkant
    zt=h-.052; bx,by=B-.055,Lg-.055
    def sarg(L0,fn,mat,plass):
        K=60; xs=[-L0+2*L0*k/K for k in range(K+1)]; V=[]; F=[]
        for yy in(0,.018):
            V+=[(u,yy,zt) for u in xs]+[(u,yy,zt-fn(u/L0)) for u in xs]
        M_=K+1
        for k in range(K): F+=[(k,k+1,M_+k+1,M_+k),(2*M_+k,3*M_+k,3*M_+k+1,2*M_+k+1),(M_+k,M_+k+1,3*M_+k+1,3*M_+k)]
        o=obj('fb',V,F,mat,False); o.matrix_world=plass
    bue=lambda u:.060+.030*max(0,1-(u/.42)**2)**.6+(.010 if abs(abs(u)-.46)<.05 else 0)+.018*max(0,(abs(u)-.86)/.14)
    for s in(-1,1):
        sarg(by-.01,bue,tre,Matrix.Translation((s*bx,0,0))@Matrix.Rotation(math.pi/2 if s<0 else -math.pi/2,4,'Z')@Matrix.Translation((0,-.018 if False else 0,0)))
        sarg(bx-.01,lambda u:.060,tre,Matrix.Translation((0,s*by,0))@Matrix.Rotation(math.pi if s>0 else 0,4,'Z'))
        for k in range(22):
            u=-.13+k*.26/21; ln=.078+.014*math.sin(k*.9)+.016*(k/21); boks('fb',u-.0055,u+.0055,s*(by+.004)-.008,s*(by+.004)+.008,zt-ln,zt,ribbe,.003)
    # bein
    for sx in(-1,1):
        for sy in(-1,1):
            V=[];F=[];Z=26;R=12
            for j in range(Z+1):
                t=j/Z; z=zt*(1-t); w=.029*(1-t)**.75+.0115; ut=-.010*math.sin(math.pi*min(1,t*1.15))+.034*max(0,(t-.55)/.45)**2.1
                for k in range(R):
                    a=2*math.pi*k/R; ca,sa=math.cos(a),math.sin(a); g=lambda v:math.copysign(abs(v)**.7,v); V.append((sx*(bx-.004+ut)+w*g(ca)*.8,sy*(by-.004+ut)+w*g(sa)*.8,z))
            F=[(j*R+k,j*R+(k+1)%R,(j+1)*R+(k+1)%R,(j+1)*R+k) for j in range(Z) for k in range(R)]+[tuple(Z*R+k for k in range(R))]
            obj('fb',V,F,tre,True)
    M_=Matrix.Translation((x,y,.012)); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-fore: o.matrix_world=M_@o.matrix_world
def hylle_kryss(yb,tl,ts,far,ker,z0=1.10,d=.13):
    """Vegghylle av kryssede bord, 79 x 72 x 13 cm. Forenklet etter samme prinsipp."""
    t=.020; y0=yb-d
    for x,a,b in((-.045,.075,.72),(.185,.0,.645)): boks('kr_',x-t/2,x+t/2,y0,yb,z0+a,z0+b,ts,.0015)
    Z=((-.395,.345,.165),(-.235,.395,.40),(-.315,.335,.605))
    for a,b,z in Z: boks('kr_',a,b,y0-.0015,yb,z0+z,z0+z+t,tl,.0015)
    f=[z0+z+t for _,_,z in Z]; y=y0+.006
    _ligg(-.33,yb-.004,f[0],(('#6f7683',.19,0,.026),('#e6dfd0',.175,.01,.022),('#ab8570',.15,.012,.024))); vase(.265,yb-.068,f[0],ker[1],.05,.05,1)
    rs=[( '#8b8f7b',.026,.165),('#e6dfd0',.018,.15),('#6f7683',.030,.172),('#d8d0c0',.022,.158),('#ab8570',.02,.146)]; x=-.030
    for c,w,h in rs: boks('kr_',x,x+w-.001,y,y+.115,f[1],f[1]+h,enkel('lig'+c,c,.8),.001); x+=w
    finerlampe(.295,yb-.067,f[1],R=.060,H=.125)
    vase(-.20,yb-.066,f[2],ker[0],.13,.045,0)
def hylle_to(yb,t1,far,ker,bok='#8b8f7b'):
    """To like, enkle hyller rett over hverandre, 66 x 18 cm."""
    for z in(1.14,1.52): boks('to_',-.33,.33,yb-.18,yb,z,z+.024,t1,.005)
    _ligg(-.27,yb-.03,1.164,(('#6f7683',.20,0,.028),('#e6dfd0',.185,.01,.022),('#ab8570',.16,.004,.026))); finerlampe(.20,yb-.092,1.164)
    x=-.28; y=yb-.165
    for c,w,h in((bok,.030,.185),('#e6dfd0',.020,.165),('#6f7683',.034,.195),('#d8d0c0',.024,.172),('#ab8570',.022,.160),('#c4b498',.030,.180)): boks('to_',x,x+w-.001,y,y+.13,1.544,1.544+h,enkel('lig'+c,c,.8),.0015); x+=w
    vase(.19,yb-.09,1.544,ker[0],.14,.05,0)

def pullampe(x,y,mot,tre,trefot,skjerm,snor,energi=.4):
    """Muuto Pull: eikestang 150 cm, fot Ø31,5, tekstilskjerm Ø27 i svart snor. Mål fra butikk, form etter produktbilde. Skjermen peker mot mot."""
    f0=set(bpy.data.objects); H=1.50
    dreid('pl',[(.0005,0),(.155,0),(.1575,.003),(.1575,.021),(.154,.025),(.0005,.025)],trefot,(0,0,0),96)
    stang('pl',(0,0,.02),(0,0,H),.0135,.0135,tre,32)
    tilt=math.radians(22); T_=Matrix.Translation((.076,0,1.312))@Matrix.Rotation(math.pi-tilt,4,'Y')
    dreid('pl',[(.0005,0),(.008,0),(.011,.014),(.024,.036),(.030,.050),(.0005,.050)],tre,(0,0,0),48).matrix_basis=T_
    dreid('pl',[(.028,.047),(.081,.047),(.135,.277),(.1335,.277),(.0797,.0485),(.028,.0485)],skjerm,(0,0,0),96).matrix_basis=T_
    rad('pl',[(.076,0,1.310),(.066,0,1.35),(.030,0,1.46),(.012,0,1.503),(0,0,1.500)],.0026,snor)
    rad('pl',[(-.010,0,1.375),(-.034,0,1.372),(-.052,0,1.31),(-.046,0,1.24),(-.010,0,1.222)],.0026,snor)
    rad('pl',[(-.010,0,.105),(-.036,0,.100),(-.044,0,.055),(-.046,0,.026)],.0026,snor)
    l=bpy.data.lights.new('lese','POINT'); l.energy=energi; l.color=(1,.70,.42); l.shadow_soft_size=.03; o=bpy.data.objects.new('lese',l); bpy.context.scene.collection.objects.link(o); o.matrix_basis=T_@Matrix.Translation((0,0,.15))
    G=Matrix.Translation((x,y,0))@Matrix.Rotation(math.atan2(mot[1]-y,mot[0]-x),4,'Z')
    for o in set(bpy.data.objects)-f0: o.matrix_world=G@o.matrix_basis

def leselampe(x,y,mot,svart,skjerm,energi=.4):
    """Slank leselampe på fot: stang 128 cm, vridbar arm og liten skjerm Ø15 rettet mot punktet mot. Eget utkast."""
    zt=1.28; m_=Vector(mot); d=(Vector((m_.x,m_.y,zt))-Vector((x,y,zt))); d.normalize(); a=Vector((x,y,zt)); e=a+d*.36+Vector((0,0,.05))
    dreid('ll',[(.0005,0),(.125,0),(.125,.010),(.118,.014),(.0005,.014)],svart,(x,y,0),64)
    stang('ll',(x,y,.012),(x,y,zt+.02),.007,.007,svart); stang('ll',tuple(a),tuple(e),.0055,.0055,svart)
    r=(m_-e).normalized(); M_=r.to_track_quat('Z','Y').to_matrix().to_4x4(); M_.translation=e-r*.03
    for prof,mt in(([(.0005,-.002),(.026,-.002),(.028,.0),(.075,.115),(.0735,.115),(.0265,.0025),(.0005,.0025)],skjerm),):
        s=dreid('ll',prof,mt,(0,0,0),72); s.matrix_world=M_
    l=bpy.data.lights.new('lese','POINT'); l.energy=energi; l.color=(1,.70,.42); l.shadow_soft_size=.022; o=bpy.data.objects.new('lese',l); bpy.context.scene.collection.objects.link(o); o.matrix_world=M_@Matrix.Translation((0,0,.065))
