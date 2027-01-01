"""Syrommet (tegnet som kontor). Vegghengt benk 4,53 x 0,70 m langs vinduene, fritt spenn 2,32 m, hurtser samlet innerst, hyllevegg 2,18 x 2,33 m. Meter, husets koordinater."""
import bpy,math,random
from mathutils import Matrix,Vector
import os
STOTTE=os.environ.get('STOTTE','list');FRAMME=os.environ.get('FRAMME')=='1';STRYK=os.environ.get('STRYK')=='1'
def bygg(M,ASK,HV,LIN,LIN2,OLI,LEI,KER,MES,GU):
    X0,X1,Y0,Y1=4.637,9.173,.137,2.126;B=M.boks;rs=random.Random(4)
    # gulv i nisjen ved hyllen
    B('gu',9.175,9.345,1.135,2.128,-.008,.003,GU[0],0)
    KU0=M.tyg('kurv','#cdb48a','#a98d60',120,1.);TR0=[M.enkel('traad0','#7f8a63',.7),M.enkel('traad1','#b5694a',.7)]
    def glas(x,y,z,m,h=.13):
        M.dreid('gl',[(.0005,0),(.038,0),(.04,h*.75),(.0005,h*.75)],m,(x,y,z),32);M.dreid('gl',[(.0005,0),(.042,0),(.042,.016),(.0005,.016)],ASK[1],(x,y,z+h*.75),32)
    # en kabelspalte i bakkant av benken ved hurtsene, 26 x 5 cm, med fast askelist paa begge sider, og stikkontakter under og over
    SV=M.enkel('spalte','#3b352c',.9);EL=M.enkel('elhvit','#fbfaf6',.35);ELH=M.enkel('elhull','#c9c6be',.6)
    for x in(6.81,): B('ks',x-.13,x+.13,Y0+.03,Y0+.08,.7395,.7412,SV,.0);B('ksr',x-.137,x+.137,Y0+.023,Y0+.03,.738,.743,ASK[0],.001);B('ksr',x-.137,x+.137,Y0+.08,Y0+.087,.738,.743,ASK[0],.001)
    def stikk(x,z,n=2):
        B('stk',x-.0425*n,x+.0425*n,Y0-.001,Y0+.010,z-.0425,z+.0425,EL,.004)
        for k in range(n):
            xc=x+(k-(n-1)/2)*.081;M.stang('stk',(xc,Y0+.009,z),(xc,Y0+.0108,z),.0215,.0215,ELH,32);M.stang('stk',(xc,Y0+.0108,z),(xc,Y0+.0112,z),.019,.019,EL,32)
            for d in(-.0095,.0095): M.stang('stk',(xc+d,Y0+.0111,z),(xc+d,Y0+.0118,z),.003,.003,SV,12)
    for x in(5.27,6.35): stikk(x,.40)
    for x in(7.75,8.50): stikk(x,.92)
    # seks uttak felt ned i benken, flukt med platen, 5 cm fra veggen
    ux,uy=6.33,Y0+.083;B('ur',ux-.170,ux+.170,uy-.034,uy+.034,.7385,.7412,ASK[2],.001);B('ur',ux-.165,ux+.165,uy-.029,uy+.029,.739,.7418,EL,.002)
    for k_ in range(6):
        xc=ux+(k_-2.5)*.053;M.stang('us',(xc,uy,.7416),(xc,uy,.7424),.0215,.0215,ELH,32);M.stang('us',(xc,uy,.7422),(xc,uy,.7426),.0195,.0195,EL,32)
        for d_ in(-.0095,.0095): M.stang('us',(xc+d_*.707,uy+d_*.707,.7425),(xc+d_*.707,uy+d_*.707,.7431),.0028,.0028,SV,12)
    # benk, 74 cm hoey
    YF=Y0+.70;B('sbenk',X0,X1,Y0,YF,.70,.74,ASK[0],.004)
    def skap(a,b,n,hs):
        B('sk',a,b,Y0,YF-.04,.06,.70,HV,.001);B('sks',a+.02,b-.02,Y0,YF-.09,0,.06,ASK[0],0);w=(b-a)/n
        for i in range(n):
            z=.065;q=sum(hs)
            for h in hs:
                hh=(.695-.065)*h/q;B('skf',a+i*w+.002,a+(i+1)*w-.002,YF-.039,YF-.021,z+.002,z+hh-.002,HV,.002)
                B('skg',a+(i+.5)*w-.07,a+(i+.5)*w+.07,YF-.021,YF-.004,z+hh-.035,z+hh-.019,ASK[0],.003);z+=hh
    skap(6.96,8.842,4,(2,2,1.3))
    if STOTTE=='bein': B('bein',5.535,5.595,YF-.11,YF-.05,0,.70,ASK[2],.006)   # stoettebein 6 x 6 cm, 90-96 cm fra endeveggen
    elif STOTTE=='gavl':                                                          # smal gavl med smaa hyller, 26 cm bred
        for x in(5.535,5.765): B('gavlb',x,x+.03,Y0+.12,YF-.05,0,.70,ASK[2],.003)
        for z in(.05,.27,.49): B('gavlh',5.565,5.765,Y0+.12,YF-.055,z,z+.02,ASK[0],.002)
        for k in range(2): glas(5.615+k*.095,YF-.13,.51,TR0[k],.14)
        B('gavk',5.58,5.75,YF-.30,YF-.08,.29,.42,KU0,.014);B('gavk',5.58,5.75,YF-.30,YF-.08,.07,.21,KU0,.014)
    else: [B('kant',X0+.03,6.96,y,y+.045,.65,.70,ASK[0],.003) for y in(YF-.10,YF-.365)]   # to skjulte lister 45x50, limt og skrudd
    # baerelist mot vegg og endevegg, uten staalvinkler: platen er 4 cm
    B('bl',X0,6.96,Y0,Y0+.045,.605,.70,ASK[0],.003);B('bl',X0,X0+.03,Y0+.045,YF-.06,.605,.70,ASK[1],.003)
    # to hyller paa veggen til hoeyre for vinduene
    ST=[M.tyg('st%d'%i,c,None,600,.3) for i,c in enumerate(('#73838d','#b3bdc2','#e8dfcd','#b98a6c','#d6c3a1','#f3eee2','#a7765b','#93a1a9','#cbb9a0'))]
    STR=M.tyg('stripe','#efe8d8','#8597a2',60,.2);KU=M.tyg('kurv','#cdb48a','#a98d60',120,1.);BO=M.enkel('eske','#efe9dd',.8);BO2=M.enkel('eske2','#82939e',.8)
    def stabel(a,b,y0,y1,z,hmax):
        t=0
        while t<hmax-.03:
            h=rs.uniform(.022,.042);d=rs.uniform(0,.012);o=B('stf',a+d,b-rs.uniform(0,.012),y0+d,y1-d,z+t,z+t+h-.001,STR if rs.random()<.12 else rs.choice(ST),0)
            q=o.modifiers.new('b','BEVEL');q.width=h*.42;q.segments=4
            for p in o.data.polygons:p.use_smooth=True
            t+=h
    def kurv(a,b,y0,y1,z,h):
        o=B('kurv',a,b,y0,y1,z,z+h,KU,.018);B('kurvh',(a+b)/2-.04,(a+b)/2+.04,min(y0,y1)-.002,min(y0,y1)+.001,z+h*.62,z+h*.78,M.enkel('hull','#6f5b40',.9),0)
    def eske(a,b,y0,y1,z,h,m=BO,front=-1):
        B('eske',a,b,y0,y1,z,z+h*.72,m,.003);B('eske',a-.003,b+.003,y0-.003,y1+.003,z+h*.72,z+h,m,.003)
        yf=y0-.005 if front<0 else y1+.005;B('lapp',(a+b)/2-.03,(a+b)/2+.03,yf-.001,yf+.001,z+h*.3,z+h*.5,MES,0)
    TR=[M.enkel('traad%d'%i,c,.7) for i,c in enumerate(('#7f8a63','#b5694a','#e9dcc0','#d2a24f','#5f7f86','#f6f2e8','#8c5a48','#a9b49a','#c9a7a0','#46584f'))]
    def snelle(x,y,z,m):
        M.dreid('sn',[(.0005,0),(.014,0),(.014,.004),(.006,.006),(.006,.05),(.012,.052),(.012,.056),(.0005,.056)],ASK[2],(x,y,z),20);M.dreid('sn',[(.006,.007),(.013,.008),(.0125,.046),(.006,.048)],m,(x,y,z),20)
    def glas(x,y,z,m,h=.13):
        M.dreid('gl',[(.0005,0),(.038,0),(.04,h*.75),(.0005,h*.75)],m,(x,y,z),32);M.dreid('gl',[(.0005,0),(.042,0),(.042,.016),(.0005,.016)],ASK[1],(x,y,z+h*.75),32)
    # hyllevegg mot soverommet: 4 felt, 30 cm dyp
    T=lambda x:min(2.474+.577*(x-4.66),3.715-.577*(x-7))-.003
    def skraa(n,x0,x1,y0,y1,z0,m,dx=0):
        """Staaende plate med skraa topp som foelger taket."""
        a_,b_=T(x0+dx),T(x1+dx);M.obj(n,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,a_),(x1,y0,b_),(x1,y1,b_),(x0,y1,a_)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False)
    def strykeskap():
        """Grunt skap ytterst paa hylleveggen, 12 x 38 cm. Brettet 118 x 35 cm felles ned mot glassdoeren, 90 cm hoeyt, med bein."""
        ST_=M.enkel('staal','#c9cac8',.35);ST_.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8
        TR_=M.tyg('strykt','#e9e2d2','#c9c4ad',46,.4);a,b=Y1-.38,Y1;xa,xb=7.16,7.283;k=(a+b)/2;zb=.90
        skraa('sk1',xa,xb,a,a+.014,0,ASK[2],DX);skraa('sk1',xa,xb,b-.014,b,0,ASK[2],DX);skraa('sk1',xb-.008,xb,a+.014,b-.014,0,ASK[1],DX)
        B('sk1',xa,xa+.016,a+.014,b-.014,0,zb-.062,ASK[2],.001);skraa('sk1',xa,xa+.016,a+.014,b-.014,zb+1.15,ASK[2],DX)
        B('sk1',xa+.017,xb-.009,a+.015,b-.015,zb-.062,zb-.046,ASK[1],0);B('sk1',xa+.017,xb-.009,a+.015,b-.015,zb+1.15,zb+1.166,ASK[1],0)
        def plate(z0,z1,m,bev,w,x1,x0):
            n=40;P=[(x1,k-w),(x1,k+w)]+[(x0+.28-.28*math.sin(t*math.pi/n),k+w*math.cos(t*math.pi/n)) for t in range(n+1)];m_=len(P)
            o=M.obj('brett',[(p[0],p[1],z0) for p in P]+[(p[0],p[1],z1) for p in P],[tuple(range(m_-1,-1,-1)),tuple(range(m_,2*m_))]+[(i,(i+1)%m_,m_+(i+1)%m_,m_+i) for i in range(m_)],m,False)
            q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4;q.limit_method='ANGLE'
        if STRYK:
            plate(zb-.018,zb,TR_,.007,.172,7.15,5.98);B('bun',6.0+.20,7.15,k-.168,k+.168,zb-.034,zb-.019,ASK[1],.002)
            for s_ in(-1,1): M.stang('bein',(6.42,k+s_*.13,0),(6.52,k+s_*.10,zb-.036),.011,.011,ASK[2],16)
            M.stang('bein',(6.45,k-.12,.28),(6.45,k+.12,.28),.008,.008,ASK[2],12)
            # en duk i lin som henger fritt paa begge langsider
            LD=M.enkel('duk','#b9c5cb',.9);N,K=60,80;V_=[];F_=[];x0,x1=6.24,6.86;H_=.176
            def prof(t,f):
                L=.60;u=t*(L+H_);e=abs(u)-H_;sg=1 if u>0 else -1
                if e<=0: return u,zb+.004
                return sg*(H_+.006+.012*min(1,e/.05)+.014*math.sin(f*11)*min(1,e/.25)),zb+.004-e
            for i_ in range(N+1):
                for j_ in range(K+1):
                    f=i_/N;y_,z_=prof(-1+2*j_/K,f*2+ (1 if j_>K/2 else 0));V_.append((x0+(x1-x0)*f+.01*math.sin(j_*.2),k+y_,z_))
            for i_ in range(N):
                for j_ in range(K): q=i_*(K+1)+j_;F_.append((q,q+K+1,q+K+2,q+1))
            o=M.obj('duk',V_,F_,LD);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.002
        else:
            B('brdoer',xa-.001,xa+.016,a+.017,b-.017,zb-.043,zb+1.147,ASK[2],.002);B('brg',xa-.013,xa-.001,k-.06,k+.06,zb+1.06,zb+1.078,ASK[0],.003)
        # fast plass til strykejernet i foerste hyllefag, staalforet, like ved brettets fot
        z=.822;x0,x1=7.313,7.52;y0,y1=Y1-.295,Y1-.012
        B('sp',x0,x1,y0,y1,z+.001,z+.005,ST_,.001);B('sp',x0,x1,y1-.004,y1,z,1.128,ST_,0);B('sp',x0,x0+.003,y0,y1,z,1.128,ST_,0);B('sp',x1,x1+.018,y0-.003,y1,z,1.128,ASK[2],.001);B('sp',x1-.003,x1,y0,y1,z,1.128,ST_,0);B('sp',x0,x1,y0,y1,1.125,1.128,ST_,0)
        c=(x0+x1)/2;JH=M.enkel('jern','#f1f0ec',.3);JG=M.enkel('jerngr','#7f8a63',.35);ys=y0+.12
        B('jh',c-.055,c+.055,ys-.10,ys,z+.006,z+.03,JG,.008);n=24
        P=[(c-.055,z+.02),(c+.055,z+.02),(c+.056,z+.11)]+[(c+.056*(1-t/n)**.6,z+.11+.14*(t/n)) for t in range(1,n)]+[(c,z+.25)]+[(c-.056*(1-t/n)**.6,z+.11+.14*(t/n)) for t in range(n-1,0,-1)]+[(c-.056,z+.11)]
        for ya,yb_,m_ in((ys,ys+.006,ST_),(ys-.045,ys,JH)):
            m=len(P);M.obj('jern',[(p[0],ya,p[1]) for p in P]+[(p[0],yb_,p[1]) for p in P],[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,m+i,m+(i+1)%m,(i+1)%m) for i in range(m)],m_,False)
        M.rad('jhk',[(c,ys-.045,z+.04),(c,ys-.085,z+.05),(c,ys-.105,z+.09),(c,ys-.105,z+.14),(c,ys-.08,z+.18),(c,ys-.045,z+.195)],.013,JG)
        stabel(x1+.03,7.285+.593-.03,y0+.01,y1-.02,z,.22)
    H0,H1=7.063,8.842;yb=Y1;yf=yb-.30;n=3;w=(H1-H0)/n;HT=2.33;Z=[.06,.44,.80,1.13,1.46,1.79,2.06]
    skraa('hb',H0,H1,yb-.008,yb,0,HV)
    for i in range(n+1):
        x=min(max(H0+i*w-.011,H0),H1-.022);skraa('hs',x,x+.022,yf,yb-.008,0,ASK[2])
    for z in Z+[HT-.022]: B('hh',H0+.02,H1-.02,yf+.004,yb-.008,z,z+.022,ASK[0],.002)
    # opp til skraataket: hyller som slutter der taket moeter dem
    for z,q_ in((2.69,2),(3.04,1)): B('hh',H0+.02,H0+q_*w-.005,yf+.004,yb-.008,z,z+.022,ASK[0],.002)
    for i,z,h,t in((0,2.33,.25,'E'),(0,2.712,.22,'K'),(0,3.062,.20,'S'),(1,2.33,.25,'K'),(1,2.712,.20,'E'),(2,2.33,.22,'E')):
        a=H0+i*w+.035;b=a+w-.07;m=(a+b)/2
        if t=='K': kurv(a,b,yf+.02,yb-.03,z,h)
        elif t=='S': stabel(a,m-.01,yf+.02,yb-.03,z,h);stabel(m+.01,b,yf+.02,yb-.03,z,h*.8)
        else: eske(a,m-.006,yf+.02,yb-.03,z,h*.8,BO);eske(m+.006,b,yf+.02,yb-.03,z,h*.8,BO2)
    B('hsok',H0+.02,H1-.02,yf+.03,yf+.045,0,.06,ASK[0],0)
    DX=-.222;f_=set(bpy.data.objects);strykeskap()
    for o in set(bpy.data.objects)-f_:o.matrix_world=Matrix.Translation((DX,0,0))@o.matrix_basis
    plan=['KKKK','SKSK','.SBS','SGSS','BSST','SSKS','EEFE']
    for r,rad in enumerate(plan):
        z=Z[r]+.022;ht=(Z+[HT-.022])[r+1]-z
        for i,t in enumerate(rad[:n]):
            a=H0+i*w+.03;b=a+w-.06
            if t=='K': kurv(a+.01,b-.01,yf+.02,yb-.03,z,ht*.74)
            elif t=='S':
                m=(a+b)/2;stabel(a,m-.008,yf+.02,yb-.03,z,ht*rs.uniform(.6,.88));stabel(m+.008,b,yf+.02,yb-.03,z,ht*rs.uniform(.5,.85))
            elif t in'EF':
                m=(a+b)/2;e=BO2 if t=='F' else BO;eske(a,m-.006,yf+.02,yb-.03,z,ht*.72,e);eske(m+.006,b,yf+.02,yb-.03,z,ht*.72,e)
            elif t=='G':
                for k in range(5): glas(a+.05+k*.095,yf+.08,z,TR[k*2%10],rs.uniform(.12,.17))
            elif t=='B':
                f=set(bpy.data.objects);M.boker(0,0,0,b-a-.1,'x',['#8b8f7b','#ab8570','#e6dfd0','#d8d0c0','#c4b498'],5+r,.18)
                for o in set(bpy.data.objects)-f:o.matrix_world=Matrix.Translation((a,yf+.04,z))@o.matrix_basis
            elif t=='T':
                M.vase(a+.12,yf+.12,z,KER[0],.18,.06,0);kurv(a+.24,b,yf+.03,yb-.04,z,.17)
    # hyllene til hoeyre: stoff, glass, plante
    # grunne fakk paa vinduveggen, 62 x 86 cm, 10 cm dype, i hoeyde med traadtavlen. Til hoeyre en knaggelist for linjaler
    FX0,FX1,FZ0,FZ1,FD=7.64,8.26,1.16,2.02,.10
    HZ=(1.16,1.46,1.76)   # tre hyller med 4 cm kant rundt
    for z in HZ:
        B('fk',FX0,FX1,Y0,Y0+FD,z,z+.014,ASK[0],.001);B('fk',FX0,FX1,Y0+FD-.012,Y0+FD,z+.014,z+.052,ASK[0],.002);B('fk',FX0,FX1,Y0,Y0+.010,z+.014,z+.052,ASK[1],.001)
        for x in(FX0,FX1-.012): B('fk',x,x+.012,Y0+.010,Y0+FD-.012,z+.014,z+.052,ASK[2],.001)
    KP=[M.enkel('kopp%d'%i,c,.45) for i,c in enumerate(('#e9e2d4','#6f8493','#b5694a','#d8c7a8'))];PB=[M.enkel('blyant%d'%i,c,.5) for i,c in enumerate(('#d2a24f','#5f7f86','#b5694a','#efe8d8','#46586a','#8c5a48'))];SM_=M.enkel('sakse','#b9bbbb',.3,.9)
    yc=Y0+.053
    def kopp(x,z,m,hva='p',n=6,R=.033,h=.085):
        M.dreid('kopp',[(.0005,0),(R*.92,0),(R,h),(R-.003,h),(R*.92-.003,.004),(.0005,.004)],m,(x,yc,z),32)
        for k in range(n):
            g=k*2.4;r0=R*.45;dx,dy=math.cos(g)*r0,math.sin(g)*r0
            H=rs.uniform(.145,.172) if hva=='p' else rs.uniform(.15,.17)
            M.stang('blyant',(x-dx*.5,yc-dy*.5,z+.006),(x+dx*1.2,yc+dy*1.2,z+H),.0036,.0036,PB[k%6] if hva=='p' else ASK[k%3],8)
        if hva=='s':
            for s_ in(-1,1): M.rad('saksh',[(x+.012*s_+.014*math.cos(t*.628),yc+.012,z+.15+.019*math.sin(t*.628)) for t in range(11)],.0035,KP[2])
    z=HZ[0]+.014
    for x,m,h in((7.70,0,'p'),(7.785,1,'p'),(7.87,2,'s')): kopp(x,z,KP[m],h)
    for k in range(3): M.stang('tape',(7.965+k*.052,yc-.02,z+.026),(7.965+k*.052,yc+.02,z+.026),.025,.025,(KP[1],KP[3],KP[2])[k],32)
    eske(8.125,8.235,Y0+.014,Y0+.084,z,.085,BO2,1)
    z=HZ[1]+.014
    for k in range(4): glas(7.70+k*.088,yc,z,TR[(1,4,2,7)[k]],.11+.03*(k%2))
    kopp(8.06,z,KP[3],'q',5);eske(8.125,8.235,Y0+.014,Y0+.084,z,.08,BO,1)
    z=HZ[2]+.014
    eske(7.665,7.80,Y0+.014,Y0+.084,z,.09,BO,1);eske(7.815,7.95,Y0+.014,Y0+.084,z,.09,BO2,1)
    M.dreid('skaal',[(.0005,0),(.026,0),(.036,.06),(.033,.06),(.024,.004),(.0005,.004)],KP[0],(8.01,yc,z),32);kopp(8.10,z,KP[1],'p');kopp(8.19,z,KP[0],'s')
    # knaggelist i ask, med to linjaler 25 x 80 cm bak hverandre og en smal ved siden av
    B('kl',8.32,8.835,Y0,Y0+.018,1.965,2.02,ASK[2],.003)
    for x in(8.385,8.695): M.stang('kn',(x,Y0+.015,1.992),(x,Y0+.075,1.998),.0065,.0065,ASK[0],16)
    for i_,(xc_,wd,ht_,yy) in enumerate(((8.695,.25,.80,.026),(8.695,.25,.80,.040),(8.385,.10,.60,.028))):
        LM=M.enkel('linjal%d'%(i_//2),'#dfeaec',.15);LM.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.38
        ST2=M.enkel('linjalstrek','#4a5f6e',.6);KA=M.enkel('linjalkant','#9fb9c4',.3);zt=2.012;a,b=xc_-wd/2,xc_+wd/2
        B('linjal',a,b,Y0+yy,Y0+yy+.003,zt-ht_,zt,LM,.0008)
        for q0,q1,z0,z1 in((a,a+.0015,zt-ht_,zt),(b-.0015,b,zt-ht_,zt),(a,b,zt-ht_,zt-ht_+.0015),(a,b,zt-.0015,zt)): B('linjal',q0,q1,Y0+yy-.0002,Y0+yy+.0034,z0,z1,KA,0)
        if i_!=0:
            for k in range(1,int(ht_/.05)): B('lstr',a+.004,b-.004,Y0+yy+.003,Y0+yy+.0034,zt-k*.05-.0005,zt-k*.05+.0005,ST2,0)
            for k in range(1,int(wd/.05+.5)): B('lstr',a+k*.05-.0005,a+k*.05+.0005,Y0+yy+.003,Y0+yy+.0034,zt-ht_+.004,zt-.004,ST2,0)
    # traadtavle mellom vinduene
    B('tt',6.15,6.48,Y0,Y0+.018,1.16,2.02,ASK[2],.003)
    for r in range(8):
        z=1.20+r*.10;B('tl',6.165,6.465,Y0+.018,Y0+.055,z,z+.008,ASK[0],.001)
        for c in range(8): snelle(6.185+c*.037,Y0+.036,z+.008,TR[(r*3+c//2+rs.randint(0,1))%10])
    G=M.enkel('maskin','#f3f1ec',.3);MO=M.enkel('maskingraa','#8b8f86',.4);GG=M.enkel('maskingronn','#9fb0b8',.35)
    def symaskin(G):
        s=0;y=0
        B('ma',s-.21,s+.21,y-.09,y+.09,.74,.80,G,.012);B('ma',s-.20,s-.10,y-.075,y+.075,.79,1.03,G,.022);B('ma',s-.20,s+.20,y-.07,y+.07,.93,1.04,G,.025);B('ma',s+.10,s+.20,y-.065,y+.065,.875,1.0,G,.018)
        M.stang('ma',(s-.20,y,.985),(s-.235,y,.985),.032,.032,MO,32);M.stang('ma',(s+.15,y,.875),(s+.15,y,.80),.003,.002,MO);B('ma',s+.135,s+.165,y-.01,y+.02,.803,.808,MO,.001)
        M.stang('ma',(s-.15,y+.075,.87),(s-.15,y+.083,.87),.018,.016,MO,24)
    def overlock(G):
        q=0;y=0;B('ol',q-.16,q+.16,y-.13,y+.13,.747,.84,G,.018);B('ol',q-.02,q+.16,y-.12,y+.10,.83,1.02,G,.022);B('ol',q-.16,q+.16,y-.11,y+.05,.94,1.03,G,.020)
        M.stang('ol',(q+.16,y,.90),(q+.185,y,.90),.036,.036,MO,32);M.stang('ol',(q-.10,y-.03,.94),(q-.10,y-.03,.85),.004,.003,MO)
        for k_ in range(4):
            xk=q-.12+k_*.08;M.stang('ol',(xk,y-.15,.75),(xk,y-.15,.80),.004,.004,MO)
            M.dreid('kon',[(.0005,0),(.03,0),(.017,.10),(.0005,.10)],TR[(0,2,1,5)[k_]],(xk,y-.19,.745),24);M.stang('ol',(q-.03+k_*.045,y+.105,.95),(q-.03+k_*.045,y+.112,.95),.014,.013,MO,20)
    def sett(fn,G_,zt):
        """Maskin i fakk paa tverrveggen, front mot rommet."""
        f=set(bpy.data.objects);fn(G_)
        for o in set(bpy.data.objects)-f:o.matrix_world=Matrix.Translation((9.075,1.48,zt-.74))@Matrix.Rotation(math.pi/2,4,'Z')@o.matrix_basis
    def framme(fn,G_,x):
        f=set(bpy.data.objects);fn(G_)
        for o in set(bpy.data.objects)-f:o.matrix_world=Matrix.Translation((x,Y0+.40,.007))@o.matrix_basis
    if FRAMME: framme(overlock,G,6.50);M.rad('kab',[(6.65,Y0+.40,.78),(6.75,Y0+.34,.748),(6.82,Y0+.26,.746),(6.82,Y0+.12,.752),(6.81,Y0+.055,.745),(6.81,Y0+.055,.70)],.0035,SV);B('omat',6.31,6.69,Y0+.24,Y0+.57,.7405,.747,MO,.003)
    stabel(5.95,6.19,Y0+.24,Y0+.46,.741,.07)
    # skjaerematte, linjal og stoff til hoeyre
    SM=M.enkel('matte','#6f8271',.8);B('sm',7.62,8.52,Y0+.06,Y0+.66,.7405,.7435,SM,.002)
    for i in range(1,18): B('sml',7.62+i*.05-.0004,7.62+i*.05+.0004,Y0+.08,Y0+.64,.7436,.7438,M.enkel('strek','#a9b8a6',.8),0)
    for i in range(1,12): B('sml',7.64,8.50,Y0+.06+i*.05-.0004,Y0+.06+i*.05+.0004,.7436,.7438,M.enkel('strek','#a9b8a6',.8),0)
    B('linj',7.72,8.32,Y0+.50,Y0+.55,.744,.747,ASK[0],.001);stabel(8.66,8.96,Y0+.22,Y0+.50,.741,.15)
    M.stol(6.35 if FRAMME else 5.60,YF+.16,math.pi,ASK[2],LIN2)
    # hyller paa tverrveggen innerst: fra gulv til 2,33 m ved siden av benken, og over benken. 50 cm dyp i nisjen (y over 1,135), 33 cm i resten, fronten i ett plan
    XF=8.845;yA=YF+.004;yM=1.826
    def flate(t,a,b,z,ht):
        """a..b langs y, front mot -x. Bygges langs x og dreies."""
        f=set(bpy.data.objects);L=b-a;y0,y1=.02,(.46 if a>1.1 else .29)
        if t=='K': kurv(.01,L-.01,y0,y1,z,ht*.72)
        elif t=='T': stabel(0,L,y0,y1,z,ht*rs.uniform(.5,.8))
        elif t=='O': eske(0,L,y0,y1,z,ht*.7,BO2)
        elif t=='S': stabel(0,L/2-.008,y0,y1,z,ht*rs.uniform(.6,.86));stabel(L/2+.008,L,y0,y1,z,ht*rs.uniform(.5,.82))
        elif t=='E': eske(0,L/2-.008,y0,y1,z,ht*.7,BO);eske(L/2+.008,L,y0,y1,z,ht*.7,BO2)
        elif t=='G':
            for k in range(int(L/.1)): glas(.05+k*.1,.09,z,TR[(k*3+2)%10],rs.uniform(.12,.17))
        elif t=='B': M.boker(0,.04,z,L-.12,'x',['#8b8f7b','#ab8570','#e6dfd0','#d8d0c0','#c4b498'],8,.18)
        for o in set(bpy.data.objects)-f:o.matrix_world=Matrix.Translation((XF,b,0))@Matrix.Rotation(-math.pi/2,4,'Z')@o.matrix_basis
    bak=lambda y:9.173 if y<1.13 else 9.343
    ym2=1.135
    for y,z0 in((Y0,.745),(yA-.011,.745),(ym2-.011,0),(yM-.022,0)): skraa('ts',XF,bak(y+.02),y,y+.022,z0,ASK[2])
    skraa('ts',XF,9.173,yA+.011,yA+.030,0,ASK[2])
    for z in Z+[HT-.022]:
        B('th',XF+.004,9.173,yA+.02,1.133,z,z+.022,ASK[1],.002)
        if z>1.1: B('th',XF+.004,9.173,Y0+.02,yA-.01,z,z+.022,ASK[1],.002)
    B('tsok',XF+.03,XF+.045,yA+.03,yM-.02,0,.06,ASK[1],0)
    hoy=Z+[HT-.022];NZ=[.06,.43,.832,1.234,1.636,2.06,HT-.022]
    for z in NZ: B('th',XF+.004,9.343,1.136,yM-.02,z,z+.022,ASK[1],.002)
    flate('K',ym2+.025,yM-.035,NZ[0]+.022,.348);flate('S',ym2+.025,yM-.035,NZ[4]+.022,.34);flate('E',ym2+.025,yM-.035,NZ[5]+.022,.22)
    sett(symaskin,G,NZ[3]+.022);None if FRAMME else sett(overlock,G,NZ[2]+.022);sett(symaskin,GG,NZ[1]+.022)
    for r_,(a_,b_,c_) in enumerate((('K','K',None),('T','K',None),('B','S',None),('G','S','S'),('T','S','K'),('K','K','S'),('O','E','E'))):
        z=hoy[r_]+.022;ht=hoy[r_+1]-z
        if a_: flate(a_,yA+.05,ym2-.025,z,ht)
        if c_: flate(c_,Y0+.04,yA-.03,z,ht)
    # skapdoerer: hvite, som hurtsene, med askegrep. Nede og oeverst; hyllene imellom er aapne. Lister i ask mot skraataket
    LH=.05
    def grep(f,p,a,b,z):
        if f=='y': B('dg',a,b,p-.018,p,z-.008,z+.008,ASK[0],.003)
        else: B('dg',p-.018,p,a,b,z-.008,z+.008,ASK[0],.003)
    def doer(f,a,b,z0,z1=None,n=2,gz='o',side=1):
        """f='y': hyllevegg mot soverommet (front i yf). f='x': tverrveggen (front i XF). z1=None: foelger taket."""
        w_=(b-a)/n
        for i in range(n):
            p,q=a+i*w_+.0015,a+(i+1)*w_-.0015;pl=yf-.001 if f=='y' else XF-.001
            tp=(lambda u:z1-.0015) if z1 else ((lambda u:T(u)-LH-.002) if f=='y' else (lambda u:T(XF)-LH-.002))
            z=z0+.0015;V0=[(p,pl-.019,z),(q,pl-.019,z),(q,pl,z),(p,pl,z),(p,pl-.019,tp(p)),(q,pl-.019,tp(q)),(q,pl,tp(q)),(p,pl,tp(p))]
            if f=='x': V0=[(pl-(pl-v[1]),v[0],v[2]) for v in V0]
            F0=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
            if f=='x': F0=[t[::-1] for t in F0]
            o=M.obj('skd',V0,F0,HV,False);m_=o.modifiers.new('b','BEVEL');m_.width=.0015;m_.segments=2
            inn=(i==0) if n==2 else side>0
            ga,gb=(q-.115,q-.025) if inn else (p+.025,p+.115)
            
            if gz=='v': c_=(q-.035) if inn else (p+.035);B('dg',pl-.037,pl-.019,c_-.008,c_+.008,.92,1.17,ASK[0],.003)
            else: grep(f,pl-.019,ga,gb,(z0+.045) if gz=='u' else (z1-.045))
    for i in range(3):
        a=H0+i*w;doer('y',a,a+w,.062,.811)
    doer('x',ym2,yM-.002,.062,None,2,'v');doer('x',yA,ym2,.062,None,1,'v',-1)
    flate('E',Y0+.04,yA-.03,2.33,.30)
    # skraa toppplate i full dybde: hvert felt slutter mot den som en lukket ramme
    def topp(x0,x1,ya,yb_,t=.022):
        a_,b_=T(x0),T(x1);M.obj('topp',[(x0,ya,a_-t),(x1,ya,b_-t),(x1,yb_,b_-t),(x0,yb_,a_-t),(x0,ya,a_),(x1,ya,b_),(x1,yb_,b_),(x0,yb_,a_)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ASK[2],False)
    topp(H0,H1,yf,yb-.008);topp(XF,9.173,Y0,yA)
    def list_(x0,x1,ya,yb_):
        a_,b_=T(x0)+.002,T(x1)+.002;M.obj('tlist',[(x0,ya,a_-LH),(x1,ya,b_-LH),(x1,yb_,b_-LH),(x0,yb_,a_-LH),(x0,ya,a_),(x1,ya,b_),(x1,yb_,b_),(x0,yb_,a_)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ASK[0],False)
    list_(H0,XF,yf-.026,yf);list_(XF-.026,XF,Y0,yf)
    sx0,sx1=7.16+DX,7.283+DX;list_(sx0-.014,sx1+.014,Y1-.394,Y1-.38);list_(sx0-.014,sx0,Y1-.394,Y1);list_(sx1,sx1+.014,Y1-.38,yf)
    # tre lange ledlamper i ask, 120 cm, henger vannrett over benken. Underkant 2,15 m, over vinduslistene
    LED=M.enkel('led','#fffaf2',.4);q=LED.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=M.lin('#fff3e2');q.inputs['Emission Strength'].default_value=4
    tak=lambda x:min(2.474+.577*(x-4.66),3.715-.577*(x-7))
    yl=Y0+.42;n=3;L=1.20;gl=(XF-X0-n*L)/(n+1)
    for i in range(n):
        a=X0+gl+i*(L+gl);b=a+L
        B('led',a,b,yl-.02,yl+.02,2.156,2.20,ASK[0],.004);B('ledl',a+.012,b-.012,yl-.014,yl+.014,2.15,2.157,LED,0)
        for x in(a+.18,b-.18):
            M.stang('leds',(x,yl,2.20),(x,yl,tak(x)),.0016,.0016,MES,8);M.stang('ledk',(x,yl,tak(x)-.03),(x,yl,tak(x)+.02),.022,.022,HV,24)
        l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=L,.03;l.energy=7;l.color=(1,.955,.89);o=bpy.data.objects.new('l',l);o.location=((a+b)/2,yl,2.145);bpy.context.scene.collection.objects.link(o);o.visible_camera=False
    # modellen har en 4 cm glipe mellom gavlveggen og taket: dekkes med gips
    G2=bpy.data.materials['gipshvit'];e=.002
    for a,b in((4.636,6.906),(6.906,9.174)): M.obj('glipe',[(a,.13,tak(a)-e),(b,.13,tak(b)-e),(b,.19,tak(b)-e),(a,.19,tak(a)-e)],[(0,1,2,3)],G2,False)
    # samme lampe over skrivebordet i soverommet: 120 cm, 38 cm fra veggen
    px=3.0;py0,py1=3.85,5.05;B('led',px-.02,px+.02,py0,py1,2.156,2.20,ASK[1],.004);B('ledl',px-.014,px+.014,py0+.012,py1-.012,2.15,2.157,LED,0)
    dg=bpy.context.evaluated_depsgraph_get()
    for y in(py0+.18,py1-.18):
        t_=bpy.context.scene.ray_cast(dg,Vector((px,y,2.3)),Vector((0,0,1)));zt=t_[1].z if t_[0] else 3.1
        M.stang('leds',(px,y,2.20),(px,y,zt),.0016,.0016,MES,8);M.stang('ledk',(px,y,zt-.03),(px,y,zt+.02),.022,.022,HV,24)
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=.03,1.2;l.energy=6;l.color=(1,.955,.89);o=bpy.data.objects.new('l',l);o.location=(px,(py0+py1)/2,2.145);bpy.context.scene.collection.objects.link(o);o.visible_camera=False
