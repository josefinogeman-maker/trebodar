import bpy,math,random,sys,os
V_='B';TEMA='relieff';DOR=os.environ['DOR']
from mathutils import Vector,Matrix
ut,view,W,S=sys.argv[-4],sys.argv[-3],int(sys.argv[-2]),int(sys.argv[-1])
import os
CA='/tmp/as/rom.blend'
if not os.path.exists(CA):
  exec('''
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/hus/hus.glb')
for o in bpy.data.objects:
    if o.parent is None: o.location.y-=1.891
bpy.context.view_layer.update()
bort=[]
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    c=[o.matrix_world@Vector(b) for b in o.bound_box]
    lo=[min(p[i] for p in c) for i in range(3)];hi=[max(p[i] for p in c) for i in range(3)]
    if hi[0]<9.6 or lo[0]>14.3 or hi[1]<2.7 or lo[1]>4.8 or hi[2]<-.3 or lo[2]>4.5: bort.append(o)
    if lo[0]>13.75 and hi[0]>14.3 : bort.append(o)
bpy.data.batch_remove(list(set(bort)))
bpy.ops.wm.save_as_mainfile(filepath=CA)
''')
if ut=='prep': sys.exit()
bpy.ops.wm.open_mainfile(filepath=CA)
sc=bpy.context.scene
def srgb(h): 
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,c,r=.6,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=srgb(c);b.inputs['Roughness'].default_value=r
    for a,v in k.items(): b.inputs[a].default_value=v
    return m
def wood(n,c1,c2,axis,sc_=1.,bord=0,tv=0):
    m=mat(n,c1,.5);t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF']
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');s=[48*sc_]*3;s[axis]=1.6*sc_;mp.inputs['Scale'].default_value=s
    no=N.new('ShaderNodeTexNoise');no.inputs['Detail'].default_value=8;no.inputs['Distortion'].default_value=.6
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
    r.color_ramp.elements[0].color=srgb(c2);r.color_ramp.elements[1].color=srgb(c1)
    L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs[0]);L.new(no.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    return m
WH=mat('hvit','#f3f1ea',.8);SA=mat('salvie','#e6e0d3' if TEMA=='relieff' else '#d9dcd6',.9)
G=[mat('g1','#5f7d50',.6),mat('g2','#7f9a68',.6),mat('g3','#40603f',.6)]
MU=[mat('m1','#7d9670',.9),mat('m2','#a9b996',.9),mat('m3','#66825d',.9)]
BI=wood('bjørk','#ead9b9','#dcc59d',2);BX=wood('bjørkx','#ead9b9','#dcc59d',0);GR=wood('gren','#a57b50','#7a5636',2,1.6);GRX=wood('grenx','#a57b50','#7a5636',0,1.6)
GU=wood('gulv','#dccbb0','#c5ad89',0)
LI=mat('oliven','#6b705a' if V_=='A' else '#3d443f',.95);TX=mat('hvit tekstil','#f0ece0',.95);DY=mat('dyne','#a3ab93' if V_=='A' else ('#c9a58a' if TEMA=='relieff' else '#54706e'),.95);RU=mat('ull','#cdbb98',1);TE=mat('terra','#b98a6c',.8);LE=mat('lær','#9a6a45',.6);SV=mat('mørk','#2f3b30',.8)
def obj(n,v,f,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(x0,x1,y0,y1,z0,z1,m,bev=.003):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    o=obj('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def cyl(p,q,r,m,r2=None):
    p,q=Vector(p),Vector(q);r2=r if r2 is None else r2;R=(q-p).to_track_quat('Z','Y');n=20;v=[]
    for c,rr in((p,r),(q,r2)): v+=[c+R@Vector((rr*math.cos(2*math.pi*i/n),rr*math.sin(2*math.pi*i/n),0)) for i in range(n)]
    o=obj('c',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    return o
TC={}
def torus(R,r,loc,ax,m):
    k=(round(R,3),r,m.name)
    if k not in TC:
        v=[];f=[];N,M=28,8
        for i in range(N):
            for j in range(M):
                a,b=2*math.pi*i/N,2*math.pi*j/M;v.append(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)))
                f.append((i*M+j,((i+1)%N)*M+j,((i+1)%N)*M+(j+1)%M,i*M+(j+1)%M))
        me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        TC[k]=me
    o=bpy.data.objects.new('t',TC[k]);o.location=loc;o.rotation_euler=(0,0 if ax=='z' else math.pi/2,0);sc.collection.objects.link(o)
def blad(kind,pos,size,rot,m,plan='xz',tyk=.008,krum=.12):
    v=[];f=[];lag=[0]
    mid=lambda a:(krum*a*a,a)
    def flik(p,ang,L,W,pr=.7,buet=0.):
        n=12;k=len(v);lag[0]+=1
        for i in range(n+1):
            t=i/n;an=ang+buet*t;x=p[0]+math.sin(ang+buet*t/2)*L*t;y=p[1]+math.cos(ang+buet*t/2)*L*t;w=W*max(.02,math.sin(math.pi*min(1,t**pr*.97+.03)))**.7
            v.extend([(x-math.cos(an)*w,y+math.sin(an)*w,lag[0]),(x+math.cos(an)*w,y-math.sin(an)*w,lag[0])])
        for i in range(n): q=k+2*i;f.append((q,q+1,q+3,q+2))
    if kind=='p':
        flik((0,-.1),0,.6,.012);flik(mid(.45),krum*1.3,.58,.012)
        for i in range(14):
            a=.12+i*.062;L=.36*math.sin(math.pi*(.16+.74*i/13))+.05
            for sg in(-1,1): flik(mid(a),sg*(1.15-.5*i/13),L,.026,.75,sg*.35)
        flik(mid(.95),krum*2,.17,.022)
    elif kind=='m':
        flik((0,-.32),0,.5,.012)
        for sg in(-1,1):
            flik((0,.12),sg*.30,.62,.15,.8)
            for a,an,L,W in((.12,2.55,.27,.105),(.13,1.95,.40,.075),(.22,1.55,.46,.066),(.33,1.25,.46,.062),(.44,.98,.42,.058),(.55,.70,.36,.054)): flik((0,a),sg*an,L,W,.85,-sg*.25)
        flik((0,.45),0,.5,.09,.8)
    else:
        flik((0,-.1),0,.2,.012);flik((0,0),krum*.5,1.,.145,.8,krum*2)
    P=[]
    for x,y,l in v:
        x*=size;z=y*size;c,s_=math.cos(rot),math.sin(rot);X,Z=x*c+z*s_,-x*s_+z*c;d=l*(.00002 if tyk<.002 else .0002)
        P.append((pos[0]+X,pos[1]-d,pos[2]+Z) if plan=='xz' else (pos[0]-d,pos[1]+X,pos[2]+Z))
    o=obj('blad',P,f,m)
    if tyk>.002: q=o.modifiers.new('s','SOLIDIFY');q.thickness=tyk;q.offset=0
    return o
X0,X1,Y0,Y1=11.075,13.675,2.855,4.626
rn=random.Random(4)
# vegger: salvie til 155 cm, hvitt over (tynne felt innenfor husets vegg)
def flate(v,m): return obj('fl',v,[(0,1,2,3)],m)
e=.0015;H=1.55
# åpent til skråtaket: det nedsenkede taket (NT1) tas bort, veggene følger den kledde skråflaten
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith('NT2-')])
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith(('GR-R01','G04-R'))])   # strømrøret lå over det flate taket
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith(('GR-L01-TAKKOPP','GR-L01-SLADD','GR-L01-KAPA'))])
ME=mat('messing','#b8904f',.3,Metallic=1.)
cyl((12.03,3.434,2.342),(12.03,3.434,2.40),.036,ME,.030);cyl((12.03,3.434,2.40),(12.03,3.434,3.40),.0025,WH);cyl((12.03,3.434,3.365),(12.03,3.434,3.42),.05,ME)
GL=mat('opal','#fff6e6',.4,**{'Emission Strength':1.1});GL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=srgb('#ffe9c8')
for o in bpy.data.objects:
    if o.name.startswith('GR-L01-LINS'): o.data.materials.clear();o.data.materials.append(GL)
T=3.288;MX=11.655;MZ=3.624;RP=[(X1,2.457),(MX,MZ),(X0,T)]
obj('fl',[(X0,Y0+e,.035),(X1,Y0+e,.035)]+[(x,Y0+e,z) for x,z in RP],[(0,1,2,3,4)],SA)
for y0,y1,z0,z1 in((Y0,3.149,.035,2.50),(3.149,3.919,.035,1.313),(3.149,3.919,2.085,2.50),(3.919,Y1,.035,2.50)): flate([(X1-e,y0,z0),(X1-e,y1,z0),(X1-e,y1,z1),(X1-e,y0,z1)],SA)
for y0,y1,z0 in((3.655,Y1,.035),(Y0,3.655,2.085)): flate([(X0+e,y0,z0),(X0+e,y1,z0),(X0+e,y1,T),(X0+e,y0,T)],SA)
# gulvplank
w=.177;y=Y0;i=0
while y<Y1-.01:
    x=X0-(i*.83%1.9)
    while x<X1:
        a,b=max(x,X0),min(x+1.9,X1)
        if b-a>.02: box(a+.0008,b-.0008,y+.0008,min(y+w,Y1)-.0008,.0,.006,GU,.001)
        x+=1.9
    y+=w;i+=1
# malte blader som vokser opp over kanten


if V_=='A':
    DK=mat('dyp','#56695a',.92);TN=[mat('tn%d'%i,c,.92) for i,c in enumerate(('#61765f','#4b5e50','#6c8069'))]
    y=Y1-.003;obj('v',[(X0,y,.035),(X1,y,.035),(X1,y,2.50),(13.25,y,2.705),(X0,y,2.705)],[(0,1,2,3,4)],DK)
    q=random.Random(21);k=0
    for rad in range(4):
        for kol in range(9):
            blad('pbm'[(kol+rad*2)%3],(X0-.05+kol*.33+q.uniform(-.06,.06)+(rad%2)*.16,Y1-.0036-.0022*k/36,1.02+rad*.42+q.uniform(-.06,.06)),q.uniform(.55,.78),q.uniform(-.7,.7),TN[(kol+rad)%3],'xz',.0004,q.choice((-.18,.18)));k+=1
else:
    def bilde(n,fil,rough=.85):
        m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;q=t.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(fil);q.extension='EXTEND';b=t.nodes['Principled BSDF'];t.links.new(q.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;return m
    def flis(P,uv,m):
        o=obj('foto',P,[tuple(range(len(P)))],m);l=o.data.uv_layers.new()
        for k in o.data.loops:l.data[k.index].uv=uv[k.vertex_index]
        return o
    y=Y1-.003;P=[(X0,y,.035),(X1,y,.035)]+[(x,y,z) for x,z in RP]
    if TEMA=='hav': flis(P,[(.05+.9*(p[0]-X0)/2.6,(p[2]-.49)/3.3) for p in P],bilde('tapet','/tmp/as/hav.png'))
    else:
        RV=mat('relieff',os.environ.get('FARGE','#68857f'),.75);obj('v',P,[(0,1,2,3,4)],RV)
        n=30*32;v=[];f=[]           # 25 cm brede plater med myke loddrette bolger, 16 mm dype
        for i in range(n+1):
            x=X0+2.6*i/n;z=T+(MZ-T)*(x-X0)/(MX-X0) if x<MX else MZ+(2.457-MZ)*(x-MX)/(X1-MX)
            yy=y-.016*abs(math.sin(math.pi*(x-X0)/.0833))**.75
            v+=[(x,yy,1.15),(x,yy,z)]
        for i in range(n):f.append((2*i,2*i+2,2*i+3,2*i+1))
        obj('rel',v,f,RV,True)
# hytte
HX=X0+.52
fy=3.766;ft=.022;HX=X0+.52;bx1=X1-.002

BA=[wood('bam%d'%i,a,b,2,.5) for i,(a,b) in enumerate((('#e6d3aa','#d6bd8c'),('#dec89c','#ccb07c'),('#ead9b4','#dac596')))]
BK=wood('bamx','#dcc597','#c6a973',0,.5);TAU=wood('tau','#cdb68e','#a88d62',0,3.);RD=mat('ring','#94773f',.7);ST=[mat('strå%d'%i,c,.9) for i,c in enumerate(('#cbb077','#b89a5f','#d8c18c'))]
rb=random.Random(8)
def ror(p,q,r,m,ledd=.3): cyl(p,q,r,BI)
def surr(*a,**k): pass
KIS=[wood('ki%d'%i,a,b,0,1.1) for i,(a,b) in enumerate((('#3b5a49','#26402f'),('#345242','#213829'),('#436351','#2c4837')))];KI=KIS[1];KH=wood('list','#b98f5f','#8f6a42',2,1.2);HV=mat('maling','#ece7db',.8);RU_=mat('rust','#bd6f50',.8)
rp=random.Random(6);PL=[wood('pl%d'%i,a,b,2,1.1) for i,(a,b) in enumerate((('#dcc39a','#c4a374'),('#d5ba8e','#bb9868'),('#e2cba5','#ccad80'),('#cfb386','#b59263')))]
def spon(x0,x1,z0,z1):
    if V_=='A':
        n=max(1,round((x1-x0)/.095));d=(x1-x0)/n
        for i in range(n): box(x0+i*d+.0012,x0+(i+1)*d-.0012,fy,fy+ft,z0,z1,BI,.003)
    else:
        B0=.1158;k=int((x0-HX)/B0-1e-6)
        while HX+k*B0<x1-1e-4:      # faste, stående planker som går i ett over åpningene
            a,b=max(x0,HX+k*B0+.0014),min(x1,HX+(k+1)*B0-.0014)
            if b-a>.003: box(a,b,fy,fy+ft,z0,z1,PL[(k*7+k*k)%4],0)
            k+=1
E0,E1=HX+.06,HX+.60;D0,D1=HX+1.04,HX+1.91
DT=HX+.1158*5      # tredoeren foelger plankeskjoetene
if DOR=='tre': spon(DT,D0,.006,1.15);spon(HX+.002,DT,1.0975,1.15)
else: spon(HX+.002,E0,.006,1.15);spon(E1,D0,.006,1.15);spon(E0,E1,.98,1.15);spon(D1,bx1,.006,1.15)
spon(D0,D1,1.085,1.15)
spon(HX+.002,HX+.64,1.15,H);spon(HX+1.0,bx1,1.15,H);spon(HX+.64,HX+1.0,1.15,1.29)
TR=BX if V_=='A' else KH
box(HX+.0,HX+.64,fy-.012,fy+.034,H,H+.022,TR);box(HX+1.0,bx1,fy-.012,fy+.034,H,H+.022,TR)
if V_=='B':
    EGEN=0
    def ramme(x0,x1,z0,z1,b=.022):
        box(x0-b,x0,fy-.012,fy,z0,z1+b,KH);box(x1,x1+b,fy-.012,fy,z0,z1+b,KH);box(x0,x1,fy-.012,fy,z1,z1+b,KH)
    ramme(D0,D1,.006,1.085)
    # skilt
    # lyslenke
    LP=mat('pære','#fff0d0',.4,**{'Emission Strength':5.});LP.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=srgb('#ffd59a')
    for a,b in((HX+.02,HX+.62),(HX+1.02,bx1-.02)): box(a,b,fy-.0115,fy-.006,H-.007,H-.001,LP,0)
box(bx1-.022,bx1,fy+.022,Y1-.003,.006,H,BI)          # gavl mot garderoben
box(HX+.003,bx1-.022,fy+.022,Y1-.003,1.10,1.15,BX)       # sengebunn
def pute(x0,x1,y0,y1,z0,z1,m,b=.04):
    o=box(x0,x1,y0,y1,z0,z1,m,0);s=o.modifiers.new('b','BEVEL');s.width=b;s.segments=6
    for p in o.data.polygons:p.use_smooth=True
    return o
pute(HX+.03,HX+2.03,fy+.03,Y1-.02,1.15,1.27,TX);pute(HX+.62,HX+2.02,fy+.035,Y1-.025,1.25,1.33,DY,.035);pute(HX+.05,HX+.45,fy+.1,Y1-.1,1.27,1.39,TX,.05)
# aapen gavl mot garderoben, og stenger foran vinduet
box(HX+.002,HX+.024,fy+.022,Y1-.003,.006,H,PL[1])
# forheng
def heng(x0,x1,z0,z1,y,m,n=8,amp=.014):
    v=[];f=[];N=n*12
    for i in range(N+1):
        a=i/N
        for j in range(9):
            t=j/8;v.append((x0+(x1-x0)*a,y+amp*(.5+.5*(1-t))*math.sin(a*n*2*math.pi)+.004*math.sin(a*17+t*3),z1+(z0-z1)*(1-t)))
    for i in range(N):
        for j in range(8):k=i*9+j;f.append((k,k+9,k+10,k+1))
    o=obj('heng',v,f,m,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.002
import json
AP=math.radians(float(os.environ.get('AP','0')));hx,hy=E0-.028,fy-.018      # hengslet mot garderoben
def dor(u0,u1,v0,v1,z0,z1,m,bev=.003):       # u langs døren, v ut fra fronten
    o=box(u0,u1,-v1,-v0,z0,z1,m,bev);o.location=(hx,hy,0);o.rotation_euler=(0,0,-AP);return o
if DOR=='tre':
    hx,hy=HX+.002,fy
    for k in range(5):
        u0=max(0,k*.1158-.002+.0014);dor(u0,(k+1)*.1158-.002-.0014-(.001 if k==4 else 0),-.022,0,.010,1.0945,PL[(k*7+k*k)%4],0)
    dor(.002,.572,-.040,-.022,.03,1.07,BX)      # baksiden som holder plankene sammen
else:
    DW,Z0,Z1=.602,.025,1.035
    dor(0,DW,.002,.014,Z0,Z1,BI)
    for a in((0,.022,Z0,Z1),(DW-.022,DW,Z0,Z1),(.022,DW-.022,Z0,Z0+.022),(.022,DW-.022,Z1-.022,Z1)): dor(a[0],a[1],.002,.030,a[2],a[3],BI)
    SP=mat('speil','#eef1f0',.0,Metallic=1.)
    dor(.022,DW-.022,.014,.018,Z0+.022,Z1-.022,SP,0)
box(D0,D1,fy+.30,fy+.318,.006,.57,PL[3],0);box(D0-.016,D0,fy+.02,fy+.318,.006,.57,PL[3],0);box(D1,D1+.016,fy+.02,fy+.318,.006,.57,PL[3],0);box(D0-.016,D1+.016,fy+.02,fy+.33,.572,.59,BX,0)
# skrivebord, 50 dypt, 30 ute
KD=.455;BX=BX if V_=='A' else BX
if view!='2':
    box(D0+.005,D1-.005,fy-.015-KD,fy-.015,.595,.619,BX,.005)
    for x in(D0+.035,D1-.035):
        cyl((x,fy-KD+.02,.62),(x,fy-.035,1.10),.0055,SV);cyl((x,fy-KD+.02,.622),(x,fy-KD+.02,.645),.012,TAU)
else:
    box(D0+.005,D1-.005,fy-.05,fy-.028,.612,1.072,BX,.005)
    for x in(D0+.035,D1-.035): cyl((x,fy-.052,.98),(x,fy-.052,1.01),.012,TAU)
box(D0,D1,fy-.012,fy+.03,.57,.594,BX)
# stige av grener
sx0,sx1=HX+.665,HX+.975;sy=fy-.05;GR=GRX=mat('stål','#23282b',.45,Metallic=.6) if V_=='B' else BI
for x in(sx0,sx1): cyl((x,sy,.006),(x,sy,1.66),.022,GR,.018)
for z in(.25,.5,.75,1.0,1.24): cyl((sx0-.035,sy,z),(sx1+.035,sy,z),.017,GRX);surr(sx0,z,sy,.028,4);surr(sx1,z,sy,.028,4)
# liane langs kanten, med små blader, og hengende tau
def liane(P,r,m,bl=0,seed=1,sz=.075):
    q=random.Random(seed);cu=bpy.data.curves.new('l','CURVE');cu.dimensions='3D';cu.bevel_depth=r;sp=cu.splines.new('NURBS');sp.points.add(len(P)-1);sp.use_endpoint_u=True;sp.order_u=4
    for a,p in zip(sp.points,P): a.co=(*p,1)
    o=bpy.data.objects.new('l',cu);sc.collection.objects.link(o);cu.materials.append(m)
    for a,b in zip(P,P[1:]):
        for i in range(bl):
            t=q.random();p=[a[k]+(b[k]-a[k])*t for k in range(3)];blad('b',(p[0],p[1]-.012-q.random()*.02,p[2]),sz*q.uniform(.7,1.25),q.uniform(1.6,4.7),G[q.randint(0,2)],'xz',.0012,.2)
LN=mat('liane','#5d6b3c',.8)
# garderobe
gx0,gx1,gy0=X0+.006,X0+.508,Y1-.50
box(gx0,gx1,gy0+.02,Y1-.003,.006,2.0,WH);box(gx0+.002,gx1-.002,gy0,gy0+.019,.05,1.997,BI)
cyl((gx1-.07,gy0,1.02),(gx1-.07,gy0-.03,1.02),.014,LE)
# krakk/stol
cx,cy=(HX+1.53,fy-.60) if view=='1' else (HX+1.50,fy-.42)
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.165,depth=.028,location=(cx,cy,.36));o=bpy.context.object;o.data.materials.append(BX);q=o.modifiers.new('b','BEVEL');q.width=.008;q.segments=3
for a in(.8,2.36,3.93,5.5): cyl((cx+.12*math.cos(a),cy+.12*math.sin(a),.35),(cx+.17*math.cos(a),cy+.17*math.sin(a),.006),.013,BI,.011)
box(cx-.15,cx+.15,cy-.175,cy-.158,.50,.62,BX,.012)
for dx in(-.11,.11): cyl((cx+dx,cy-.13,.36),(cx+dx,cy-.166,.6),.011,BI)
if 0:
    px,py=X0+.36,Y1-.34;cyl((px,py,2.0),(px,py,2.13),.062,TE,.078)
    for a,(dx,L) in enumerate(((-.16,.42),(-.07,.62),(.03,.5),(.10,.75))): liane([(px,py,2.13),(px+dx*.5,py-.10,2.19),(px+dx,gy0-.03,2.06),(px+dx*1.1,gy0-.03,2.0-L*.4),(px+dx*1.2,gy0-.03,2.0-L)],.003,LN,7,30+a,.085)
    for a in range(9): blad('b',(px,py-.02-.003*a,2.12),.15,-1.3+a*.33,G[a%3],'xz',.0012,.3)
# hyller på vindusveggen
sh0,sh1=2.90,3.66
for z in(.84,1.07):
    box(X1-.155,X1-.002,sh0,sh1,z-.02,z,BI,.003)
    for y in(sh0+.10,sh1-.10): ror((X1-.012,y,z-.13),(X1-.012,y,z-.02),.009,BA[1],1);cyl((X1-.012,y,z-.12),(X1-.13,y,z-.022),.006,SV)
fa=['#2e4637','#e8dfca','#a8683f','#8d9a86','#d9cdb4','#1f2a24','#c9a36a'] if 0 else ['#4d6f6b','#e8e4da','#b98a6c','#8fa6a1','#d9d3c6','#2b3d3f','#c9b38a']
bm=[mat('bok%d'%i,c) for i,c in enumerate(fa)]
def bokrad(y,z,n,se):
    q=random.Random(se)
    for i in range(n): w=q.uniform(.014,.03);box(X1-.135,X1-.02,y,y+w-.001,z,z+q.uniform(.15,.20),bm[(i*3+se)%7],.0015);y+=w
    return y
def kopp(x,y,z):
    cyl((x,y,z),(x,y,z+.083),.032,TE)
    for i in range(5): cyl((x-.008+.005*i,y-.006+.004*(i%3),z+.013),(x-.03+.014*i,y-.02+.016*(i%3),z+.172),.0038,bm[(i*2)%7])
def kurv(y,z,r,h):
    for i in range(int(h/.012)):
        torus(r*(1+.12*i*.012/h),.0068,(X1-.082,y,z+.007+i*.012),'z',ST[i%3])
    cyl((X1-.082,y,z+.003),(X1-.082,y,z+h*.75),r*.96,ST[1])
bokrad(3.40,1.07,8,2);kurv(3.02,1.07,.06,.11);kurv(3.20,1.07,.05,.08)
bokrad(2.94,.84,9,4);kopp(X1-.08,3.27 if view=='2' else 3.55,.84) if view=='2' else None
if view=='2':
    for i,wd in enumerate((.2,.18,.17)): box(X1-.14,X1-.015,3.37,3.37+wd,.84+i*.022,.86+i*.022,bm[i],.002)
else:
    for i,wd in enumerate((.2,.18,.17)): box(D0+.12,D0+.12+wd,fy-.30,fy-.17,.619+i*.022,.639+i*.022,bm[i],.002)
    kopp(D1-.16,fy-.12,.619)
# teppe i hytta og på gulvet
pute(HX+.05,bx1-.06,fy+.345,Y1-.03,.006,.075,RU,.025);pute(HX+.05,D0-.03,fy+.05,fy+.36,.006,.075,RU,.025)
pute(HX+.62,HX+.95,Y1-.17,Y1-.04,.08,.36,TE,.05);pute(HX+.98,HX+1.32,Y1-.18,Y1-.04,.08,.38,TX,.05)
bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.36,depth=.014,location=(X0+.62,3.27,.013));bpy.context.object.data.materials.append(RU)
box(9.72,9.74,1.5,5.5,0,2.75,WH,0)
box(9.74,11.03,1.5,5.5,.0,.006,GU,0)
# lys
def area(p,sz,en,c,rot):
    l=bpy.data.lights.new('l','AREA');l.size=sz[0];l.shape='RECTANGLE';l.size_y=sz[1];l.energy=en;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=rot;sc.collection.objects.link(o);o.visible_camera=False;return o
area((14.0,3.725,1.75),(.95,.95),75,(.93,.97,1),(0,math.radians(80),0))
area((10.3,3.3,2.5),(.8,2),22,(1,.97,.92),(0,0,0))
area((12.3,3.35,2.68),(1.9,.8),17,(1,.95,.88),(0,0,0))
def pt(p,en,c,r=.04):
    l=bpy.data.lights.new('p','POINT');l.energy=en;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=p;sc.collection.objects.link(o)
area((12.0,3.6,2.9),(.9,1.0),7,(1,.95,.88),(math.pi,0,0))
for i in range(4): pt((HX+.35+.45*i,Y1-.1,1.03),1.6,(1,.72,.42))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.87,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.3
for o in bpy.data.objects:     # glassene skal ikke stoppe lyset, listene i lys bjørk
    for s in o.material_slots:
        if s.material and 'glas' in s.material.name.lower() and o.location.x>13.6: o.visible_shadow=False
V={'1':((12.375,-.2,1.36),(12.375,4.),38.2,0),'2':((11.11,2.90,1.55),(12.95,4.02),15,-.10),'4':((12.27,2.885,1.32),(12.0,3.75),16.5,-.20),'3':((13.46,2.89,1.50),(12.08,4.02),14.5,-.17)}[view]
c=bpy.data.cameras.new('k');c.lens=V[2];c.shift_y=V[3] if view!='1' else .177;c.sensor_fit='HORIZONTAL';c.clip_start={'1':3.09}.get(view,.02);o=bpy.data.objects.new('k',c);o.location=V[0];o.rotation_euler=(Vector((*V[1],V[0][2]))-Vector(V[0])).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.max_bounces=8
sc.render.resolution_x=W;sc.render.resolution_y=round(W*1.36) if view=='1' else W if view in '14' else W*9//16;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.9
import time;print('BYGD',time.process_time(),len(bpy.data.objects),flush=True);sc.render.filepath=ut;bpy.ops.render.render(write_still=True)
