import os
"""Det store soverommet, forslag 3. python sov3.py <ut.png> <bed|vest|plan|pult|sy|syinn> <bredde> <sampler>   Meter, husets koordinater."""
import bpy,sys,math,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector,Matrix
ut,view,W,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.open_mainfile(filepath='/tmp/sov/rom.blend')
import mobler as M
sc=bpy.context.scene
def tre(n,c1,c2,ax,s=1.):
    m=M.enkel(n,c1,.5);t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF']
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');k=[45*s]*3;k[ax]=1.6*s;mp.inputs['Scale'].default_value=k
    no=N.new('ShaderNodeTexNoise');no.inputs['Detail'].default_value=8;no.inputs['Distortion'].default_value=.6
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
    r.color_ramp.elements[0].color=M.lin(c2);r.color_ramp.elements[1].color=M.lin(c1)
    L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs[0]);L.new(no.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);return m
ASK=[tre(f'ask{i}','#e3cda6','#c9ad80',i) for i in range(3)]
GU=[tre(f'eik{i}',a,b,1) for i,(a,b) in enumerate((('#ddccb2','#c6ae8c'),('#d8c5a8','#bfa684'),('#e2d3bb','#cbb594')))]
BLAA=os.environ.get('BLAA','')   # 'vegg' = sengeveggen, 'alle' = alle veggene i soverommet
HV=M.enkel('hvit','#f4f2ec',.55);GIPS=M.enkel('gipshvit','#f4f3ee',.9);GRO=M.enkel('kalkgronn','#a9ad97',.95)
t=GRO.node_tree;b=t.nodes['Principled BSDF'];no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=7
r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=M.lin('#6b7c87' if BLAA else '#a0a58d');r.color_ramp.elements[1].color=M.lin('#82929c' if BLAA else '#b4b7a3')
g=t.nodes.new('ShaderNodeNewGeometry');t.links.new(g.outputs['Position'],no.inputs[0]);t.links.new(no.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
LIN=M.tyg('lin','#f1ece0',None,700);LIN2=M.tyg('lin2','#dfd5c2',None,700);OLI=M.tyg('oliven',*(('#73838d','#63727b') if BLAA else ('#868a70','#777b62')),500,.35);LEI=M.tyg('leire','#b08a72',None,700)
RUG=M.tyg('ull','#e2d9c7','#cfc3ab',220,.9);GA=M.gardinmat('gardin','#e9e1d1');MES=M.enkel('messing','#b8904f',.3,1);KER=[M.enkel('k%d'%i,c,.6) for i,c in enumerate(('#8b8f7b','#e6ddcc','#ab8570'))]
if BLAA=='alle':
    t=GIPS.node_tree;N=t.nodes;b=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');sn=N.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Position'],sp.inputs[0]);t.links.new(g.outputs['True Normal'],sn.inputs[0])
    def mt(op,a,v):
        m=N.new('ShaderNodeMath');m.operation=op;t.links.new(a,m.inputs[0])
        if isinstance(v,(int,float)): m.inputs[1].default_value=v
        else: t.links.new(v,m.inputs[1])
        return m.outputs[0]
    az=N.new('ShaderNodeMath');az.operation='ABSOLUTE';t.links.new(sn.outputs['Z'],az.inputs[0])
    k=mt('MULTIPLY',mt('GREATER_THAN',sp.outputs['Y'],2.2),mt('LESS_THAN',az.outputs[0],.2));mx=N.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(k,mx.inputs[0]);mx.inputs[6].default_value=M.lin('#f4f3ee');mx.inputs[7].default_value=M.lin('#a9b2b5');t.links.new(mx.outputs[2],b.inputs['Base Color'])
# dypere farger, samme som i gjesterommet (gjest7.py), og helt jevn farge paa sengeveggen
def ramp(m,a,b):
    q=next(n for n in m.node_tree.nodes if n.type=='VALTORGB').color_ramp.elements;q[0].color=M.lin(a);q[1].color=M.lin(b)
for m in ASK: ramp(m,'#bb9f76','#dac39b')
for m,(a,b) in zip(GU,(('#b8a68a','#d2c3a9'),('#b19e80','#cdbda0'),('#c0ae92','#d8cab1'))): ramp(m,a,b)
ramp(OLI,'#50616e','#5e707e');ramp(LEI,'#8f6c55','#8f6c55');ramp(LIN2,'#c6bba8','#c6bba8');ramp(RUG,'#aa9d88','#c8bda8')
VF=os.environ.get('VEGGFARGE','#687682');ramp(GRO,VF,VF)
# det som var tegnet: seng bort, doerer hvite, glass klart, gips hvit, groenn vegg bak sengen
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith('SG-')])
GL=M.klarglass()
for o in bpy.data.objects:   # koblingsbokser og innfelte armaturer i taket vises hvite
    if o.type=='MESH' and (o.name.split('.')[0].endswith('-DOSA') or o.name.startswith(('KT-L','BV-SV'))): o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(HV)
for o in bpy.data.objects:
    for s in o.material_slots:
        n=s.material.name if s.material else ''
        if n=='Glas' : s.link='OBJECT';s.material=GL;o.visible_shadow=False
        elif n=='Ventilationsdon': s.link='OBJECT';s.material=HV
        elif n=='Furu' and o.name.startswith('GD'): s.link='OBJECT';s.material=ASK[2] if os.environ.get('DORER')=='ask' else HV
        elif n in('Gips','Fönsterträ','Våtrumsfärg') : s.link='OBJECT';s.material=GIPS
        elif n=='Ask': s.link='OBJECT';s.material=ASK[2 if o.dimensions.z>max(o.dimensions.x,o.dimensions.y) else (0 if o.dimensions.x>o.dimensions.y else 1)]
YA,YB,XV=2.273,4.965,9.345
me=M.obj('gronnvegg',[(XV-.0015,YA,0),(XV-.0015,YB,0),(XV-.0015,YB,2.3605),(XV-.0015,YA,2.3605)],[(0,1,2,3)],GRO,False)
# gulv
rs=random.Random(5)
for x0,x1,y0,y1 in((2.62,4.63,3.725,5.9),(4.63,9.345,2.13,5.6),(4.63,9.175,.135,2.13)):
    x=x0;i=0
    while x<x1-.01:
        y=y0-rs.uniform(0,2)
        while y<y1:
            l=rs.choice([1.8,2.,2.2,2.4]);a,c=max(y,y0),min(y+l,y1)
            if c-a>.03: M.boks('gu',x+.0006,min(x+.185,x1)-.0006,a+.0006,c-.0006,-.008,.003,GU[rs.randint(0,2)],0)
            y+=l
        x+=.185
# sengegavl i ask fra vegg til vegg, 12 cm dyp, hylle oppaa
GX=XV-.12;n=24;d=(YB-YA)/n
M.boks('gavl',GX+.02,XV-.002,YA+.002,YB-.002,.0,1.07,ASK[2],0)
for i in range(n): M.boks('gavl',GX,GX+.02,YA+i*d+.0015,YA+(i+1)*d-.0015,.0,1.07,ASK[2],.003)
M.boks('gavl',GX-.012,XV-.002,YA+.002,YB-.002,1.07,1.095,ASK[1],.003)
# seng 160 x 200
ym=(YA+YB)/2;x0=GX-2.0;y0,y1=ym-.8,ym+.8
M.boks('ramme',x0-.025,GX,y0-.025,y1+.025,.14,.32,ASK[0],.004)
for x in(x0+.06,GX-.1):
    for y in(y0+.05,y1-.05): M.boks('bein',x-.025,x+.025,y-.025,y+.025,0,.14,ASK[2],.002)
def myk(x0,x1,y0,y1,z0,z1,m,b=.04):
    o=M.boks('myk',x0,x1,y0,y1,z0,z1,m,0);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=6
    for p in o.data.polygons:p.use_smooth=True
    return o
myk(x0,GX-.005,y0,y1,.30,.52,LIN,.05)
# dyne med myk overflate som henger over kantene
def dyne(x0,x1,z,m,ut=.05,fall=.20,th=.05,se=1,b=.012):
    q=random.Random(se);f=[(q.uniform(2,7),q.uniform(2,7),q.uniform(0,6)) for _ in range(6)];N,K=70,90;v=[];F=[];H=.8+ut
    for i in range(N+1):
        for j in range(K+1):
            s=-(H+fall)+2*(H+fall)*j/K;x=x0+(x1-x0)*i/N;a=min(abs(s),H);ned=max(0,abs(s)-H)
            yy=math.copysign(a+.02*math.sin(min(1,ned/.06)*1.57),s) if s else 0
            h=sum(math.sin(p*x*1.3+r_*s*1.1+w) for p,r_,w in f)/6
            k=max(0,(a-.74)/(H-.74)) ;zz=z+th*(1-k**3*.6)-ned+h*b*(1 if ned==0 else .3)
            e=min(i,N-i)/N*(x1-x0);zz-=.03*max(0,1-e/.04)**2
            v.append((x,ym+yy+(h*b*1.2 if ned>0 else 0),zz))
    for i in range(N):
        for j in range(K):k=i*(K+1)+j;F.append((k,k+K+1,k+K+2,k+1))
    o=M.obj('dyne',v,F,m);q_=o.modifiers.new('s','SOLIDIFY');q_.thickness=.025;return o
dyne(x0-.03,GX-.62,.53,LIN,th=.06);dyne(GX-.78,GX-.60,.578,LIN2,ut=.055,fall=.20,th=.05,se=3)
dyne(x0-.045,x0+.62,.56,OLI,ut=.07,fall=.26,th=.05,se=7,b=.016)
for sg in(-1,1):
    M.pute('p',(GX-.17,ym+sg*.40,.70),(.09,.35,.24),LIN,e=.4,rot=(0,.30,0));M.pute('p',(GX-.33,ym+sg*.40,.655),(.085,.33,.20),LIN2,e=.42,rot=(0,.42,0))
M.pute('p',(GX-.50,ym+.04,.655),(.065,.27,.16),LEI,e=.45,rot=(0,.5,.05))
# nattskap som henger paa gavlen, skuff i ask, messinglampe paa gavlen
for sg in(-1,1):
    yc=(YA+y0-.025)/2 if sg<0 else (YB+y1+.025)/2
    M.boks('natt',GX-.34,GX,yc-.215,yc+.215,.40,.55,ASK[1],.004);M.boks('nattf',GX-.356,GX-.341,yc-.212,yc+.212,.403,.547,ASK[1],.003)
    M.boks('grep',GX-.358,GX-.354,yc-.05,yc+.05,.528,.547,M.enkel('morkgrep','#6f5b40',.8),0)
    M.stang('la',(GX-.001,yc+sg*-.06,.93),(GX-.022,yc+sg*-.06,.93),.032,.032,MES,32);M.rad('la',[(GX-.02,yc-sg*.06,.93),(GX-.10,yc-sg*.06,.94),(GX-.12,yc-sg*.06,1.0),(GX-.12,yc-sg*.06,1.10)],.005,MES)
    M.dreid('la',[(.030,.12),(.034,.115),(.072,0),(.070,0),(.030,.113)],M.enkel('lampehvit','#efe9dc',.5),(GX-.12,yc-sg*.06,1.04),48)
    l=bpy.data.lights.new('l','POINT');l.energy=3.2;l.color=(1,.72,.45);l.shadow_soft_size=.03;o=bpy.data.objects.new('l',l);o.location=(GX-.12,yc-sg*.06,1.075);sc.collection.objects.link(o)
yl=(YA+y0)/2;yr=(YB+y1)/2
for i,(c,w) in enumerate((('#8b8f7b',.15),('#e6dfd0',.135))): M.boks('bok',GX-.27,GX-.27+w,yr-.10,yr+.10,.55+i*.022,.571+i*.022,M.enkel('bok%d'%i,c,.8),.002)
M.vase(GX-.22,yl-.08,.55,KER[1],.09,.04,2)
# paa hylla
def grupp(fn,Mx):
    f=set(bpy.data.objects);fn()
    for o in set(bpy.data.objects)-f:o.matrix_world=Mx@o.matrix_basis
GULL=M.enkel('gull','#c9a25c',.32);GULL.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9
def bildemat(f):
    m=bpy.data.materials.new('mot');m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.6;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/tmp/sov/'+f);n.links.new(t.outputs[0],p.inputs['Base Color']);return m
def bilde(y,z0,b,h,f,ramme,aapn,x=None,len_=0.,bunn=.125,fb=.016):
    """Ramme b x h med passepartout, aapning aapn (b,h). Henger flatt paa veggen, eller lener seg naar x er satt."""
    def lag():
        M.boks('kb',-b/2+.004,b/2-.004,-.016,-.001,.004,h-.004,M.enkel('pp','#f4f2ec',.9),0)
        for q in((-b/2,b/2,0,fb),(-b/2,b/2,h-fb,h),(-b/2,-b/2+fb,fb,h-fb),(b/2-fb,b/2,fb,h-fb)): M.boks('kr',q[0],q[1],-.026,0,q[2],q[3],ramme,.002)
        w,g=aapn;o=M.obj('km',[(-w/2,-.0168,bunn),(w/2,-.0168,bunn),(w/2,-.0168,bunn+g),(-w/2,-.0168,bunn+g)],[(0,1,2,3)],bildemat(f),False)
        uv=o.data.uv_layers.new(name='u') if not o.data.uv_layers else o.data.uv_layers[0]
        for l_,c_ in zip(o.data.loops,((0,0),(1,0),(1,1),(0,1))): uv.data[l_.index].uv=c_
    grupp(lag,Matrix.Translation((x if x else XV-.002,y,z0))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(-len_,4,'X'))
KU_=os.environ.get('KUNST','rad')
if KU_=='rad':      # tre like rammer, hennes i midten
    for k,f in((-1,'k_sand.png'),(0,'k_hennes.png'),(1,'k_gronn.png')): bilde(ym-k*.46,1.30,.40,.50,f,GULL,(.21,.2825))
    M.vase(XV-.065,ym+.98,1.096,KER[0],.13,.05,0);M.vase(XV-.065,ym+.86,1.096,KER[1],.08,.045,1)
else:               # paa hyllen: stort landskap i ask bak, hennes foran, gren i vase
    bilde(ym+.13,1.096,.86,.62,'k_bred.png',ASK[1],(.70,.46),XV-.045,.07,.08,.018)
    bilde(ym-.33,1.096,.40,.50,'k_hennes.png',GULL,(.21,.2825),XV-.088,.07)
    M.vase(XV-.065,ym+.78,1.096,KER[0],.20,.05,0);M.kvist(XV-.065,ym+.78,1.27,M.enkel('kvist','#6b5138',.8),M.enkel('blad','#7c8a5c',.7),.36,5,4);M.vase(XV-.065,ym-.66,1.096,KER[1],.09,.05,1)
# teppe 170 x 240, fri av garderobedoerene
M.boks('teppe',7.17,8.87,ym-1.2,ym+1.2,.003,.016,RUG,.005)
# garderobe: freste askegrep
for a,bb in((5.568,1),(6.647,1)):
    for s in(-1,1): xx=a+.001+s*.045;M.boks('grep',xx-.011,xx+.011,YB-.026,YB-.001,.95,1.25,ASK[2],.005)
# hjoernet ved doeren: skrivebord 130 x 60 med pc-skjerm, stol og hylle
K0,K1=3.80,5.10;KX=2.622;yc=(K0+K1)/2
M.boks('pult',KX,KX+.60,K0,K1,.705,.73,ASK[1],.004)
M.boks('pult',KX+.02,KX+.56,K1-.40,K1-.03,.585,.703,ASK[1],.003);M.boks('pultf',KX+.561,KX+.578,K1-.398,K1-.032,.588,.700,HV,.002);M.boks('pultg',KX+.578,KX+.594,K1-.27,K1-.16,.672,.688,ASK[1],.003)
for x in(KX+.05,KX+.54):
    for y in(K0+.05,K1-.05): M.stang('pb',(x,y,0),(x,y,.705),.014,.021,ASK[2])
SO=M.enkel('skjermramme','#26282a',.4);SB=M.enkel('skjermbilde','#9fb0ae',.25);q=SB.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=M.lin('#a9bab6');q.inputs['Emission Strength'].default_value=.35
M.boks('skjerm',KX+.13,KX+.155,yc-.305,yc+.305,.86,1.215,SO,.006);M.boks('skjermb',KX+.155,KX+.1565,yc-.297,yc+.297,.869,1.207,SB,0)
M.boks('fot',KX+.10,KX+.13,yc-.03,yc+.03,.74,1.0,SO,.004);M.boks('fot',KX+.05,KX+.25,yc-.12,yc+.12,.731,.741,SO,.003)
M.boks('tast',KX+.34,KX+.46,yc-.20,yc+.14,.731,.743,HV,.003);M.pute('mus',(KX+.40,yc+.24,.743),(.05,.03,.014),HV,e=.7)
M.stol(KX+.86,yc,math.pi/2,ASK[2],LIN2)
# to hyller: 1,42 og 1,80 m over gulvet (skjermen er 1,215 hoey)
for z in(1.42,1.80): M.boks('hylle',KX,KX+.20,K0+.1,K1-.1,z,z+.022,ASK[1],.003)
def bk(y,z,l,seed,pal):
    f=set(bpy.data.objects);M.boker(0,0,z+.0225,l,'y',pal,seed,.16)
    for o in set(bpy.data.objects)-f:o.matrix_world=Matrix.Translation((KX+.02,y,0))@o.matrix_basis
PAL=['#8b8f7b','#ab8570','#e6dfd0','#d8d0c0','#c4b498']
bk(K0+.18,1.42,.34,3,PAL);bk(K0+.72,1.80,.30,9,PAL)
M.vase(KX+.1,K1-.35,1.442,KER[1],.13,.055,2);M.vase(KX+.1,K1-.48,1.442,KER[2],.09,.04,1)
M.vase(KX+.1,K0+.32,1.822,KER[1],.20,.06,0);M.kvist(KX+.1,K0+.32,1.99,M.enkel('kvist','#6b5138',.8),M.enkel('blad','#7c8a5c',.7),.30,5,8);M.vase(KX+.12,K0+.12,.73,KER[2],.10,.04,2)
# gardin foran glassdoeren: listen er festet i veggen, helt oppe i hjoernet mot taket. Ingen gardin mot syrommet
ZS=2.40
M.boks('list',4.635+.035,4.635+.056,1.72,3.71,ZS,ZS+.04,ASK[1],.002)
for y in(1.80,2.2,2.6,3.0,3.4,3.65): M.stang('list',(4.634,y,ZS+.02),(4.672,y,ZS+.02),.005,.005,ASK[1])
M.gardin(4.71,3.10,4.71,3.70,.012,ZS,GA,8,.035)
import syrom17;syrom17.bygg(M,ASK,HV,LIN,LIN2,OLI,LEI,KER,MES,GU)
# globen lyser svakt
OP=M.enkel('opal2','#fff8ec',.4);q=OP.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=M.lin('#ffe6c2');q.inputs['Emission Strength'].default_value=.9
for o in bpy.data.objects:
    if o.name.startswith('SV-L01-LINS'): o.data.materials.clear();o.data.materials.append(OP)
# Nordlux Grant 25 som i barnrommet: opalglass og messing
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith(('SV-L01-TAKKOPP','SV-L01-SLADD','SV-L01-KAPA','SV-L01-DOSA'))])
gx,gy=7.0425,3.425;M.stang('gr',(gx,gy,2.342),(gx,gy,2.40),.036,.030,MES,40);M.stang('gr',(gx,gy,2.40),(gx,gy,3.66),.0025,.0025,HV,10);M.stang('gr',(gx,gy,3.635),(gx,gy,3.70),.05,.05,MES,40)
M.landskap()
M.boks('avsats',.2,4.38,-.3,3.45,-.95,-.50,M.enkel('granitt','#a8a29a',.9),.01);M.boks('trinn',3.55,4.39,1.75,3.3,-.25,-.21,M.enkel('trinn','#b9ab95',.8),.004)
# lys
def area(p,sz,en,rot,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=en;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=rot;sc.collection.objects.link(o);o.visible_camera=False;o.visible_glossy=False
D=(.95,.98,1)
area((4.25,2.52,1.15),(2,.95),85,(0,math.radians(-88),0),D);area((3.27,3.3,1.1),(.5,2),38,(math.radians(88),0,0),D)
for x in(5.61,7.01): area((x,-.25,1.6),(.9,.9),38,(math.radians(85),0,0),D)
area((5.9,3.6,3.2),(1.2,1.4),16,(0,0,0),(1,.96,.9));area((3.7,5.4,2.3),(.6,.5),5,(0,0,0),(1,.96,.9))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.72,.85,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.6
su=bpy.data.lights.new('sol','SUN');su.energy=1.7;su.angle=.01;su.color=(1,.93,.82);o=bpy.data.objects.new('sol',su);o.rotation_euler=Vector((.75,.30,-.55)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
V={'fk':((7.35,1.72,1.58),(8.10,.15,1.5),22),'tak':((5.55,.40,1.75),(8.1,1.85,1.6),16),'utt':((6.72,1.12,1.50),(6.44,.15,.8),24),'st2':((4.95,3.45,1.60),(6.85,1.45,1.0),22),'st3':((5.05,1.05,1.60),(7.3,1.85,1.0),22),'kunst':((6.45,3.72,1.52),(9.3,3.62,1.3),27),'stryk':((6.45,1.02,1.62),(8.95,1.40,1.0),24),'kab':((7.16,1.05,1.36),(6.70,.15,.8),24),'sml':((6.05,2.95,1.66),(5.98,.2,.8),23),'pult2':((4.66,4.80,1.55),(2.62,4.40,1.0),13.5),'fakk':((7.05,1.12,1.45),(9.0,1.42,1.0),22),'inn':((3.85,5.78,1.60),(6.75,1.5,1.2),25),'sy':((4.72,1.80,1.55),(9.0,.72,1.2),17),'syinn':((5.95,4.88,1.50),(5.75,.2,1.2),21),'sy2':((4.70,1.02,1.64),(8.6,1.10,1.2),16),'sy3':((4.70,1.45,1.64),(8.6,.95,1.2),16),'pult':((4.66,4.80,1.50),(2.62,4.36,1.0),15),'apning':((5.60,4.88,1.55),(5.85,1.9,1.5),19),'bed':((4.72,3.98,1.50),(9.3,3.56,.98),16.5),'vest':((8.95,3.70,1.45),(4.3,3.72,.95),19),'plan':((6.0,3.0,9),(6.0,3.0001,0),30)}
a,b,f=V[view];c=bpy.data.cameras.new('k');c.lens=f;c.clip_start=.02 if view!='plan' else 6.85
o=bpy.data.objects.new('k',c);o.location=a
if view=='plan':o.rotation_euler=(0,0,0)
else:
    o.rotation_euler=(Vector((b[0],b[1],a[2]))-Vector(a)).to_track_quat('-Z','Y').to_euler();c.shift_y={'fk':-.02,'tak':.07,'utt':-.42,'st2':-.10,'st3':-.10,'kunst':-.06,'stryk':-.13,'apning':.06,'pult':-.06,'sy':-.07,'syinn':.04,'sml':-.30,'kab':-.28,'pult2':.02,'fakk':-.06,'inn':-.03,'sy2':-.05,'sy3':-.05}.get(view,-.085)
sc.collection.objects.link(o);sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.max_bounces=8
sc.render.resolution_x=W;sc.render.resolution_y=W if view=='apning' else W*9//16;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure={'fk':.5,'tak':.6,'utt':.5,'st2':.6,'st3':.6,'kunst':.75,'stryk':.6,'kab':.5,'sml':.6,'pult2':.65,'fakk':.6,'inn':.55,'sy':.5,'syinn':.55,'sy2':.5,'sy3':.5,'pult':.7,'apning':.55,'bed':.75,'vest':.45,'plan':.7}[view]-.35
if os.environ.get('UT'):
    u=[float(v) for v in os.environ['UT'].split(',')];sc.render.use_border=True;sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=u
sc.render.filepath=ut;bpy.ops.render.render(write_still=True)
