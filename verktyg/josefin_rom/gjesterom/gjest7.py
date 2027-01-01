"""Gjesterommet, forslag 7, dypere farger (FARGE=gammel gir fargene i forslag 6, EKS = eksponering), langvegg i sand uten groent (PANEL=1 gir askepanel langs sengen; BLA=tekstil eller vegg), hvite vegger (VEGG=sand gir sandfargen), garderobe til taket i ask (SKAP=hvit gir hvit). python gjest7.py <ut.png> <inn|ut|vegg|tegnet|plan> <bredde> <sampler>   Meter, husets koordinater.
Trenger /tmp/gj/rom.blend fra prep.py."""
import bpy,sys,math,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector,Matrix
ut,view,W,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);TEGN=view=='tegnet';GARD=os.environ.get('GARD','B')   # A: garderober fra vegg til vegg, B: garderobe og aapen plass
bpy.ops.wm.open_mainfile(filepath='/tmp/gj/rom.blend')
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
GU=[tre(f'eik{i}',a,b,0) for i,(a,b) in enumerate((('#ddccb2','#c6ae8c'),('#d8c5a8','#bfa684'),('#e2d3bb','#cbb594')))]
HV=M.enkel('hvit','#f4f2ec',.55);GIPS=M.enkel('gipshvit','#f4f3ee',.9);SAND=M.enkel('sand','#cdbda3',.95)
t=SAND.node_tree;b=t.nodes['Principled BSDF'];no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=7
r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=M.lin('#c6b598');r.color_ramp.elements[1].color=M.lin('#d5c7af')
g=t.nodes.new('ShaderNodeNewGeometry');t.links.new(g.outputs['Position'],no.inputs[0]);t.links.new(no.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
LIN=M.tyg('lin','#f1ece0',None,700);LIN2=M.tyg('lin2','#dfd5c2',None,700);OLI=M.tyg('teppefarge',*{'tekstil':('#7e93a5','#6f8496')}.get(os.environ.get('BLA'),('#b39b7d','#a28a6c')),500,.35);LEI=M.tyg('leire','#b08a72' if not os.environ.get('BLA') else '#c9b394',None,700)
RUG=M.tyg('ull','#d9ceb8','#c3b598',220,.9);GA=M.gardinmat('gardin','#e9e1d1');MES=M.enkel('messing','#b8904f',.3,1);KER=[M.enkel('k%d'%i,c,.6) for i,c in enumerate(('#c9b79c','#e6ddcc','#ab8570'))]
GL=M.klarglass()
for o in bpy.data.objects:
    for s in o.material_slots:
        n=s.material.name if s.material else ''
        if n=='Glas': s.link='OBJECT';s.material=GL;o.visible_shadow=False
        elif n=='Ventilationsdon': s.link='OBJECT';s.material=HV
        elif n in('Gips','Fönsterträ'): s.link='OBJECT';s.material=GIPS
        elif n=='Ask': s.link='OBJECT';s.material=ASK[2 if o.dimensions.z>max(o.dimensions.x,o.dimensions.y) else (0 if o.dimensions.x>o.dimensions.y else 1)]
bpy.data.batch_remove([o for o in bpy.data.objects if o.name.startswith('SL-DD1')])
DYP=os.environ.get('FARGE')!='gammel'
if DYP:
    def ramp(m,a,b):
        q=next(n for n in m.node_tree.nodes if n.type=='VALTORGB').color_ramp.elements;q[0].color=M.lin(a);q[1].color=M.lin(b)
    ramp(SAND,'#ab9e8a','#b8ac99')
    for m in ASK: ramp(m,'#bb9f76','#dac39b')
    for m,(a,b) in zip(GU,(('#b8a68a','#d2c3a9'),('#b19e80','#cdbda0'),('#c0ae92','#d8cab1'))): ramp(m,a,b)
    ramp(OLI,'#50616e','#5e707e');ramp(LEI,'#8f6c55','#8f6c55');ramp(LIN2,'#c6bba8','#c6bba8');ramp(RUG,'#aa9d88','#c8bda8')
X0,X1,Y0,Y1=9.465,13.675,1.135,2.735;MX=11.655
def myk(x0,x1,y0,y1,z0,z1,m,b=.04):
    o=M.boks('myk',x0,x1,y0,y1,z0,z1,m,0);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=6
    for p in o.data.polygons:p.use_smooth=True
    return o
def gulv(x0,x1,y0,y1,rs):
    y=y0
    while y<y1-.01:
        x=x0-rs.uniform(0,2)
        while x<x1:
            l=rs.choice([1.8,2.,2.2,2.4]);a,c=max(x,x0),min(x+l,x1)
            if c-a>.03: M.boks('gu',a+.0006,c-.0006,y+.0006,min(y+.185,y1)-.0006,-.008,.003,GU[rs.randint(0,2)],0)
            x+=l
        y+=.185
def innred():
    gulv(X0,X1,Y0,Y1,random.Random(5));gulv(9.465,10.955,2.735,6.4,random.Random(6))
    # sovedelen i sand: veggene og skraataket fra moenet til vinduet
    e=.0015
    def fl(v):
        if os.environ.get('VEGG')=='sand': M.obj('sand',v,[tuple(range(len(v)))],SAND,False)
    tak=lambda x:3.625-(x-MX)*(3.625-2.459)/(X1-MX)
    for x0,x1,z0,z1 in((MX,12.105,0,2.45),(13.075,X1,0,2.45),(12.105,13.075,0,1.112),(12.105,13.075,2.086,2.45)): fl([(x0,Y0+e,z0),(x1,Y0+e,z0),(x1,Y0+e,z1),(x0,Y0+e,z1)])
    for y in(Y0+e,Y1-e):
        fl([(MX,y,2.45 if y<2 else 0),(X1,y,2.45 if y<2 else 0),(X1,y,tak(X1)),(MX,y,tak(MX))])
    for y0,y1,z0,z1 in((Y0,1.64,0,2.47),(2.41,Y1,0,2.47),(1.64,2.41,0,1.312),(1.64,2.41,2.086,2.47)): fl([(X1-e,y0,z0),(X1-e,y1,z0),(X1-e,y1,z1),(X1-e,y0,z1)])
    fl([(MX,Y0,tak(MX)-.022),(X1,Y0,tak(X1)-.022+.014),(X1,Y1,tak(X1)-.022+.014),(MX,Y1,tak(MX)-.022)])
    # plattformseng fra vegg til vegg, madrass 140 x 200, avsats 16 cm mot det store vinduet
    BX=11.482;MY=Y0;ZP=.42
    M.boks('front',BX+.022,BX+.04,Y0+.002,Y1-.002,0,ZP,ASK[1],0)
    M.boks('sokkel',BX+.02,BX+.03,Y0+.002,Y1-.002,0,.03,M.enkel('skygge','#8c7a5e',.8),0)
    for a,c in((Y0+.004,(Y0+Y1)/2-.0015),((Y0+Y1)/2+.0015,Y1-.004)):
        M.boks('skuff',BX,BX+.02,a,c,.03,ZP-.022,ASK[1],.002);m=(a+c)/2
        M.boks('grep',BX-.002,BX+.004,m-.09,m+.09,ZP-.05,ZP-.024,M.enkel('morkgrep','#6f5b40',.8),0)
    M.boks('topp',BX-.004,X1-.15,Y0+.002,Y1-.002,ZP-.02,ZP,ASK[0],.003)
    # gavl
    GX=X1-.15;HG=1.18;n=14;d=(Y1-Y0-.004)/n
    for i in range(n): M.boks('gavl',GX,X1-.002,Y0+.002+i*d+.0012,Y0+.002+(i+1)*d-.0012,ZP,HG,ASK[2],.003)
    M.boks('gavl',GX-.008,X1-.002,Y0+.002,Y1-.002,HG,HG+.022,ASK[1],.003)
    x0=GX-2.0;ym=MY+.80
    myk(x0,GX-.004,MY+.004,MY+1.596,ZP+.002,ZP+.20,LIN,.045)
    def dyne(x0,x1,z,m,fall,th=.05,se=1,b=.012,sid=.788):
        q=random.Random(se);f=[(q.uniform(2,7),q.uniform(2,7),q.uniform(0,6)) for _ in range(6)];N,K=80,70;v=[];F=[];L=x1-x0
        for i in range(N+1):      # henger bare over fotenden
            u=(L+fall)*i/N;ned=max(0,fall-u);x=x0+max(0,u-fall)-.025*math.sin(min(1,ned/.06)*1.57)
            for j in range(K+1):
                s=-sid+2*sid*j/K;h=sum(math.sin(p*x*1.3+r_*s*1.1+w) for p,r_,w in f)/6
                k=max(0,(abs(s)-sid+.08)/.08);zz=z+th*(1-k**2*.8)-ned+h*b*(1 if ned==0 else .3)
                zz-=.03*max(0,1-(N-i)/N*(L+fall)/.05)**2
                v.append((x-(h*b if ned>0 else 0),ym+s,zz))
        for i in range(N):
            for j in range(K):k=i*(K+1)+j;F.append((k,k+K+1,k+K+2,k+1))
        o=M.obj('dyne',v,F,m);q_=o.modifiers.new('s','SOLIDIFY');q_.thickness=.022
    dyne(x0,GX-.60,.63,LIN,.17,th=.06);dyne(GX-.78,GX-.58,.685,LIN2,0,th=.04,se=3)
    dyne(x0-.012,x0+.60,.66,OLI,.215,th=.05,se=7,b=.015,sid=.786)
    for sg in(-1,1):
        M.pute('p',(GX-.14,ym+sg*.385,.82),(.09,.34,.22),LIN,e=.4,rot=(0,.30,0));M.pute('p',(GX-.30,ym+sg*.385,.765),(.08,.32,.19),LIN2,e=.42,rot=(0,.42,0))
    M.pute('p',(GX-.46,ym+.03,.76),(.06,.25,.15),LEI,e=.45,rot=(0,.5,.04))
    WX=X1-.002
    for y in(Y0+.25,Y1-.16):    # leselamper paa veggen over gavlhyllen
        M.stang('la',(WX,y,1.50),(WX-.022,y,1.50),.030,.030,MES,32);M.rad('la',[(WX-.02,y,1.50),(WX-.10,y,1.51),(WX-.12,y,1.56),(WX-.12,y,1.65)],.005,MES)
        M.dreid('la',[(.030,.11),(.033,.105),(.064,0),(.062,0),(.030,.103)],M.enkel('lampehvit','#efe9dc',.5),(WX-.12,y,1.58),48)
        l=bpy.data.lights.new('l','POINT');l.energy=2.2;l.color=(1,.72,.45);l.shadow_soft_size=.03;o=bpy.data.objects.new('l',l);o.location=(WX-.12,y,1.61);sc.collection.objects.link(o)
    KZ=1.31
    for y in(Y0+.25,Y1-.16):    # dobbel stikkontakt i veggen under hver leselampe, rett over gavlhyllen
        M.boks('ktk',X1-.011,X1-.001,y-.076,y+.076,KZ-.04,KZ+.04,HV,.004)
        for q in(-.036,.036):
            M.stang('ktkh',(X1-.0115,y+q,KZ),(X1-.0111,y+q,KZ),.021,.021,M.enkel('kthull','#d9d6cc',.6),32)
            for h in(-.0095,.0095): M.stang('ktkp',(X1-.0121,y+q+h,KZ),(X1-.0116,y+q+h,KZ),.0027,.0027,M.enkel('ktsvart','#33322e',.7),12)
    HZ=HG+.022
    for i,(c,w,q) in enumerate((('#a98f74',.18,.12),('#e6dfd0',.16,.11))): M.boks('bok',X1-.135,X1-.135+q,Y0+.34,Y0+.34+w,HZ+i*.022,HZ+.021+i*.022,M.enkel('bok%d'%i,c,.8),.002)
    M.vase(X1-.075,Y0+.10,HZ,KER[1],.05,.033,2);M.vase(X1-.07,ym+.03,HZ,KER[2],.06,.04,1)
    M.vase(X1-.075,ym+.30,HZ,KER[0],.10,.035,0);M.kvist(X1-.075,ym+.30,HZ+.08,M.enkel('kvist','#6b5138',.8),M.enkel('blad','#b59c74',.7),.18,4,4)
    SKM=HV if os.environ.get('SKAP')=='hvit' else ASK[2];GRM=M.enkel('morkgrep','#6f5b40',.8)
    # garderober paa den innerste veggen, 50 dypt, til taket: underskap til 2,10, overskap over
    D=X0+.50;HGA=2.10
    def skap(a,c,nd):
        M.boks('skap',X0+.002,D-.022,a,c,.06,HGA,SKM,.002);M.boks('skapsokkel',X0+.002,D-.05,a,c,0,.06,SKM,0);w=(c-a)/nd
        for k in range(nd):
            M.boks('skapdor',D-.02,D,a+k*w+.0015,a+(k+1)*w-.0015,.062,HGA-.002,SKM,.002)
            g=a+(k+1)*w-.045 if k%2==0 else a+k*w+.045
            M.boks('skapgrep',D-.001,D+.003,g-.011,g+.011,.98,1.26,GRM,0)
    # overskap: toppen foelger skraataket
    ct=lambda x:2.361+(x-X0)*.5774
    a,c,f=Y0+.003,Y1-.003,D-.022
    P=[(x,y,z) for y in(a,c) for x,z in((X0+.002,HGA),(f,HGA),(f,ct(f)-.003),(X0+.002,ct(X0)-.003))]
    M.obj('overskap',P,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],SKM,False)
    M.boks('list2',f,D-.006,a,c,2.604,2.638,SKM,0)
    kol=[Y0+.004+k*(Y1-Y0-.008)/4 for k in range(5)] if GARD=='A' else [Y0+.004,Y0+.467,Y0+.93,Y1-.004]
    for k in range(len(kol)-1):
        M.boks('overdor',D-.02,D,kol[k]+.0015,kol[k+1]-.0015,HGA+.002,2.601,SKM,.002)
        g=kol[k+1]-.045 if k%2==0 and not(GARD=='B' and k==2) else kol[k]+.045
        M.boks('skapgrep',D-.001,D+.003,g-.011,g+.011,HGA+.04,HGA+.16,GRM,0)
    if GARD=='A':
        skap(Y0+.004,Y1-.004,4)
    else:
        C=Y0+.93;skap(Y0+.004,C,2)
        M.boks('skapside',X0+.002,D,C,C+.018,0,HGA,ASK[2],.002)
        M.boks('benk',X0+.002,D-.01,C+.019,Y1-.002,.42,.45,ASK[1],.004)
        M.boks('list',X0+.002,X0+.020,C+.019,Y1-.002,1.60,1.67,ASK[1],.003)
        for k in range(4): y=C+.11+k*(Y1-C-.20)/3;M.stang('kn',(X0+.018,y,1.635),(X0+.078,y,1.652),.009,.011,ASK[0],16)
        M.gardin(X0+.085,C+.10,X0+.085,C+.27,1.00,1.64,LIN2,2,.016);M.gardin(X0+.085,C+.38,X0+.085,C+.54,1.05,1.64,OLI,2,.016)
        for k,(c,h) in enumerate(((LIN,.07),(OLI,.06),(LIN2,.06))): myk(X0+.10,X0+.38,C+.16,C+.52,.452+sum((.07,.06,.06)[:k]),.452+sum((.07,.06,.06)[:k+1]),c,.022)
        M.boks('kurv',X0+.06,X0+.42,C+.08,C+.60,.01,.26,RUG,.03)
    # smal hylle og rundt speil mellom vinduene, krakk under
    hx=11.24
    M.dreid('speil',[(.0005,.006),(.245,.006),(.246,.018),(.262,.018),(.264,.0),(.0005,0)],ASK[0],(0,0,0),96).matrix_world=Matrix.Translation((hx,Y0+.002,1.50))@Matrix.Rotation(-math.pi/2,4,'X')
    M.dreid('speilglass',[(.0005,0),(.244,0)],M.enkel('speilm','#f2f4f3',.02,1),(0,0,0),96).matrix_world=Matrix.Translation((hx,Y0+.0095,1.50))@Matrix.Rotation(-math.pi/2,4,'X')
    hx=11.16
    M.dreid('krakk',[(.0005,.45),(.16,.45),(.165,.445),(.165,.422),(.16,.418),(.0005,.418)],ASK[0],(hx,Y0+.20,0),64)
    for a in range(3): a=a*2.094+.5;M.stang('krakk',(hx+.10*math.cos(a),Y0+.20+.10*math.sin(a),.42),(hx+.145*math.cos(a),Y0+.20+.145*math.sin(a),0),.014,.011,ASK[2])
    # hele langveggen i sand, med hull for skyvedoeren
    def sand(v): M.obj('sandvegg',v,[tuple(range(len(v)))],SAND,False)
    if os.environ.get('BLA')=='vegg':
        q=SAND.node_tree.nodes['Color Ramp'].color_ramp.elements;q[0].color=M.lin('#8799a7');q[1].color=M.lin('#96a7b3')
    yv=Y1-.0016;zt=lambda x:min(2.361+(x-X0)*.5774,3.625-(x-MX)*(3.625-2.459)/(X1-MX))
    sand([(X0,yv,0),(9.964,yv,0),(9.964,yv,zt(9.964)),(X0,yv,zt(X0))]);sand([(9.964,yv,2.101),(10.691,yv,2.101),(10.691,yv,zt(10.691)),(9.964,yv,zt(9.964))])
    sand([(10.691,yv,0),(X1,yv,0),(X1,yv,zt(X1)),(MX,yv,3.625),(10.691,yv,zt(10.691))])
    if os.environ.get('PANEL'):      # askepanel i gavlens hoeyde langs sengen, over madrassen
        a,c=11.482,X1-.15;n=round((c-a)/.1146);d=(c-a)/n
        for k in range(n): M.boks('panel',a+k*d+.0012,a+(k+1)*d-.0012,Y1-.020,Y1-.002,.60,1.18,ASK[2],.003)
        M.boks('panel',a,c,Y1-.060,Y1-.002,1.18,1.202,ASK[0],.003)
        for q in bpy.data.objects:
            if q.name.startswith(('SL-B1-RAM','SL-B1-VIPPA')): q.matrix_world=Matrix.Translation((0,-.019,0))@q.matrix_world
    # loeper og gardiner
    M.boks('teppe',10.10,11.36,1.60,2.30,.003,.014,RUG,.005)
    # rullegardiner i vindusnisjene, trukket litt ned. Ingen gardiner
    RG=M.gardinmat('rullegardin','#ece5d6')
    for a,c in((10.277,10.803),(12.127,13.053)):
        M.boks('rull',a,c,1.082,1.128,2.018,2.063,HV,.008);M.boks('duk',a+.012,c-.012,1.100,1.1015,1.84,2.03,RG,0);M.boks('dlist',a+.012,c-.012,1.095,1.107,1.822,1.842,ASK[0],.003)
    M.boks('rull',13.682,13.728,1.662,2.388,2.018,2.063,HV,.008);M.boks('duk',13.708,13.7095,1.674,2.376,1.92,2.03,RG,0);M.boks('dlist',13.702,13.714,1.674,2.376,1.902,1.922,ASK[1],.003)
if not TEGN: innred()
# gangen utenfor: lukket vegg og barnrommets doer, saa kuttet i husmodellen ikke vises
M.boks('gang',10.945,10.953,2.875,6.4,0,3.3,GIPS,0);M.boks('gangdor',10.935,10.944,2.877,3.65,.005,2.08,ASK[2],0);M.boks('gangende',9.3,11.0,6.4,6.42,0,3.3,GIPS,0)
M.landskap()
def area(p,sz,en,rot,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=en;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=rot;sc.collection.objects.link(o);o.visible_camera=False;o.visible_glossy=False
D=(.95,.98,1)
area((12.59,.80,1.65),(.95,.95),34,(math.radians(85),0,0),D);area((10.54,.80,1.1),(.55,2),26,(math.radians(88),0,0),D);area((14.0,2.02,1.72),(.75,.75),22,(0,math.radians(86),0),D)
area((11.65,1.93,3.45),(.25,1.2),9,(0,0,0),(1,.96,.9));area((10.3,3.6,2.3),(.6,1.2),9,(0,0,0),(1,.96,.9))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.72,.85,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.6
su=bpy.data.lights.new('sol','SUN');su.energy=1.7;su.angle=.01;su.color=(1,.93,.82);o=bpy.data.objects.new('sol',su);o.rotation_euler=Vector((.35,.75,-.50)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
V={'vegg':((10.80,1.42,1.55),(12.75,2.60,1.55),18.5,-.05),'inn':((9.98,2.05,1.55),(13.6,1.90,1.5),17.5,-.02),'tegnet':((9.55,2.05,1.50),(13.6,1.90,1.5),17.5,-.02),'ut':((12.95,2.42,1.55),(9.5,1.78,1.55),18,-.10),'plan':((11.57,1.935,9),(11.57,1.936,0),68,0)}
a,b,f,sh=V[view];c=bpy.data.cameras.new('k');c.lens=f;c.sensor_fit='HORIZONTAL';c.shift_y=sh;c.clip_start=.02 if view!='plan' else 6.9
o=bpy.data.objects.new('k',c);o.location=a
o.rotation_euler=(0,0,0) if view=='plan' else (Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler()
sc.collection.objects.link(o);sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.max_bounces=8
sc.render.resolution_x=W;sc.render.resolution_y=W//2 if view=='plan' else W*9//8;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast' if DYP else 'AgX - Medium High Contrast';sc.view_settings.exposure=float(os.environ.get('EKS',.3 if DYP else .7))
sc.render.filepath=os.path.abspath(ut);bpy.ops.render.render(write_still=True)
