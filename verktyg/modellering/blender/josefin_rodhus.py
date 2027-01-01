"""Det røde huset (huskropp 1): smal vit träpanel i hallen och i badrummets tak, och ett förslag till badrummets väggar.
Körs bara för vyerna som börjar med RH. Vardagsrummet (josefin.py), allrummet och sovrummet ändras inte här.
Meter, husets koordinater."""
import math

import bpy
import graf
import josefin_matplass as MP
import josefin_mobler as M
import material
import numpy as np
from mathutils import Matrix, Vector

HALL_PANEL = True                                                # väggarna i hallen (taket och väggen 1D har redan panel)
BAD_TAK = True                                                   # badrummets tak: samma smala panel (Josefin 2026-12-31)
BAD_FLIS = {'1SO'}                                               # FÖRSLAG: kakel på väggen vid badkaret (våtzon 1)
Y0, X0, B = 11.073, 2.155, 4.687 / 49 * 1000                     # samma fogar som i vardagsrummets tak
GAIN = {'RHA': 1.8, 'RHAH': 2.1, 'RHB': 1.5, 'RHB5': 1.75, 'RHB6': .8}
G = dict(typ='bradpanel', behandling='tackfarg', farg='#fbfbf8', farg2='#f3f2ee', genomslag=.03, strimmor=0.,
         relief=.5, kvistar=1.1, skarvar=0., grovhet=.62, variation=.02, fog=3.5, bredd=B, kvistsyn=.13, kvistandel=.6)


# Bricmate J-Limestone Select White Honed (Josefin 2026-12-31): 60x60 på golv och väggar, J073 7,2x29,7 i fiskben i duschen,
# 60x60 på hallens golv. False: den tidigare Jura-plattan och ekgolvet i hallen
LIMESTONE, HALL_FLIS = True, True
HOG = 1.11                                                       # RHBJ, RHBK: högre sten, i höjd med fönstrets underkant (Josefin 2026-12-31)
LAG = .90                                                        # RHBI: stenens höjd (Josefin 2026-12-31: längre ned än 1,2 m)
TORKVAGG, BANK = [], []                                          # förslaget RHBI: väggen med handdukstorken (1A), bänkskivan
KARVAGG, STENVAGG = [], {}                                       # väggen vid badkaret (1SO), se kamera()
STEN = dict(fog=2., fogfarg='#c4bdb2', variation=.05, grovhet=.5)      # stenen: Bricmates bilder, texturer/josefin_limestone.jpg
# Hallen: takfönstrets kalla ljus gör stenen grå; vyerna RHA får golv och vitbalans som stämmer med badet (Josefin 2026-12-31)
# 2027-01-01 21:20: mätt mot väggen blev stenen för gul (.64 .59 .50 mot rätt .59 .56 .53), så ton och vitbalans är neutrala igen
HALLTON, HALLWB = (.98, .97, .98), (1., 1., 1.)
# Plattorna slutar där väggarna slutar (Josefin 2026-12-31): ändbrädan på 1D, x 2,165; utanför ligger ekgolvet
HALLGOLV = ((.13, 1.66, 7.19, 9.36), (.13, 2.165, 9.36, 10.94))


def ytplan(g):
    """(u, v, väljare) i meter i väggens eller golvets plan."""
    m = g.matte
    geo = g.nod('ShaderNodeNewGeometry')
    x, y, z = g.sep(geo.outputs['Position'])
    n = g.sep(geo.outputs['True Normal'])
    plan = m('GREATER_THAN', m('ABSOLUTE', n[2]), .7)
    ly = m('GREATER_THAN', m('ABSOLUTE', n[0]), m('ABSOLUTE', n[1]))
    val = lambda q, a, b: m('ADD', m('MULTIPLY', q, a), m('MULTIPLY', m('SUBTRACT', 1., q), b))
    return val(plan, x, val(ly, y, x)), val(plan, y, z), val


def stenbild(g, a, b, val, s):
    """Bricmates egna bilder av plattan (två motiv bredvid varandra i en bild): a, b 0-1 i plattan, s slumptal; speglas slumpvis."""
    from pathlib import Path
    m = g.matte
    im = bpy.data.images.load(str(Path(__file__).resolve().parents[3] / 'modeller/trebodar/texturer/josefin_limestone.jpg'),
                              check_existing=True)
    motiv, sa, sb = (m('GREATER_THAN', q, .5) for q in s[:3])
    a, b = val(sa, m('SUBTRACT', 1., a), a), val(sb, m('SUBTRACT', 1., b), b)
    a, b = (m('ADD', m('MULTIPLY', q, .99), .005) for q in (a, b))
    t = g.nod('ShaderNodeTexImage', {'image': im, 'extension': 'EXTEND'},
              Vector=g.vektor(m('MULTIPLY', m('ADD', a, motiv), .5), b, 0.))
    return g.vmatte('MULTIPLY', t.outputs['Color'], (1.17, 1.22, 1.22))    # mätt mot Bricmates rumsbild "Lyst baderom": plattan / vitt = .78 .76 .71


def blandflis(g, p):
    """Väggarnas plattor som i Bricmates rumsbild: liggande rader 30x60 och 20x60 om vartannat, förskjutna. Hel platta överst vid 0,9 m."""
    m, lin = g.matte, g.linj
    u, v, val = ytplan(g)
    v = m('ADD', v, .5 * 4 + .1)
    per = m('FLOOR', m('DIVIDE', v, .5))
    r = m('SUBTRACT', v, m('MULTIPLY', per, .5))
    lag = m('GREATER_THAN', r, .3)                               # 1 i raden med 20 cm höga plattor
    rad, h, lv = lin((per, 2.), (lag, 1.)), lin((lag, -.1), bas=.3), lin((r, 1.), (lag, -.3))
    a = lin((u, 1 / .6), (m('FRACT', m('MULTIPLY', rad, .37)), 1.), bas=20.)
    i = m('FLOOR', a)
    fa = m('SUBTRACT', a, i)
    kant = m('MINIMUM', m('MULTIPLY', m('MINIMUM', fa, m('SUBTRACT', 1., fa)), .6), m('MINIMUM', lv, m('SUBTRACT', h, lv)))
    tal = lin((i, 17.13), (rad, 3.71))
    s, t = g.slump4(tal), g.slump4(m('ADD', tal, 511.3))
    b = m('ADD', m('DIVIDE', lv, .6), m('MULTIPLY', t[1], lin((h, -1 / .6), bas=1.)))
    stenyta(g, p, stenbild(g, fa, b, val, s), kant, s[3])


def stenyta(g, p, sten, kant, r):
    m, lin = g.matte, g.linj
    f = float(p.get('fog', 2.)) / 1000
    fog, rund = g.jamn(kant, f / 2, f / 2 - .0004), g.jamn(kant, f / 2 + .0015, f / 2)
    platta = g.ljus(sten, lin((m('SUBTRACT', r, .5), float(p.get('variation', .05))), bas=1.))
    g.yta(g.blanda(fog, platta, graf.rgba(p['fogfarg'])), lin((fog, .25), bas=float(p.get('grovhet', .5))), 0.,
          lin((fog, -.0005), (rund, -.0002)), styrka=1., avstand=1.)


def storflis(g, p):
    """Kvadratiska plattor med raka fogar, varje platta med Bricmates bild."""
    m = g.matte
    u, v, val = ytplan(g)
    S = float(p.get('storlek', 599.)) / 1000
    a, b = g.linj((u, 1 / S), bas=100. - .15 / S), g.linj((v, 1 / S), bas=100.)
    i, j = m('FLOOR', a), m('FLOOR', b)
    fa, fb = m('SUBTRACT', a, i), m('SUBTRACT', b, j)
    kant = m('MULTIPLY', m('MINIMUM', m('MINIMUM', fa, m('SUBTRACT', 1., fa)), m('MINIMUM', fb, m('SUBTRACT', 1., fb))), S)
    s = g.slump4(g.linj((i, 17.13), (j, 3.71)))
    sten = stenbild(g, fa, fb, val, s)
    if 'ton' in p:                                               # bara hallens vyer, se HALLTON
        sten = g.vmatte('MULTIPLY', sten, p['ton'])
    stenyta(g, p, sten, kant, s[3])


def fiskben(g, p):
    """Fiskben 45 grader av plattor 1:4 (bredd mm inklusive fog), i väggens eller golvets plan, varje platta med egen sten."""
    m, lin = g.matte, g.linj
    u, v, val = ytplan(g)
    inv = lambda q: m('SUBTRACT', 1., q)
    W = float(p.get('bredd', 74.5)) / 1000
    k2 = 1 / (math.sqrt(2) * W)
    a, b = lin((u, k2), (v, k2), bas=800.), lin((u, -k2), (v, k2), bas=800.)
    i, j = m('FLOOR', a), m('FLOOR', b)
    fa, fb = m('SUBTRACT', a, i), m('SUBTRACT', b, j)
    k = m('MODULO', m('ADD', m('SUBTRACT', i, j), 800.), 8.)
    ligg = m('LESS_THAN', k, 3.5)
    bak = m('SUBTRACT', 7., k)
    langs, tvars = val(ligg, m('ADD', k, fa), m('ADD', bak, fb)), val(ligg, fb, fa)
    iu, iv = val(ligg, m('SUBTRACT', i, k), i), val(ligg, j, m('SUBTRACT', j, bak))
    kant = m('MULTIPLY', m('MINIMUM', m('MINIMUM', langs, m('SUBTRACT', 4., langs)), m('MINIMUM', tvars, inv(tvars))), W)
    tal = lin((iu, 17.13), (iv, 3.71), (ligg, .37))
    s, t = g.slump4(tal), g.slump4(m('ADD', tal, 511.3))
    A, B4 = 4 * W / .6, W / .6                                    # biten som skärs ur bilden av 60x60-plattan
    a2 = m('ADD', m('MULTIPLY', m('MULTIPLY', langs, .25), A), m('MULTIPLY', t[1], 1 - A))
    b2 = m('ADD', m('MULTIPLY', tvars, B4), m('MULTIPLY', t[2], 1 - B4))
    stenyta(g, p, stenbild(g, a2, b2, val, s), kant, s[3])


def flis():
    """Byter badrummets kakel och klinker, och lägger hallens golv."""
    material.TYPER['fiskben'] = fiskben
    material.TYPER['storflis'] = storflis
    material.TYPER['blandflis'] = blandflis
    material.skapa('RH flis vegg', {**STEN, 'typ': 'blandflis', 'variation': .08, 'fogfarg': '#c0b8aa'})
    material.skapa('RH flis stor', {**STEN, 'typ': 'storflis', 'storlek': 599.})
    material.skapa('RH flis fiskben', {**STEN, 'typ': 'fiskben', 'bredd': 74.5, 'variation': .2, 'fogfarg': '#aca499'})
    n = [0, 0]
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not o.get('sokvag'):
            continue
        for q in o.material_slots:
            if q.material and q.material.name in ('Kakel', 'Klinker'):
                h = [o.matrix_world @ Vector(b) for b in o.bound_box]
                c = sum(h, Vector()) / 8
                golv = max(b.z for b in h) < .15                 # fiskben bara på duschens golv (Josefin 2026-12-31)
                dusch = golv and c.y > 7.12 and c.x > 2.1
                print('RODHUS flis', o['sokvag'], [round(k, 2) for k in c], golv, dusch)
                q.link = 'OBJECT'
                q.material = bpy.data.materials['RH flis fiskben' if dusch else 'RH flis stor' if golv else 'RH flis vegg']
                n[dusch] += 1
    print('RODHUS flis, stora och fiskben', n)
    if HALL_FLIS:
        for x0, x1, y0, y1 in HALLGOLV:
            M.obj('rhgolv', [(x0, y0, .002), (x1, y0, .002), (x1, y1, .002), (x0, y1, .002)], [(0, 1, 2, 3)],
                  bpy.data.materials['RH flis stor'], False)


# omålad panel i badrummets tak (Josefin 2026-12-31), samma brädor: ljus gran
TRA = dict(typ='bradpanel', behandling='obehandlad', farg='#e6d2ae', farg2='#cba97a', farg3='#d8b98c', kvistfarg='#94683c', brun=.25,
           strimmor=0., fibrer=.5, relief=.4, kvistar=1.1, skarvar=0., grovhet=.6, variation=.07, fog=3.5, bredd=B, kvistandel=.6)
# Josefin 2027-01-01: ljusare, lite vitpigmenterat men fortfarande trä, med tydliga mellanrum mellan brädorna som i den vita panelen
TRALJUS = {**TRA, 'farg': '#efe6d6', 'farg2': '#dccdb2', 'farg3': '#e5d7bd', 'kvistfarg': '#bfa27c', 'brun': .15, 'variation': .05, 'fog': 5.5}
VITA = []                                                        # badrummets tak och panelade väggar: (slot, panel, alternativ i RHBK/RHBL, a, b)


def panelmat(o, d, tak, G=G, namn='RHPanel'):
    """Panelens material för delen: brädorna stående på väggen, längs fallet i taket; fogarna i husets rutnät."""
    R = np.array(o.matrix_world.to_3x3())
    R = R / np.linalg.norm(R, axis=0)
    vt = 1 if tak or d[0] < d[1] else 0
    it = int(np.argmax(abs(R[vt])))
    il = max((i for i in range(3) if i != it), key=lambda i: abs(R[0 if tak else 2, i]))
    tk = 1. if R[vt, it] > 0 else -1.
    sk = round(float(o.matrix_world.translation[vt]) - (Y0 if vt else X0), 4)
    langs, tvars = 'xzy'[il], 'xzy'[it]                          # materialens axlar är modellens (y och z byter plats i Blender)
    nm = f"{namn} {langs}{tvars}{tk:.0f}{sk}"
    if nm not in bpy.data.materials:
        material.skapa(nm, {**G, 'riktning': langs, 'tvars': tvars, 'tecken': tk, 'skift': sk})
    return bpy.data.materials[nm]


def inred():
    bpy.context.view_layer.update()
    n = {}
    for o in list(bpy.data.objects):
        sv = o.get('sokvag', '')
        malad = any(q.material and q.material.name == 'Våtrumsfärg' for q in o.material_slots)
        if o.type != 'MESH' or '/Invändigt/' not in sv and not malad:
            continue
        c = np.array([o.matrix_world @ Vector(b) for b in o.bound_box])
        a, b = c.min(0), c.max(0)
        m, d = (a + b) / 2, b - a
        for q in o.material_slots:
            namn = q.material.name if q.material else ''
            ny, vad = None, ''
            if namn == 'Takpanel' and BAD_TAK:
                ny, vad = panelmat(o, d, True), 'badets tak'
            elif namn == 'Gips' and HALL_PANEL and .05 < m[0] < 3.36 and 7.1 < m[1] < 11. and 'Innertak' not in sv:
                ny, vad = panelmat(o, d, False), 'hallen'
                HALLVAGG.append((q, ny, q.material))
                if a[0] > 1.40 and a[1] > 7.15 and b[1] < 9.60 and b[0] < 2.35:    # väggen runt garderoben, se kamera()
                    GARDVAGG.append((q, ny, q.material))
                    print('RODHUS garderobsvägg', sv, np.round(a, 2), np.round(b, 2))
            elif namn == 'Gips' and ('Innertak 1SO' in sv or 'Innertak 1NV' in sv) and a[0] < 3. and a[1] < 9.3 and b[1] > 7.3:
                ny, vad = panelmat(o, d, True), 'hallens tak innerst'    # Josefin 2027-01-01 22:13: panel i hela taket
            elif namn == 'Våtrumsfärg' and not any(f'Insida {k}' in sv for k in BAD_FLIS):    # också runt skåpet (Josefin 2026-12-31)
                ny, vad = panelmat(o, d, False), 'badets väggar'
            elif namn == 'Våtrumsfärg' and any(f'Insida {k}' in sv for k in BAD_FLIS):
                ny, vad = bpy.data.materials['Kakel'], 'kakel'
                KARVAGG.append((q, panelmat(o, d, False), a, b))
            elif namn == 'Kakel' and d[1] < .03 and d[0] > .1 and 6.9 < m[1] < 7.15 and m[0] < 2.1:
                q.link = 'OBJECT'
                TORKVAGG.append((q, panelmat(o, d, False), a, b))
            if ny:
                if vad in ('badets tak', 'badets väggar'):
                    tak = vad == 'badets tak'
                    VITA.append((q, ny, panelmat(o, d, True, TRA, 'RHTra') if tak else q.material,
                                 panelmat(o, d, True, TRALJUS, 'RHTraljus') if tak else q.material, a, b))
                q.link = 'OBJECT'
                q.material = ny
                n[vad] = n.get(vad, 0) + 1
                print('RODHUS', vad, sv, np.round(a, 2), np.round(b, 2))
    print('RODHUS', n)
    if not {'badets tak', 'hallen', 'badets väggar', 'kakel'} <= set(n):
        raise RuntimeError(f"RODHUS: något hittades inte: {n}")
    if LIMESTONE:
        flis()
    matplatsen()
    hallmobel()
    bildvagg()                                                   # halltavlor() är växtbilderna som visades först, sparade


# knoppar på långväggen: (y, z, radie, utstick, form, träslag); form k kula, s skiva, t tratt
KNOPPAR = ((7.72, 1.62, .030, .060, 'k', 'ek'), (7.83, 1.24, .045, .055, 's', 'ask'), (7.90, 1.86, .022, .050, 'k', 'valnöt'), (7.98, 1.50, .038, .065, 't', 'björk'),
           (8.07, 1.06, .024, .050, 'k', 'körsbär'), (8.13, 1.72, .050, .055, 's', 'valnöt'), (8.24, 1.33, .030, .060, 'k', 'björk'), (8.33, 1.90, .034, .060, 't', 'ask'),
           (8.38, 1.56, .022, .050, 'k', 'ek'), (8.45, 1.12, .042, .055, 's', 'ek'), (8.56, 1.74, .030, .060, 'k', 'körsbär'), (8.62, 1.38, .048, .055, 's', 'björk'),
           (8.73, .98, .026, .055, 't', 'valnöt'), (8.76, 1.88, .040, .055, 's', 'ek'), (8.84, 1.58, .026, .055, 'k', 'ask'), (8.92, 1.22, .032, .060, 'k', 'valnöt'),
           (9.02, 1.76, .024, .050, 't', 'björk'), (9.08, 1.44, .044, .055, 's', 'körsbär'), (9.17, 1.06, .030, .060, 'k', 'ask'), (9.24, 1.68, .034, .060, 'k', 'ek'),
           (9.33, 1.34, .042, .055, 's', 'ask'), (9.40, 1.88, .030, .060, 'k', 'valnöt'), (9.47, 1.56, .024, .050, 'k', 'björk'))


# Josefin 2027-01-01 21:38: modernare knoppar. Raka cylindrar och skivor: (y, z, radie, skivans tjocklek, utstick, träslag)
KNOPPAR2 = ((7.78, 1.58, .020, .050, .050, 'ek'), (7.90, 1.22, .040, .020, .048, 'ask'), (7.98, 1.82, .030, .032, .050, 'valnöt'), (8.12, 1.46, .050, .018, .050, 'björk'),
            (8.24, 1.74, .016, .055, .055, 'ask'), (8.26, 1.10, .025, .040, .050, 'körsbär'), (8.42, 1.58, .030, .032, .050, 'ask'), (8.47, 1.90, .045, .020, .048, 'ek'),
            (8.58, 1.28, .020, .050, .050, 'valnöt'), (8.68, 1.70, .050, .018, .050, 'körsbär'), (8.80, 1.08, .035, .024, .048, 'björk'), (8.86, 1.48, .025, .040, .050, 'ek'),
            (8.98, 1.84, .020, .050, .050, 'björk'), (9.06, 1.24, .045, .020, .048, 'valnöt'), (9.16, 1.62, .030, .032, .050, 'ask'), (9.30, 1.40, .020, .050, .050, 'körsbär'),
            (9.38, 1.80, .040, .020, .048, 'ek'))


def hallmobel():
    """Innerst i hallen, andra rundan (Josefin 2027-01-01 21:38): luftigt bord mitt på gaveln utan skor, rektangulär kristallkrona, modernare knoppar, ingen hatt.
    80 x 26 cm: garderobens närmaste dörr går upp cirka 75 grader. Första rundan: hallmobel1(). Syns i RHAH."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()

    def traff(p, d):
        ok, q, *_ = bpy.context.scene.ray_cast(dg, Vector(p), Vector(d))
        if not ok:
            raise RuntimeError(f'RODHUS hallmobel: ingen träff från {p} mot {d}')
        return q
    yw, xw, xo = traff((.8, 8.4, 1.4), (0, -1, 0)).y, traff((.8, 8.5, 1.45), (-1, 0, 0)).x, traff((.8, 7.26, 1.4), (1, 0, 0)).x
    XC, YL = (xw + xo) / 2, yw + .30
    print('RODHUS hallmöbel: gavel y', round(yw, 3), 'x', round(xw, 3), round(xo, 3), 'mitt', round(XC, 3))
    fore = set(bpy.data.objects)
    ask = bpy.data.materials['Ask']
    tra = {'ask': ask, **{n: M.enkel('RH trä ' + n, f, .5) for n, f in (('ek', '#c6aa86'), ('valnöt', '#7d6552'), ('björk', '#e6d8bf'), ('körsbär', '#b98a70'))}}
    massing = M.enkel('RH mässing', '#b8924f', .3, 1)
    B = lambda *a, r=.003, m=ask: M.boks('mob', *a, m, r)
    # bordet: tunn skiva, låg sarg och smala, lätt avsmalnande ben
    x0, x1, y0, y1 = XC - .40, XC + .40, yw + .004, yw + .264
    B(x0, x1, y0, y1, .800, .820)
    B(x0 + .03, x1 - .03, y0 + .016, y0 + .032, .755, .800, r=.002)
    B(x0 + .03, x1 - .03, y1 - .032, y1 - .016, .755, .800, r=.002)
    for x in (x0 + .03, x1 - .03):
        for y in (y0 + .024, y1 - .024):
            M.stang('mob', (x, y, .800), (x, y, 0), .014, .009, ask, 24)
        B(x - .008, x + .008, y0 + .03, y1 - .03, .755, .800, r=.002)
    M.vase(x0 + .13, yw + .13, .820, M.enkel('RH stengods', '#b9a88f', .7), .22, .060, 0)
    M.kvist(x0 + .13, yw + .13, 1.025, tra['valnöt'], M.enkel('RH kvistblad', '#7f8a68', .8), h=.36, n=4, seed=3)
    M.dreid('mob', [(.0005, .004), (.050, .004), (.075, .030), (.080, .030), (.055, 0), (.0005, 0)], tra['valnöt'], (x1 - .16, yw + .135, .820))
    # spegeln, 62 x 84 med smal ram i ask
    sb, z0, z1, r = .31, 1.00, 1.84, .022
    for q in ((-sb, sb, z0, z0 + r), (-sb, sb, z1 - r, z1), (-sb, -sb + r, z0 + r, z1 - r), (sb - r, sb, z0 + r, z1 - r)):
        B(XC + q[0], XC + q[1], yw + .001, yw + .030, q[2], q[3])
    M.obj('mob', [(XC + u * (sb - r), yw + .014, z) for u, z in ((1, z0 + r), (-1, z0 + r), (-1, z1 - r), (1, z1 - r))], [(0, 1, 2, 3)],
          M.enkel('RH spegelglas', '#f3f5f4', .015, 1), False)
    # kristallkronan: rektangulär, 56 x 22 cm, två mässingsramar med prismor
    gl = bpy.data.materials.get('RH kristall') or bpy.data.materials.new('RH kristall')
    gl.use_nodes = True
    n = gl.node_tree
    n.nodes.clear()
    ut, g = n.nodes.new('ShaderNodeOutputMaterial'), n.nodes.new('ShaderNodeBsdfGlass')
    g.inputs['Roughness'].default_value, g.inputs['IOR'].default_value = .0, 1.54
    n.links.new(g.outputs[0], ut.inputs[0])
    for sx, sy, z, lg, nx, ny in ((.28, .11, 2.24, .14, 18, 7), (.21, .055, 2.24, .21, 13, 3)):
        for a, b, antal in (((-sx, -sy), (sx, -sy), nx), ((sx, -sy), (sx, sy), ny), ((sx, sy), (-sx, sy), nx), ((-sx, sy), (-sx, -sy), ny)):
            M.stang('mob', (XC + a[0], YL + a[1], z), (XC + b[0], YL + b[1], z), .005, .005, massing, 12)
            for i in range(antal):
                t = (i + .5) / antal
                x, y = XC + a[0] + (b[0] - a[0]) * t, YL + a[1] + (b[1] - a[1]) * t
                for q in (M.stang('mob', (x, y, z - .010), (x, y, z - lg), .0105, .0085, gl, 6), M.stang('mob', (x, y, z - lg - .002), (x, y, z - lg - .022), .0085, .001, gl, 6)):
                    q.data.polygons.foreach_set('use_smooth', [False] * len(q.data.polygons))
    M.stang('mob', (XC - .28, YL, 2.24), (XC + .28, YL, 2.24), .005, .005, massing, 12)
    for s in (-.18, .18):                                        # två smala stänger upp till det sluttande taket
        M.stang('mob', (XC + s, YL - .11, 2.24), (XC + s, YL + .11, 2.24), .005, .005, massing, 12)
        M.stang('mob', (XC + s, YL, 2.24), (XC + s, YL, traff((XC + s, YL, 1.95), (0, 0, 1)).z + .004), .005, .005, massing, 12)
    em = bpy.data.materials.get('RH kronljus') or bpy.data.materials.new('RH kronljus')
    em.use_nodes = True
    n = em.node_tree
    n.nodes.clear()
    ut, e = n.nodes.new('ShaderNodeOutputMaterial'), n.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value, e.inputs[1].default_value = (1, .78, .52, 1), 6
    n.links.new(e.outputs[0], ut.inputs[0])
    for s in (-.15, -.05, .05, .15):
        p = Vector((XC + s, YL, 2.165))
        M.stang('mob', p + Vector((0, 0, .075)), p + Vector((0, 0, .02)), .009, .009, massing, 12)
        M.pute('mob', p, (.014, .014, .022), em, e=.7, n=16).visible_shadow = False
        lj = bpy.data.lights.new('mob', 'POINT')
        lj.energy, lj.color, lj.shadow_soft_size = 2.2, (1, .82, .62), .014    # ljusare (Josefin 2027-01-01 22:14: "er det for mørkt?")
        o = bpy.data.objects.new('mob', lj)
        o.location = p
        bpy.context.scene.collection.objects.link(o)
    # knopparna: plan framsida, fin fasad kant, smal hals mot väggen
    for y, z, r, tj, ut_, t in KNOPPAR2:
        t = 'ek' if t == 'körsbär' else t                        # lugnare: det röda trät bort (Claudes förslag 22:15)
        if ut_ > tj:
            M.stang('mob', (xw - .002, y, z), (xw + ut_ - tj + .002, y, z), min(.011, r * .6), min(.011, r * .6), tra[t])
        o = M.stang('mob', (xw + ut_ - tj, y, z), (xw + ut_, y, z), r, r, tra[t], 56)
        o.data.polygons.foreach_set('use_smooth', [len(q.vertices) == 4 for q in o.data.polygons])
        b = o.modifiers.new('b', 'BEVEL')
        b.width, b.segments, b.limit_method = .0018, 2, 'ANGLE'
    handduk(M.tyg('RH linne', '#ddd3c1', '#cfc4b0'), .16, .60, .48, (xw + .030, 8.58, 1.300), -math.pi / 2, 4)
    for o in set(bpy.data.objects) - fore:
        o.name = 'rhmobel'


def hallmobel1():
    """FÖRSTA rundan, sparad, körs inte. Innerst i hallen (Josefin 2027-01-01): möbel med lådor och skohylla, spegel med ram, fyrkantig kristallkrona och knoppar på långväggen.
    92 x 34 cm, så att garderobens dörrar går upp 90 grader bredvid."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()

    def traff(p, d):
        ok, q, *_ = bpy.context.scene.ray_cast(dg, Vector(p), Vector(d))
        if not ok:
            raise RuntimeError(f'RODHUS hallmobel: ingen träff från {p} mot {d}')
        return q
    XC, YL = .61, 7.50
    yw, xw, zt = traff((XC, 8.4, 1.4), (0, -1, 0)).y, traff((.8, 8.5, 1.45), (-1, 0, 0)).x, traff((XC, YL, 1.4), (0, 0, 1)).z
    print('RODHUS hallmöbel: gavel y', round(yw, 3), 'långvägg x', round(xw, 3), 'tak z', round(zt, 3))
    fore = set(bpy.data.objects)
    ask = bpy.data.materials['Ask']
    tra = {'ask': ask, **{n: M.enkel('RH trä ' + n, f, .5) for n, f in (('ek', '#c6aa86'), ('valnöt', '#7d6552'), ('björk', '#e6d8bf'), ('körsbär', '#b98a70'))}}

    def kula(c, rx, r, m, axel='x'):                             # rund knopp: halva tjockleken rx längs axeln, radien r
        o = M.dreid('mob', [(max(.0003, r * math.sin(math.pi * i / 16)), rx * math.cos(math.pi * i / 16)) for i in range(16, -1, -1)], m, c, 32)
        o.rotation_euler = (0, math.pi / 2, 0) if axel == 'x' else (math.pi / 2, 0, 0)
    massing = M.enkel('RH mässing', '#b8924f', .3, 1)
    B = lambda *a, r=.003, m=ask: M.boks('mob', *a, m, r)
    x0, x1, yf = XC - .46, XC + .46, yw + .34
    B(x0 - .008, x1 + .008, yw + .002, yf + .012, .80, .826)
    for x in (x0, x1 - .024):
        B(x, x + .024, yw + .004, yf, 0, .80)
    B(x0 + .024, x1 - .024, yw + .004, yw + .014, .10, .80, r=0)
    B(x0 + .024, x1 - .024, yw + .014, yf - .02, .588, .606)
    for a, b, k in ((x0 + .027, XC - .002, 'valnöt'), (XC + .002, x1 - .027, 'körsbär')):
        B(a, b, yf - .020, yf - .001, .612, .796)
        M.stang('mob', ((a + b) / 2, yf - .002, .704), ((a + b) / 2, yf + .020, .704), .007, .007, tra[k])
        kula(((a + b) / 2, yf + .026, .704), .012, .018, tra[k], 'y')
    for z in (.11, .35):                                         # skohyllans ribbor, lätt lutande framåt
        for i in range(6):
            B(x0 + .024, x1 - .024, yw + .03 + i * .05, yw + .062 + i * .05, z + .012 - .004 * i, z + .028 - .004 * i, r=.002)
    for (n, f), x, z in zip((('a', '#6e5a48'), ('b', '#d8cdb8'), ('c', '#8a9078'), ('d', '#3f4348'), ('e', '#b98a6a')), (XC - .28, XC, XC + .28, XC - .17, XC + .17), (.135, .135, .135, .375, .375)):
        ms, su = M.enkel('RH sko ' + n, f, .7), M.enkel('RH sula', '#efe9dc', .7)
        for s in (-.056, .056):
            M.pute('mob', Vector((x + s, yw + .185, z + .010)), (.046, .135, .012), su, e=.7, n=24)
            M.pute('mob', Vector((x + s, yw + .195, z + .045)), (.042, .125, .034), ms, e=.8, n=24)
            M.pute('mob', Vector((x + s, yw + .115, z + .075)), (.036, .048, .040), ms, e=.8, n=24)
    M.vase(x0 + .14, yw + .17, .826, M.enkel('RH stengods', '#b9a88f', .7), .22, .065, 0)
    M.kvist(x0 + .14, yw + .17, 1.03, tra['valnöt'], M.enkel('RH kvistblad', '#7f8a68', .8), h=.38, n=4, seed=3)
    M.dreid('mob', [(.0005, .004), (.055, .004), (.085, .034), (.090, .034), (.060, 0), (.0005, 0)], tra['valnöt'], (x1 - .18, yw + .19, .826))
    # spegeln, 62 x 84 med ram i ek
    sb, z0, z1, r = .31, .99, 1.83, .040
    for q in ((-sb, sb, z0, z0 + r), (-sb, sb, z1 - r, z1), (-sb, -sb + r, z0 + r, z1 - r), (sb - r, sb, z0 + r, z1 - r)):
        B(XC + q[0], XC + q[1], yw + .001, yw + .030, q[2], q[3], m=tra['ek'])
    M.obj('mob', [(XC + u * (sb - r), yw + .014, z) for u, z in ((1, z0 + r), (-1, z0 + r), (-1, z1 - r), (1, z1 - r))], [(0, 1, 2, 3)],
          M.enkel('RH spegelglas', '#f3f5f4', .015, 1), False)
    # kristallkronan: två fyrkantiga mässingsramar med prismor
    gl = bpy.data.materials.get('RH kristall') or bpy.data.materials.new('RH kristall')
    gl.use_nodes = True
    n = gl.node_tree
    n.nodes.clear()
    ut, g = n.nodes.new('ShaderNodeOutputMaterial'), n.nodes.new('ShaderNodeBsdfGlass')
    g.inputs['Roughness'].default_value, g.inputs['IOR'].default_value = .0, 1.54
    n.links.new(g.outputs[0], ut.inputs[0])
    for s, z, lg, antal in ((.17, 2.24, .15, 11), (.11, 2.26, .24, 7)):
        for a, b in (((-s, -s), (s, -s)), ((s, -s), (s, s)), ((s, s), (-s, s)), ((-s, s), (-s, -s))):
            M.stang('mob', (XC + a[0], YL + a[1], z), (XC + b[0], YL + b[1], z), .006, .006, massing, 12)
            for i in range(antal):
                t = (i + .5) / antal
                x, y = XC + a[0] + (b[0] - a[0]) * t, YL + a[1] + (b[1] - a[1]) * t
                o = M.stang('mob', (x, y, z - .010), (x, y, z - lg), .0105, .0085, gl, 6)
                p = M.stang('mob', (x, y, z - lg - .002), (x, y, z - lg - .022), .0085, .001, gl, 6)
                for q in (o, p):
                    q.data.polygons.foreach_set('use_smooth', [False] * len(q.data.polygons))
    for s in (-1, 1):
        M.stang('mob', (XC - .17, YL + s * .17 * 0 + s * .055, 2.24), (XC + .17, YL + s * .055, 2.24), .005, .005, massing, 12)
    M.stang('mob', (XC, YL, 2.24), (XC, YL, zt), .006, .006, massing, 12)
    B(XC - .06, XC + .06, YL - .06, YL + .06, zt - .03, zt + .01, m=massing)
    em = bpy.data.materials.get('RH kronljus') or bpy.data.materials.new('RH kronljus')
    em.use_nodes = True
    n = em.node_tree
    n.nodes.clear()
    ut, e = n.nodes.new('ShaderNodeOutputMaterial'), n.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value, e.inputs[1].default_value = (1, .72, .42, 1), 6
    n.links.new(e.outputs[0], ut.inputs[0])
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = Vector((XC + sx * .055, YL + sy * .055, 2.17))
            M.stang('mob', p + Vector((0, 0, .07)), p + Vector((0, 0, .02)), .009, .009, massing, 12)
            M.pute('mob', p, (.014, .014, .022), em, e=1., n=16).visible_shadow = False
            lj = bpy.data.lights.new('mob', 'POINT')
            lj.energy, lj.color, lj.shadow_soft_size = .5, (1, .74, .46), .014
            o = bpy.data.objects.new('mob', lj)
            o.location = p
            bpy.context.scene.collection.objects.link(o)
    # knopparna på långväggen, med en halsduk och en hatt
    for y, z, r, ut_, form, t in KNOPPAR:
        m = tra[t]
        if form == 's':
            M.stang('mob', (xw - .002, y, z), (xw + ut_ - .018, y, z), .011, .011, m)
            kula((xw + ut_ - .008, y, z), .012, r, m)
        elif form == 'k':
            M.stang('mob', (xw - .002, y, z), (xw + ut_ - r * .6, y, z), .010, .009, m)
            kula((xw + ut_ - r * .5, y, z), r, r, m)
        else:
            M.stang('mob', (xw - .002, y, z), (xw + ut_, y, z), r * .45, r, m, 32)
    handduk(M.tyg('RH salvia', '#b3b8a4', '#a4aa94'), .17, .62, .50, (xw + .030, 8.24, 1.352), -math.pi / 2, 4)
    stra = M.enkel('RH stråhatt', '#dfcfae', .9)
    kula((xw + .052, 9.02, 1.70), .008, .165, stra)
    kula((xw + .066, 9.02, 1.70), .085, .088, stra)
    for o in set(bpy.data.objects) - fore:
        o.name = 'rhmobel'


# Josefins skiss "alternativ A" (2027-01-01), 8 punkter per cm: (ytterkant, ramens bredd, trä), och duken 50 x 70 utan ram
BILDRAMAR = (((38, 23, 269, 302), 20, 'm'), ((293, 23, 477, 207), 12, 'l'), ((509, 23, 773, 287), 12, 'l'), ((796, 31, 1004, 287), 32, 'd'),
             ((293, 231, 485, 492), 12, 'l'), ((78, 330, 246, 538), 32, 'd'), ((533, 310, 733, 470), 20, 'm'), ((764, 318, 948, 462), 20, 'm'),
             ((38, 570, 302, 913), 12, 'l'), ((361, 523, 545, 771), 12, 'l'), ((341, 803, 565, 1027), 32, 'd'), ((94, 937, 254, 1057), 20, 'm'))
DUK = (605, 494, 1004, 1053)


def bildvagg(xc=1.14, z=.82):
    """Bildväggen på 1D mot hallen, till höger när man ser mot entrédörren: 12 ramar och en duk med många små barnbilder.
    Motiven (texturer/josefin_hallbilder.jpg) är egna teckningar som exempel; de riktiga bilderna är familjens."""
    from pathlib import Path
    bpy.context.view_layer.update()
    traff, p, *_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((xc, 10.2, 1.45)), Vector((0, 1, 0)))
    if not traff or not 10.8 < p.y < 11.:
        raise RuntimeError(f'RODHUS bildvagg: väggen hittades inte, {p}')
    mb = bpy.data.materials.new('RH barnbilder')
    mb.use_nodes = True
    t = mb.node_tree.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(str(Path(__file__).resolve().parents[3] / 'modeller/trebodar/texturer/josefin_hallbilder_dov.jpg'), check_existing=True)   # dovare färger (Josefin 2027-01-01); de första: josefin_hallbilder.jpg
    bs = next(n for n in mb.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bs.inputs['Roughness'].default_value = .55
    mb.node_tree.links.new(t.outputs['Color'], bs.inputs['Base Color'])
    tra = {'l': M.enkel('RH ram ljus', '#dcb987', .55), 'm': M.enkel('RH ram mellan', '#b07b4a', .5), 'd': M.enkel('RH ram mörk', '#7f5230', .5)}
    U0, V0, U1, V1 = 38, 23, 1004, 1057
    X, Z = (lambda u: xc + (u - (U0 + U1) / 2) / 800), (lambda v: z + (V1 - v) / 800)

    def motiv(q, djup):
        u0, v0, u1, v1 = q
        o = M.obj('rhbild', [(X(u), p.y - djup, Z(v)) for u, v in ((u0, v1), (u1, v1), (u1, v0), (u0, v0))], [(0, 1, 2, 3)], mb, False)
        uv = o.data.uv_layers.new(name='UVMap')
        for lp in o.data.loops:
            u, v = ((u0, v1), (u1, v1), (u1, v0), (u0, v0))[lp.vertex_index]
            uv.data[lp.index].uv = ((u - U0) / (U1 - U0), (V1 - v) / (V1 - V0))

    fore = set(bpy.data.objects)
    for (u0, v0, u1, v1), b, s in BILDRAMAR:
        dj = .022 if s == 'l' else .026
        for a0, c0, a1, c1 in ((u0, v0, u1, v0 + b), (u0, v1 - b, u1, v1), (u0, v0 + b, u0 + b, v1 - b), (u1 - b, v0 + b, u1, v1 - b)):
            M.boks('rhbild', X(a0), X(a1), p.y - dj, p.y, Z(c1), Z(c0), tra[s], .0015)
        motiv((u0 + b, v0 + b, u1 - b, v1 - b), .012)
    M.boks('rhbild', X(DUK[0]), X(DUK[2]), p.y - .030, p.y, Z(DUK[3]), Z(DUK[1]), M.enkel('RH duk', '#f7f4ec', .8), .001)
    motiv(DUK, .0306)
    for o in set(bpy.data.objects) - fore:
        o.name = 'rhbild'
    print('RODHUS bildvägg, väggen y', round(p.y, 3))


def halltavlor(xc=1.14, z=.84, k=.84):
    """Sex växtbilder i askramar på 1D mot hallen, till höger när man ser mot entrédörren (Josefin 2027-01-01).
    Samma motiv som förslag d för den stora väggen i matplatsen; 42 x 59 cm här (k = skalan mot 50 x 70)."""
    bpy.context.view_layer.update()
    traff, p, *_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((xc, 10.2, 1.45)), Vector((0, 1, 0)))
    if not traff or not 10.8 < p.y < 11.:
        raise RuntimeError(f'RODHUS halltavlor: väggen hittades inte, {p}')
    fore, ask = set(bpy.data.objects), bpy.data.materials['Ask']
    papper = M.enkel('RH växtpapper', '#f5f1e6', .9)
    gr = [M.enkel(f'RH växt{i}', c, .9) for i, c in enumerate(('#7d846d', '#a3a88b', '#8b7f5e'))]
    b, h, g = .50, .70, .08

    def flate(pts, m, lag):
        M.obj('vg', [(u * k, -.012 - lag * .0012, v * k) for u, v in pts], [tuple(range(len(pts)))], m, False)

    def rita():
        for n in range(6):
            x0, z0 = -1.5 * b - g + (n % 3) * (b + g), (n // 3) * (h + g)
            M.boks('vg', x0 * k, (x0 + b) * k, -.010, 0, z0 * k, (z0 + h) * k, papper, 0)
            for q in ((0, b, 0, .018), (0, b, h - .018, h), (0, .018, .018, h - .018), (b - .018, b, .018, h - .018)):
                M.boks('vg', (x0 + q[0]) * k, (x0 + q[1]) * k, -.024, 0, (z0 + q[2]) * k, (z0 + q[3]) * k, ask, .002)
            m, xm, par = gr[n % 3], x0 + b / 2, (5, 7, 4, 6, 5, 8)[n]
            flate([(xm - .003, z0 + .10), (xm + .003, z0 + .10), (xm + .002, z0 + h - .12), (xm - .002, z0 + h - .12)], m, 0)
            for i in range(par):
                zz, l = z0 + .17 + i * (h - .33) / par, (.15, .11, .16, .12, .15, .09)[n] * (1 - .55 * i / par)
                v, bb = math.radians((38, 55, 25, 45, 60, 30)[n]), (.22, .16, .34, .26, .13, .30)[n]
                P = [(t, w * bb * math.sin(math.pi * t) ** .8) for w in (1, -1) for t in ([j / 12 for j in range(13)] if w > 0 else [1 - j / 12 for j in range(1, 12)])]
                for s in (-1, 1):
                    flate([(xm + s * l * (u * math.cos(v) - w * math.sin(v)), zz + l * (u * math.sin(v) + w * math.cos(v))) for u, w in P][::s], m, 1)

    M.gruppe(rita, xc, p.y, 0)
    for o in set(bpy.data.objects) - fore:
        o.matrix_world = Matrix.Translation((0, 0, z)) @ o.matrix_world
        o.name = 'rhalltavla'
    print('RODHUS halltavlor, väggen y', round(p.y, 3))


GARDVAGG = []                                                    # väggen runt garderoben: slät i RHAHn och RHAHp (Josefin 2027-01-01 22:14)
HALLVAGG = []                                                    # hallens väggar utom 1D: (slot, panel, gips). RHAG: gips, panel bara på 1D med tavlorna (Josefin 2027-01-01)
LUCKOR = []                                                      # hallgarderobens dörrar: (slot, Viktors ljusblå)


# RHAF1-6: färgprov (Josefin 2027-01-01: en grön nyans, några beige, beigegul, några lera mot rosa); 0 vit
LUCKFARG = {'0': '#f8f7f3', '1': '#a3ad92', '2': '#ddd0b9', '3': '#c4b294', '4': '#dcc48d', '5': '#dbb9a6', '6': '#c0937e',
            'a': '#c5cab9', 'b': '#ebe4d6', 'c': '#ddd1bd', 'd': '#eadcb9', 'e': '#ead5ca', 'f': '#dcbfb2',    # a-f: samma sex, ljusare och dovare
            # bilden återger dörrfärger för mörkt och mättat (cirka kvadraten av kvoten mot vitt, mätt 2027-01-01); här motverkat så att
            # dörren i bilden, mätt mot vit dörr, stämmer med färgkoden: Jotun 11206 Coral Sand #ddcbb2, 1140 Sand #cfc5b4,
            # 20047 Blushing Peach #c3a590, 11210 Harvest Yellow #ba9875, 20046 Savanna Sunset #af8a76, och r = c #ddd1bd
            'm': '#e3d9c7', 'n': '#dad4c7', 'o': '#d0bdae', 'p': '#c8b29b', 'q': '#bea799', 'r': '#e3ddce'}    # andra mätningen, mot väggen i samma bild


def garderobsdorrar(vita, knoppar=False):
    """vita: nyckel i LUCKFARG, '' är Viktors ljusblå. RHAV: vita som panelen (Claudes förslag 2027-01-01)."""
    if not LUCKOR:
        blad = []
        for o in list(bpy.data.objects):
            if o.type == 'MESH' and 'HG-BLAD' in o.get('sokvag', ''):
                h = [o.matrix_world @ Vector(c) for c in o.bound_box]
                blad.append((min(c.y for c in h), max(c.y for c in h), min(c.x for c in h)))
                for q in o.material_slots:
                    bla, q.link = q.material, 'OBJECT'
                    q.material = bla
                    LUCKOR.append((q, bla))
        # knoppar i ask, 36 mm (Josefin 2027-01-01: "sett knotter på garderoben"), där dörrarna i varje par möts; syns i RHAG
        fore, ask = set(bpy.data.objects), bpy.data.materials['Ask']
        for i, (ya, yb, x) in enumerate(sorted(blad)):
            y = yb - .045 if i % 2 == 0 else ya + .045
            M.stang('rhknopp', (x + .001, y, 1.05), (x - .020, y, 1.05), .008, .008, ask)
            M.pute('rhknopp', Vector((x - .026, y, 1.05)), (.011, .018, .018), ask, e=.7, n=20)
        for o in set(bpy.data.objects) - fore:
            o.name = 'rhknopp'
        print('RODHUS knoppar', len(blad), [tuple(round(k, 3) for k in b) for b in sorted(blad)])
    for o in bpy.data.objects:
        if o.name.startswith('rhknopp'):
            o.hide_render = not knoppar
    if vita and not LUCKOR:
        raise RuntimeError('RODHUS: garderobens dörrar hittades inte')
    for q, bla in LUCKOR:
        q.material = M.enkel(f'RH lucka {vita}', LUCKFARG[vita], .6) if vita else bla


def matplatsen():
    """Den senaste matplatsen och köket syns genom dörren och från hallen (Josefin 2027-01-01: gammal kamin och stolar i badbilderna).
    Efter panelen och plattorna här, så att josefin_matplass.panelen() låter det röda huset vara; stenen() utan flis() en gång till."""
    if 'mp_tegel' in bpy.data.materials:                         # redan gjort: vyerna MP och MG i samma körning
        return
    global flis
    egen, flis = flis, lambda: None
    try:
        MP.inred()
    finally:
        flis = egen


def badbank(g, p):
    """Som josefin_matplass.bankbild (Bricmates bild av hela skivan 100136, 1590 x 3200 mm), men skivans långsida längs badets bänk (x)."""
    from pathlib import Path
    m = g.matte
    u, v, val = ytplan(g)
    im = bpy.data.images.load(str(Path(__file__).resolve().parents[3] / 'modeller/trebodar/texturer/josefin_benkeplate.jpg'), check_existing=True)
    t = g.nod('ShaderNodeTexImage', {'image': im, 'extension': 'MIRROR'}, Vector=g.vektor(m('DIVIDE', u, 3.2), m('DIVIDE', v, 1.59), 0.))
    g.yta(t.outputs['Color'], float(p.get('grovhet', .5)), 0., 0., styrka=0., avstand=1.)


def handduk(mat, b, fram, bak, plats, rot, seed=1):
    """Hängande handduk över en stång: b bred, fram och bak är längderna nedåt. Lokalt: x längs stången, framsidan mot +y."""
    prof = [(-.013, -bak * (1 - i / 10)) for i in range(10)]
    prof += [(-.013 * math.cos(i * math.pi / 8), .013 * math.sin(i * math.pi / 8)) for i in range(9)]
    prof += [(.013, -fram * i / 24) for i in range(1, 25)]
    v, nx = [], 48
    for y, z in prof:
        ned = min(1., max(0., -z) / .35)
        for i in range(nx + 1):
            u = i / nx - .5
            vag = .007 * ned * (math.sin(u * 15 + seed) + .5 * math.sin(u * 31 + 2 * seed))
            v.append((u * b * (1 - .04 * ned), y + (abs(vag) + .002 if y > 0 else -.3 * abs(vag)), z))
    f = [(r * (nx + 1) + i, r * (nx + 1) + i + 1, (r + 1) * (nx + 1) + i + 1, (r + 1) * (nx + 1) + i)
         for r in range(len(prof) - 1) for i in range(nx)]
    o = M.obj('handduk', v, f, mat, True, plats, rot)
    s = o.modifiers.new('s', 'SOLIDIFY')
    s.thickness = .004
    return o


def ljus(x, y, z, glas):
    """Värmeljus i en liten keramikkopp, med låga och svagt ljus."""
    M.dreid('ljus', [(.0005, 0), (.034, 0), (.040, .012), (.041, .062), (.037, .062), (.036, .016), (.0005, .014)], glas, (x, y, z))
    M.dreid('ljus', [(.034, .014), (.034, .040), (.0005, .040)], M.enkel('RH stearin', '#f4ecdc', .5), (x, y, z))
    m = bpy.data.materials.get('RH flamma')
    if not m:
        m = bpy.data.materials.new('RH flamma')
        m.use_nodes = True
        n = m.node_tree
        n.nodes.clear()
        ut, e = n.nodes.new('ShaderNodeOutputMaterial'), n.nodes.new('ShaderNodeEmission')
        e.inputs[0].default_value, e.inputs[1].default_value = (1, .5, .16, 1), 9
        n.links.new(e.outputs[0], ut.inputs[0])
    M.dreid('ljus', [(.0005, .044), (.005, .048), (.0055, .055), (.003, .068), (.0005, .076)], m, (x, y, z)).visible_shadow = False
    lj = bpy.data.lights.new('ljus', 'POINT')
    lj.energy, lj.color, lj.shadow_soft_size = .08, (1, .55, .24), .008
    o = bpy.data.objects.new('ljus', lj)
    o.location = (x, y, z + .085)
    bpy.context.scene.collection.objects.link(o)


def kvisttavla(x, y, z, b, h, ram, luta=.10):
    """Liten tavla som står på hyllan mot väggen, framsidan mot +y: en grön kvist på varmvitt papper (eget motiv)."""
    fore = set(bpy.data.objects)
    M.boks('tavla', -b / 2, b / 2, 0, .010, 0, h, M.enkel('RH papper', '#efe8da', .9), 0)
    for q in ((-b / 2, b / 2, 0, .014), (-b / 2, b / 2, h - .014, h), (-b / 2, -b / 2 + .014, .014, h - .014), (b / 2 - .014, b / 2, .014, h - .014)):
        M.boks('tavla', q[0], q[1], 0, .018, q[2], q[3], ram, .0015)
    mitt = lambda t: (.10 * b * math.sin(2.2 * t - .6), h * (.16 + .66 * t))
    v, f = [], []
    for i in range(20):
        (x0, z0), (x1, z1) = mitt(i / 20), mitt((i + 1) / 20)
        k = len(v)
        v += [(x0 - .0009, .0106, z0), (x0 + .0009, .0106, z0), (x1 + .0009, .0106, z1), (x1 - .0009, .0106, z1)]
        f.append((k, k + 1, k + 2, k + 3))
    for i in range(13):
        t, s = .10 + .9 * i / 12, 1 if i % 2 else -1
        px, pz = mitt(t)
        a, ln = (.62 if i < 12 else 1.45), b * (.30 - .13 * t)
        dx, dz = s * math.cos(a), math.sin(a)
        k = len(v)
        v += [(px + dx * ln * q - dz * ln * .19 * math.sin(math.pi * q ** .8) * w, .0108, pz + dz * ln * q + dx * ln * .19 * math.sin(math.pi * q ** .8) * w)
              for w, qs in ((1, [j / 10 for j in range(11)]), (-1, [j / 10 for j in range(9, 0, -1)])) for q in qs]
        f.append(tuple(range(k, len(v))))
    M.obj('tavla', v, f, M.enkel('RH kvistgrön', '#7f8a68', .9), False)
    T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(luta, 4, 'X')
    for o in set(bpy.data.objects) - fore:
        o.matrix_world = T @ o.matrix_basis


def orkide(x, y, z, kruka, gren):
    """Vit orkidé i kruka, cirka 45 cm hög, blommorna mot rummet (+y)."""
    M.dreid('ork', [(.0005, 0), (.048, 0), (.060, .105), (.055, .105), (.052, .09), (.0005, .09)], kruka, (x, y, z))
    grn, vit, gul = M.enkel('RH orkidéblad', '#5c7446', .4), M.enkel('RH orkidévit', '#fbf8f3', .55), M.enkel('RH orkidémitt', '#d9b45c', .6)
    v, f = [], []
    for a, ln in ((.2, .17), (1.5, .13), (2.9, .18), (4.0, .14), (5.3, .13)):
        k = len(v)
        for i in range(13):
            t = i / 12
            br, r, h = .024 * math.sin(math.pi * min(1., .12 + .88 * t)) ** .6, .01 + ln * t, .09 + .10 * t - .13 * t * t
            for s, dz in ((-1, .008), (0, 0.), (1, .008)):
                v.append((x + r * math.cos(a) - s * br * math.sin(a), y + r * math.sin(a) + s * br * math.cos(a), z + h + dz))
        f += [(k + i * 3 + j, k + i * 3 + j + 1, k + i * 3 + j + 4, k + i * 3 + j + 3) for i in range(12) for j in range(2)]
    M.obj('ork', v, f, grn)
    v, f = [], []
    for s, topp in ((-1, .43), (1, .36)):
        P = [Vector(q) + Vector((x, y, z)) for q in ((0, 0, .09), (s * .012, .005, .24), (s * .035, .015, topp), (s * .10, .035, topp + .01), (s * .15, .055, topp - .06))]
        M.rad('ork', P, .0022, grn)
        for i in range(5):
            t = 1.75 + i * .5
            j = min(3, int(t))
            c = P[j].lerp(P[j + 1], t - j) + Vector((0, .012, -.012 + .006 * (i % 2)))
            n = Vector((.25 + .12 * s, 1, -.05 + .1 * (i % 3))).normalized()
            u = n.cross(Vector((0, 0, 1))).normalized()
            w = u.cross(n)
            for a, ln, br, d in ((90, .026, .010, 0), (215, .025, .010, 0), (325, .025, .010, 0), (18, .028, .017, .002), (162, .028, .017, .002)):
                a = math.radians(a)
                e, g = u * math.cos(a) + w * math.sin(a), w * math.cos(a) - u * math.sin(a)
                k = len(v)
                v += [c + n * (d + .004 * math.sin(math.pi * q)) + e * ln * q + g * br * m * math.sin(math.pi * min(1., q ** .7))
                      for m, qs in ((1, [o / 8 for o in range(9)]), (-1, [o / 8 for o in range(7, 0, -1)])) for q in qs]
                f.append(tuple(range(k, len(v))))
            M.pute('ork', c + n * .005 - w * .003, (.0045, .0045, .006), gul, e=1., n=12)
    M.obj('ork', v, f, vit, False)


def golvblomma(x, y, kruka, jord, xmin, ymin):
    """Monstera cirka 1 m hög; bladen hålls fria från väggen (xmin) och bänkens framkant (ymin)."""
    fore = set(bpy.data.objects)
    M.monstera(x, y, kruka, jord, h=1.02, seed=5, ymax=5.30, xmin=xmin)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - fore:
        if o.type == 'MESH':
            m = min((o.matrix_world @ Vector(c)).y for c in o.bound_box)
            if m < ymin + .02:
                o.location.y += ymin + .02 - m


def pallen(px, py, ask):
    """Rund askpall, 33 cm bred och 45,5 cm hög."""
    M.dreid('pall', [(.0005, .425), (.155, .425), (.165, .433), (.165, .447), (.157, .455), (.0005, .455)], ask, (px, py, 0), 64)
    for i in range(3):
        a = i * 2.0944 + .5
        M.stang('pall', (px + .155 * math.cos(a), py + .155 * math.sin(a), .02), (px + .10 * math.cos(a), py + .10 * math.sin(a), .43), .011, .015, ask)


def bukett(x, y, z, kruka):
    """Vas med sju vita blommor och några blad, cirka 38 cm hög, blommorna mot rummet (+y)."""
    M.vase(x, y, z, kruka, .17, .058, 0)
    grn, vit, gul = M.enkel('RH stjälk', '#6f8256', .6), M.enkel('RH kronblad', '#f9f4ea', .7), M.enkel('RH blommitt', '#cfae62', .8)
    v, f, bv, bf = [], [], [], []
    for i, (a, ut, h) in enumerate(((1.2, .03, .37), (.1, .09, .33), (2.4, .08, .34), (3.3, .11, .29), (4.4, .07, .31), (5.6, .10, .28), (1.6, .10, .28))):
        r = Vector((math.cos(a), math.sin(a), 0))
        b, t = Vector((x, y, z + .155)), Vector((x, y, z + h)) + r * ut
        mitt = b.lerp(t, .5) - r * ut * .2
        M.rad('buk', [b, mitt, t], .0017, grn)
        n = (r * (.35 + 3 * ut) + Vector((0, .55, .8))).normalized()
        u = n.cross(Vector((1, .1, 0))).normalized()
        w = u.cross(n)
        for lager, (ln, br, lyft) in enumerate(((.030, .0115, .006), (.021, .0095, .013))):
            for k in range(9):
                q = k * math.tau / 9 + lager * .35 + i
                e, g = u * math.cos(q) + w * math.sin(q), w * math.cos(q) - u * math.sin(q)
                j0 = len(v)
                v += [t + n * (lyft * s ** 1.5 + .001 * (k % 2) + .002 * lager) + e * ln * s + g * br * m * math.sin(math.pi * min(1., .08 + .92 * s ** 1.3))
                      for m, qs in ((1, [o / 8 for o in range(9)]), (-1, [o / 8 for o in range(7, 0, -1)])) for s in qs]
                f.append(tuple(range(j0, len(v))))
        M.pute('buk', t + n * .005, (.0065, .0065, .005), gul, e=1., n=12)
        for s in (-1, 1):                                        # två smala blad på varje stjälk
            p = b.lerp(t, .55 + .12 * s)
            d = (r * .5 + Vector((s * .7, .2 * s, .5))).normalized()
            g = d.cross(Vector((0, 0, 1))).normalized() * .009
            j0 = len(bv)
            bv += [p, p + d * .03 + g, p + d * .07, p + d * .03 - g]
            bf.append((j0, j0 + 1, j0 + 2, j0 + 3))
    M.obj('buk', v, f, vit, False)
    M.obj('buk', bv, bf, grn, False)


def pynt(ask, spegel, fx, fy, xv, zb):
    """Spegeln till vänster om fönstret, hylla till höger, textilier och småsaker (Josefin 2026-12-31: "litt koseligere").
    fx fönstrets mitt, fy gavelväggens yta, xv väggen L9:s yta, zb bänkskivans överkant."""
    fore = set(bpy.data.objects)
    linne, sand = M.tyg('RH linne', '#ddd3c0', '#cbbfa9'), M.tyg('RH sand', '#c9b99f', '#b8a78b')
    gron, vit = M.tyg('RH salvia', '#98a183', '#868f72'), M.tyg('RH vit frotté', '#f2eee6', '#e6e0d4')
    lera, vitlera = M.enkel('RH stengods', '#b9a88f', .7), M.enkel('RH vitt stengods', '#ece6da', .55)
    massing, gren = M.enkel('RH mässing', '#b8924f', .3, 1), M.enkel('RH gren', '#6b5a44', .8)
    # spegeln, 56 x 98, lika hög som fönstret, FYRKANTIG (Josefin 2026-12-31: "Jeg tenkte skrive firkentet speil"); annars runda ändar
    FYRKANT, r, HALV, zm, xm = True, .28, .21, 1.60, (fx + .50 + xv) / 2

    def kontur(q):
        h = r - q
        if FYRKANT:                                              # nästan skarpa hörn, radie 6 mm
            R, bx, bz = max(.006 - h, .001), .24 - h, .36 - h    # 48 x 72, mindre än fönstret (Josefin 2026-12-31)
        else:
            R, bx, bz = q, q, q + HALV
        return [(xm + R * math.cos(v) + (bx - R) * sx, zm + R * math.sin(v) + (bz - R) * sz)
                for sx, sz, v0 in ((1, -1, 0), (-1, -1, -math.pi / 2), (-1, 1, -math.pi), (1, 1, -1.5 * math.pi))
                for v in (v0 - k * math.pi / 62 for k in range(32))]
    fore_a = set(bpy.data.objects)
    K = kontur(r)
    M.obj('spegel', [(x, y, z) for y in (fy, fy + .028) for x, z in K],
          [(i, (i + 1) % 128, 128 + (i + 1) % 128, 128 + i) for i in range(128)] + [tuple(range(128, 256))], ask, False)
    M.obj('spegel', [(x, fy + .0295, z) for x, z in kontur(r - .018)], [tuple(range(128))], spegel, False)
    # hyllan till höger: ask, 40 x 12 cm, med en liten tavla och en vas
    xh = .5 * (.15 + fx - .50)
    # Josefin 2026-12-31: "noe større på andre siden": hylla 50 cm och tavla 40 x 80, i höjd med spegeln
    M.boks('hylla', xh - .25, xh + .25, fy, fy + .13, 1.226, 1.25, ask, .004)
    kvisttavla(xh + .035, fy + .045, 1.25, .38, .62, ask, .06)
    M.vase(xh - .185, fy + .088, 1.25, lera, .15, .036, 0)
    bara_a = set(bpy.data.objects) - fore_a                      # visas inte i RHBM
    # bänken: vas med kvist i hörnet vid L9, bricka med tvål, handdukar och ljus till höger
    # Josefin 2026-12-31: en blomma på bänken och en på golvet: vit orkidé vid fönstret, monstera i hörnet vid badkaret
    orkide(fx - .46, fy + .15, zb, vitlera, gren)
    fore_a = set(bpy.data.objects)
    golvblomma(.47, 4.72, vitlera, M.enkel('RH jord', '#4a3b2e', .95), .163, fy + .52)
    bara_a |= set(bpy.data.objects) - fore_a
    M.boks('bricka', fx + .30, fx + .56, fy + .14, fy + .27, zb, zb + .012, ask, .004)
    for x, m in ((fx + .37, lera), (fx + .48, vitlera)):
        M.dreid('tvål', [(.0005, 0), (.030, 0), (.032, .006), (.032, .115), (.024, .130), (.011, .134), (.011, .142), (.0005, .142)], m, (x, fy + .205, zb + .012))
        M.stang('tvål', (x, fy + .205, zb + .150), (x, fy + .205, zb + .182), .004, .004, massing)
        M.stang('tvål', (x, fy + .200, zb + .182), (x, fy + .255, zb + .180), .005, .004, massing)
    for i, m in enumerate((linne, gron, vit)):
        M.boks('vikt', xh - .14, xh + .10, fy + .10, fy + .30, zb + .036 * i, zb + .036 * (i + 1) - .001, m, .015)
    ljus(fx - .39, fy + .37, zb, vitlera)
    # L9 där spegeln satt: list av ask med tre knoppar och en linnehandduk
    fore_a = set(bpy.data.objects)
    M.boks('list', xv - .018, xv, 4.33, 4.73, 1.52, 1.58, ask, .003)
    for y in (4.39, 4.53, 4.67):
        M.stang('list', (xv - .075, y, 1.555), (xv - .015, y, 1.55), .011, .008, ask)
    handduk(linne, .24, .52, .40, (xv - .050, 4.53, 1.563), math.pi / 2, 2)
    bara_a |= set(bpy.data.objects) - fore_a
    # RHBM (Josefin 2027-01-01): spegeln tillbaka på L9, 50 x 80, och handduken lägre ned bredvid toaletten, under spegeln
    fore_m = set(bpy.data.objects)
    M.boks('spegel', xv - .028, xv, 4.27, 4.77, 1.12, 1.92, ask, .003)
    M.obj('spegel', [(xv - .0295, y, z) for y, z in ((4.286, 1.136), (4.286, 1.904), (4.754, 1.904), (4.754, 1.136))], [(0, 1, 2, 3)], spegel, False)
    M.boks('list', xv - .018, xv, 4.38, 4.66, .93, .98, ask, .003)
    for y in (4.43, 4.61):
        M.stang('list', (xv - .075, y, .96), (xv - .015, y, .955), .011, .008, ask)
    handduk(linne, .26, .48, .38, (xv - .050, 4.52, .968), math.pi / 2, 2)
    # Josefin 2027-01-01: pallen under blomman, blomman mindre, och en blomma till vänster om tvättstället
    bx, by, k = .47, 4.74, .62
    pallen(bx, by, ask)
    fore_b = set(bpy.data.objects)
    golvblomma(bx, by, vitlera, M.enkel('RH jord', '#4a3b2e', .95), .163, fy + .52)
    bpy.context.view_layer.update()
    T = Matrix.Translation((bx, by, .455 - .013 * k)) @ Matrix.Scale(k, 4) @ Matrix.Translation((-bx, -by, 0))
    for o in set(bpy.data.objects) - fore_b:
        o.matrix_world = T @ o.matrix_world
    bukett(fx + .84, fy + .18, zb, lera)
    bara_m = set(bpy.data.objects) - fore_m
    # handdukstorken: två handdukar
    tork = []
    for o in bpy.data.objects:
        if o in fore and o.type == 'MESH' and o.get('sokvag'):
            h = [o.matrix_world @ Vector(c) for c in o.bound_box]
            a, b = [min(q[k] for q in h) for k in range(3)], [max(q[k] for q in h) for k in range(3)]
            if a[0] > 1.35 and b[0] < 1.95 and a[1] > 6.8 and b[1] < 7.15 and a[2] > .3 and b[2] < 1.75:
                tork.append((a, b, o['sokvag']))
    print('RODHUS handdukstork', [(np.round(a, 3), np.round(b, 3), s) for a, b, s in tork][:4], 'spegel', round(xm, 3), 'hylla', round(xh, 3), 'bänk', round(zb, 3))
    if not tork:
        raise RuntimeError('RODHUS: handdukstorken hittades inte')
    yt, zt = min(a[1] for a, b, s in tork), max(b[2] for a, b, s in tork)
    handduk(sand, .40, .62, .05, (1.65, yt - .004, zt - .02), math.pi, 3)
    handduk(vit, .36, .34, .05, (1.65, yt - .022, zt - .02), math.pi, 5)
    # mattan vid badkaret (golvet ligger 25-35 mm över bjälklaget), pallen och korgen
    M.boks('matta', 1.17, 1.73, 5.52, 6.52, .015, .046, sand, .010)
    for y in (5.64, 5.70, 6.34, 6.40):
        M.boks('matta', 1.18, 1.72, y, y + .022, .040, .0475, linne, .001)
    px, py = 1.05, 5.17
    fore_a = set(bpy.data.objects)
    pallen(px, py, ask)
    ljus(px - .05, py + .05, .455, lera)
    M.boks('vikt', px - .02, px + .11, py - .10, py + .01, .455, .485, vit, .012)
    bara_a |= set(bpy.data.objects) - fore_a
    korg = M.enkel('RH korg', '#c2a477', .85)
    for i in range(13):
        q = i / 12
        R = .125 + .035 * math.sin(math.pi * (.2 + .6 * q))
        M.rad('korg', [(1.63 + R * math.cos(k * math.pi / 8), 6.83 + R * math.sin(k * math.pi / 8), .035 + .24 * q) for k in range(17)], .0115, korg, 8)
    for k, m in enumerate((linne, gron, vit)):
        a = k * 2.0944 + .4
        M.stang('korg', (1.63 + .06 * math.cos(a), 6.83 + .06 * math.sin(a), .05), (1.63 + .065 * math.cos(a), 6.83 + .065 * math.sin(a), .31), .05, .05, m, 32)
    for o in set(bpy.data.objects) - fore:
        o.name = 'rhtorktingA' if o in bara_a else 'rhtorktingM' if o in bara_m else 'rhtorkting'


def forslaget(pa):
    """RHBI: sten till 0,9 m också på väggen med handdukstorken, kökets bänkskiva, spegeln vid fönstret och pynt()."""
    mt = bpy.data.materials
    gammal = [o for o in bpy.data.objects if o.type == 'MESH' and 'BA-SPEGEL' in o.get('sokvag', '')]
    if pa and 'RH bank' not in mt:
        if not TORKVAGG or not gammal:
            raise RuntimeError(f'RODHUS förslaget: {len(TORKVAGG)} väggdelar, {len(gammal)} speglar')
        material.TYPER['badbank'] = badbank                      # samma skiva som i köket, i verkligt mönster (2027-01-01)
        material.skapa('RH bank', {'typ': 'badbank', 'grovhet': .5})
        for o in bpy.data.objects:                               # samma sten som josefin_matplass.stenen()
            for q in o.material_slots:
                if q.material and q.material.name == 'Bänkskiva' and (o.matrix_world @ Vector(o.bound_box[0])).y < 5:
                    gmat, q.link = q.material, 'OBJECT'
                    q.material = gmat
                    BANK.append((q, gmat))
        y = min(a[1] for _, _, a, b in TORKVAGG)
        x0, x1, h, t = min(a[0] for _, _, a, b in TORKVAGG), max(b[0] for _, _, a, b in TORKVAGG), LAG, y - .012
        print('RODHUS väggen 1A', round(y, 3), round(x0, 3), round(x1, 3), 'bänk', len(BANK))
        if len(BANK) == 0:
            raise RuntimeError('RODHUS: bänkskivan hittades inte')
        for nb, h in (('rhtorkbandI', LAG), ('rhtorkbandK', HOG)):
            M.obj(nb, [(x0, t, 0), (x1, t, 0), (x1, t, h), (x0, t, h), (x0, y, h), (x1, y, h), (x1, y, 0)],
                  [(0, 1, 2, 3), (3, 2, 5, 4), (1, 6, 5, 2)], mt['RH flis vegg'], False)
    if pa and not any(o.name.startswith('rhtorklampa') for o in bpy.data.objects):
        # en opalglob till, samma som över tvättstället (BA-L07): mitt över badkaret (Josefin 2026-12-31: bara fönstret och badkaret)
        orig = [o for o in bpy.data.objects if '/BA-L07' in o.get('sokvag', '') or o.type == 'LIGHT' and o.data.name.startswith('BA-L07')]
        lj = [o for o in orig if o.type == 'LIGHT']
        if not lj or len(orig) < 2:
            raise RuntimeError(f'RODHUS: lampan BA-L07, {len(orig)} delar')
        p = lj[0].matrix_world.translation.copy()
        pts = [o.matrix_world @ Vector(c) for o in orig if o.type == 'MESH' for c in o.bound_box]
        fast = Vector((p.x, min(q.y for q in pts), p.z))         # väggfästet
        xv = max((gammal[0].matrix_world @ Vector(c)).x for c in gammal[0].bound_box)
        xk = max(b[0] for _, _, a, b in KARVAGG if b[0] < .3)
        zb = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' for q in o.material_slots
                 if q.material and q.material.name in ('RH bank', 'Bänkskiva') and (o.matrix_world @ Vector(o.bound_box[0])).y < 5 for c in o.bound_box)
        # RHBJ, RHBK: stenen runt hörnet och bak tvättstället, från bänken till fönstrets underkant
        M.obj('rhtorkbankband', [(.15, fast.y + .012, zb - .01), (xv, fast.y + .012, zb - .01), (xv, fast.y + .012, HOG), (.15, fast.y + .012, HOG),
                                 (.15, fast.y, HOG), (xv, fast.y, HOG)], [(0, 1, 2, 3), (3, 2, 5, 4)], mt['RH flis vegg'], False)
        pynt(mt['Ask'] if 'Ask' in mt else gammal[0].material_slots[0].material, gammal[0].material_slots[0].material, fast.x, fast.y, xv, zb)
        for x, y, z, v in ((xk, 6.05, 2.02, -math.pi / 2),):
            T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(v, 4, 'Z') @ Matrix.Translation(-fast)
            for o in orig:
                k = o.copy()
                k.name, k.parent = 'rhtorklampa', None
                if 'sokvag' in k:
                    del k['sokvag']
                bpy.context.scene.collection.objects.link(k)
                k.matrix_world = T @ o.matrix_world
        print('RODHUS lampor', len(orig), [round(q, 2) for q in fast])
    for o in bpy.data.objects:                                   # linsernas ljus följer originalets nivå
        if o.name.startswith('rhtorklampa') and 'lysande' in o:
            l7 = next(q for q in bpy.data.objects if '/BA-L07' in q.get('sokvag', '') and 'lysande' in q)
            o['lysande'], o['lysande_farg'] = l7['lysande'], l7['lysande_farg']
    for q, panel, a, b in TORKVAGG:
        q.material = panel if pa else mt['RH flis vegg']
    for q, m in BANK:
        q.material = mt['RH bank'] if pa else m
    for o in gammal:
        o.hide_render = pa
    for o in bpy.data.objects:
        if o.name.startswith('rhtork'):
            o.hide_render = not pa


DUSCH_INNERST = False                                            # Josefin 2027-01-01 20:03: tillbaka som i modellen, väggen 1C är bärande
DUSCH = {}                                                       # duschsetets och brunnens lägen: {objekt: (före, efter)}, golvet: {objekt: (före, efter)}


def duschen(ny):
    """Josefin 2027-01-01: duschen vrids 90 grader till nischens innersta vägg (1C), golvbrunnen flyttas 25 cm inåt (golvets fall följer med)."""
    if not DUSCH:
        sc, dg = bpy.context.scene, bpy.context.evaluated_depsgraph_get()
        ob = lambda *k: [o for o in bpy.data.objects if o.type == 'MESH' and o.get('sokvag', '').endswith(k)]
        horn = lambda o: [o.matrix_world @ Vector(c) for c in o.bound_box]
        seten = ob('BA-DUSCH-BLANDARE', 'BA-DUSCH-STANG', 'BA-DUSCH-TAKDUSCH', 'BA-DUSCH-HANDDUSCH')
        p = Vector((2.7, 7.5, 1.6))
        yv, x0, x1 = sc.ray_cast(dg, p, (0, 1, 0))[1].y, sc.ray_cast(dg, p, (-1, 0, 0))[1].x, sc.ray_cast(dg, p, (1, 0, 0))[1].x
        bl = horn(next(o for o in seten if o['sokvag'].endswith('BLANDARE')))
        yd = (min(c.y for c in bl) + max(c.y for c in bl)) / 2
        brunn = []
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.get('sokvag'):
                h = horn(o)
                a, b = [min(c[k] for c in h) for k in range(3)], [max(c[k] for c in h) for k in range(3)]
                if abs(a[0] + b[0] - 5.0) < .04 and abs(a[1] + b[1] - 14.78) < .04 and b[0] - a[0] < .35 and -.3 < a[2] and b[2] < .06:
                    brunn.append(o)
        print('RODHUS duschen', len(seten), 'vägg', round(yv, 3), 'nisch', round(x0, 3), round(x1, 3), 'blandare', round(yd, 3), 'brunn', [o['sokvag'] for o in brunn])
        if len(seten) != 4 or not brunn or not 8.0 < yv < 8.25 or not 3.1 < x1 < 3.45 or not 2.1 < x0 < 2.35:
            raise RuntimeError(f'RODHUS duschen: {len(seten)} delar, {len(brunn)} brunn, {yv:.3f} {x0:.3f} {x1:.3f}')
        T = Matrix.Translation(((x0 + x1) / 2, yv, 0)) @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Translation((-x1, -yd, 0))
        for o in seten:
            DUSCH[o.name] = (o.matrix_world.copy(), T @ o.matrix_world)
        for o in brunn:
            DUSCH[o.name] = (o.matrix_world.copy(), Matrix.Translation((0, .25, 0)) @ o.matrix_world)
        n = 0
        for o in bpy.data.objects:                               # golvets lager: hålets kant följer med brunnen
            if o.type == 'MESH' and o.name not in DUSCH and '/BA-' in o.get('sokvag', '') and o['sokvag'].split('/')[-1][:5] in ('BA-KL', 'BA-TS', 'BA-FB'):
                inv, me = o.matrix_world.inverted(), o.data.copy()
                for v in me.vertices:
                    w = o.matrix_world @ v.co
                    if (w.x - 2.5) ** 2 + (w.y - 7.39) ** 2 < .14 ** 2:
                        v.co = inv @ (w + Vector((0, .25, 0)))
                        n += 1
                me.update()
                DUSCH[o.name] = (o.data, me)
        print('RODHUS duschens golv', n)
        if not n:
            raise RuntimeError('RODHUS duschen: golvet hittades inte')
    for namn, q in DUSCH.items():
        o = bpy.data.objects[namn]
        if isinstance(q[0], Matrix):
            o.matrix_world = q[ny]
        else:
            o.data = q[ny]


def kamera(namn):
    """RHB6: ovanifrån, allt över 2,25 m skärs bort. RHBP: panel på hela väggen vid badkaret, RHBH: sten till 1,2 m och panel över."""
    if namn.startswith('RH'):                                    # tjock kalk, två bokhyllor, den senaste kåpan; 9 = kväll
        MP.kamera('MGB7adk-smalrund' if namn[4:5] == '9' else 'MGB7ad-smalrund')
    for i, (q, panel, a, b) in enumerate(KARVAGG):
        sten = STENVAGG.setdefault(i, q.material)
        q.material = panel if namn[:4] in ('RHBP', 'RHBH', 'RHBI') else sten
    # RHBJ: sten till taket på väggen med handdukstorken (1A), till HOG längs badkaret och bak tvättstället. RHBK: sten till taket
    # på båda väggarna vid badkaret, till HOG bak tvättstället; RHBL: till taket också bak tvättstället. I K och L är de andra
    # väggarna vitmålade och takets panel omålad (Josefin 2026-12-31)
    v4, sten = namn[:4], bpy.data.materials['RH flis vegg']
    forslaget(v4 in ('RHBI', 'RHBJ', 'RHBK', 'RHBL', 'RHBM'))    # RHBM: som L, ljusare tak, spegeln på L9, ingen tavla
    if v4 in ('RHBJ', 'RHBK', 'RHBL', 'RHBM'):
        for q, panel, a, b in TORKVAGG:
            q.material = sten
        for q, panel, a, b in KARVAGG:
            q.material = panel if v4 == 'RHBJ' else sten
    n = 0
    for q, panel, alt, altm, a, b in VITA:
        bak = b[1] < 3.8 and b[1] - a[1] < .05                   # gavelväggen 1NO bak tvättstället
        n += bool(bak)
        q.material = panel if v4 not in ('RHBK', 'RHBL', 'RHBM') else sten if bak and v4 != 'RHBK' else altm if v4 == 'RHBM' else alt
    print('RODHUS', namn, 'tak och väggar', len(VITA), 'bak tvättstället', n)
    if v4 in ('RHBL', 'RHBM') and not n:
        raise RuntimeError('RODHUS: väggen bak tvättstället hittades inte')
    for o in bpy.data.objects:
        if o.name.startswith('rhtorktingA'):
            o.hide_render = o.hide_render or v4 == 'RHBM'
        elif o.name.startswith('rhtorklampa') and v4 == 'RHBM':  # Josefin 2027-01-01: ingen lampa vid badkaret, bara vid tvättstället
            o.hide_render = True
        elif o.name.startswith('rhtorktingM'):
            o.hide_render = v4 != 'RHBM'
        elif o.name.startswith('rhtorkband'):
            o.hide_render = v4 != 'RHBI' or not o.name.startswith('rhtorkbandI')
        elif o.name.startswith('rhtorkbankband'):
            o.hide_render = namn[:4] not in ('RHBJ', 'RHBK')
    garderobsdorrar('0' if namn.startswith('RHAV') else namn[4:5] if namn.startswith(('RHAF', 'RHAG', 'RHAH')) else '', namn.startswith(('RHAG', 'RHAH')))
    for o in bpy.data.objects:
        if o.name.startswith('rhmobel'):
            o.hide_render = not namn.startswith('RHAH')
    for q, panel, gips in HALLVAGG:
        q.material = gips if namn.startswith(('RHAGb', 'RHAGc')) else panel    # gips provades; Josefin 2027-01-01 21:06: panel i hela hallen igen
    for q, panel, gips in GARDVAGG:
        if namn.startswith(('RHAHn', 'RHAHp')):
            q.material = gips
    if DUSCH_INNERST and (v4 == 'RHBM' or DUSCH):
        duschen(v4 == 'RHBM')
    if LIMESTONE and HALL_FLIS:
        if 'RH flis hall' not in bpy.data.materials:
            material.skapa('RH flis hall', {**STEN, 'typ': 'storflis', 'storlek': 599., 'ton': HALLTON})
        for o in bpy.data.objects:
            if o.name.startswith('rhgolv'):
                o.material_slots[0].material = bpy.data.materials['RH flis hall' if namn.startswith('RHA') else 'RH flis stor']
    nm = {'RHBH': 'rhhalvH', 'RHBI': 'rhhalvI', 'RHBJ': 'rhhalvJ'}.get(namn[:4])
    if nm and KARVAGG and not any(o.name.startswith(nm) for o in bpy.data.objects):
        x = max(b[0] for _, _, a, b in KARVAGG if b[0] < .3)
        y0, y1 = min(a[1] for _, _, a, b in KARVAGG), max(b[1] for _, _, a, b in KARVAGG)
        h, t = {'rhhalvI': LAG, 'rhhalvJ': HOG}.get(nm, 1.198), x + .012
        print('RODHUS halv vägg', round(x, 3), round(y0, 3), round(y1, 3))
        M.obj(nm, [(t, y0, 0), (t, y1, 0), (t, y1, h), (t, y0, h), (x, y0, h), (x, y1, h)], [(0, 1, 2, 3), (3, 2, 5, 4)],
              bpy.data.materials['RH flis vegg'], False)
    for o in bpy.data.objects:
        if o.name.startswith('rhhalv'):
            o.hide_render = not nm or not o.name.startswith(nm)
    if namn.startswith(('RHB6', 'RHBH6')):
        bpy.context.scene.camera.data.clip_start = 7.25


def efterbehandla(fil, namn):
    MP.GAIN['R'] = 1.85 if namn.startswith(('RHBI', 'RHBJ', 'RHBK', 'RHBL', 'RHBM')) else GAIN.get(namn.replace('RHBH', 'RHB')[:4], GAIN.get(namn[:3], 1.6))
    wb = MP.WB
    if namn.startswith('RHA'):
        MP.WB = tuple(a * b for a, b in zip(wb, HALLWB))
    try:
        MP.efterbehandla(fil)
    finally:
        MP.WB = wb
