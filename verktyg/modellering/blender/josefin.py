"""Josefins inredning av vardagsrummet, läggs in i huset vid renderingen (rendera.py anropar inred, kamera och
efterbehandla). Ändra möblerna i inred_rummet, vad som visas i VALGT, panelen i PANEL (mm, 0 = släta väggar) och
ekgolvets rum i GOLV (x0, x1, y0, y1 i meter; tom lista = betonggolvet)."""
import inspect
import math

import bpy
import josefin_mobler as M
import material
import numpy as np
import tra
from mathutils import Vector

# kartan, stolarna, hyllorna, växten, tavlan, bordet, gardinlisten (GS_ask: ask med dold skena, GS_hvit: vit skena)
VALGT = {"KA_lukket", "to_stoler", "TO", "P1", "T1", "rundt", "GS_ask"}
PANEL = 95.0
PANEL_HVIT = True                                                          # False: den tidigare panelen med tydligare kvist
GOLV = [(.05, 3.45, 8.62, 15.72), (3.45, 4.45, 6.08, 15.72), (4.45, 9.45, 6.08, 10.95), (9.45, 13.75, 7.45, 12.45),
        (9.45, 10.95, 2.95, 7.45)]
TEMA = dict(sofa='#d5cab5', pute=['#8b8f7b', '#ab8570', '#e6dfd0'], teppe=('#d9cfbc', '#cbbfa8'), sete='#a07f62',
            lin='#ece5d6', keramikk=['#8b8f7b', '#e6ddcc', '#ab8570'], stoltre='Ask')
BLATT = True                                                               # blått i stället för grönt (Josefin 2027-01-01); False: version 4
GRONT = {'vas': '#7c8698', 'bok': '#7a8394', 'tavla': '#5d7085'} if BLATT else {'vas': '#8b8f7b', 'bok': '#8b8f7b', 'tavla': '#7d846d'}
TEMA['keramikk'][0] = GRONT['vas']                                         # vasen på tv-bänken och på hyllan
v_op = 2.2
# ljusning och vitbalans per vy: (faktor, (r, g, b), kväll)
LJUS = {"J4": (1.75, (.84, 1, 1.30), True), "J6": (1.65, (1.03, 1, .98), True), "J5": (2.0, (.97, 1, 1.12), False),
        "J7": (1.45, (.95, 1, 1.24), False)}
DAG, KVALL = (2.2, (.955, .985, 1.26), False), (1.7, (.92, 1, 1.15), True)

UTE = {False: .8, True: 1.05}                                              # ljusningen av utsikten: dag, kväll


def skapa(n, **p):
    if p.get('art') == 'ek_brun' and 'farg' in p:                          # egen träton: färgen in i träslaget
        tra.ARTER['egen_' + n] = {**tra.ARTER['ek_brun'], **{k: v for k, v in p.items() if k in (
            'farg', 'farg2', 'varmfarg', 'kvistfarg', 'kontrast', 'variation')}}
        p = {**p, 'art': 'egen_' + n}
    material.skapa(n, p)


def trematerial():
    skapa('Ask stående', typ='virke', art='ask', yta='olja', riktning='z', tvars='y')
    skapa('Eikplank', typ='virke', art='ek_brun', yta='vitpigmenterad', riktning='y', tvars='x', farg='#e2d3bb',
          farg2='#c4ad8c', varmfarg='#dac8ab', kvistfarg='#a58a68', variation=.05, kontrast=.5)
    for n, ri, tv in (('Eik l', 'x', 'y'), ('Eik st', 'z', 'x')):
        skapa(n, typ='virke', art='ek_brun', yta='olja', riktning=ri, tvars=tv, farg='#d6b98f', farg2='#b08f64',
              varmfarg='#cdae82', kvistfarg='#a98558', variation=.05, kontrast=.5)
    for n, ri, tv, f1, f2 in (('Bøk', 'y', 'x', '#e2b98c', '#c9986a'), ('Bøk rav', 'z', 'x', '#d79a55', '#b8773a'),
                              ('Bjørk l', 'x', 'y', '#efe0c4', '#dcc49c'), ('Bjørk st', 'z', 'x', '#efe0c4', '#dcc49c')):
        skapa(n, typ='virke', art='ek_brun', yta='olja', riktning=ri, tvars=tv, farg=f1, farg2=f2, varmfarg=f1,
              kvistfarg=f2, variation=.04, kontrast=.28)


def panel(bredd):
    """Smal vit träpanel som i Vegahytta: stående på väggarna och vidare upp i taket, fogarna möts."""
    kod = inspect.getsource(tra.bradpanel)
    ny = kod.replace('(i_fog, -0.82)', '(i_fog, -0.5)').replace(
        '(kvist, 0.5), (kvistkant, 0.3)', '(kvist, _f(d, "kvistsyn", 0.5)), (kvistkant, 0.6 * _f(d, "kvistsyn", 0.5))').replace(
        '    b = _f(d, "bredd", 145.0) / 1000\n',
        '    T = m("ADD", m("MULTIPLY", T, _f(d, "tecken", 1.0)), _f(d, "skift", 0.0))\n'
        '    b = _f(d, "bredd", 145.0) / 1000\n', 1)
    if 'i_fog, -0.5' not in ny or '"skift"' not in ny or '"kvistsyn"' not in ny:
        raise RuntimeError("tra.bradpanel har ändrats: anpassa josefin.panel")
    exec(compile('from __future__ import annotations\n' + ny, 'panel', 'exec'), tra.__dict__)
    material.TYPER['bradpanel'] = tra.bradpanel
    y0, y1 = 11.073, 15.76
    b = (y1 - y0) / round((y1 - y0) * 1000 / bredd) * 1000                    # hela plankor mellan gavlarna
    g = dict(typ='bradpanel', behandling='tackfarg', farg='#f3f2ec', farg2='#e4e1d8', genomslag=.10, strimmor=0.,
             relief=.5, kvistar=1.1, skarvar=0., grovhet=.62, variation=.035, fog=3.5, bredd=b)
    if PANEL_HVIT:                                                             # vitare, kvistarna anas bara (Josefin 2026-12-30)
        g.update(farg='#fbfbf8', farg2='#f3f2ee', genomslag=.03, variation=.02, kvistsyn=.13, kvistandel=.6)
    material.skapa('Panel gavel', {**g, 'riktning': 'y', 'tvars': 'x'})

    def rett(o, langs, tvars, akse):
        tk = 1. if o.matrix_world.col[akse][1] > 0 else -1.
        sk = round(o.matrix_world.translation.y - y0, 4)
        nm = f'Panel {langs}{tvars}{tk:.0f}{sk}'
        if nm not in bpy.data.materials:
            material.skapa(nm, {**g, 'riktning': langs, 'tvars': tvars, 'tecken': tk, 'skift': sk})
        return nm
    n = 0
    for o in bpy.data.objects:
        sv = o.get('sokvag', '')
        if o.type != 'MESH' or not sv:
            continue
        y = sum((o.matrix_world @ Vector(c)).y for c in o.bound_box) / 8
        x = sum((o.matrix_world @ Vector(c)).x for c in o.bound_box) / 8
        ny = None
        if '/Golvlister/' in sv and y > 11 and x < 4.5:
            ny = ('Ask', 'Bjørk l')
        elif ('Innertak 1NV' in sv or 'Innertak 1SO' in sv) and y > 8.2:
            ny = ('Gips', rett(o, 'x', 'z', 1))
        elif ('Insida 1NV' in sv or 'Insida 1SO' in sv) and y > 10.5:
            ny = ('Gips', rett(o, 'y', 'x', 0))
        elif 'Insida 1SV' in sv or 'Skikt 1D' in sv:
            ny = ('Gips', 'Panel gavel')
        for q in o.material_slots if ny else ():
            if q.material and q.material.name == ny[0]:
                q.link = 'OBJECT'
                q.material = bpy.data.materials[ny[1]]
                n += 1
    print('JOSEFIN panel', n, round(b, 1))


def inred():
    bpy.context.view_layer.update()
    for n in ('Ask', 'Eva ram'):
        if n not in bpy.data.materials:
            raise RuntimeError(f"materialet {n} saknas i huset")
    trematerial()
    if PANEL:
        panel(PANEL)
    mobler_inn(TEMA)


def kamera(sc, namn):
    sc.camera.data.clip_start = 7.25 if namn.startswith('J7') else .02
    lav = namn.startswith('JL')                                            # JL: gardinlisten 10 cm lavere, alle andre: dagens høyde
    for o in bpy.data.objects:
        if o.get('sett') in ('GS_ask', 'GS_ask_lav'):
            o.hide_render = (o['sett'] == 'GS_ask_lav') != lav


def rummets_trad():
    """Alla ogenomskinliga delar i vardagsrummets del av huset i ett sökträd (för att se var fönstren är)."""
    from mathutils.bvhtree import BVHTree
    V, F, n = [], [], 0
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.hide_render or o.name.startswith('Portal'):
            continue
        c = np.array([o.matrix_world @ Vector(q) for q in o.bound_box])
        a, b = c.min(0), c.max(0)
        if b[0] < -.2 or a[0] > 4.75 or b[1] < 11 or a[1] > 16 or b[2] < -.1 or a[2] > 4.2 or b[0] - a[0] > 14:
            continue
        m = o.material_slots[0].material.name.lower() if o.material_slots and o.material_slots[0].material else ''
        if 'glas' in m:
            continue
        me = o.data
        v = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get('co', v)
        M4 = np.array(o.matrix_world)
        V.append(v.reshape(-1, 3) @ M4[:3, :3].T + M4[:3, 3])
        me.calc_loop_triangles()
        t = np.empty(len(me.loop_triangles) * 3, np.int64)
        me.loop_triangles.foreach_get('vertices', t)
        F.append(t.reshape(-1, 3) + n)
        n += len(me.vertices)
    return BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist(), all_triangles=True)


def ute_mask(w, h):
    """1 där kameran ser ut genom ett fönster i vardagsrummet, 0 inne (strålar i ett rutnät, sedan mjuk kant)."""
    sc = bpy.context.scene
    r = sc.camera.matrix_world
    r3, o0 = r.to_3x3(), r.translation.copy()
    oh, nh, _, ov = (Vector(c) for c in sc.camera.data.view_frame(scene=sc))
    trad = rummets_trad()
    st = max(1, round(w / 640))
    nx, ny = w // st, h // st
    ut = np.zeros((ny, nx), np.float32)
    for j in range(ny):
        for i in range(nx):
            d = (r3 @ (ov.lerp(oh, (i + .5) / nx) + (nh - oh) * ((j + .5) / ny))).normalized()
            if trad.ray_cast(o0, d, 60.)[0] is not None:
                continue
            tx = ((4.6 if d.x > 0 else -.1) - o0.x) / d.x if abs(d.x) > 1e-6 else 1e9
            ty = ((15.9 if d.y > 0 else 11.0) - o0.y) / d.y if abs(d.y) > 1e-6 else 1e9
            ut[j, i] = not (d.y < 0 and 0 < ty < tx) and (o0.y > 11 or d.y > 0)    # inte mot hallen
    f = np.kron(ut, np.ones((st, st), np.float32))
    f = np.pad(f, ((0, h - f.shape[0]), (0, w - f.shape[1])), mode='edge')
    for _k in range(st):
        f = (f + np.roll(f, 1, 0) + np.roll(f, -1, 0) + np.roll(f, 1, 1) + np.roll(f, -1, 1)) / 5
    return f[::-1].reshape(-1, 1)                                          # Blenders bilder börjar nedifrån


def efterbehandla(fil, namn, vy):
    """Ljusar upp bilden och gör väggarna vita, bara i vardagsrummets bilder."""
    if not vy.get('inne'):
        return
    k = vy['kamera']
    if namn[:2] not in ('J7',) and not (0 < k[0] < 4400 and 10900 < k[1] < 15900):
        return
    kvall = vy['ljus']['sol_hojd'] < 2
    gain, wb, kv = LJUS.get(namn[:2], (KVALL if kvall else DAG)) if namn[0] == 'J' else (KVALL if kvall else DAG)
    im = bpy.data.images.load(fil, check_existing=False)
    im.colorspace_settings.name = 'Non-Color'
    w, h = im.size
    p = np.empty(w * h * im.channels, np.float32)
    im.pixels.foreach_get(p)
    p = p.reshape(-1, im.channels)
    o = p[:, :3].astype(float)
    m = o.min(-1, keepdims=True)
    f = np.clip((m - .62) / .25, 0, 1)
    f = f * f * (3 - 2 * f) if kv else 0 * f
    a = np.where(o <= .04045, o / 12.92, ((o + .055) / 1.055) ** 2.4) * (1 + (np.array(wb) - 1) * (1 - f)) * gain
    if namn[:2] != 'J7':                                                   # utsikten behåller sina egna färger
        u = ute_mask(w, h)
        a = a * (1 - u) + np.where(o <= .04045, o / 12.92, ((o + .055) / 1.055) ** 2.4) * UTE[bool(kvall)] * u
    L = a.max(-1, keepdims=True)
    a = np.clip(a * np.where(L > .62, .62 + .38 * (1 - np.exp(-(L - .62) / .38)), L) / np.maximum(L, 1e-6), 0, 1)
    p[:, :3] = np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055)
    im.pixels.foreach_set(p.ravel())
    im.filepath_raw = fil
    im.file_format = 'PNG'
    im.save()
    bpy.data.images.remove(im)


def mobler_inn(t):
    mt=bpy.data.materials; ask=mt['Ask']; st=mt[t['stoltre']] if t['stoltre'] in mt else ask
    T=M.tyg; sete=T('sete',t['sete'],None,300,.08,.0,.55); sofa=T('sofa',t['sofa'],None,700)
    pt=[T(f'pute{i}',c,None,800) for i,c in enumerate(t['pute'])]; tp=T('teppe',t['teppe'][0],t['teppe'][1],260,.8)
    lin=M.gardinmat('lin',t['lin']); ke=[M.enkel(f'ker{i}',c,.55) for i,c in enumerate(t['keramikk'])]
    kv=M.enkel('kvist','#6b5138',.8); bl=M.enkel('blad','#7c8a5c',.7)
    fr=[M.enkel('br'+c,c,.8) for c in t['pute']]
    # STUE, forslag 2
    import random; rs=random.Random(5); W=.185
    for x0,x1,y0,y1 in GOLV:
        x=x0
        while x<x1-.02:
            y=y0-rs.uniform(0,2.)
            while y<y1:
                L=rs.choice([1.8,2.0,2.2,2.4]); a,b_=max(y,y0),min(y+L,y1)
                if b_-a>.05: M.boks('gu',x+.0006,min(x+W,x1)-.0006,a+.0006,b_-.0006,-.008,.0006,mt['Eikplank'],0)
                y+=L
            x+=W
    S_=bpy.context.scene; dg=lambda:bpy.context.evaluated_depsgraph_get(); V_=__import__('mathutils').Vector
    bpy.context.view_layer.update(); yv=S_.ray_cast(dg(),(1.1,12.0,1.0),(0,-1,0))[1].y
    for x in(.25,.33,.6,1.1,1.6,1.95): print('TAK',x,round(S_.ray_cast(dg(),(x,yv+.04,1.0),(0,0,1))[1].z,2))
    print('VEGG',round(yv,3),[round(S_.ray_cast(dg(),(1.1,yv+.05,1.0),(d,0,0))[1].x,2) for d in(-1,1)])
    g=T('grønn',"#8b8f7b",None,700)
    tyrol=T('tyrol','#7a808e','#989590',500,.35,.3); sand=T('sand','#cbb99c',None,800)
    M.gruppe(lambda:M.spilesofa(ask,tyrol,[(-.72,sand,.15,.23),(.74,pt[1],-.15,.23),(.36,pt[2],.1,.20)]),.665,13.415,-math.pi/2)
    def merk(navn,fn):
        if navn not in VALGT: return
        for_=set(bpy.data.objects); fn()
        for o in set(bpy.data.objects)-for_: o['sett']=navn
    sl=T('stolin','#d3c7b0',None,700)
    def stoler():
        M.gruppe(lambda:M.hvilestol(ask,sl),2.70,12.915,math.pi/2); M.gruppe(lambda:M.hvilestol(ask,sl),2.70,13.915,math.pi/2)
    def benk():
        M.boks('be',1.35,2.95,14.92,15.34,.30,.36,ask,.006); M.pute('bp',(2.15,15.13,.395),(.79,.205,.042),sete,e=.1)
        for bx in(1.45,2.85): M.boks('bb',bx-.02,bx+.02,14.95,15.31,.0,.30,ask,.004)
    merk('to_stoler',stoler); merk('benk',benk)
    M.teppe(.95,3.25,12.085,14.745,tp)
    def rundt():
        M.dreid('bord',[(.001,.40),(.40,.40),(.41,.388),(.40,.37),(.001,.37)],ask,(1.70,13.415,0),72)
        for k in range(3): a=k*2.094+.4; M.stang('b',(1.70+.29*math.cos(a),13.415+.29*math.sin(a),0),(1.70+.25*math.cos(a),13.415+.25*math.sin(a),.375),.016,.021,ask)
        M.vase(1.60,13.315,.40,ke[2],.10,.10,2); M.vase(1.85,13.535,.40,ke[1],.06,.13,1)
    merk('rundt',rundt)
    def flis():
        M.flisbord(1.71,13.415,mt['Bøk'],mt['Bøk rav']); M.vase(1.70,13.60,.565,ke[1],.055,.085,1)
    merk('flis',flis)
    zd=min(S_.ray_cast(dg(),(4.152,y,1.6),(0,0,1))[1].z for y in(11.8,13.4,15.2))-.001; print('GARDIN',round(zd,3))
    def skinne_hvit():                                                     # tidligere utgave, beholdt: hvit skinne oppe ved taket
        M.boks('skinne',4.122,4.152,11.40,15.66,zd-.016,zd,M.enkel('skinnehvit','#f2f1e8',.88),0)
        M.gardin(4.098,15.14,4.098,15.395,.015,zd-.012,lin,6,.040); M.gardin(4.098,15.405,4.098,15.66,.015,zd-.012,lin,6,.040)
    def skinne_ask(ned=0.):                                                # Viktors gardinlist, samme ask som rundt vinduene; ned = m lavere
        tr=[S_.ray_cast(dg(),(3.9,y,zd-.03),(1,0,0))[1].x for y in(11.8,13.4,15.2)]; xw=min(tr)
        print('GARDINLIST vegg',[round(q,3) for q in tr],'dor',[round(S_.ray_cast(dg(),(3.9,y,1.6),(1,0,0))[1].x,3) for y in(11.8,12.4,13.0,13.6,14.2,14.8)])
        r=[]; M.gruppe(lambda:r.append(M.gardinlist(4.26,zd-.010-ned,ask,M.enkel('skinnemetall','#b9b9b6',.35,1),((3.74,3.995),(4.005,4.26)))),xw,11.40,math.pi/2)
        xg=xw-r[0][0]
        for a,b in((15.14,15.395),(15.405,15.66)): M.gardin(xg,a,xg,b,.015,r[0][1],lin,6,.024)    # 5 cm dype folder: går akkurat fri av gulvlisten (15 mm)
    if 'GS_ask' in VALGT:                                                  # prøve, 10 cm lavere: vises bare i vyene JL (se kamera)
        f0=set(bpy.data.objects); skinne_ask(.10)                          # før den høye, så strålen mot veggen ikke treffer listen
        for o in set(bpy.data.objects)-f0: o['sett']='GS_ask_lav'; o.hide_render=True
    merk('GS_hvit',skinne_hvit); merk('GS_ask',skinne_ask)
    yg=S_.ray_cast(dg(),(.6,14.95,1.9),(0,1,0))[1].y; print('GAVL',round(yg,3))
    op=bpy.data.materials.new('opal'); op.use_nodes=True; n_=op.node_tree; n_.nodes.clear(); o_=n_.nodes.new('ShaderNodeOutputMaterial'); e_=n_.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value=(1,.62,.33,1); e_.inputs[1].default_value=v_op; n_.links.new(e_.outputs[0],o_.inputs[0])
    FB=['#8b8f7b','#ab8570','#e6dfd0','#d8d0c0','#6f7683','#c4b498']; xc=.60; yb=yg-.001
    merk('H1',lambda:M.hylle_stige(xc,yb,mt['Eik st'],mt['Eik l'],FB,ke,op))
    merk('H2',lambda:M.hylle_svev(xc,yb,mt['Eva ram'],FB,ke,op))
    merk('H3',lambda:M.hylle_tarn(xc,yb,mt['Ask stående'],ask,FB,ke,op))
    merk('H4',lambda:M.tavle(xc,yb,1.12,.60,.80,mt['Eik l']))
    merk('H6',lambda:M.hylle_e3(xc,yb,mt['Eik l'],mt['Eva ram'],['#6f7683','#e6dfd0','#ab8570'],mt['Mässing'] if 'Mässing' in mt else M.enkel('msg','#c9a35b',.22,1)))
    merk('H5',lambda:M.hylle_e2(xc,yb,mt['Eik l'],mt['Eva ram'],['#6f7683','#e6dfd0','#ab8570'],mt['Mässing'] if 'Mässing' in mt else M.enkel('msg','#c9a35b',.22,1)))
    xv=lambda y,z:S_.ray_cast(dg(),(.9,y,z),(-1,0,0))[1].x+.001
    x1_,x2_=xv(15.30,1.9),xv(11.98,2.0); print('LANGVEGG',round(x1_,3),round(x2_,3))
    fb=['#8b8f7b','#e6dfd0','#6f7683','#d8d0c0','#ab8570','#c4b498']
    for nn,fn in(('VA',lambda:M.hv_a(0,mt['Eva ram'])),('VB',lambda:M.hv_b(0,ask,fb)),('VC',lambda:M.hv_c(0,mt['Eik l'],fb)),('VD',lambda:M.hv_d(0,ask)),('VE',lambda:M.hv_e(0,mt['Eva ram'],ask,fb,ke[1]))):
        merk(nn,lambda:M.gruppe(fn,x1_,15.30,math.pi/2))
    for nn,a_,b_ in(('KE',mt['Eik l'],mt['Eik st']),('KB',mt['Bjørk l'],mt['Bjørk st'])): merk(nn,lambda:M.gruppe(lambda:M.hylle_kryss(0,a_,b_,fb,ke),x1_,15.27,math.pi/2))
    merk('TO',lambda:M.gruppe(lambda:M.hylle_to(0,mt['Eik l'],fb,ke,GRONT['bok']),x1_,15.28,math.pi/2))
    merk('H8',lambda:M.gruppe(lambda:M.hylle_e5(0,0,mt['Eik l'],['#8b8f7b','#e6dfd0','#6f7683','#d8d0c0','#ab8570','#c4b498']),x1_,15.30,math.pi/2))
    def stor(): M.stortavle(.90,1.20,mt['Eva ram'],GRONT['tavla'])
    def stor_():
        f0=set(bpy.data.objects); M.gruppe(stor,x2_,11.99,math.pi/2)
        for o in set(bpy.data.objects)-f0: o.matrix_world=__import__('mathutils').Matrix.Translation((0,0,.98))@o.matrix_world
    merk('T1',stor_)
    merk('P1',lambda:M.monstera(.60,15.40,M.enkel('potte','#c9beac',.85),M.enkel('jord','#3a2c22',.95),1.02,5,yb,.172))
    M.oslolampe(3.62,15.28,M.enkel('lampesort','#161616',.45),M.gardinmat('skjerm','#cdbb9d'),M.enkel('resotekst','#2a211a',.8),math.radians(-168))
    # Tidligere utkast, beholdt: M.leselampe(.40,14.70,(.78,13.98,.72),M.enkel('lampesort','#161616',.45),M.enkel('leseskjerm','#cdbb9d',.6))
    M.pullampe(.40,14.65,(.78,13.98,.72),mt['Eik st'],mt['Eik l'],M.gardinmat('pullskjerm','#f1ece0'),M.enkel('lampesort','#161616',.45))
    # medievegg: benk, tv, skinner, kart
    M.boks('lb',.22,2.0,yv+.005,yv+.42,.16,.50,ask,.004)
    for k in range(3):
        if k==1: 
            for q in range(26): M.boks('ls',.80+q*.0232,.80+q*.0232+.012,yv+.42,yv+.436,.17,.48,mt['Ask stående'],.001)
        else: M.boks('ls',.225+k*.592,.225+k*.592+.587,yv+.42,yv+.438,.165,.48,ask,.003)
    M.vase(.42,yv+.22,.50,ke[0],.22,.085,0); M.kvist(.42,yv+.22,.69,kv,bl,.42,5,9)
    sv=M.enkel('tvsort','#0b0c0d',.12); M.boks('tv',1.11-.615,1.11+.615,yv+.012,yv+.045,.80,1.51,sv,.003)
    PO=['#2f4f9b','#4f7fc0','#7fb0dc','#3c8a4a','#9cc04b','#e9c23c','#8a5233','#fafafa']
    PJ=['#d9cfbc','#e2dacb','#ebe5d9','#8b8f7b','#a8aa92','#c9ab86','#8d6250','#fbf9f4']
    hv=M.enkel('ramme','#ece8df',.4)
    for n,pal,dz in(q for q in(('KA_lukket',PO,0),('KJ_lukket',PJ,0),('KA_apen',PO,.76)) if q[0] in VALGT):
        for o in M.lego_kart(n,1.11+.776,yv+.058,.765+dz,pal,hv): o['sett']=n
    # tynn messinglist med lys over

