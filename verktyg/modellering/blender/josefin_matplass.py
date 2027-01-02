"""Matplatsen och köket (allrum + kök), Josefins förslag 3: Rais 600 RD (långa glas mot köket och allrummet, kortsidan ut)
inbyggd i väggen 2B, som slutar där den slutar i dag; sidan mot allrummet är murad, två Eva hög, matbordet där modellen har det. Körs bara för vyerna som börjar med MP (vit träpanel) eller MG (vit gips); samma inredning.
Husets delar i modellen ändras inte: de döljs, flyttas och läggs till här vid renderingen. Meter, husets koordinater."""
import math
import os
import re

import bpy
import josefin
import josefin_mobler as M
import material
import numpy as np
from mathutils import Matrix, Vector

BORT = ('/Kamin/', 'AR-STOL', 'AR-EVA')                         # det gamla kaminhörnet och platshållarna
FLYTT = ('AR-BORD', 'AL-L10', 'AL-L11')                         # bordet och de två PH 5 (förslag 1: -.505)
DX = 0.
# kaminen: Rais 600 RD, hål 713 x 410 x 603, kropp 721 x 416 x 846, 120 kg. I liv med väggens köksida och med väggens ände (y 7 380).
# Muren (slammat tegel) täcker hela väggbiten mot allrummet, från hörnet mot 2C till änden, i liv med glaset, rakt upp till taket.
# Avsatsen är 34 cm hög och 34 cm djup; vednisch i hörnet. Skorstenen är inte löst (Viktor): bjälken DB2 och dalen ligger rakt ovanför.
KX1, KY0, KY1 = 9.462, 6.570, 7.380
GX0, IY0, IZ0, IZ1 = 9.046, 6.667, .36, .963                     # murens liv mot allrummet, glasens början, under- och överkant
HY0, AX0, AZ = 6.0215, 8.705, .34                                # hörnet, avsatsens framkant och höjd
NY0, NY1, NZ0, NZ1 = 6.110, 6.490, .34, 1.42                     # vednischen
RUM = ((3.2, 9.42, 5.95, 10.86), (9.38, 13.72, 6.85, 12.46))    # allrum, kök: x0, x1, y0, y1
MED = ('2B-GI03', '3SO-GI01', '3SO-GY12', '3SO-GY13')              # sträcker sig ut ur köket men syns därifrån
# Eva-stolarna efter Josefins skiss 2026-12-31: ryggarna mot väggen 2C, vridna mot varandra; x, y och riktning i grader
# (0 = mot kaminen, 90 = mot bordet); sedan det runda bordet mellan dem och mattans mitt
EVA = ((5.08, 6.70, 61), (6.655, 6.845, 131))
BX, BY, EX, EY = 5.86, 6.50, 5.87, 7.05
# bokhyllan i väggen 2C där Josefin ritat den röda ringen (tekniken kontrolleras när designen är vald): väggen rymmer 118 mm
NBX0, NBX1, NBZ0, NBZ1, NBY = 7.32, 8.40, .34, 2.10, 5.902
STORA = []                                                       # gipsen på den stora väggen 2C mot fönstren
VAXLA = []                                                       # (slot, panelen, gipsen)
GAIN, WB = {'H': 1.6, 'L': 1.6, 'E': 1.6, 'F': 1.6, 'S': 1.6, 'A': 1.7, 'B': 1.6, 'O': .95, 'C': 1.6, 'N': 1.6, 'D': 1.6, 'T': 1.6, 'V': 1.6, 'W': 1.6, 'X': 1.6, 'Y': 1.6, 'U': 1.6, 'R': 1.6, 'Q': 1.6}, (.985, .995, 1.08)


def tak_z(x):
    return 2.7189 + (8.725 - x) * math.tan(math.radians(30))


def panelen():
    g = dict(typ='bradpanel', behandling='tackfarg', farg='#fbfbf8', farg2='#f3f2ee', genomslag=.03, strimmor=0.,
             relief=.5, kvistar=1.1, skarvar=0., grovhet=.62, variation=.02, fog=3.5, bredd=95.7, kvistsyn=.13, kvistandel=.6)

    def mat(langs, tvars, tk, sk):
        nm = f'MPanel {langs}{tvars}{tk:.0f}{sk}'
        if nm not in bpy.data.materials:
            material.skapa(nm, {**g, 'riktning': langs, 'tvars': tvars, 'tecken': tk, 'skift': sk})
        return bpy.data.materials[nm]
    n = 0
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or '/Invändigt/' not in o.get('sokvag', '') and not o.get('lapp'):
            continue
        slots = [q for q in o.material_slots if q.material and q.material.name == 'Gips']
        if not slots:
            continue
        c = np.array([o.matrix_world @ Vector(b) for b in o.bound_box])
        a, b = c.min(0), c.max(0)
        m, d = (a + b) / 2, b - a
        if not o['sokvag'].endswith(MED) and not any(x0 < m[0] < x1 and y0 < m[1] < y1 for x0, x1, y0, y1 in RUM) or b[2] < .2:
            continue
        R = np.array(o.matrix_world.to_3x3())
        R = R / np.linalg.norm(R, axis=0)
        tak = d[0] > .15 and d[1] > .02 and a[2] > 2.2 and 'Innertak' in o['sokvag'] or o.get('lapp')
        vt = 1 if tak or d[0] < d[1] else 0                       # tvärs brädan: y i taket och på väggar längs y, annars x
        it = int(np.argmax(abs(R[vt])))
        il = max((i for i in range(3) if i != it), key=lambda i: abs(R[0 if tak else 2, i]))
        sk = round(float(o.matrix_world.translation[vt]) - (6.02 if vt else 4.40), 4)
        p = mat('xzy'[il], 'xzy'[it], 1. if R[vt, it] > 0 else -1., sk)
        for q in slots:
            q.link = 'OBJECT'
            # väggen mot hallen och badet hör till det röda huset: panel också i gipsversionen
            VAXLA.append((q, p, p if not tak and d[0] < .2 and m[0] < 3.7 or '/L12-GI' in o['sokvag'] or '/1NV-' in o['sokvag'] else bpy.data.materials['Gips']))
            if not tak and d[1] < .1 and abs(m[1] - 6.015) < .03:
                STORA.append(q)
            n += 1
    # det röda huset har alltid panel (Josefin 2026-12-31): hallens väggar och badets tak, i båda alternativen
    for o in list(bpy.data.objects):
        sv = o.get('sokvag', '')
        if o.type != 'MESH' or '/Invändigt/' not in sv:
            continue
        c = np.array([o.matrix_world @ Vector(b) for b in o.bound_box])
        m, d = (c.min(0) + c.max(0)) / 2, c.max(0) - c.min(0)
        for q in o.material_slots:
            nm = q.material.name if q.material else ''
            hall = nm == 'Gips' and .05 < m[0] < 3.36 and 7.1 < m[1] < 11. and 'Innertak' not in sv
            if not (hall or nm == 'Takpanel'):
                continue
            R = np.array(o.matrix_world.to_3x3())
            R = R / np.linalg.norm(R, axis=0)
            vt = 1 if not hall or d[0] < d[1] else 0
            it = int(np.argmax(abs(R[vt])))
            il = max((i for i in range(3) if i != it), key=lambda i: abs(R[2 if hall else 0, i]))
            sk = round(float(o.matrix_world.translation[vt]) - (11.073 if vt else 2.155), 4)
            q.link = 'OBJECT'
            q.material = mat('xzy'[il], 'xzy'[it], 1. if R[vt, it] > 0 else -1., sk)
            n += 1
    print('MATPLASS panel', n)


def eva(tre, gjord):
    """Bruno Mathsson Mi 473 Eva hög, 60 x 74 x 110, sits 34, utan nackkudde. Fram mot +y. Förenklad efter bild."""
    P = lambda d, z: (.37 - d, z)
    sits = [P(*q) for q in ((.03, .405), (.10, .405), (.24, .355), (.38, .325), (.49, .40), (.56, .56), (.62, .76), (.68, .95), (.735, 1.10))]

    def jamn(pts, n=90):
        t = np.linspace(0, len(pts) - 1, n)
        q = np.array(pts)
        ut = np.zeros((n, 2))
        for i, u in enumerate(t):                                # Catmull-Rom
            k = min(int(u), len(q) - 2)
            f = u - k
            p0, p1, p2, p3 = q[max(k - 1, 0)], q[k], q[k + 1], q[min(k + 2, len(q) - 1)]
            ut[i] = .5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
        return ut

    def band(pts, x0, x1, t, mat):
        c = jamn(pts)
        d = np.gradient(c, axis=0)
        nn = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]
        V, F = [], []
        for p, n in zip(c, nn):
            for x, s in ((x0, 1), (x1, 1), (x1, -1), (x0, -1)):
                V.append((x, p[0] + n[0] * s * t / 2, p[1] + n[1] * s * t / 2))
        m = len(c)
        for i in range(m - 1):
            F += [(i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k) for k in range(4)]
        F += [(0, 3, 2, 1), tuple((m - 1) * 4 + k for k in range(4))]
        o = M.obj('ev', V, F, mat, False)
        b = o.modifiers.new('b', 'BEVEL')
        b.width, b.segments, b.limit_method, b.angle_limit = .004, 2, 'ANGLE', .9
    ben = [P(*q) for q in ((.05, 0), (.075, .12), (.085, .30), (.075, .46), (.105, .565), (.19, .60), (.34, .595), (.50, .585), (.60, .60))]
    bak = [P(*q) for q in ((.30, .335), (.42, .30), (.53, .22), (.62, .10), (.70, 0))]
    for s in (-1, 1):
        a, b = sorted((s * .262, s * .236))
        band(sits, a, b, .042, tre)
        a, b = sorted((s * .300, s * .264))
        band(ben, a, b, .020, tre)
        band(bak, a, b, .022, tre)
    for i in (2, 40, 87):
        p = jamn(sits)[i]
        M.stang('ev', (-.24, p[0], p[1] - .004), (.24, p[0], p[1] - .004), .011, .011, tre)
    # flätad gjord: band längs och tvärs, omväxlande över och under
    c = jamn(sits, 260)[6:-5]
    d = np.gradient(c, axis=0)
    nn = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))])
    nl, w = 8, .472 / 8
    nt = int(s[-1] / w)
    w2 = s[-1] / nt

    def lagg(xs, idx, fas, tv):
        V, F = [], []
        for i in idx:
            for x in xs:
                u = x / w + nl / 2
                lyft = .0022 * (math.sin(math.pi * s[i] / w2) * fas if not tv else -math.sin(math.pi * (u)) * fas)
                p = c[i] + nn[i] * (lyft + .012)
                V.append((x, p[0], p[1]))
        k = len(xs)
        F = [(a * k + b, a * k + b + 1, a * k + k + b + 1, a * k + k + b) for a in range(len(idx) - 1) for b in range(k - 1)]
        M.obj('ev', V, F, gjord, True)
    for k in range(nl):
        x0 = -.236 + k * w
        lagg(np.linspace(x0 + .002, x0 + w - .002, 4), range(len(c)), 1 if k % 2 else -1, False)
    for j in range(nt):
        idx = [i for i in range(len(c)) if j * w2 + .002 <= s[i] <= (j + 1) * w2 - .002]
        if len(idx) > 1:
            lagg(np.linspace(-.236, .236, 97), idx, 1 if j % 2 else -1, True)


def lys(x, y, z, energi, farg, r=.04):
    l = bpy.data.lights.new('mp', 'POINT')
    l.energy, l.color, l.shadow_soft_size = energi, farg, r
    o = bpy.data.objects.new('mp', l)
    o.location = (x, y, z)
    bpy.context.scene.collection.objects.link(o)


def tegel():
    """Slammat tegel i halvstensförband (228 x 54, fog 12), vitt, med tegelytans relief."""
    m = bpy.data.materials.new('mp_tegel')
    m.use_nodes = True
    n = m.node_tree
    N, L = n.nodes.new, n.links.new
    b = n.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = .92
    geo = N('ShaderNodeNewGeometry')
    p, k = N('ShaderNodeSeparateXYZ'), N('ShaderNodeSeparateXYZ')
    L(geo.outputs['Position'], p.inputs[0])
    L(geo.outputs['True Normal'], k.inputs[0])
    ab, gt = N('ShaderNodeMath'), N('ShaderNodeMath')
    ab.operation, gt.operation = 'ABSOLUTE', 'GREATER_THAN'
    gt.inputs[1].default_value = .5
    L(k.outputs[0], ab.inputs[0])
    L(ab.outputs[0], gt.inputs[0])
    mx = N('ShaderNodeMix')                                      # längs muren: y på sidor mot x, annars x
    L(gt.outputs[0], mx.inputs[0])
    L(p.outputs[0], mx.inputs[2])
    L(p.outputs[1], mx.inputs[3])
    v = N('ShaderNodeCombineXYZ')
    L(mx.outputs[0], v.inputs[0])
    L(p.outputs[2], v.inputs[1])
    t = N('ShaderNodeTexBrick')
    t.name = 'tegel'
    L(v.outputs[0], t.inputs['Vector'])
    for a_, c in (('Color1', '#fbfaf7'), ('Color2', '#f3f1ec'), ('Mortar', '#edeae4')):
        t.inputs[a_].default_value = M.lin(c)
    for a_, c in (('Scale', 1.), ('Mortar Size', .006), ('Mortar Smooth', .35), ('Brick Width', .240), ('Row Height', .0667)):
        t.inputs[a_].default_value = c
    no = N('ShaderNodeTexNoise')
    no.inputs['Scale'].default_value, no.inputs['Detail'].default_value = 28, 5
    L(geo.outputs['Position'], no.inputs['Vector'])
    h = N('ShaderNodeMath')
    h.name, no.name = 'relief', 'korn'
    h.operation = 'MULTIPLY_ADD'
    h.inputs[1].default_value = -.8
    L(t.outputs['Fac'], h.inputs[0])
    L(no.outputs['Fac'], h.inputs[2])
    bu = N('ShaderNodeBump')
    bu.inputs['Strength'].default_value, bu.inputs['Distance'].default_value = .75, .006
    L(h.outputs[0], bu.inputs['Height'])
    L(bu.outputs[0], b.inputs['Normal'])
    # tunn kalk över teglet: ojämn, så att teglet skymtar; styrkan sätts i kamera() (0 = ingen kalk)
    ka, kr, ks, kx = N('ShaderNodeTexNoise'), N('ShaderNodeMapRange'), N('ShaderNodeMath'), N('ShaderNodeMix')
    ka.inputs['Scale'].default_value, ka.inputs['Detail'].default_value, ka.inputs['Roughness'].default_value = 5.5, 8, .68
    L(geo.outputs['Position'], ka.inputs['Vector'])
    for i_, c in enumerate((.36, .60, .38, .97)):
        kr.inputs[i_ + 1].default_value = c
    L(ka.outputs['Fac'], kr.inputs[0])
    ks.name, ks.operation = 'kalk', 'MULTIPLY'
    ks.inputs[1].default_value = 0
    L(kr.outputs[0], ks.inputs[0])
    kx.data_type = 'RGBA'
    L(ks.outputs[0], kx.inputs[0])
    L(t.outputs['Color'], kx.inputs[6])
    kx.name = 'kalkton'
    kx.inputs[7].default_value = M.lin('#f7f4ec')
    L(kx.outputs[2], b.inputs['Base Color'])
    return m


def kaminen():
    puts = tegel()
    svart = M.enkel('mp_svart', '#1d1d1e', .55, .4)
    inne = M.enkel('mp_inne', '#4a443d', .95)

    def bit(x0, x1, y0, y1, z0, z1=None):
        t = (z1, z1) if z1 else (tak_z(x0) + .004, max(tak_z(x1) + .004, 2.375))
        V = [(x, y, z) for x, zt in ((x0, t[0]), (x1, t[1])) for y in (y0, y1) for z in (z0, zt)]
        M.obj('ka', V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], puts, False)
    vagg = 9.350                                                 # muren går in till väggens gips
    bit(GX0, KX1, KY0, KY1, 0, IZ0)
    bit(GX0, KX1, KY0, IY0, IZ0, IZ1)
    bit(GX0, KX1, KY0, KY1, IZ1)
    bit(GX0, vagg, HY0, KY0, 0, NZ0)
    bit(GX0, vagg, HY0, NY0, NZ0, NZ1)
    bit(GX0, vagg, NY1, KY0, NZ0, NZ1)
    bit(GX0, vagg, HY0, KY0, NZ1)
    bit(vagg - .03, vagg, NY0, NY1, NZ0, NZ1)
    # avsatsen: murad, med en skiva i bänkskivans sten
    bit(AX0 + .012, GX0, HY0, KY1 - .012, 0, AZ - .03)
    M.boks('ka', AX0, GX0 + .001, HY0, KY1, AZ - .03, AZ, bpy.data.materials['Bänkskiva'], .003)
    # veden: travad, ändarna mot rummet
    rs = np.random.default_rng(8)
    vm, ve = [M.enkel(f'mp_vb{i}', c, .9) for i, c in enumerate(('#c9b89a', '#a58f6f', '#e6ddcb'))], [M.enkel(f'mp_ve{i}', c, .9) for i, c in enumerate(('#e3cfa6', '#d9c094'))]
    z, rad = NZ0 + .002, 0
    while z < NZ1 - .22:
        y = NY0 + .040 + (.034 if rad % 2 else 0)
        while y < NY1 - .036:
            rr, d = rs.uniform(.030, .037), rs.uniform(0, .018)
            M.stang('mp', (GX0 + .022 + d, y, z + .035), (vagg - .035, y, z + .035), rr, rr, vm[rs.integers(3)], 9)
            M.stang('mp', (GX0 + .020 + d, y, z + .035), (GX0 + .0225 + d, y, z + .035), rr * .9, rr * .9, ve[rs.integers(2)], 9)
            y += .074
        z += .064
        rad += 1
    # ljusen på avsatsen
    voks, glas = M.enkel('mp_voks', '#f4eedf', .5), bpy.data.materials['Mässing'] if 'Mässing' in bpy.data.materials else M.enkel('mp_mes', '#c9a35b', .25, 1)
    for x, y, rr, hh in ((8.86, 6.20, .036, .20), (8.93, 6.32, .036, .13), (8.83, 6.36, .036, .08)):
        M.dreid('ka', [(.0005, 0), (rr + .016, 0), (rr + .018, .010), (.0005, .008)], glas, (x, y, AZ), 32)
        M.stang('ka', (x, y, AZ + .008), (x, y, AZ + .008 + hh), rr, rr, voks, 24)
    q, h, e, bk = .004, .080, .045, .085                         # ståldörrens ram: utanpå putsen, upptill/nertill, hörnen, baktill
    for x0, x1 in ((GX0 - q, GX0 + .02), (KX1 - .02, KX1 + q)):
        for z0, z1 in ((IZ0, IZ0 + h), (IZ1 - h, IZ1)):
            M.boks('ka', x0, x1, IY0, KY1 + q, z0, z1, svart, .002)
        M.boks('ka', x0, x1, IY0, IY0 + bk, IZ0 + h, IZ1 - h, svart, .002)
        M.boks('ka', x0, x1, KY1 - e, KY1 + q, IZ0 + h, IZ1 - h, svart, .002)
    for z0, z1 in ((IZ0, IZ0 + h), (IZ1 - h, IZ1)):
        M.boks('ka', GX0, KX1, KY1 - .02, KY1 + q, z0, z1, svart, .002)
        M.boks('ka', GX0 + .02, KX1 - .02, IY0 + .004, KY1 - .02, z0 + .002, z1 - .002, inne, 0)
    for x0, x1 in ((GX0, GX0 + e), (KX1 - e, KX1)):
        M.boks('ka', x0, x1, KY1 - .02, KY1 + q, IZ0 + h, IZ1 - h, svart, .002)
    M.boks('ka', GX0 + .02, KX1 - .02, IY0 + .004, IY0 + bk - .01, IZ0 + h, IZ1 - h, inne, 0)
    for x in (GX0 - .024, KX1 + .024):                           # handtagen
        M.stang('ka', (x, IY0 + .05, .56), (x, IY0 + .05, .78), .006, .006, svart)
    gl = M.klarglass('mp_glas')
    g0, g1 = IZ0 + h, IZ1 - h
    for x in (GX0 + .008, KX1 - .008):
        M.obj('ka', [(x, IY0 + bk, g0), (x, KY1 - e, g0), (x, KY1 - e, g1), (x, IY0 + bk, g1)], [(0, 1, 2, 3)], gl, False)
    y = KY1 - .008
    M.obj('ka', [(GX0 + e, y, g0), (KX1 - e, y, g0), (KX1 - e, y, g1), (GX0 + e, y, g1)], [(0, 1, 2, 3)], gl, False)
    ved, glod = M.enkel('mp_ved', '#4b3425', .95), bpy.data.materials.new('mp_flamme')
    glod.use_nodes = True
    n = glod.node_tree
    n.nodes.clear()
    ut, e, tr, mx = (n.nodes.new('ShaderNode' + t) for t in ('OutputMaterial', 'Emission', 'BsdfTransparent', 'MixShader'))
    e.inputs[0].default_value, e.inputs[1].default_value = (1, .36, .07, 1), 16
    geo, sep = n.nodes.new('ShaderNodeNewGeometry'), n.nodes.new('ShaderNodeSeparateXYZ')
    ramp = n.nodes.new('ShaderNodeMapRange')
    ramp.inputs[1].default_value, ramp.inputs[2].default_value, ramp.inputs[3].default_value, ramp.inputs[4].default_value = .52, .82, .85, .05
    n.links.new(geo.outputs['Position'], sep.inputs[0])
    n.links.new(sep.outputs[2], ramp.inputs[0])
    n.links.new(ramp.outputs[0], mx.inputs[0])
    n.links.new(tr.outputs[0], mx.inputs[1])
    n.links.new(e.outputs[0], mx.inputs[2])
    n.links.new(mx.outputs[0], ut.inputs[0])
    xm, ym = (GX0 + KX1) / 2, (IY0 + .07 + KY1) / 2
    for a, b, z in (((-.06, -.23), (-.05, .22), .485), ((.06, -.21), (.055, .24), .485), ((-.07, -.12), (.07, .15), .565)):
        M.stang('ka', (xm + a[0], ym + a[1], z), (xm + b[0], ym + b[1], z + .01), .042, .038, ved)
    for dy, h, w in ((-.19, .16, .055), (-.11, .24, .07), (-.02, .30, .085), (.08, .25, .075), (.17, .17, .055), (.03, .17, .11)):
        for v in (0, math.pi / 2):                               # längs x
            K = 14
            V = []
            for i in range(K + 1):
                t = i / K
                b = w * (math.sin(math.pi * min(1, t * .8 + .2)) ** .8) * (1 - t) ** .35
                m_ = .018 * math.sin(4 * t + dy * 30) * t
                for sg in (-1, 1):
                    V.append((xm + math.cos(v) * (m_ + sg * b) * .8, ym + dy + math.sin(v) * (m_ + sg * b), .52 + h * t))
            o = M.obj('ka', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(K)], glod, True)
            o.visible_shadow = False
    lys(xm, ym, .72, 6., (1, .50, .20), .09)
    # obrännbar platta på golvet: 30 cm från glaset mot köket och i änden (kontrolleras mot svenska regler)
    M.boks('ka', AX0, KX1 + .30, KY0, KY1 + .30, .0008, .010, bpy.data.materials['Bänkskiva'], .002)


def korta_vaggen():
    """Väggen 2B kortas av till murningen: hörnen bortom KY0 flyttas dit, det som ligger helt bortom tas bort och
    dimrarna flyttas 620 mm in på väggen."""
    n = 0
    for o in list(bpy.data.objects):
        sv = o.get('sokvag', '')
        if o.type != 'MESH' or not ('2B' in sv or '/GA-B1/' in sv or '/KO-B' in sv or 'ocklar' in sv or 'olvlist' in sv):
            continue
        W = [o.matrix_world @ v.co for v in o.data.vertices]
        a, b = [min(v[i] for v in W) for i in range(3)], [max(v[i] for v in W) for i in range(3)]
        if b[1] <= KY0 or a[1] > 7.42 or a[0] < 9.30 or b[0] > 9.53 or a[2] < -.05 or b[2] > 2.41:
            continue
        n += 1
        if '/GA-B1/' in sv or '/KO-B' in sv:
            o.matrix_world = Matrix.Translation((0, -.62, 0)) @ o.matrix_world
        elif a[1] >= KY0 - .001:
            for c in o.users_collection:
                c.objects.unlink(o)
        else:
            o.data = o.data.copy()
            inv = o.matrix_world.inverted()
            for v, w in zip(o.data.vertices, W):
                if w.y > KY0:
                    v.co = inv @ Vector((w.x, KY0, w.z))
            print('MATPLASS kortad', sv[-60:])
    print('MATPLASS väggen 2B, delar', n)


def lappar():
    """Hålet i innertaket efter den gamla skorstenen täcks (samma lutning, 1 mm under taket)."""
    x0, x1, y0, y1 = 8.36, 8.93, 6.025, 6.62
    V = [(x, y, tak_z(x) - .0012) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    o = M.obj('lapp', V, [(0, 3, 2, 1)], bpy.data.materials['Gips'], False)
    o['lapp'], o['sokvag'] = 1, 'Josefin/Invändigt/Innertak lapp'


def krakk(x, y, tre, sete):
    for sx in (-1, 1):
        for sy in (-1, 1):
            M.stang('kr', (x + sx * .19, y + sy * .19, 0), (x + sx * .14, y + sy * .14, .63), .012, .016, tre)
        M.stang('kr', (x + sx * .178, y - .178, .22), (x + sx * .178, y + .178, .22), .009, .009, tre)
        M.stang('kr', (x - .173, y + sx * .173, .29), (x + .173, y + sx * .173, .29), .009, .009, tre)
    M.dreid('kr', [(.0005, .625), (.165, .625), (.178, .637), (.172, .652), (.10, .646), (.0005, .643)], sete, (x, y, 0), 64)


def losore():
    mt, sc = bpy.data.materials, bpy.context.scene
    ask, eik = mt['Ask'], mt['Eik l']
    gjord = M.tyg('mp_gjord', '#d8c6a3', '#c2ad86', 900, .5, .05)
    snore = M.tyg('mp_snore', '#e0d2b4', '#cdbb97', 500, .6, .05)
    ull = M.tyg('mp_ull', '#e3dac8', '#d3c7b0', 240, .9)
    lin_, gron, sand = M.tyg('mp_lin', '#e9e2d3', None, 700), M.tyg('mp_gron', '#8b8f7b', None, 700), M.tyg('mp_sand', '#cbb99c', None, 700)
    ker = [M.enkel(f'mp_ker{i}', c, .5) for i, c in enumerate(('#858b99', '#efe8da', '#ab8570'))]   # 0 var grön, nu duvblå som soffan (Josefin 2027-01-01)
    kv, bl = M.enkel('mp_kvist', '#6b5138', .8), M.enkel('mp_blad', '#7c8a5c', .7)
    mes = mt['Mässing'] if 'Mässing' in mt else M.enkel('mp_mes', '#c9a35b', .25, 1)
    voks, hvit = M.enkel('mp_voks', '#f4eedf', .5), M.enkel('mp_hvit', '#f2efe7', .35)
    stein, svart = mt['Bänkskiva'], M.enkel('mp_svart', '#1d1d1e', .55, .4)

    def ray(p, d):
        return sc.ray_cast(bpy.context.evaluated_depsgraph_get(), p, d)[1]
    # de två Eva hög framför elden, en bit från muren och vridna lite mot bordet (Josefin 2026-12-31)
    for x, y, v in EVA:
        M.gruppe(lambda: eva(ask, gjord), x, y, math.radians(v - 90))
    M.teppe(EX - 1, EX + 1, EY - 1, EY + 1, ull, rund=True, t=.014)
    M.dreid('mp', [(.0005, .43), (.205, .43), (.215, .42), (.205, .405), (.0005, .405)], ask, (BX, BY, 0), 64)
    for k in range(3):
        a = k * 2.0944 + .3
        M.stang('mp', (BX + .19 * math.cos(a), BY + .19 * math.sin(a), .012), (BX + .13 * math.cos(a), BY + .13 * math.sin(a), .41), .011, .015, ask)
    M.vase(BX + .06, BY, .43, ker[1], .075, .042, 2)
    M.vase(BX - .08, BY + .03, .43, ker[2], .06, .055, 1)
    # det gamla kaminhörnet: veden ligger i murens nisch; en tavla på väggen
    M.gruppe(lambda: M.stortavle(.70, .90, mt['Eik st']), 7.55, 6.0215, math.pi)
    for o in bpy.data.objects:
        if o.name.startswith('st_') and abs(o.matrix_world.translation.y - 6.02) < .3 and not o.get('lyft'):
            o['lyft'], o['vegg'] = 1, '0'
            o.matrix_world = Matrix.Translation((0, 0, 1.02)) @ o.matrix_world
    # matplatsen: samma bord som i modellen, flyttat; sex stolar med flätad sits
    xm = 6.905 + DX
    for i, dx in enumerate((-.65, 0., .65)):
        M.stol(xm + dx, 8.29, 0. + (.05 if i == 1 else 0), ask, snore)
        M.stol(xm + dx, 9.66, math.pi - (.06 if i == 2 else 0), ask, snore)
    M.boks('mp', xm - .78, xm + .78, 8.80, 9.15, .7402, .7422, lin_, 0)
    M.vase(xm + .06, 9.0, .742, M.enkel('mp_kerb', '#8a8e96', .5), .22, .085, 0)   # duvblå som soffan (Josefin 2027-01-01)
    M.kvist(xm + .06, 9.0, .93, kv, bl, .36, 5, 4)
    M.vase(xm - .42, 8.96, .742, ker[1], .07, .15, 1)
    for dx, h in ((.42, .19), (.53, .13)):
        M.dreid('mp', [(.0005, 0), (.036, 0), (.036, .006), (.009, .012), (.008, h * .55), (.015, h * .6), (.015, h * .66), (.0005, h * .66)], mes, (xm + dx, 8.99, .742), 32)
        M.stang('mp', (xm + dx, 8.99, .742 + h * .64), (xm + dx, 8.99, .742 + h * .64 + .19), .0105, .0095, voks)
    # lingardiner på askelist precis ovanför karmen (överkant 2 344) vid skjutdörren, samlade ytterst (som i vardagsrummet)
    yw, r = 10.822, []
    M.gruppe(lambda: r.append(M.gardinlist(4.77, 2.384, ask, M.enkel('mp_skinne', '#b9b9b6', .35, 1), ((.02, .30), (4.47, 4.75)))), 9.29, yw, math.pi)
    lg = M.gardinmat('mp_gardin', '#ece5d6')
    for a, b in ((4.54, 4.84), (8.97, 9.27)):
        M.gardin(a, yw - .055, b, yw - .055, .015, r[0][1], lg, 6, .026)
    # stor tavla på väggen mot badrummet
    xv = ray((5., 7.80, 1.5), (-1, 0, 0)).x
    print('MATPLASS vägg väster', round(xv, 3))
    f0 = set(bpy.data.objects)
    M.gruppe(lambda: M.stortavle(.80, 1.05, mt['Eva ram']), xv + .001, 7.80, math.pi / 2)
    for o in set(bpy.data.objects) - f0:
        o.matrix_world = Matrix.Translation((0, 0, 1.02)) @ o.matrix_world
    # köket: pallar, matta, stänkskydd i bänkskivans sten och några saker på bänken
    for y in (8.80, 9.50):
        krakk(10.74, y, ask, ask)
    M.teppe(11.99, 12.81, 8.10, 10.20, M.tyg('mp_lop', '#d6c8ab', '#bfae8c', 300, .9))
    z = .901
    for dy, h, w, m in ((0, .38, .26, eik), (.16, .30, .20, ask)):
        o = M.boks('mp', -.010, .010, -w / 2, w / 2, 0, h, m, .008)
        o.rotation_euler = (0, .16, 0)
        o.location = (13.60 - dy * .25, 11.25 + dy, z + h / 2 + .002)
    M.dreid('mp', [(.0005, 0), (.055, 0), (.06, .01), (.06, .15), (.055, .15), (.055, .02), (.0005, .02)], ker[1], (13.45, 10.62 + .32, z), 48)
    for k in range(5):
        a = k * 1.3
        M.stang('mp', (13.45 + .02 * math.cos(a), 10.94 + .02 * math.sin(a), z + .03), (13.45 + .05 * math.cos(a), 10.94 + .05 * math.sin(a), z + .27 + .02 * (k % 3)), .005, .009, ask if k % 2 else eik)
    for k, (h, rr) in enumerate(((.16, .052), (.13, .047), (.10, .042))):
        M.dreid('mp', [(.0005, 0), (rr, 0), (rr, h), (rr * .97, h), (rr * .97, h + .012), (.0005, h + .012)], (hvit, ker[1], M.enkel('mp_sandgods', '#cbb99c', .6))[k], (13.54, 7.51 + k * .12, z), 48)
    for k in range(0):                                           # fruktfatet borta (Josefin 2027-01-01 22:17)
        a = k * 1.05
        rr = .07 if k < 5 else 0
        M.pute('mp', (11.30 + rr * math.cos(a), 9.45 + rr * math.sin(a), z + (.065 if k < 5 else .10)), (.036, .030, .030), M.enkel('mp_paron', '#a9ad6a', .5), e=1., n=20, rot=(0, .3, a))
    # vasen med kvist och krukväxten på bänken mot havet är borttagna (Josefin 2027-01-01)


def laga(x, y, z, h=.030, energi=.05):
    """Liten ljuslåga med ljus."""
    f = bpy.data.materials.get('mp_laga')
    if not f:
        f = bpy.data.materials.new('mp_laga')
        f.use_nodes = True
        b = f.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (0, 0, 0, 1)
        b.inputs['Emission Color'].default_value, b.inputs['Emission Strength'].default_value = (1, .52, .18, 1), 8
    M.dreid('mp', [(.0005, 0), (.0045, h * .2), (.0052, h * .4), (.003, h * .75), (.0005, h)], f, (x, y, z), 16).visible_shadow = False
    lys(x, y, z + h * .5, energi, (1, .56, .25), .008)


def koholmen(x, y, z, mes):
    """Karlskrona Lampfabrik Koholmen i klart glas och mässing, 24 x 7 cm (Josefins egna lampor). Förenklad efter bild."""
    L, gl = (x, y, z), M.klarglass()
    M.dreid('mp', [(.0005, .0015), (.031, .0015), (.0334, .004), (.0334, .050), (.031, .060), (.024, .068), (.019, .0715)], gl, L)
    M.dreid('mp', [(.0005, .003), (.0315, .003), (.0320, .005), (.0320, .036), (.0005, .036)], M.enkel('mp_lampolja', '#efe9d6', .1), L)
    M.dreid('mp', [(.0005, .071), (.0192, .071), (.0192, .081), (.0125, .083), (.0125, .087), (.019, .092), (.0215, .100), (.0237, .104), (.0205, .107),
                   (.0165, .110), (.0168, .130), (.0158, .130), (.0155, .110), (.0065, .110), (.0045, .138), (.0005, .138)], mes, L)
    M.stang('mp', (x - .012, y, z + .083), (x - .024, y, z + .083), .002, .002, mes)
    for r_, t, m in ((.0105, .0015, mes), (.0085, .0022, bpy.data.materials['mp_hvit'])):
        M.dreid('mp', [(.0005, 0), (r_, 0), (r_, t), (.0005, t)], m, (x - .0235, y, z + .083), 24).rotation_euler = (0, -math.pi / 2, 0)
    M.dreid('mp', [(.0150, .112), (.0156, .150), (.0122, .158), (.0122, .240), (.0115, .240), (.0115, .158), (.0148, .150), (.0143, .112)], gl, L)
    laga(x, y, z + .139, .026, .16)


def handdukar(ask):
    """Askhylla med fyra pinnar mellan fönstret och skafferiet, ovanför uttaget och intill diskhon: handdukarnas plats."""
    xv, z = 13.669, 1.70
    M.boks('mp', xv - .018, xv, 7.52, 8.04, z - .03, z + .03, ask, .003)
    tyg = (M.tyg('mp_handduk', '#e4dac5', '#d6c9ae', 700, .5), M.tyg('mp_handduk2', '#97a081', '#868f70', 700, .5))
    for k, y in enumerate((7.585, 7.715, 7.845, 7.975)):
        M.stang('mp', (xv - .015, y, z), (xv - .075, y, z + .012), .008, .009, ask)
        if k not in (0, 2):
            continue
        n, m = 41, 26                                            # hänger i en ögla: smal upptill, faller ut i veck
        V = []
        for i in range(m):
            u = i / (m - 1)
            br = .016 + .078 * min(1, (u / .38)) ** .6
            for j in range(n):
                q = j / (n - 1) * 2 - 1
                V.append((xv - .040 - .016 * math.cos(q * 9.4 + .5 * k) * (.35 + .65 * u) * (1 - .3 * abs(q)), y + br * q, z + .004 - .43 * u - .010 * q * q * u))
        o = M.obj('mp', V, [(a * n + b, a * n + b + 1, a * n + n + b + 1, a * n + n + b) for a in range(m - 1) for b in range(n - 1)], tyg[k // 2], True)
        o.modifiers.new('t', 'SOLIDIFY').thickness = .003


def kapan():
    """Köksfläktens kåpa i kaminens kalkputs, bredare mot taket (Josefin 2026-12-31): m mjuk kurva, r nästan rak med askkant.
    Ersätter modellens spetsiga plåtkåpa. Visas en i taget, se kamera()."""
    n = 0
    for o in list(bpy.data.objects):
        if o.get('sokvag', '').endswith(('FF1-D1-SKORSTEN', 'FF1-D1-RAM', 'FF1-D1-FILTER')):
            for c in o.users_collection:
                c.objects.unlink(o)
            n += 1
    if n != 3:
        raise RuntimeError(f'KAPAN: {n} delar')
    puts, ask = bpy.data.materials['mp_tegel'], bpy.data.materials['Ask']
    stal = M.enkel('mp_stal', '#b9bbbb', .35, 1.)
    xv, yc, zu = 13.672, 9.61, 1.55
    innertak = lambda x: 2.43 + (13.75 - x) * math.tan(math.radians(30))

    def ring(b, d, r):                                           # vågrätt snitt: raka mot väggen, runda hörn mot rummet
        P = [(xv, yc + b / 2)]
        for cy, a0 in ((yc + b / 2 - r, 90), (yc - b / 2 + r, 180)):
            P += [(xv - d + r + r * math.cos(math.radians(a0 + 90 * i / 10)), cy + r * math.sin(math.radians(a0 + 90 * i / 10))) for i in range(11)]
        return P + [(xv, yc - b / 2)]

    def kropp(snitt, mat):                                       # snitt: (z, bredd, djup, radie)
        V, F = [], []
        for z, b, d, r in snitt:
            V += [(x, y, min(z, innertak(x) + .03)) for x, y in ring(b, d, r)]
        k = len(V) // len(snitt)
        for i in range(len(snitt) - 1):
            F += [(i * k + j, i * k + j + 1, i * k + k + j + 1, i * k + k + j) for j in range(k - 1)]
        o = M.obj('kapa', V, F + [tuple(range(k))[::-1]], mat, True)
        o.modifiers.new('k', 'EDGE_SPLIT').split_angle = math.radians(35)
        return o

    def form(namn, fn, kant, km):
        f0 = set(bpy.data.objects)
        b, d, r = fn(0)
        kropp([(zu, b, d, r), (zu + kant, b, d, r)], km)         # den raka kanten nertill
        kropp([(zu + kant + 1.30 * i / 40, *fn(i / 40)) for i in range(41)], puts)
        M.boks('kapa', xv - d + .035, xv - .03, yc - b / 2 + .035, yc + b / 2 - .035, zu - .002, zu + .01, stal, .001)
        for o in set(bpy.data.objects) - f0:
            o['kapa'] = namn

    def mjuk(t):                                                 # svänger in från kanten och går sedan rakt upp
        s = (1 - min(1, t / .72)) ** 2.2
        return .56 + .18 * s, .36 + .14 * s, .030
    # Josefin 2026-12-31: som den första, men bredare upptill och med samma vinkel hela vägen (74 x 50 nertill, ca 46 x 36 vid taket)
    form('v', lambda t: (.74 - .2456 * 1.30 * t, .50 - .1228 * 1.30 * t, .006), .0005, puts)
    # färdiga fläktar (Josefin 2026-12-31: enklare): b Fjäråskupan Box 60 x 50, rak till taket; c Fjäråskupan Cylindra Ø37
    vit = M.enkel('mp_flaktvit', '#f3f1eb', .5)
    form('b', lambda t: (.60, .50, .003), .0005, vit)
    f0, K, xc = set(bpy.data.objects), 64, xv - .186
    P = [(xc + .185 * math.cos(2 * math.pi * k / K), yc + .185 * math.sin(2 * math.pi * k / K)) for k in range(K)]
    V = [(x, y, zu) for x, y in P] + [(x, y, innertak(x) + .03) for x, y in P]
    M.obj('kapa', V, [(k, (k + 1) % K, K + (k + 1) % K, K + k) for k in range(K)], vit, True)
    M.dreid('kapa', [(.0005, .012), (.150, .012), (.158, .002), (.185, 0)], stal, (xc, yc, zu), K)
    for o in set(bpy.data.objects) - f0:
        o['kapa'] = 'c'
    # Fjäråskupans Aura, Bistro och Blender i vitt, efter måttskisserna (Josefin 2026-12-31): kupa och skorsten till taket
    def ror(b, d, r, z):
        kropp([(z, b, d, r), (3.2, b, d, r)], vit)

    def kupa(lager, mat):                                        # lager: (z, bredd, djup), vassa hörn, stängd upptill och nertill
        V = [q for z, b, d in lager for q in ((xv, yc + b / 2, z), (xv - d, yc + b / 2, z), (xv - d, yc - b / 2, z), (xv, yc - b / 2, z))]
        n = len(lager)
        F = [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(n - 1) for j in range(4)]
        o = M.obj('kapa', V, F + [(3, 2, 1, 0), tuple(range(4 * n - 4, 4 * n))], mat, True)
        o.modifiers.new('k', 'EDGE_SPLIT').split_angle = math.radians(30)

    def aura():
        P = ((0, 0), (.500, .065), (.320, .270), (0, .270))
        V = [(xv - d, yc + s * .299, zu + z) for s in (1, -1) for d, z in P]
        o = M.obj('kapa', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], vit, False)
        m = o.modifiers.new('b', 'BEVEL')
        m.width, m.segments, m.limit_method, m.angle_limit = .006, 3, 'ANGLE', .5
        lut = lambda d: zu + .065 * d / .5 - .002
        M.obj('kapa', [(xv - d, yc + s * .265, lut(d)) for d in (.05, .455) for s in (1, -1)], [(0, 1, 3, 2)], stal, False)
        ror(.330, .240, .012, zu + .268)

    def bistro():
        z0 = zu + .040
        kropp([(z0, .584, .492, .010), (z0 + .080, .584, .492, .010), (z0 + .087, .580, .490, .010), (z0 + .090, .570, .485, .010)], vit)
        M.boks('kapa', xv - .484, xv, yc - .284, yc + .284, z0 + .078, z0 + .0895, vit, .001)
        M.boks('kapa', xv - .455, xv - .035, yc - .255, yc + .255, z0 - .002, z0 + .010, stal, .001)
        for s in (-1, 1):                                        # redskapsstängerna: en ram på var sida
            y, a, b, u, o_ = yc + s * .2935, xv - .014, xv - .492, zu + .006, z0 + .086
            H = ((a, o_), (b, o_), (b, u), (a, u))
            for i in range(4):
                p, q = H[i], H[(i + 1) % 4]
                M.stang('kapa', (p[0], y, p[1]), (q[0], y, q[1]), .0055, .0055, stal, 12)
                M.pute('kapa', (p[0], y, p[1]), (.0058, .0058, .0058), stal, e=1., n=12)
        ror(.320, .270, .1595, z0 + .088)

    def blender():
        kupa([(zu, .698, .500), (zu + .010, .698, .500)], stal)   # listen runt om
        L = []
        for i in range(17):
            a = math.pi / 2 * i / 16
            L.append((zu + .010 + .080 * math.sin(a), .690 - .230 * (1 - math.cos(a)), .496 - .150 * (1 - math.cos(a))))
        kupa(L, vit)
        M.boks('kapa', xv - .44, xv - .06, yc - .28, yc + .28, zu - .002, zu + .004, stal, .001)
        ror(.320, .270, .1595, zu + .088)
    def myrholm():                                               # 60 bred, 90 hög (80–105 går att få), sned undersida, runda framhörn
        snitt = ((None, .500), (1., .320))                       # undersidan (lutar) och överkanten 90 cm upp
        V, H = [], .90
        for z, d in snitt:
            V += [(x, y, zu + (.100 * (xv - x) / .5 if z is None else H)) for x, y in ring(.598, d, .030)]
        k = len(V) // 2
        o = M.obj('kapa', V, [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)] + [tuple(range(k))[::-1], tuple(range(k, 2 * k))], vit, True)
        o.modifiers.new('k', 'EDGE_SPLIT').split_angle = math.radians(35)
        lut = lambda d: zu + .100 * d / .5 - .002
        M.obj('kapa', [(xv - d, yc + s * .280, lut(d)) for d in (.03, .475) for s in (1, -1)], [(0, 1, 3, 2)], stal, False)
        M.stang('kapa', (xv - .125, yc, zu + H - .01), (xv - .125, yc, innertak(xv - .125) + .02), .080, .080, vit, 48)

    def replik():                                                # 60 bred, rostfri
        P = ((0, 0), (.500, 0), (.500, .042), (.320, .120), (0, .120))
        n = len(P)
        V = [(xv - d, yc + s * .299, zu + z) for s in (1, -1) for d, z in P]
        o = M.obj('kapa', V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], stal, False)
        m = o.modifiers.new('b', 'BEVEL')
        m.width, m.segments, m.limit_method, m.angle_limit = .003, 2, 'ANGLE', .3
        kropp([(zu + .118, .270, .240, .004), (3.2, .270, .240, .004)], stal)
    for namn, fn in (('aura', aura), ('bistro', bistro), ('blender', blender), ('myrholm', myrholm), ('replik', replik)):
        f0 = set(bpy.data.objects)
        fn()
        for o in set(bpy.data.objects) - f0:
            o['kapa'] = namn
    # Josefin 2026-12-31 kväll: egen byggd form runt en inbyggnadsfläkt (ca 52 x 28 cm), geometriska former i kalkputs, en i ask
    def eget(namn, plan, mat, T=None, zu=zu, lampor=False):                            # plan(t): halva formen (djup, halv bredd) från väggen ut; t = 0 nertill, 1 vid 1,30 upp
        T = T or [i / 40 for i in range(41)]
        f0, V, F, n = set(bpy.data.objects), [], [], len(T) - 1
        for i in range(n + 1):
            H = plan(T[i])
            P = [(d, b) for d, b in H] + [(d, -b) for d, b in H[::-1] if b > 1e-6]
            V += [(xv - d, yc + b, min(zu + 1.30 * T[i], innertak(xv - d) + .03)) for d, b in P]
            k = len(P)
        for i in range(n):
            F += [(i * k + j, i * k + j + 1, i * k + k + j + 1, i * k + k + j) for j in range(k - 1)]
        if lampor:                                                # öppen undertill: fläkten och lamporna sitter 5 cm upp, bara ljuset syns (Josefin 2027-01-01 21:15)
            V += [(x, y, zu + .05) for x, y, _z in V[:k]]
            j0 = (n + 1) * k
            F += [(j, j0 + j, j0 + j + 1, j + 1) for j in range(k - 1)]
            o = M.obj('kapa', V, F + [tuple(range(j0, j0 + k))[::-1]], mat, True)
            zu += .05
        else:
            o = M.obj('kapa', V, F + [tuple(range(k))[::-1]], mat, True)
        o.modifiers.new('k', 'EDGE_SPLIT').split_angle = math.radians(20)
        M.boks('kapa', xv - .335, xv - .055, yc - .24, yc + .24, zu - .004, zu + .01, stal, .001)
        for s in (-1, 1) if lampor else ():                       # fläktens två små LED-lampor, 3000 K, tända (Josefin 2027-01-01)
            sk = bpy.data.materials.get('mp_kapled')
            if not sk:
                sk = bpy.data.materials.new('mp_kapled')
                sk.use_nodes = True
                q = sk.node_tree.nodes['Principled BSDF'].inputs
                q['Emission Color'].default_value, q['Emission Strength'].default_value = (1, .80, .58, 1), 12
            x, y = xv - .285, yc + s * .17
            M.dreid('kapa', [(.0005, 0), (.027, 0), (.027, .002), (.0005, .002)], sk, (x, y, zu - .0065), 32).visible_shadow = False
            l = bpy.data.lights.new('kapljus', 'AREA')
            l.shape, l.size, l.energy, l.color, l.spread = 'DISK', .05, 1.6, (1, .80, .58), math.radians(130)
            lo = bpy.data.objects.new('kapljus', l)
            lo.location = (x, y, zu - .010)                       # lyser rakt ned
            bpy.context.scene.collection.objects.link(lo)
        for o in set(bpy.data.objects) - f0:
            o['kapa'] = namn

    def rund(b, d):                                               # rakt ut från väggen, sedan en halvcirkel
        return [(0, b / 2)] + [(d - b / 2 + b / 2 * math.sin(math.radians(a)), b / 2 * math.cos(math.radians(a))) for a in range(0, 91, 5)]
    eget('halvrund', lambda t: rund(.70, .45), puts)
    eget('kjegle', lambda t: rund(.78 - .26 * t, .50 - .15 * t), puts)
    # Josefin 2026-12-31 23:38: smalnar bara lite mot taket (74 nertill, ca 62 vid taket), en enda vinkel
    eget('smalrund', lambda t: rund(.74 - .13 * t, .46 - .07 * t), puts)
    eget('smalblokk', lambda t: [(0, .37 - .066 * t), (.44 - .08 * t, .37 - .066 * t)], puts)
    # Josefin 2027-01-01: smalnar tydligt åt båda hållen, 74 x 46 nertill till ca 54 x 29 vid taket
    eget('topprund', lambda t: rund(.74 - .238 * t, .46 - .202 * t), puts)
    eget('toppblokk', lambda t: [(0, .37 - .119 * t), (.46 - .202 * t, .37 - .119 * t)], puts)
    # Josefin 2027-01-01 20:17: den kantiga (B2) med lite mjuka kanter: framhörnen rundade 3 eller 8 cm, underkanten 1,5 cm
    def mjukblokk(r, q=.015, kb=.119, kd=.202):
        def plan(t):
            h = 1.30 * t
            i = q - math.sqrt(max(0., q * q - max(0., q - h) ** 2))
            b, d = .37 - kb * t - i, .46 - kd * t - i
            return [(0, b)] + [(d - r + r * math.sin(math.radians(a)), b - r + r * math.cos(math.radians(a))) for a in range(0, 91, 9)]
        return plan
    T = [.015 * (1 - math.cos(math.radians(a))) / 1.30 for a in range(0, 90, 10)] + [.015 / 1.30] + [i / 40 for i in range(1, 41)]
    eget('softblokk3', mjukblokk(.03), puts, T)
    eget('softblokk8', mjukblokk(.08), puts, T)
    # Josefin 2027-01-01 20:49: lite smalare upptill (ca 46 x 27 vid taket mot 55 x 30) och utan kalkens flammighet: jämn slät puts
    # 21:16: inte puts utan lackerad plåt (stål eller aluminium), matt, i väggens vita
    slat = M.enkel('mp_lackplat', '#f3f1eb', .42)
    # 20:49: 10 cm högre upp (75 cm över bänken i stället för 65), med lamporna tända
    eget('innsmal3', mjukblokk(.03, kb=.188, kd=.258), slat, T, zu + .10, True)
    eget('innsmal8', mjukblokk(.08, kb=.188, kd=.258), slat, T, zu + .10, True)
    # Josefin 2027-01-01 22:02: bredden upptill som före (ca 54 x 29 vid taket), men höjden och den vita plåten från innsmal3
    eget('bredhvit3', mjukblokk(.03, kb=.131, kd=.222), slat, T, zu + .10, True)
    # modellens rör syns i taket bredvid den smala toppen (röret flyttas om den väljs): täcks, 1 mm under taket
    tz = [bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, 9.16, 2.2), (0, 0, 1))[1].z for x in (13.10, 13.60)]
    print('KAPAN tak', [round(q, 3) for q in tz])
    if abs(tz[0] - innertak(13.10)) > .03 or abs(tz[1] - innertak(13.60)) > .03:
        raise RuntimeError(f'KAPAN: taket {tz}')
    for namn in ('topprund', 'innsmal3', 'innsmal8', 'bredhvit3'):
        o = M.obj('kapa', [(x, y, z - .0012) for x, y, z in ((13.10, 9.20, tz[0]), (13.60, 9.20, tz[1]), (13.60, 9.61, tz[1]), (13.10, 9.61, tz[0]))],
                  [(0, 3, 2, 1)], bpy.data.materials['Gips'], False)
        o['kapa'] = namn
    eget('smalfasett', lambda t: [(d * (1 - .17 * t), b * (1 - .17 * t)) for d, b in ((0, .37), (.25, .37), (.45, .17))], puts)
    eget('blokk', lambda t: [(0, .37), (.42, .37)], puts)
    eget('oppover', lambda t: [(0, .30 + .09 * t), (.42 + .08 * t, .30 + .09 * t)], puts)
    eget('fasett', lambda t: [(0, .37), (.25, .37), (.45, .17)], puts)
    eget('askkasse', lambda t: [(0, .355), (.405, .355)], ask)
    f0 = set(bpy.data.objects)                                    # stående askbräder utanpå, 4 mm mellanrum
    for x0, x1, y0, y1 in ([(xv - .42, xv - .405, yc - .37 + .0925 * i + .002, yc - .37 + .0925 * (i + 1) - .002) for i in range(8)]
                           + [(xv - .42 + .084 * i + .002, xv - .42 + .084 * (i + 1) - .002, *q) for i in range(5) for q in ((yc - .37, yc - .355), (yc + .355, yc + .37))]):
        V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (zu - .006, innertak(x) + .03)]
        M.obj('kapa', V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], ask, False)
    for o in set(bpy.data.objects) - f0:
        o['kapa'] = 'askkasse'
    form('m', mjuk, .05, puts)
    form('r', lambda t: (.74 - .12 * t, .50 - .09 * t, .012), .055, ask)


def skafferidorren():
    """Handdukarnas plats: två askstänger på insidan av skafferidörren, närmast diskhon. Dörren öppnas i vyn med 'apen' i namnet."""
    ask = bpy.data.materials['Ask']
    d = [o for o in bpy.data.objects if o.get('sokvag', '').endswith(('SKAFFERI-DORR', 'SKAFFERI-HANDTAG'))]
    if len(d) != 2:
        raise RuntimeError(f'SKAFFERIDORREN: {len(d)} delar')
    for o in d:
        o['dorr'] = 1
    dorr = next(o for o in d if o['sokvag'].endswith('DORR'))
    c = np.array([dorr.matrix_world @ Vector(b) for b in dorr.bound_box])
    x0, x1, yi, yf = c[:, 0].min(), c[:, 0].max(), c[:, 1].min(), c[:, 1].max()
    GANGJARN[:] = [x0, yf]
    f0 = set(bpy.data.objects)
    xm, b = (x0 + x1) / 2, .21
    tyg = (M.tyg('mp_handduk', '#e4dac5', '#d6c9ae', 700, .5), M.tyg('mp_handduk2', '#d3c7ae', '#bdae90', 700, .5), M.tyg('mp_handduk3', '#efeadf', '#e2dbcc', 700, .5))
    for z, dukar in ((1.42, ((-.105, .17, .44, 0), (.105, .17, .40, 1))), (.80, ((0., .34, .46, 2),))):
        y = yi - .055
        M.stang('do', (xm - b - .02, y, z), (xm + b + .02, y, z), .009, .009, ask)
        for s in (-1, 1):
            M.stang('do', (xm + s * b, yi, z), (xm + s * b, y - .004, z), .010, .010, ask)
        for dx, br, h, m in dukar:                               # vikt över stången, båda sidorna ned
            prof = [(-.013, -h * (1 - i / 14)) for i in range(15)]
            prof += [(.013 * -math.cos(math.pi * i / 8), .013 * math.sin(math.pi * i / 8)) for i in range(1, 8)]
            prof += [(.013, -h * .86 * i / 14) for i in range(15)]
            X = np.linspace(-br / 2, br / 2, 31)
            V = [(xm + dx + u * (1 - .04 * min(1, -min(q, 0) / h)), y + p - .006 * math.sin(u * 60 + m) * min(1, -min(q, 0) / .15), z + q)
                 for p, q in prof for u in X]
            k = len(X)
            o = M.obj('do', V, [(i * k + j, i * k + j + 1, i * k + k + j + 1, i * k + k + j) for i in range(len(prof) - 1) for j in range(k - 1)], tyg[m], True)
            o.modifiers.new('t', 'SOLIDIFY').thickness = .004
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - f0:
        o['dorr'] = 1
    # några burkar och en korg på hyllorna längst in i skafferiet
    ker = [bpy.data.materials[n] for n in ('mp_sandgods', 'mp_ker1', 'mp_ker2')]
    for i, z in enumerate((.85, 1.25, 1.65)):
        for j in range(4):
            r, h = .045 + .008 * ((i + j) % 3), .13 + .035 * ((2 * i + j) % 3)
            M.dreid('sk', [(.0005, 0), (r, 0), (r, h), (r * .8, h + .008), (r * .8, h + .022), (.0005, h + .022)], ker[(i + j) % 3], (x0 + .08 + j * .135, yi - .42 + .02 * (j % 2), z + .001), 32)


GANGJARN = [0., 0.]


def bordlampa(x, y, z, energi, k=1.):
    """Liten bordslampa, askfot och linneskärm, 25 cm hög (samma sort som i bokhyllan)."""
    ask, sk = bpy.data.materials['Ask'], bpy.data.materials.new('mp_skarm')
    sk.use_nodes = True
    b = sk.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = M.lin('#efe3cc'), .9
    b.inputs['Emission Color'].default_value, b.inputs['Emission Strength'].default_value = (1, .74, .46, 1), .9
    q = lambda P: [(a * k if a > .001 else a, c * k) for a, c in P]
    M.dreid('mp', q([(.0005, 0), (.045, 0), (.046, .008), (.040, .018), (.016, .030), (.012, .060), (.012, .125), (.0005, .125)]), ask, (x, y, z))
    M.dreid('mp', q([(.074, .115), (.048, .245), (.047, .245), (.073, .115)]), sk, (x, y, z)).visible_shadow = False
    lys(x, y, z + .175 * k, energi, (1, .70, .42), .025)


def rosdala(x, y, z):
    """Konsthantverk 1301-7 Studio Rosdala, råmässing och matt vitt glas, Ø 110 x 200 mm (efter produktbilden)."""
    L, rm, sk = (x, y, z), M.enkel('mp_ramassing', '#a8834a', .38, 1.), bpy.data.materials.new('mp_skarm')
    sk.use_nodes = True
    b = sk.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = M.lin('#f6f4ee'), .45
    b.inputs['Emission Color'].default_value, b.inputs['Emission Strength'].default_value = (1, .84, .62, 1), .55
    M.dreid('mp', [(.0005, 0), (.0305, 0), (.0315, .001), (.0315, .091), (.0005, .091)], rm, L, 64)
    M.dreid('mp', [(.0005, .092), (.040, .092), (.049, .095), (.054, .102), (.055, .110), (.055, .184), (.054, .190), (.050, .199), (.0490, .200),
                   (.0475, .199), (.0515, .189), (.0525, .110), (.046, .097), (.0005, .095)], sk, L, 64).visible_shadow = False
    M.rad('mp', [Vector(q) for q in ((x + .031, y, z + .018), (x + .055, y - .004, z + .010), (x + .09, y + .006, z + .0035), (x + .15, y + .012, z + .003),
                                     (x + .22, y + .004, z + .003))], .0026, M.enkel('mp_sladd', '#1b1b1b', .9))
    lys(x, y, z + .145, .25, (1, .74, .48), .03)


def oljekanna(x, y, z, h, farger, vrid=0.):
    """Oljekanna i vitglaserad keramik med målade ränder, pip och grepp, h hög (Josefin 2027-01-01). Exempel, ingen bestämd produkt."""
    R, H = .165 * h + .004, .82 * h
    vit = M.enkel('mp_kannvit', '#f4efe3', .28)
    fa = [M.enkel('mp_kann' + c[1:], c, .28) for c in farger]
    t = np.linspace(0, 1, 121)
    r = np.interp(t, (0, .03, .10, .50, .70, .86, .95, 1), (.84, .95, 1., 1., .70, .34, .30, .36))
    r = np.convolve(np.pad(r, 6, mode='edge'), np.ones(13) / 13, 'valid') * R
    rand = np.floor(t * H / .0115).astype(int)                    # varannan rand vit, varannan färgad, från 8 till 80 procent av höjden
    i = 0
    while i < 120:
        j = i
        while j < 120 and rand[j] == rand[i]:
            j += 1
        m = fa[(rand[i] // 2) % len(fa)] if rand[i] % 2 and .06 < t[i] < .84 else vit
        M.dreid('mp', [(r[q], t[q] * H) for q in range(i, j + 1)], m, (x, y, z), 64)
        i = j
    M.dreid('mp', [(.0005, .0015), (r[0], 0)], vit, (x, y, z), 64)
    M.dreid('mp', [(r[-1], H), (.0005, H)], vit, (x, y, z), 32)
    M.dreid('mp', [(r[-1] * .75, H - .002), (r[-1] * .85, H + .014), (.0005, H + .016)], bpy.data.materials['Eik l'], (x, y, z), 32)   # kork
    d = Vector((math.cos(vrid), math.sin(vrid), 0))
    P = lambda a, b: Vector((x, y, z + b * h)) + d * a
    M.rad('mp', [P(R * .80, .40), P(R * 1.25, .50), P(R * 1.45, .66), P(R * 1.62, .84), P(R * 2.05, .93)], .0052, vit)     # pipen
    M.rad('mp', [P(-r[-1] * .8, .76), P(-R * .95, .79), P(-R * 1.42, .68), P(-R * 1.45, .50), P(-R * .96, .34)], .0058, fa[0])   # greppet


def muraglia(x, y, z, gron=False, h=.215, br=.085):
    """Frantoio Muraglias handmålade keramikkrus Arcobaleno 500 ml, 21,5 x 8,5 cm (Josefins länk 2027-01-01, Orci Box): regnbåge eller grön.
    Mått, profil och ränder efter produktbilderna."""
    Z = (0, .02, .11, .45, .56, .62, .66, .70, .735, .77, .805, .84, .925, .935)
    K = (.90, .96, .97, 1., 1., .97, .90, .78, .62, .49, .37, .31, .30, .27)
    vit = M.enkel('mp_kannvit', '#f6f3ec', .2)
    band = ((604, 566, '#2b4aa0'), (563, 536, '#1f6fc0'), (533, 505, '#14587f'), (502, 475, '#2fa0dc'), (470, 440, '#2f5122'), (436, 408, '#6e8f22'),
            (404, 378, '#a82740'), (375, 349, '#c03050'), (343, 318, '#8f3f35'), (314, 290, '#a04a34'), (283, 260, '#ee6c28'), (255, 238, '#f59322'),
            (234, 219, '#f8b41f'), (215, 201, '#f5cf1e'), (197, 183, '#e8c81c'), (179, 166, '#b0942a'), (158, 146, '#16473f'), (138, 122, '#1d6a58'))

    def bit(a, b, mat):
        t = np.linspace(a, b, max(3, int((b - a) * 120)))
        M.dreid('mp', [(float(np.interp(q, Z, K)) * br / 2, q * h) for q in t], mat, (x, y, z), 64)
    nu = 0.
    for i, (a, b, c) in enumerate(band):
        a, b = (618 - a) / 548, (618 - b) / 548
        if gron:                                                 # mörkgrön nertill, nästan vit vid halsen
            f = min(1., i / 14)
            c = '#' + ''.join(f'{round(p + (q - p) * f):02x}' for p, q in ((0x1f, 0xd4), (0x78, 0xf0), (0x34, 0xe0)))
        bit(nu, a, vit)
        bit(a, b, M.enkel('mp_mur' + c[1:], c, .2))
        nu = b
    bit(nu, .935, vit)
    M.dreid('mp', [(.0005, .935 * h), (.155 * br, .935 * h), (.16 * br, .945 * h), (.16 * br, .995 * h), (.15 * br, h), (.0005, h)], M.enkel('mp_murkork', '#d9b48c', .7),
            (x, y, z), 40)


def ort(x, y, z, sort, kruka, fro=0):
    """Krydda i en liten keramikkruka (Ø 9,6, 9 cm hög): basilika, rosmarin, graslok eller timjan, 20-28 cm hög med krukan."""
    rs = np.random.default_rng(40 + fro)
    M.dreid('mp', [(.0005, 0), (.036, 0), (.048, .088), (.045, .090), (.043, .078), (.0005, .078)], kruka, (x, y, z), 48)
    M.dreid('mp', [(.0005, .0785), (.0435, .0785)], M.enkel('mp_jord', '#4a3b2e', .95), (x, y, z), 32)
    grn = M.enkel('mp_ort_' + sort, {'basilika': '#6f9a45', 'rosmarin': '#667a5c', 'graslok': '#6a9447', 'timjan': '#7d8c62'}[sort], .6)
    V, F, fot = [], [], Vector((x, y, z + .078))

    def blad(p, d, l, b):                                        # ett blad, lätt vikt längs mitten
        d = d.normalized()
        g = d.cross(Vector((0, 0, 1)))
        g = (g if g.length > .05 else Vector((1, 0, 0))).normalized()
        n, k = g.cross(d), len(V)
        V.extend((p, p + d * l * .35 + g * b - n * b * .3, p + d * l * .75 + g * b * .7 - n * b * .3, p + d * l,
                  p + d * l * .75 - g * b * .7 - n * b * .3, p + d * l * .35 - g * b - n * b * .3, p + d * l * .5))
        F.extend(((k, k + 1, k + 6), (k + 1, k + 2, k + 6), (k + 2, k + 3, k + 6), (k + 3, k + 4, k + 6), (k + 4, k + 5, k + 6), (k + 5, k, k + 6)))

    antal, hojd, ut = {'basilika': (13, .125, .045), 'rosmarin': (12, .175, .030), 'graslok': (70, .18, .035), 'timjan': (26, .10, .055)}[sort]
    for i in range(antal):
        a, q = i * 2.39996, math.sqrt((i + .5) / antal)
        r = Vector((math.cos(a), math.sin(a), 0))
        h = hojd * rs.uniform(.75, 1.05) * (1 - .25 * q)
        p0, p1 = fot + r * .034 * q, fot + r * (.034 * q + ut * q) + Vector((0, 0, h))
        if sort == 'graslok':
            M.stang('mp', p0, p1 + Vector((rs.uniform(-.01, .01), rs.uniform(-.01, .01), 0)), .0013, .0005, grn, 5)
            continue
        M.stang('mp', p0, p1, .0014, .0009, grn, 5)
        steg = {'basilika': 5, 'rosmarin': 22, 'timjan': 9}[sort]
        for j in range(steg):
            t = (j + 1) / steg if sort == 'basilika' else .12 + .88 * j / (steg - 1)
            for s in range(4 if sort == 'rosmarin' else 2):
                v = a + j * 1.57 + s * (math.pi / 2 if sort == 'rosmarin' else math.pi) + rs.uniform(-.3, .3)
                d = Vector((math.cos(v), math.sin(v), {'basilika': .25, 'rosmarin': .9, 'timjan': .5}[sort]))
                l, b = {'basilika': (.036 * (1.1 - .45 * t), .0125 * (1.1 - .4 * t)), 'rosmarin': (.019, .0011), 'timjan': (.008, .0025)}[sort]
                blad(p0.lerp(p1, t), d, l * rs.uniform(.85, 1.15), b)
    if V:
        M.obj('mp', [tuple(q) for q in V], F, grn, sort == 'basilika')


UTE = .050                                                       # så mycket djupare: 70 mm ut från väggen i stället för 20


def fonsterbankar():
    """Kökets tre fönsterbänkar lite djupare (Josefin 2027-01-01 22:26): framkanten flyttas ut. Köksblandaren (y 8,36) står 106 mm från väggen."""
    n = 0
    for o in list(bpy.data.objects):
        kod = o.get('sokvag', '').split('/')[-1]
        if o.type != 'MESH' or kod not in ('3NV-F4-BANK', '3NV-F5-BANK', '3SV-F1-BANK'):
            continue
        ax = 0 if kod.startswith('3NV') else 1
        o.data = o.data.copy()
        P = [o.matrix_world @ v.co for v in o.data.vertices]
        fram, inv = min(p[ax] for p in P), o.matrix_world.inverted()
        for v, p in zip(o.data.vertices, P):
            if p[ax] < fram + .003:
                p[ax] -= UTE
                v.co = inv @ p
        o.data.update()
        n += 1
        print('FÖNSTERBÄNK', kod, [round(min(p[k] for p in P), 3) for k in range(3)], [round(max(p[k] for p in P), 3) for k in range(3)])
    if n != 3:
        raise RuntimeError(f'FÖNSTERBÄNK: {n} av 3, {[o["sokvag"] for o in bpy.data.objects if o.get("sokvag", "").endswith("-BANK")]}')
    bpy.context.view_layer.update()


def fonstersaker():
    """Några få saker på de djupare fönsterbänkarna; bänken och ön är tomma (Josefin 2027-01-01 22:26)."""
    import josefin_rodhus as R
    mt, z = bpy.data.materials, 1.1312
    ask, eik = mt['Ask'], mt['Eik l']
    M.dreid('mp', [(.0005, 0), (.028, 0), (.029, .010), (.019, .060), (.022, .110), (.026, .128), (.016, .134), (.025, .150), (.022, .178), (.006, .188), (.006, .198), (.0005, .200)],
            eik, (13.65, 10.14, z), 48)
    M.dreid('mp', [(.0005, 0), (.040, 0), (.044, .012), (.044, .050), (.0005, .050)], mt['mp_ker1'], (13.65, 10.26, z), 48)
    M.dreid('mp', [(.0005, .0502), (.046, .0502), (.046, .060), (.0005, .062)], ask, (13.65, 10.26, z), 48)
    M.gruppe(lambda: R.bukett(0, 0, z, mt['mp_kerb']), 13.65, 9.07, math.radians(90))    # vita blommor i duvblå vas, mot rummet
    M.vase(13.65, 8.58, z, mt['mp_sandgods'], .11, .045, 2)
    ort(12.70, 12.37, z, 'basilika', mt['mp_ker2'], 5)


def enkelhylla(y0=11.38, y1=12.02, z=1.45, dj=.12):
    """En enkel askhylla, 12 cm djup, med en liten tavla och en liten växt, i stället för bokhyllan (Josefin 2027-01-02 06:09)."""
    sc, ask, k = bpy.context.scene, bpy.data.materials['Ask'], .75
    bpy.context.view_layer.update()
    xv = min(sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (13.3, y, z), (1, 0, 0))[1].x for y in (y0 + .02, (y0 + y1) / 2, y1 - .02))
    print('ENKELHYLLA vägg x', round(xv, 3))
    if not 13.64 < xv < 13.70:
        raise RuntimeError(f'ENKELHYLLA: väggen hittades inte, {xv}')
    f0 = set(bpy.data.objects)                                   # växten, i mindre skala
    hyllvaxt(y1, z, .162, xv)
    bpy.context.view_layer.update()
    S = Matrix.Translation((xv, y1, z)) @ Matrix.Scale(k, 4) @ Matrix.Translation((-xv, -y1, -z))
    for o in set(bpy.data.objects) - f0:
        o.matrix_world = S @ o.matrix_world
    M.boks('vh', xv - dj, xv, y0, y1, z - .024, z, ask, .002)
    f0 = set(bpy.data.objects)                                   # tavla 30 x 40, lutad mot väggen: hav, skär och himmel i dova färger
    yc, xb, zb, b, h, r = 11.61, xv - .050, z + .0005, .30, .40, .014
    M.boks('vh', xb - .010, xb, yc - b / 2 + .002, yc + b / 2 - .002, zb + .002, zb + h - .002, M.enkel('vh_papper', '#f1ece1', .9), 0)
    for q in ((yc - b / 2, yc - b / 2 + r, zb, zb + h), (yc + b / 2 - r, yc + b / 2, zb, zb + h), (yc - b / 2 + r, yc + b / 2 - r, zb, zb + r), (yc - b / 2 + r, yc + b / 2 - r, zb + h - r, zb + h)):
        M.boks('vh', xb - .020, xb, *q, ask, .001)
    bb, hh, zz = .19, .27, zb + .065                             # själva motivet, med passepartout runt
    for i, (c, fn) in enumerate((('#dcd8cd', lambda u: 1.), ('#b9bcc2', lambda u: .56), ('#858b99', lambda u: .44 + .012 * math.sin(7 * u)),
                                 ('#a89a86', lambda u: .20 + .17 * math.exp(-((u - .28) / .22) ** 2)), ('#cdb996', lambda u: .10 + .07 * u))):
        x = xb - .0104 - .0004 * i
        P = [(x, yc + bb / 2, zz), (x, yc - bb / 2, zz)] + [(x, yc - bb / 2 + bb * j / 40, zz + hh * fn(1 - j / 40)) for j in range(41)]
        M.obj('vh', P, [tuple(range(len(P)))], M.enkel(f'vh_motiv{i}', c, .9), False)
    bpy.context.view_layer.update()
    R_ = Matrix.Translation((xb, 0, zb)) @ Matrix.Rotation(math.asin(.118), 4, 'Y') @ Matrix.Translation((-xb, 0, -zb))
    for o in set(bpy.data.objects) - f0:
        o.matrix_world = R_ @ o.matrix_world


def hyllvaxt(y1, z, dj, xv):
    """Hängande klätterväxt i kruka på en hylla vid väggen x = xv, hyllans ände y1 och överkant z."""
    px, py = xv - .082, y1 - .085                                # krukan Ø 12
    M.dreid('vh', [(.0005, 0), (.046, 0), (.060, .105), (.056, .105), (.053, .090), (.0005, .090)], M.enkel('mp_krukgods', '#b9a88f', .8), (px, py, z + .0005), 48)
    M.dreid('vh', [(.0005, .091), (.053, .091)], M.enkel('mp_jord', '#4a3b2e', .95), (px, py, z), 32)
    grn = [M.enkel(f'mp_ranka{i}', c, .45) for i, c in enumerate(('#55753f', '#6b8a4c', '#48683a'))]
    stj, rs = M.enkel('mp_rankstjalk', '#7c8a55', .6), np.random.default_rng(12)
    V, F = [[], [], []], [[], [], []]
    HJ = ((0, 0), (-.10, .26), (.06, .44), (.30, .46), (.62, .30), (1, 0), (.62, -.30), (.30, -.46), (.06, -.44), (-.10, -.26))

    def blad(p, d, n, l):                                        # hjärtformat blad, lätt kupat
        d = d.normalized()
        n = (n - d * n.dot(d)).normalized()
        g, i = d.cross(n), int(rs.integers(3))
        k = len(V[i])
        V[i].append(p + d * l * .35 - n * l * .05)
        V[i].extend(p + d * l * a + g * l * b + n * l * (.16 * abs(b) - .14 * a * a) for a, b in HJ)
        F[i].extend((k, k + 1 + j, k + 1 + (j + 1) % 10) for j in range(10))

    def ranka(P, steg, ut):
        P = [Vector(p) for p in P]
        M.rad('vh', P, .0016, stj)
        L = [0.]
        for a, b in zip(P, P[1:]):
            L.append(L[-1] + (b - a).length)
        s, j = .05, 0
        while s < L[-1]:
            i = next(q for q in range(len(P) - 1) if L[q + 1] >= s)
            p, t = P[i].lerp(P[i + 1], (s - L[i]) / (L[i + 1] - L[i])), (P[i + 1] - P[i]).normalized()
            sida = t.cross(ut).normalized() * (1 if j % 2 else -1)
            d = sida + ut * rs.uniform(.15, .5) + Vector((0, 0, rs.uniform(-.9, -.4)))
            blad(p + sida * .012 + ut * .006, d, ut + Vector((0, 0, .5)) + sida * .2, rs.uniform(.040, .062) * (1 - .35 * s / L[-1]))
            s, j = s + steg * rs.uniform(.8, 1.2), j + 1
    fx, topp, UT = xv - dj - .018, z + .115, Vector((-1, 0, 0))
    for dy, ned in ((-.050, .30), (-.012, .46), (.030, .36), (.062, .22)):      # hänger ned framför hyllan
        y = py + dy
        ranka([(px - .01, py + dy * .5, z + .095), (px - .050, y, topp + .012), (fx, y + .004, z + .015)]
              + [(fx - .004 * (k % 2), y + .012 * math.sin(k * 1.7 + dy * 60), z + .015 - ned * k / 5) for k in range(1, 6)], .034, UT)
    ranka([(px, py + .01, z + .095), (px + .01, y1 - .01, topp), (px, y1 + .020, z - .01)] + [(px - .01, y1 + .022 + .008 * (k % 2), z - .01 - .07 * k) for k in range(1, 5)], .036, Vector((-.7, .7, 0)))
    u = .62
    ranka([(px, py, z + .095), (px + .03, py - .02, z + .095 + .095 * u), (xv - .012, py - .05, z + .28 * u), (xv - .010, py - .15, z + .34 * u), (xv - .010, py - .27, z + .36 * u),
           (xv - .010, py - .39, z + .41 * u)], .040, UT)            # en klättrar uppåt väggen
    for a in range(9):                                           # tätt med blad över krukan
        v = a * 2.4
        r = Vector((math.cos(v), math.sin(v), 0))
        p = Vector((px, py, z + .10)) + r * .030
        blad(p, r + Vector((0, 0, .55)), Vector((0, 0, 1)) - r * .4, .055)
    for i in range(3):
        M.obj('vh', [tuple(p) for p in V[i]], F[i], grn[i], True)


def koselig():
    """Sparat, används inte efter 22:26. Köket ombonat (Josefin 2027-01-01 22:03): gråblå gryta på hällen, pepparkvarn och saltkar, bricka med tekanna, muggar och ljus på ön, kvist i vas."""
    mt = bpy.data.materials
    ask, eik, vit, voks = mt['Ask'], mt['Eik l'], mt['mp_hvit'], mt['mp_voks']
    emalj, mes = M.enkel('mp_emalj', '#858b99', .25), mt['mp_mes'] if 'mp_mes' in mt else mt['Mässing']
    L = (13.44, 9.74, .906)                                      # gryta Ø 24
    M.dreid('mp', [(.0005, 0), (.108, 0), (.118, .012), (.120, .105), (.123, .108), (.123, .114), (.112, .124), (.060, .136), (.0005, .139)], emalj, L, 64)
    M.dreid('mp', [(.0005, .137), (.010, .139), (.010, .150), (.020, .156), (.020, .164), (.0005, .167)], mes, L, 32)
    for s in (-1, 1):
        y = L[1] + s * .118
        M.rad('mp', [Vector((L[0] - .040, y, .992)), Vector((L[0] - .034, y + s * .028, .996)), Vector((L[0] + .034, y + s * .028, .996)), Vector((L[0] + .040, y, .992))], .0065, emalj)
    M.dreid('mp', [(.0005, 0), (.028, 0), (.029, .010), (.019, .060), (.022, .110), (.026, .128), (.016, .134), (.025, .150), (.022, .178), (.006, .188), (.006, .198), (.0005, .200)],
            eik, (13.55, 9.20, .901), 48)
    M.dreid('mp', [(.0005, 0), (.040, 0), (.044, .012), (.044, .050), (.0005, .050)], mt['mp_ker1'], (13.53, 9.09, .901), 48)
    M.dreid('mp', [(.0005, .0502), (.046, .0502), (.046, .060), (.0005, .062)], ask, (13.53, 9.09, .901), 48)
    import josefin_rodhus as R                                   # Josefin 22:17: bara EN sak på ön, en blomma på ett fat
    M.dreid('mp', [(.0005, 0), (.085, 0), (.150, .012), (.156, .018), (.150, .020), (.085, .010), (.0005, .010)], ask, (11.36, 9.20, .9005), 72)
    for v in (0, 25, 155):
        M.gruppe(lambda: R.bukett(0, 0, .9107 + v * 1e-6, M.enkel('RH stengods', '#b9a88f', .7)), 11.36, 9.20, math.radians(v))
    sc, f0 = bpy.context.scene, set(bpy.data.objects)             # och en större krukväxt i bänkens hörn
    bpy.context.view_layer.update()
    s, X = .64, 13.36
    yv = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (13.50, 11.9, 1.30), (0, 1, 0))[1].y
    Y = min(yv, 12.60) - .31
    print('KRUKVÄXT vägg y', round(yv, 3))
    M.monstera(0, 0, M.enkel('mp_krukgods', '#b9a88f', .8), M.enkel('mp_jord', '#4a3b2e', .95), 1.02, 5, (13.665 - X) / s, -(min(yv, 12.60) - Y) / s)
    T_ = Matrix.Translation((X, Y, .901 - .013 * s)) @ Matrix.Rotation(-math.pi / 2, 4, 'Z') @ Matrix.Scale(s, 4)
    for o in set(bpy.data.objects) - f0:
        o.matrix_world = T_ @ o.matrix_basis
    return
    bx, by, z = 11.42, 9.84, .9005                               # sparat, används inte: rund askbricka på ön med tekanna
    M.dreid('mp', [(.0005, 0), (.190, 0), (.198, .006), (.198, .024), (.190, .024), (.188, .010), (.0005, .010)], ask, (bx, by, z), 72)
    z += .0102
    T = (bx + .060, by - .040, z)
    M.dreid('mp', [(.0005, 0), (.048, 0), (.070, .025), (.074, .055), (.060, .088), (.034, .100), (.034, .104), (.0005, .110)], emalj, T, 64)
    M.dreid('mp', [(.0005, .109), (.008, .110), (.011, .120), (.0005, .126)], eik, T, 24)
    M.rad('mp', [Vector((T[0], T[1] - .066, z + .045)), Vector((T[0], T[1] - .092, z + .062)), Vector((T[0], T[1] - .112, z + .094))], .0085, emalj)
    M.rad('mp', [Vector((T[0], T[1] + q * .058, z + h)) for q, h in ((-1, .086), (-.95, .130), (-.5, .158), (.5, .158), (.95, .130), (1, .086))], .0042, eik)
    for dx, dy in ((-.105, -.045), (-.075, .060)):
        M.dreid('mp', [(.0005, 0), (.028, 0), (.036, .012), (.038, .070), (.035, .070), (.033, .014), (.0005, .012)], mt['mp_ker1'], (bx + dx, by + dy, z), 48)
    for x, y, zz in ((bx + .045, by + .110, z), (11.62, 9.13, .9005)):      # två värmeljus i glas
        M.dreid('mp', [(.0005, .002), (.032, .002), (.036, .010), (.037, .060), (.0355, .060), (.0345, .010), (.0005, .008)], M.klarglass(), (x, y, zz), 32)
        M.dreid('mp', [(.0005, .008), (.030, .008), (.030, .026), (.0005, .026)], voks, (x, y, zz), 32)
        laga(x, y, zz + .028, .022, .05)
    M.vase(11.06, 8.40, .9005, mt['mp_kerb'], .24, .080, 0)        # kvist i vas på öns bortre ände
    M.kvist(11.06, 8.40, 1.10, mt['mp_kvist'], mt['mp_blad'], .38, 5, 7)


def mysigt():
    """Det som gör rummen ombonade: oljelampor i köksfönstren, levande ljus, små lampor, pläd, korg och textil (Josefin 2026-12-31)."""
    mt, sc = bpy.data.materials, bpy.context.scene
    mes = mt['Mässing'] if 'Mässing' in mt else mt['mp_mes']
    # blått i stället för grönt (Josefin 2027-01-01); samma djupa gråblå som i gästrummet och sovrummet
    ull, sand = M.tyg('mp_plad', '#a0a4ac', '#8e929b', 260, .8), M.tyg('mp_plad2', '#cdb899', '#b8a180', 240, .9)
    lin_ = M.tyg('mp_handduk', '#dfd3bb', '#cfc2a6', 700, .5)
    voks = mt['mp_voks']
    fonsterbankar()
    # fönstret mot havet (3SV-F1, mitt x 12,645): båda oljelamporna och Rosdala på fönsterbänken (Josefin 2027-01-01)
    karm = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (12.60, 11.9, 1.150), (0, 1, 0))[1].y
    print('SJÖFÖNSTRET karm y', round(karm, 3))
    for x in (12.36, 12.50):
        koholmen(x, min(12.392, karm - .040), 1.131, mes)
    rosdala(12.89, min(12.385, karm - .058), 1.131)
    xm = 6.905 + DX
    for dx, h in ((.42, .19), (.53, .13)):                       # de två ljusen på bordet, tända
        laga(xm + dx, 8.99, .742 + h * .64 + .192)
    for dx in (-.62, .24):                                       # två små ljusglas
        L = (xm + dx, 9.02 if dx < 0 else 8.93, .7425)
        M.dreid('mp', [(.0005, .002), (.032, .002), (.036, .010), (.037, .060), (.0355, .060), (.0345, .010), (.0005, .008)], M.klarglass(), L, 32)
        M.dreid('mp', [(.0005, .008), (.030, .008), (.030, .026), (.0005, .026)], voks, L, 32)
        laga(L[0], L[1], L[2] + .028, .022, .05)
    bordlampa(BX + .02, BY - .115, .430, .30)                    # liten lampa med linneskärm på sidobordet
    # lampan i hörnet av köksbänken är utbytt mot vita blommor; örter i de två fönstren vid spisen (Josefin 2027-01-01)
    # buketten i hörnet är utbytt mot en större krukväxt, se koselig() (Josefin 2027-01-01 22:17)
    for k, (y, sort) in enumerate(((10.60, 'basilika'), (10.75, 'rosmarin'), (8.93, 'graslok'), (8.78, 'timjan'))):
        karm = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (13.35, y, 1.150), (1, 0, 0))[1].x
        x = min(13.66, karm - .054)
        zb = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, y, 1.40), (0, 0, -1))[1].z
        print('ÖRTER', sort, 'karm x', round(karm, 3), 'bänk z', round(zb, 3))
        if not 13.55 < x < 13.9 or not 1.0 < zb < 1.25:
            raise RuntimeError(f'ÖRTER: fönsterbänken hittades inte, {sort} {x} {zb}')
        ort(x, y, zb, sort, mt[f'mp_ker{(1, 2, 1, 2)[k]}'], k)
    # bara det regnbågsrandiga oljekruset, i fönstret vid spisen (Josefin 2027-01-01 22:03)
    karm = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (13.35, 10.44, 1.150), (1, 0, 0))[1].x
    x = min(13.66, karm - .050)
    muraglia(x, 10.44, sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, 10.44, 1.40), (0, 0, -1))[1].z)
    enkelhylla()
    kapan()
    skafferidorren()

    def plad():                                                  # ullpläd över ryggen på den ena Eva-stolen
        c = [(-.195, .66), (-.245, .82), (-.283, .96), (-.330, 1.095), (-.352, 1.128), (-.378, 1.130), (-.402, 1.095), (-.408, .95), (-.402, .78), (-.398, .60)]
        t = np.linspace(0, len(c) - 1, 60)
        p = np.stack([np.interp(t, range(len(c)), [q[k] for q in c]) for k in (0, 1)], 1)
        X = np.linspace(-.17, .17, 41)
        V, F = [], []
        for i, (yy, zz) in enumerate(p):
            ut = abs(i / 59 - .45) * 2                           # vecken ökar nedåt
            for x in X:
                v = .007 * ut * math.sin(x * 47 + .6 * math.sin(i * .12))
                V.append((x * (1 + .05 * ut) + .03, yy + (abs(v) + .004 if i < 27 else -abs(v) - .004), zz))
        k = len(X)
        F = [(a * k + b, a * k + b + 1, a * k + k + b + 1, a * k + k + b) for a in range(59) for b in range(k - 1)]
        o = M.obj('ev', V, F, ull, True)
        m = o.modifiers.new('t', 'SOLIDIFY')
        m.thickness, m.offset = .006, 0
        for rad, s_ in ((0, 1), (59, -1)):
            for b in range(0, k):
                x, yy, zz = V[rad * k + b]
                M.stang('ev', (x, yy, zz), (x + .002, yy + .004 * s_, zz - .055), .0022, .0016, ull, 5)
    x, y, v = EVA[1]
    M.gruppe(plad, x, y, math.radians(v - 90))
    # flätad korg med plädar under bokhyllan
    kx, ky, korg = 8.32, 6.29, M.tyg('mp_korg', '#c9a876', '#a98656', 420, 1.2)
    n = 13
    prof = [(.0005, .004), (.150, .004)] + [(.158 + .030 * i / n + .004 * (i % 2), .004 + .27 * i / n) for i in range(n + 1)]
    M.dreid('mp', prof + [(q[0] - .014, q[1]) for q in prof[:1:-1]] + [(.0005, .018)], korg, (kx, ky, 0), 64)
    for i, (dx, dy, m_, rz) in enumerate(((-.055, .02, sand, .3), (.060, .0, ull, .2), (.0, -.055, sand, 1.4))):
        M.pute('mp', (kx + dx, ky + dy, .255 + .012 * i), (.125, .060, .042), m_, e=.6, rot=(0, .12 * (i - 1), rz))
    # barstolarna: filtdynor; köksön: skärbräda med bröd
    for y in (8.80, 9.50):
        M.dreid('mp', [(.0005, 0), (.150, 0), (.158, .006), (.158, .016), (.150, .022), (.0005, .022)], M.tyg('mp_ralin', '#d3c7ae', '#bdae90', 800, .5), (10.74, y, .646), 48)   # ofärgat lin
    # skärbrädan med bröd borta (Josefin 2027-01-01 22:17)


def inred(armaturer=()):
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        sv = o.get('sokvag', '')
        if any(k in sv for k in BORT) or sv.endswith('2B-ANDE'):
            for c in o.users_collection:
                c.objects.unlink(o)
        elif any(k in sv for k in FLYTT) and '-R1' not in sv:
            o.matrix_world = Matrix.Translation((DX, 0, 0)) @ o.matrix_world
    for a in armaturer:                                          # ljuset i de flyttade PH 5
        for v in vars(a).values():
            for o in (v if isinstance(v, (list, tuple)) else (v,)):
                if isinstance(o, bpy.types.Object) and o.type == 'LIGHT' and a.tand == 'AL-T3':
                    o.matrix_world = Matrix.Translation((DX, 0, 0)) @ o.matrix_world
    bpy.context.view_layer.update()
    korta_vaggen()
    lappar()
    kaminen()
    losore()
    mysigt()
    forslag()
    bokhylla()
    kokshylla()
    stenen()
    bpy.context.view_layer.update()
    panelen()


# murens tegel (två toner och fogen); MPT1, MPA1, MPB1 … 5 provar färgerna, alla andra vyer har TEGEL[0]
TEGEL = {0: ('#fbfaf7', '#f3f1ec', '#edeae4'), 1: ('#e0c48e', '#cfac72', '#dcd4c5'), 2: ('#cd7f4f', '#b5623a', '#d2c9bb'),
         3: ('#a9543d', '#8a3d2e', '#cbc2b5'), 4: ('#dccbb2', '#c8b498', '#e0d8cb'), 5: ('#86614b', '#5c4335', '#bdb3a6'),
         6: ('#c79f7c', '#a97f5e', '#efeae0'),                      # 6 = kalkat tegel
         7: ('#f3eee3', '#f3eee3', '#f3eee3')}                    # 7 = tjock kalkputs, teglet syns inte

# Wienerbergers Retro, 285 x 85 x 60 med 12 mm fog, färgerna mätta i produktbilderna och justerade så att de ser likadana ut i rummets ljus: Kuura (länken "retro-gulaktig"), Olki, Pellava
RETRO = {'K': ('#e9e2d0', '#ddd5c1', '#f3f0e8'), 'O': ('#ebd4b2', '#dcc29c', '#f0e9dc'), 'P': ('#e8ddcf', '#dacdbd', '#f1ece4')}


def forslag():
    """Över stolarna: a vävnad, e stor tavla (de tidigare förslagen b–d finns i förra versionen av filen). Visas en i taget, se kamera()."""
    ask, xc, yv = bpy.data.materials['Ask'], 5.87, 6.0215

    def lagg(namn, fn, x=xc):
        f0 = set(bpy.data.objects)
        M.gruppe(fn, x, yv, math.pi)
        for o in set(bpy.data.objects) - f0:
            o['vegg'] = namn

    def flate(pts, m, k):
        M.obj('vg', [(u, -.012 - k * .0012, v) for u, v in pts], [tuple(range(len(pts)))], m, False)

    def vev(b=1.50, h=1.18, z=.90):                              # a: stor vävnad i ull på en askstång
        t = lambda n, c, c2: M.tyg('vev_' + n, c, c2, 260, .9, .1)
        M.boks('vg', -b / 2, b / 2, -.012, -.004, z, z + h, t('bas', '#e6dcc8', '#d8ccb4'), 0)
        X, Z = (lambda u: (u - .5) * b), (lambda v: z + v * h)
        berg = lambda fn: [(X(0), Z(0)), (X(1), Z(0))] + [(X(1 - i / 50), Z(fn(1 - i / 50))) for i in range(51)]
        flate([(X(.66 + .13 * math.cos(a * .10472)), Z(.78) + .13 * b * math.sin(a * .10472)) for a in range(60)], t('sol', '#d3b48c', '#c4a378'), 1)
        flate(berg(lambda u: .56 + .07 * math.sin(3.1 * u + .5)), t('sand', '#cdb996', '#bfaa85'), 2)
        flate(berg(lambda u: .33 + .13 * math.exp(-((u - .25) / .28) ** 2)), t('ljusbla', '#8496a3', '#748694'), 3)
        flate(berg(lambda u: .12 + .15 * math.exp(-((u - .80) / .30) ** 2)), t('morkbla', '#5f707e', '#516270'), 4)
        M.stang('vg', (-b / 2 - .07, -.02, z + h + .012), (b / 2 + .07, -.02, z + h + .012), .014, .014, ask)
        for i in range(90):
            x = -b / 2 + (i + .5) * b / 90
            M.stang('vg', (x, -.008, z), (x + .004 * math.sin(i * 2.3), -.010, z - .11 - .008 * math.sin(i * 1.7)), .0035, .003, t('bas', '#e6dcc8', '#d8ccb4'), 6)

    lagg('a', vev)
    f0 = set(bpy.data.objects)
    M.gruppe(lambda: M.stortavle(1.40, 1.05, bpy.data.materials['Eik st']), xc, yv, math.pi)
    for o in set(bpy.data.objects) - f0:
        o['vegg'] = 'e'
        o.matrix_world = Matrix.Translation((0, 0, 1.32)) @ o.matrix_world


def stenen():
    """Alla bänkskivor, stänkskyddet, avsatsen och plattan vid kaminen i samma sten som badets och hallens plattor:
    Bricmate Limestone Select White Honed, som säljs som bänkskiva 12 mm (art. 100136). Hallens golv: samma platta."""
    import josefin_rodhus as R
    material.TYPER['bankbild'] = bankbild
    material.skapa('Bänkskiva', {'typ': 'bankbild', 'grovhet': .5})
    R.flis()


def bankbild(g, p):
    """Bricmates egen bild av hela bänkskivan 100136 (1590 x 3200 mm) i verklig skala och färg (Josefin 2027-01-01: är färgen rätt?);
    skivans långsida längs y. Tidigare en påhittad kalksten med nästan samma medelfärg men utan mönstret."""
    from pathlib import Path
    m = g.matte
    geo = g.nod('ShaderNodeNewGeometry')
    x, y, z = g.sep(geo.outputs['Position'])
    n = g.sep(geo.outputs['True Normal'])
    val = lambda q, a, b: m('ADD', m('MULTIPLY', q, a), m('MULTIPLY', m('SUBTRACT', 1., q), b))
    plan = m('GREATER_THAN', m('ABSOLUTE', n[2]), .7)
    ly = m('GREATER_THAN', m('ABSOLUTE', n[0]), m('ABSOLUTE', n[1]))
    u, v = val(plan, y, val(ly, y, x)), val(plan, x, z)
    im = bpy.data.images.load(str(Path(__file__).resolve().parents[3] / 'modeller/trebodar/texturer/josefin_benkeplate.jpg'), check_existing=True)
    t = g.nod('ShaderNodeTexImage', {'image': im, 'extension': 'MIRROR'}, Vector=g.vektor(m('DIVIDE', u, 3.2), m('DIVIDE', v, 1.59), 0.))
    g.yta(t.outputs['Color'], float(p.get('grovhet', .5)), 0., 0., styrka=0., avstand=1.)


def bokhylla():
    """Inbyggd bokhylla av ask i väggen 2C: gipsen och OSB:n skärs ut, inget sticker ut i rummet."""
    ask, n = bpy.data.materials['Ask'], 0
    X0, X1 = 7.27, 8.65                                          # öppningen; gipsbitar fyller den vid sidan av hyllorna
    bort = []
    sk = M.boks('skar', X0, X1, NBY + .001, 6.10, NBZ0, NBZ1, ask, 0)
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and o.get('sokvag', '').endswith(('2C-GI01', '2C-OS01')):
            o.data = o.data.copy()
            mo = o.modifiers.new('hylla', 'BOOLEAN')
            mo.operation, mo.object, mo.solver = 'DIFFERENCE', sk, 'EXACT'
            with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
                bpy.ops.object.modifier_apply(modifier='hylla')
            n += 1
        elif o.type == 'MESH' and o.get('sokvag', '').endswith(('2C-R09', '2C-R10')):
            bort.append(o)                                       # stommen löses i den tekniska kontrollen
        elif o.type == 'MESH' and 'Elrör' in [q.material.name for q in o.material_slots if q.material]:
            v = np.array([o.matrix_world @ q.co for q in o.data.vertices])
            if ((v[:, 0] > X0) & (v[:, 0] < X1) & (abs(v[:, 1] - 5.96) < .06) & (v[:, 2] > NBZ0) & (v[:, 2] < NBZ1)).any():
                print('BOKHYLLA elrör i vägen', o['sokvag'])
                bort.append(o)
    for o in bort + [sk]:
        bpy.data.objects.remove(o)
    if n != 2:
        raise RuntimeError(f'BOKHYLLA: {n} skivor')
    yf, t, H = 6.0205, .020, (NBZ1 - NBZ0 - .020) / 6
    far = ['#5e707e', '#e6dfd0', '#ab8570', '#cbb99c', '#efe8da', '#8496a3', '#c9b48f', '#4d5d6a']
    ker = [bpy.data.materials[q] for q in ('mp_kerb', 'mp_ker1', 'mp_ker2')]
    z = lambda i: NBZ0 + i * H + (.0185 if i else t + .0005)
    # rad, läge i facket (0,51 m brett), böckernas längd och frö; rad, läge, höjd, radie, färg och form
    BOK = (((0, .02, .30, 3), (2, .01, .34, 9), (4, .01, .20, 18), (5, .16, .30, 21)),
           ((0, .03, .24, 4), (1, .15, .30, 7), (3, .02, .36, 14), (4, .23, .24, 19)))
    KER = (((1, .14, .20, .044, 0, 0), (1, .32, .10, .046, 1, 1), (3, .12, .09, .046, 1, 1), (3, .36, .18, .044, 2, 0), (4, .40, .14, .046, 0, 2)),
           ((0, .41, .17, .046, 1, 0), (2, .13, .13, .046, 2, 1), (2, .35, .19, .044, 1, 0), (5, .15, .18, .044, 0, 0), (5, .39, .10, .046, 1, 1)))

    def in_(x, i, l, fr):                                        # pocketböcker, högst 105 mm djupa
        f0 = set(bpy.data.objects)
        M.boker(x, NBY + .010, z(i), l, 'x', far, fr, .110)
        for o in set(bpy.data.objects) - f0:
            v = [q.co.z for q in o.data.vertices]
            o.scale.z *= .86
            o.location.z = z(i) - .86 * min(v) + .0005

    def lampan(x, zz):                                           # liten bordslampa 19 cm, Ø 9, med linneskärm; uttaget 80 x 80 i ryggen
        vit, yr = M.enkel('mp_uttag', '#f6f5f1', .35), NBY + .009
        sk = bpy.data.materials.new('mp_skarm')
        sk.use_nodes = True
        b = sk.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = M.lin('#efe3cc'), .9
        b.inputs['Emission Color'].default_value, b.inputs['Emission Strength'].default_value = (1, .74, .46, 1), 1.1
        y = NBY + .063
        M.dreid('bh', [(.0005, 0), (.034, 0), (.034, .012), (.030, .016), (.0005, .016)], ask, (x, y, zz))
        M.stang('bh', (x, y, zz + .015), (x, y, zz + .125), .006, .006, ask)
        M.dreid('bh', [(.045, .095), (.032, .190), (.031, .190), (.044, .095)], sk, (x, y, zz)).visible_shadow = False
        l = bpy.data.lights.new('bh', 'POINT')
        l.energy, l.color, l.shadow_soft_size = .22, (1, .70, .42), .02
        lo = bpy.data.objects.new('bh', l)
        lo.location = (x, y, zz + .145)
        bpy.context.scene.collection.objects.link(lo)
        u, zu = x - .125, zz + .085
        M.boks('bh', u - .04, u + .04, yr, yr + .009, zu - .04, zu + .04, vit, .002)
        M.stang('bh', (u, yr + .009, zu), (u, yr + .034, zu), .019, .017, vit)
        M.rad('bh', [Vector(q) for q in ((u, yr + .032, zu - .012), (u + .004, yr + .038, zu - .05), (u + .02, yr + .036, zz + .004),
                                         (x - .06, y - .01, zz + .003), (x - .033, y, zz + .005))], .0022, vit)

    def lada(x0, x1, fack, forsta=0, lampa=False):
        b = lambda *q: M.boks('bh', *q, ask, .0015)
        b(x0, x1, NBY + .001, NBY + .009, NBZ0, NBZ1)
        b(x0, x0 + t, NBY, yf, NBZ0, NBZ1)
        b(x1 - t, x1, NBY, yf, NBZ0, NBZ1)
        b(x0 + t, x1 - t, NBY, yf, NBZ0, NBZ0 + t)
        b(x0 + t, x1 - t, NBY, yf, NBZ1 - t, NBZ1)
        w = (x1 - x0 - t * (fack + 1)) / fack
        for j in range(fack):
            a = x0 + t + j * (w + t)
            if j:
                b(a - t, a, NBY, yf, NBZ0 + t, NBZ1 - t)
            for i in range(1, 6):
                b(a, a + w, NBY + .009, yf - .004, NBZ0 + i * H, NBZ0 + i * H + .018)
            for i, x, l, fr in BOK[(j + forsta) % 2]:
                x *= w / .51
                in_(a + x, i, min(l * w / .51, w - x - .042), fr)
            for i, x, h, rr, k_, ty in KER[(j + forsta) % 2]:
                if lampa and i == 3:
                    continue
                M.vase(a + x * w / .51, NBY + .064, z(i), ker[k_], h, rr, ty)
            if lampa:
                lampan(a + .225, z(3))

    # 2: en bred med två fack; 1: en smal; d: två smala med vit vägg mellan
    for namn, delar in (('2', ((NBX0, NBX1, 2, 0),)), ('1', ((7.58, 8.14, 1, 0),)), ('d', ((7.27, 7.73, 1, 0), (7.99, 8.45, 1, 1)))):
        f0, x = set(bpy.data.objects), X0
        for x0, x1, fack, forsta in delar:
            lada(x0, x1, fack, forsta, namn == 'd' and not forsta)
        for x0, x1 in [(q[0], q[1]) for q in delar] + [(X1, X1)]:
            if x0 - x > .001:
                M.boks('bh', x, x0, NBY, 6.02, NBZ0, NBZ1, bpy.data.materials['Gips'], 0)
            x = x1
        for o in set(bpy.data.objects) - f0:
            o['hylla'] = namn


def kokshylla():
    """Inbyggd hylla av ask i kökets hörn, i väggen mot skafferiet (L15), överkanten i höjd med skåpen (Josefin 2026-12-31)."""
    x0, x1, yb, yf, z0, z1, t = 13.045, 13.565, 7.180, 7.3805, 1.02, 2.08, .020
    ask, n, bort = bpy.data.materials['Ask'], 0, []
    sk = M.boks('skar', x0, x1, yb - .001, 7.44, z0, z1, ask, 0)
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        sv = o.get('sokvag', '')
        if o.type != 'MESH' or not sv:
            continue
        if sv.endswith(('L15-GI01', 'L15-OS01', 'L15-GI02')) or 'SKAFFERI-HYLLA' in sv:
            c = np.array([o.matrix_world @ Vector(b) for b in o.bound_box])
            if (c.max(0) < (x0, yb, z0)).any() or (c.min(0) > (x1, 7.44, z1)).any():
                continue
            o.data = o.data.copy()
            mo = o.modifiers.new('hylla', 'BOOLEAN')
            mo.operation, mo.object, mo.solver = 'DIFFERENCE', sk, 'EXACT'
            with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
                bpy.ops.object.modifier_apply(modifier='hylla')
            n += 1
        elif 'Elrör' in [q.material.name for q in o.material_slots if q.material]:
            v = np.array([o.matrix_world @ q.co for q in o.data.vertices])
            e = np.array([q.vertices[:] for q in o.data.edges])
            v = (v[e[:, 0], None] + (v[e[:, 1]] - v[e[:, 0]])[:, None] * np.linspace(0, 1, 40)[None, :, None]).reshape(-1, 3)
            if ((v > (x0, yb, z0)) & (v < (x1, yf, z1))).all(1).any():
                bort.append(o)                                   # löses i den tekniska kontrollen
    for o in bort + [sk]:
        bpy.data.objects.remove(o)
    print('KOKSHYLLA', n, 'delar,', len(bort), 'rör')
    if n < 3:
        raise RuntimeError('KOKSHYLLA')
    b = lambda *q: M.boks('kh', *q, ask, .0015)
    b(x0, x1, yb, yb + .008, z0, z1)
    b(x0, x0 + t, yb, yf, z0, z1)
    b(x1 - t, x1, yb, yf, z0, z1)
    b(x0 + t, x1 - t, yb, yf, z0, z0 + t)
    b(x0 + t, x1 - t, yb, yf, z1 - t, z1)
    H = (z1 - z0 - t) / 4
    for i in range(1, 4):
        b(x0 + t, x1 - t, yb + .008, yf - .004, z0 + i * H, z0 + i * H + .018)
    z = lambda i: z0 + i * H + (.0185 if i else t + .0005)
    a, y = x0 + t, 7.285
    ker = [bpy.data.materials[f'mp_ker{i}'] for i in range(3)]
    vit = bpy.data.materials['mp_hvit']

    def fat(x, i, rr, antal, m, steg=.009):
        for k in range(antal):
            M.dreid('kh', [(.0005, 0), (rr * .6, 0), (rr, .012), (rr, .015), (rr * .62, .004), (.0005, .004)], m, (x, y, z(i) + k * steg), 48)

    def skal(x, i, rr, h, antal, m):
        for k in range(antal):
            M.dreid('kh', [(.0005, 0), (rr * .45, 0), (rr * .85, h * .5), (rr, h), (rr * .95, h), (rr * .8, h * .5), (rr * .4, .006), (.0005, .006)], m, (x, y, z(i) + k * h * .33), 48)
    fat(a + .115, 0, .098, 7, vit)                               # tallrikar och skålar längst ned
    skal(a + .345, 0, .075, .065, 3, ker[1])
    f0 = set(bpy.data.objects)                                   # kokböcker
    M.boker(a + .015, yb + .012, z(1), .25, 'x', ['#858b99', '#e6dfd0', '#ab8570', '#efe8da', '#9a9fab', '#c9b48f'], 12, .175)
    for o in set(bpy.data.objects) - f0:
        v = [q.co.z for q in o.data.vertices]
        o.scale.z *= .88
        o.location.z = z(1) - .88 * min(v) + .0005
    M.vase(a + .39, y, z(1), ker[0], .17, .055, 0)
    for k in range(4):                                           # muggar
        M.dreid('kh', [(.0005, 0), (.034, 0), (.039, .010), (.040, .085), (.037, .085), (.036, .012), (.0005, .010)], (vit, ker[1])[k % 2],
                (a + .055 + (k % 2) * .092, y - .040 + (k // 2) * .088, z(2)), 40)
    skal(a + .345, 2, .095, .080, 1, ker[2])
    M.vase(a + .10, y, z(3), ker[1], .19, .060, 0)
    skal(a + .32, 3, .085, .060, 2, bpy.data.materials['Eik l'])


def kamera(namn):
    vegg = namn[4:5] if namn[4:5] in ('a', 'e') else 'a'            # MGC7a vävnad, MGC7e tavla
    for o in bpy.data.objects:
        if o.get('vegg'):
            o.hide_render = o['vegg'] != vegg
        elif o.get('hylla'):                                       # MGC7a1 en smal hylla, MGC7ad två smala, annars den breda
            o.hide_render = o['hylla'] != (namn[5:6] if namn[5:6] in ('1', 'd') else '2')
    apen = 'apen' in namn                                          # skafferidörren öppen, handdukarna syns
    px, py = GANGJARN
    vrid = Matrix.Translation((px, py, 0)) @ Matrix.Rotation(math.radians(90), 4, 'Z') @ Matrix.Translation((-px, -py, 0))
    for o in bpy.data.objects:
        if o.get('kapa'):                                          # 'rett' i namnet: B med askkant, 'myk': A, annars den med en enda vinkel
            o.hide_render = o['kapa'] != ('r' if 'rett' in namn else 'm' if 'myk' in namn else 'b' if 'box' in namn else 'c' if 'cyl' in namn else
                                          next((k for k in ('bredhvit3', 'innsmal3', 'innsmal8', 'softblokk3', 'softblokk8', 'topprund', 'toppblokk', 'smalrund', 'smalblokk', 'smalfasett', 'halvrund', 'kjegle', 'blokk', 'oppover', 'fasett', 'askkasse', 'aura', 'bistro', 'blender', 'myrholm', 'replik') if k in namn and 'blaa' not in namn), 'bredhvit3'))   # bredhvit3 är vald (Josefin 2027-01-01 22:26)
        elif o.get('dorr'):
            if 'stangd' not in o:
                o['stangd'] = [v for r in o.matrix_world for v in r]
            q = list(o['stangd'])
            s = Matrix([q[i:i + 4] for i in (0, 4, 8, 12)])
            o.matrix_world = vrid @ s if apen else s
            if not o.get('sokvag'):
                o.hide_render = not apen
    # fläktens yta: 'stal' borstat rostfritt, 'ren' en neutral renare vit, annars nära väggens vita (Jotun 1624 Letthet, #f1f0e7)
    b = bpy.data.materials['mp_flaktvit'].node_tree.nodes['Principled BSDF'].inputs
    farg, grov, metall = ('#b9bbbb', .35, 1.) if 'stal' in namn else ('#f6f7f8', .4, 0.) if 'ren' in namn else \
        ('#ddd3c4', .5, 0.) if 'beige' in namn else ('#d0bda3', .5, 0.) if 'sand' in namn else ('#f3f1eb', .5, 0.)
    b['Base Color'].default_value, b['Roughness'].default_value, b['Metallic'].default_value = M.lin(farg), grov, metall
    bpy.context.view_layer.update()
    kvall = .4 if namn[6:7] == 'k' else 1.                       # MG.7adk: kväll, de små lamporna och elden dämpas så att de inte bränner ut
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.name.split('.')[0] in ('mp', 'bh', 'kapljus'):
            o['full'] = o.get('full', o.data.energy)
            o.data.energy = o['full'] * (kvall if o.name[:7] != 'kapljus' else 1.4 if kvall == 1. else .045)   # dagens bild är mycket ljusare
    for m in bpy.data.materials:
        if m.name.split('.')[0] in ('mp_skarm', 'mp_laga', 'mp_flamme') and m.use_nodes:
            for q in m.node_tree.nodes:
                k = next((i for i in q.inputs if i.name == 'Emission Strength' or q.type == 'EMISSION' and i.name == 'Strength'), None)
                if k and not k.is_linked:
                    m['full'] = m.get('full', k.default_value)
                    k.default_value = m['full'] * (kvall if m.name[:7] != 'mp_laga' else .7)
    n = bpy.data.materials['mp_tegel'].node_tree.nodes
    n['kalk'].inputs[1].default_value = float(namn[3:4] in ('6', '7'))
    tjock = namn[3:4] == '7'
    n['relief'].inputs[1].default_value = 0 if tjock else -.8
    n['kalkton'].inputs[7].default_value = M.lin('#fdfbf5' if tjock else '#f7f4ec')
    n['korn'].inputs['Scale'].default_value = 7 if tjock else 28
    n = n['tegel']
    n.inputs['Brick Width'].default_value, n.inputs['Row Height'].default_value = (.297, .072) if namn[3:4] in RETRO else (.240, .0667)
    for a_, c in zip(('Color1', 'Color2', 'Mortar'), RETRO.get(namn[3:4]) or TEGEL[int(namn[3]) if namn[3:4].isdigit() else 0]):
        n.inputs[a_].default_value = M.lin(c)
    if namn[2:3] == 'O':                                         # ovanifrån, rätvinkligt, snittet 2,25 m över golvet
        c = bpy.context.scene.camera
        c.data.type, c.data.ortho_scale, c.data.clip_start, c.data.clip_end = 'ORTHO', PLAN[2], 6 - 2.25, 20
        c.data.shift_x = c.data.shift_y = 0
        c.matrix_world = Matrix.Translation((PLAN[0], PLAN[1], 6))
    for q, p, g in VAXLA:
        q.material = p if namn.startswith('MP') else g


PLAN = (8.30, 8.45, 9.60)                                        # mitten och bredden i vyn ovanifrån
MASKER = {}


def ute_mask(w, h):
    """1 där kameran ser ut genom glas, 0 inne. Samma kamera i MP och MG: masken räknas en gång."""
    c = bpy.context.scene.camera
    if c.data.type == 'ORTHO':
        return np.zeros((w * h, 1), np.float32)
    k = (w, h, round(c.data.lens, 3), tuple(round(v, 4) for r in c.matrix_world for v in r),
         tuple(sorted({o['kapa'] for o in bpy.data.objects if o.get('kapa') and not o.hide_render})))   # kåpan täcker olika mycket av fönstren
    if k not in MASKER:
        MASKER[k] = _ute_mask(w, h)
    return MASKER[k]


def _ute_mask(w, h):
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    r = sc.camera.matrix_world
    r3, o0 = r.to_3x3(), r.translation.copy()
    oh, nh, _, ov = (Vector(c) for c in sc.camera.data.view_frame(scene=sc))
    st = max(1, round(w / 640))
    nx, ny = w // st, h // st
    glas, minne, obj = {}, {}, []                                 # lådorna gallras med numpy: scene.ray_cast går igenom allt och tar timmar
    for ob in sc.objects:
        if ob.type == 'MESH' and ob.visible_get() and len(ob.data.polygons):
            ev = ob.evaluated_get(dg)
            c = np.array([ob.matrix_world @ Vector(b) for b in ev.bound_box])
            obj.append((ob, ev, ob.matrix_world.inverted(), c.min(0) - 1e-4, c.max(0) + 1e-4))
    lo, hi = np.array([q[3] for q in obj]), np.array([q[4] for q in obj])

    def skjut(p, d):
        pn, dn = np.array(p), np.array(d)
        dn = np.where(abs(dn) < 1e-9, 1e-9, dn)
        a, b = (lo - pn) / dn, (hi - pn) / dn
        t0, t1 = np.minimum(a, b).max(1), np.maximum(a, b).min(1)
        traff = np.nonzero((t1 >= t0) & (t1 > 0))[0]
        bast, bo, bp = 1e9, None, None
        for k in traff[np.argsort(t0[traff])]:
            if t0[k] > bast:
                break
            ob, ev, inv = obj[k][:3]
            ok, loc, _n, _i = ev.ray_cast(inv @ p, (inv.to_3x3() @ d).normalized())
            if ok:
                q = ob.matrix_world @ loc
                t = (q - p).dot(d)
                if 0 <= t < bast:
                    bast, bo, bp = t, ob, q
        return bo, bp

    def prov(i, j):
        d = (r3 @ (ov.lerp(oh, (i + .5) / nx) + (nh - oh) * ((j + .5) / ny))).normalized()
        p = o0.copy()
        for _k in range(14):
            ob, hit = skjut(p, d)
            if ob is None or not (-.3 < hit.x < 14.1 and -.3 < hit.y < 16.2):
                return 1
            if ob.name not in glas:
                mt = ob.material_slots[0].material if ob.material_slots else None
                glas[ob.name] = bool(ob.name.startswith('Portal') or ob.hide_render or mt and 'glas' in mt.name.lower())
            if glas[ob.name]:
                p = hit + d * .0005
                continue
            return int(not any(a - .12 < hit.x < b + .12 and c - .12 < hit.y < e + .12 for a, b, c, e in
                               ((-.1, 4.4, 3.5, 16.), (4.4, 9.5, -.1, 11.1), (9.4, 13.9, .9, 12.6))) or hit.z < -.1)
        return 0
    ut = None                                                    # grovt rutnät först, finare bara där inne möter ute
    for steg in (8, 4, 2, 1):
        my, mx = -(-ny // steg), -(-nx // steg)
        if ut is None:
            ny_ut, prova = np.zeros((my, mx), np.float32), np.ones((my, mx), bool)
        else:
            q = np.pad(ut, 1, mode='edge')
            gr = np.stack([np.roll(np.roll(q, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1)])
            kant = (gr.max(0) != gr.min(0))[1:-1, 1:-1]
            ny_ut = np.repeat(np.repeat(ut, 2, 0), 2, 1)[:my, :mx].copy()
            prova = np.repeat(np.repeat(kant, 2, 0), 2, 1)[:my, :mx]
        for j, i in zip(*np.nonzero(prova)):
            k = (min(int(i) * steg + steg // 2, nx - 1), min(int(j) * steg + steg // 2, ny - 1))
            if k not in minne:
                minne[k] = prov(*k)
            ny_ut[j, i] = minne[k]
        ut = ny_ut
    print('MATPLASS mask', len(minne), 'strålar av', nx * ny)
    f = np.kron(ut, np.ones((st, st), np.float32))
    f = np.pad(f, ((0, h - f.shape[0]), (0, w - f.shape[1])), mode='edge')
    for _k in range(st):
        f = (f + np.roll(f, 1, 0) + np.roll(f, -1, 0) + np.roll(f, 1, 1) + np.roll(f, -1, 1)) / 5
    return f[::-1].reshape(-1, 1)


def efterbehandla(fil):
    im = bpy.data.images.load(fil, check_existing=False)
    im.colorspace_settings.name = 'Non-Color'
    w, h = im.size
    p = np.empty(w * h * im.channels, np.float32)
    im.pixels.foreach_get(p)
    p = p.reshape(-1, im.channels)
    o = p[:, :3].astype(float)
    ln = np.where(o <= .04045, o / 12.92, ((o + .055) / 1.055) ** 2.4)
    u = ute_mask(w, h)
    gain = GAIN.get(re.sub(r'.*(M[PG])', '', os.path.basename(fil))[:1], 1.8)
    if re.search(r'MG.7adk', os.path.basename(fil)):             # kvällen ska vara mörkare än dagen
        gain *= .5
    if 'blaa' in os.path.basename(fil):                          # Josefin 2027-01-01: ljusa bilder blir för pastell
        gain *= .78
    a = ln * np.array(WB) * gain * (1 - u) + ln * .85 * u
    L = a.max(-1, keepdims=True)
    a = np.clip(a * np.where(L > .62, .62 + .38 * (1 - np.exp(-(L - .62) / .38)), L) / np.maximum(L, 1e-6), 0, 1)
    p[:, :3] = np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055)
    im.pixels.foreach_set(p.ravel())
    im.filepath_raw = fil
    im.file_format = 'PNG'
    im.save()
    bpy.data.images.remove(im)
