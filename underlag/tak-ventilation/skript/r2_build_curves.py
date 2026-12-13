"""Round 2: assemble all found sd(mean RH) curves for Isover Vario Xtra / XtraSafe / KM Duplex UV and
comparators, write the wide CSV (keeping the round-1 columns) + a long 'source points' block, and draw
a 3-panel log-sd chart with PIL.

usage: python3 -I r2_build_curves.py <csv_path> <png_path>
Reads the round-1 WUFI digitisation from the existing CSV (columns mu_digitised etc.).
NOTE: running the round-1 vario_xtra_analysis.py again would overwrite the CSV with the old layout.
"""
import sys, math, csv
from PIL import Image, ImageDraw, ImageFont

CSV, PNG = sys.argv[1], sys.argv[2]

# ---------------------------------------------------------------- round-1 data (WUFI screenshot, Eriksson 2017)
old = {}
with open(CSV, newline='') as f:
    for row in csv.reader(f):
        if not row or row[0].startswith('#') or row[0] == 'mean_RH_percent':
            continue
        try:
            rh = float(row[0])
        except ValueError:
            continue
        old[rh] = row
wufi_pts = sorted((rh, float(r[1]) / 1000.0) for rh, r in old.items())  # sd at d = 1 mm

# ---------------------------------------------------------------- new point sources
# (mean RH %, sd m)
S = {}
# DIBt abZ (official approvals). Third climate 80/93 -> arithmetic mean 86.5 % (2023 text says 87 %, 2018 text says 90 %).
S['dibt872_xtrasafe_init'] = [(25, 23.0), (71.5, 0.8), (86.5, 0.28)]
S['dibt872_xtrasafe_aged'] = [(25, 28.0), (71.5, 1.6), (86.5, 0.53)]
S['dibt871_kmduplexuv_init'] = [(25, 4.0), (71.5, 0.53), (86.5, 0.20)]
S['dibt871_kmduplexuv_aged'] = [(25, 5.4), (71.5, 0.85), (86.5, 0.39)]
S['dibt853_intello_init'] = [(25, 34.0), (71.5, 1.7), (90, 0.30)]   # 85/95 -> 90 %
S['dibt853_intello_aged'] = [(25, 55.0), (71.5, 2.0), (90, 0.30)]
S['dibt852_dbplus_init'] = [(25, 4.9), (71.5, 1.8), (90, 0.45)]     # 83/97 -> 90 %
S['dibt852_dbplus_aged'] = [(25, 2.8), (71.5, 1.4), (90, 0.40)]
# Isover Sweden chart 'Ångenomgångsmotstånd' for Vario KM Duplex UV (Z in s/m, sd = Z*25e-6), via Georgsdottir 2012 Fig.10
S['isover_se_kmduplex_chart'] = [(15, 4.30), (20, 3.88), (25, 3.50), (30, 3.17), (35, 2.90), (40, 2.58), (45, 2.28),
                                 (50, 1.97), (55, 1.66), (60, 1.40), (65, 1.12), (70, 0.83), (75, 0.61), (80, 0.52),
                                 (85, 0.52), (90, 0.48)]
# Fraunhofer IBP: Kuenzel 2001 Bild 3 (PA-based variable retarder = Vario KM), markers, 23 C
S['kuenzel2001_pa_film'] = [(16.4, 4.72), (26.4, 4.61), (41.4, 3.91), (62.4, 1.11), (71.4, 0.46), (90.0, 0.10)]
# IBP-Mitteilung 268 (1995) Bild 1, 50 um PA film, DIN 52615 cups 3/50, 33/50, 50/75, 50/93
S['ibp1995_pa_50um'] = [(26.5, 4.98), (41.5, 4.33), (62.5, 1.12), (71.5, 0.45)]
# US 9,719,246 B2 Fig.2 (EN ISO 12572), 50 um films
S['patent_pa666evoh_50um'] = [(14.2, 40.4), (20.7, 23.0), (27.2, 12.1), (52.3, 3.97), (57.3, 3.38), (62.5, 3.11),
                              (63.7, 3.06), (67.1, 2.76), (71.9, 0.28), (74.9, 0.23), (80.1, 0.20), (89.7, 0.10)]
S['patent_vario_pa6_50um'] = [(14.1, 3.86), (20.7, 3.72), (27.3, 3.00), (36.2, 2.38), (41.3, 2.26), (46.3, 1.70),
                              (57.5, 1.58), (59.9, 1.32), (62.5, 0.99), (63.7, 0.92), (74.9, 0.23)]
# pro clima INTELLO marketing graph (System INTELLO brochure p.7), linear axes 50-100 %
S['proclima_intello_graph'] = [(62, 4.86), (64, 3.94), (66, 3.32), (70, 2.38), (72, 2.02), (74, 1.71), (76, 1.42),
                               (78, 1.17), (80, 0.94), (82, 0.73), (84, 0.55), (86, 0.39), (88, 0.25), (90, 0.15),
                               (92, 0.09), (94, 0.07), (96, 0.06), (98, 0.05), (100, 0.04)]
# CertainTeed MemBrain schematic chart (perm vs 'wall cavity humidity'), sd = 3.41/perm
S['certainteed_membrain_schematic'] = [(40, 2.78), (45, 1.83), (50, 1.26), (55, 0.92), (60, 0.68), (65, 0.51),
                                       (70, 0.39), (75, 0.30), (80, 0.23), (85, 0.17), (90, 0.13)]

DIBT = {k for k in S if k.startswith('dibt')}


def interp(pts, x, mode):
    """mode 'dibt': linear in sd, horizontal extrapolation (DIBt design rule);
    'log': log-linear between points, no extrapolation."""
    pts = sorted(pts)
    if mode == 'dibt':
        if x <= pts[0][0]:
            return pts[0][1]
        if x >= pts[-1][0]:
            return pts[-1][1]
    elif x < pts[0][0] - 1e-9 or x > pts[-1][0] + 1e-9:
        return None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0) if x1 > x0 else 0
            if mode == 'dibt':
                return y0 + t * (y1 - y0)
            return math.exp(math.log(y0) + t * (math.log(y1) - math.log(y0)))
    return pts[-1][1]


def curve(key, x):
    if key == 'wufi':
        return interp(wufi_pts, x, 'log')
    return interp(S[key], x, 'dibt' if key in DIBT else 'log')


# ---------------------------------------------------------------- CSV
grid = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 71.5, 75, 80, 85, 86.5, 90, 95, 100]
oldhdr = ['mean_RH_percent', 'mu_digitised', 'sd_m_assuming_1mm', 'sd_m_scaled_to_25m_max', 'data_type', 'source']
newcols = [k + ('_sd_m_designcurve' if k in DIBT else '_sd_m_interp') for k in S]
with open(CSV, 'w', newline='') as f:
    w = csv.writer(f)
    f.write('# Round 2 (2026-12-09). Wide grid: old columns = WUFI screenshot "Isover Vario Xtra Safe" (Eriksson 2017), '
            'log-interpolated at new grid rows 5/15/71.5/86.5. New columns: dibt* = DIBt design curve '
            '(linear interpolation between the 3 approved points, horizontal beyond; rule of abZ section 3.1); '
            'others = log-linear interpolation between digitised/measured points, blank outside the measured range. '
            'Exact source points are listed in the long block below.\n')
    w.writerow(oldhdr + newcols)
    for x in grid:
        mu = curve('wufi', x) * 1000
        sd1 = mu / 1000
        base = [x, round(mu, -1), round(sd1, 3), round(sd1 * 25 / 28.4, 3),
                'read from graph (WUFI screenshot); sd columns are derived',
                "Eriksson 2017 Lund TVBH-5097 Fig.3 (WUFI 'Isover Vario Xtra Safe')"]
        vals = []
        for k in S:
            v = curve(k, x)
            vals.append('' if v is None else round(v, 3))
        w.writerow(base + vals)
    f.write('\n# official anchor points (round 1)\n')
    f.write('low RH (unspecified),27000,25.0,25.0,official (Isover SE produktblad 2024-05; mu from byggkatalogen),'
            '"Zv ~800e3 s/m, sd ~25 m"\n')
    f.write('high RH (unspecified),40,0.3,0.3,official (Isover SE produktblad 2024-05),'
            '"Zv ~12e3 s/m, sd ~0.3 m; mu 40 at high RH per byggkatalogen"\n')
    f.write('\n# exact source points (long format)\n')
    w.writerow(['series', 'product', 'thickness', 'mean_RH_percent', 'sd_m', 'data_type', 'uncertainty', 'source'])
    meta = {
        'dibt872_xtrasafe_init': ('Isover Vario XtraSafe', '0.23 mm', 'official approval, initial value (Ausgangswert), EN ISO 12572 23 C cups 0/50, 50/93, 80/93', '+-20 % (+-40 % at wet point) tolerance', 'DIBt abZ Z-9.1-872 (16.02.2018; 09.08.2018; 26.04.2023)'),
        'dibt872_xtrasafe_aged': ('Isover Vario XtraSafe', '0.23 mm', 'official approval, aged value (Alterungswert)', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-872'),
        'dibt871_kmduplexuv_init': ('Isover Vario KM Duplex UV', '0.20 mm', 'official approval, initial value', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-871 (16.02.2018; 09.08.2018; 17.02.2023)'),
        'dibt871_kmduplexuv_aged': ('Isover Vario KM Duplex UV', '0.20 mm', 'official approval, aged value', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-871'),
        'dibt853_intello_init': ('pro clima INTELLO / INTELLO PLUS', '0.25 / 0.4 mm', 'official approval, initial value; cups 0/50, 50/93, 85/95', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-853 (26.01.2016)'),
        'dibt853_intello_aged': ('pro clima INTELLO / INTELLO PLUS', '0.25 / 0.4 mm', 'official approval, aged value', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-853'),
        'dibt852_dbplus_init': ('pro clima DB+', '0.23 mm', 'official approval, initial value; cups 0/50, 50/93, 83/97', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-852 (24.07.2015)'),
        'dibt852_dbplus_aged': ('pro clima DB+', '0.23 mm', 'official approval, aged value', '+-20 % / +-40 %', 'DIBt abZ Z-9.1-852'),
        'isover_se_kmduplex_chart': ('Isover Vario KM Duplex UV', '0.22 mm', 'graph-read, Isover SE brochure Z(RH) chart (linear Z axis); sd = Z x 25e-6 m', '+-0.05 m (+-2000 s/m) and +-1 % RH', 'Isover SE "System for lufttatning" (2012), reproduced in Georgsdottir 2012 Fig.10'),
        'kuenzel2001_pa_film': ('PA-based variable retarder (Vario KM)', 'not stated', 'graph-read markers, lab, 23 C', '+-0.05 m, +-0.5 % RH (90 % point +-0.05 m)', 'Kuenzel 2001, Fraunhofer publica, Bild 3'),
        'ibp1995_pa_50um': ('PA film (prototype of Vario KM)', '50 um film', 'graph-read markers, DIN 52615 cups 3/50, 33/50, 50/75, 50/93', '+-0.1 m', 'IBP-Mitteilung 268 (1995) Bild 1'),
        'patent_pa666evoh_50um': ('Saint-Gobain PA666/EVOH 70/30 blend film', '50 um', 'graph-read markers, EN ISO 12572', '+-5 % in sd, +-0.5 % RH', 'US 9,719,246 B2 Fig.2'),
        'patent_vario_pa6_50um': ('Isover Vario (PA6 homopolymer) film', '50 um', 'graph-read markers, EN ISO 12572', '+-5 % in sd, +-0.5 % RH', 'US 9,719,246 B2 Fig.2'),
        'proclima_intello_graph': ('pro clima INTELLO / INTELLO PLUS', '0.25 mm', 'graph-read marketing chart (linear axes)', '+-0.15 m (line width)', 'pro clima "System INTELLO" brochure (2016) p.7'),
        'certainteed_membrain_schematic': ('CertainTeed MemBrain', '2 mil (~50 um) nylon', 'graph-read SCHEMATIC marketing chart; x = "wall cavity humidity", perm -> sd = 3.41/perm', 'low confidence; +-0.3 perm', 'CertainTeed "MemBrain Technical Notes" p.13'),
    }
    for k, pts in S.items():
        m = meta[k]
        for x, y in pts:
            w.writerow([k, m[0], m[1], x, y, m[2], m[3], m[4]])

# ---------------------------------------------------------------- chart
F = '/usr/share/fonts/liberation-sans-fonts/LiberationSans-%s.ttf'
f_reg = lambda s: ImageFont.truetype(F % 'Regular', s)
f_bold = lambda s: ImageFont.truetype(F % 'Bold', s)
INK, INK2, GRID, AXIS = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = ('#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac',
                                                          '#008a17', '#6a4ce2', '#ec4647')
GRAY = '#8a8a8a'

PW, PH = 640, 470          # plot area per panel
ML, MT = 80, 100           # margins inside panel
PANEL_W = ML + PW + 30
LEG_H = 230
W = 3 * PANEL_W + 40
H = 95 + MT + PH + 60 + LEG_H
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)

YMIN, YMAX = 0.01, 100.0


def X(px0, rh):
    return px0 + ML + rh / 100 * PW


def Y(sd):
    sd = min(max(sd, YMIN), YMAX)
    return 95 + MT + PH - (math.log10(sd) - math.log10(YMIN)) / (math.log10(YMAX) - math.log10(YMIN)) * PH


def dashed(pts, col, width, dash):
    if not dash:
        d.line(pts, fill=col, width=width, joint='curve')
        return
    on, off = dash
    acc, draw = 0.0, True
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        t = 0.0
        while t < L:
            seg = (on if draw else off) - acc
            step = min(seg, L - t)
            if draw:
                a = t / L if L else 0
                b = (t + step) / L if L else 0
                d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)],
                       fill=col, width=width)
            t += step
            acc += step
            if acc >= (on if draw else off) - 1e-9:
                acc, draw = 0.0, not draw


def marker(x, y, col, shape, size=6):
    r = size
    if shape == 'o':
        d.ellipse([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill='white')
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    elif shape == 'o_open':
        d.ellipse([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill='white')
        d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=3, fill='white')
    elif shape == 's':
        d.rectangle([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill='white')
        d.rectangle([x - r, y - r, x + r, y + r], fill=col)
    elif shape == 'd':
        d.polygon([(x, y - r - 3), (x + r + 3, y), (x, y + r + 3), (x - r - 3, y)], fill='white')
        d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=col)


def draw_series(px0, key, col, dash=None, mk=None, width=3, rng=None):
    if key == 'wufi':
        pts = wufi_pts
        xs = [i / 2 for i in range(0, 201)]
    else:
        pts = sorted(S[key])
        if key in DIBT:
            xs = [i / 2 for i in range(0, 201)]
        else:
            xs = [pts[0][0] + (pts[-1][0] - pts[0][0]) * i / 200 for i in range(201)]
    line = []
    for x in xs:
        v = curve(key, x)
        if v is not None:
            line.append((X(px0, x), Y(v)))
    dashed(line, col, width, dash)
    if mk and key != 'wufi':
        for x, y in pts:
            marker(X(px0, x), Y(y), col, mk)


def panel(i, title, subtitle, series, notes):
    px0 = 20 + i * PANEL_W
    top = 95 + MT
    # operating bands
    for a, b, colr, lab in ((25, 35, '#eaf2fc', 'winter 25–35 %'), (70, 85, '#fdeee6', 'summer peaks 70–85 %')):
        d.rectangle([X(px0, a), top, X(px0, b), top + PH], fill=colr)
        tw = d.textlength(lab, font=f_reg(15))
        d.text(((X(px0, a) + X(px0, b)) / 2 - tw / 2, top + 6), lab, fill=INK2, font=f_reg(15))
    # grid
    for e in range(-2, 3):
        for m in (1, 2, 5):
            v = m * 10 ** e
            if v < YMIN or v > YMAX:
                continue
            y = Y(v)
            d.line([(px0 + ML, y), (px0 + ML + PW, y)], fill=GRID if m == 1 else '#f3f3f3', width=1)
            if m == 1 or (m in (2, 5) and e >= -1):
                lab = ('%g' % v)
                tw = d.textlength(lab, font=f_reg(15))
                d.text((px0 + ML - 8 - tw, y - 9), lab, fill=INK2 if m == 1 else '#9a9a9a', font=f_reg(15))
    for rh in range(0, 101, 10):
        x = X(px0, rh)
        d.line([(x, top), (x, top + PH)], fill=GRID, width=1)
        lab = str(rh)
        tw = d.textlength(lab, font=f_reg(15))
        d.text((x - tw / 2, top + PH + 8), lab, fill=INK2, font=f_reg(15))
    d.line([(px0 + ML, top + PH), (px0 + ML + PW, top + PH)], fill=AXIS, width=2)
    d.line([(px0 + ML, top), (px0 + ML, top + PH)], fill=AXIS, width=2)
    d.text((px0 + ML + PW / 2 - 70, top + PH + 30), 'mean relative humidity (%)', fill=INK2, font=f_reg(16))
    # rotated y label
    lab = 'sd (m), log scale'
    tmp = Image.new('RGBA', (200, 24), (255, 255, 255, 0))
    ImageDraw.Draw(tmp).text((0, 0), lab, fill=INK2, font=f_reg(16))
    tmp = tmp.rotate(90, expand=True)
    img.paste(tmp, (px0 + 4, int(top + PH / 2 - 100)), tmp)
    # titles
    d.text((px0 + ML, 95 + 8), title, fill=INK, font=f_bold(20))
    for j, s in enumerate(subtitle):
        d.text((px0 + ML, 95 + 38 + j * 21), s, fill=INK2, font=f_reg(16))
    # series
    for s in series:
        draw_series(px0, *s[:2], dash=s[2], mk=s[3], width=s[4] if len(s) > 4 else 3)
    # legend
    ly = top + PH + 62
    for j, s in enumerate(series):
        key, col, dash, mk = s[:4]
        label = s[5]
        y = ly + j * 24
        dashed([(px0 + ML, y + 9), (px0 + ML + 40, y + 9)], col, 3, dash)
        if mk:
            marker(px0 + ML + 20, y + 9, col, mk, 5)
        d.text((px0 + ML + 50, y), label, fill=INK, font=f_reg(15))
    for j, n in enumerate(notes):
        d.text((px0 + ML, ly + len(series) * 24 + 6 + j * 19), n, fill=INK2, font=f_reg(14))


d.text((20 + ML, 18), 'Moisture-variable vapour retarders: sd versus mean relative humidity (all publicly found curves)',
       fill=INK, font=f_bold(26))
d.text((20 + ML, 54), 'No Vario Xtra (SE) curve is published as data. Best available: DIBt approval points for the German '
       'sibling Vario XtraSafe (orange) and the WUFI dataset screenshot labelled "Vario Xtra Safe" (blue).',
       fill=INK2, font=f_reg(17))

DA = (10, 7)   # aged / secondary dash
panel(0, 'A  Isover Vario XtraSafe / Xtra and KM Duplex UV',
      ['Official DIBt approval points (markers; lines = DIBt design rule:', 'linear interpolation, flat beyond end points)'],
      [('wufi', BLUE, None, None, 3, 'WUFI dataset "Isover Vario Xtra Safe" (Eriksson 2017), sd at d = 1 mm'),
       ('dibt872_xtrasafe_init', ORANGE, None, 'o', 3, 'Vario XtraSafe, DIBt Z-9.1-872, initial'),
       ('dibt872_xtrasafe_aged', ORANGE, DA, 'o_open', 3, 'Vario XtraSafe, DIBt Z-9.1-872, after ageing'),
       ('dibt871_kmduplexuv_init', AQUA, None, 's', 3, 'Vario KM Duplex UV, DIBt Z-9.1-871, initial'),
       ('dibt871_kmduplexuv_aged', AQUA, DA, None, 3, 'Vario KM Duplex UV, DIBt Z-9.1-871, after ageing'),
       ('isover_se_kmduplex_chart', YELLOW, None, None, 3, 'Vario KM Duplex UV, Isover SE brochure chart (2012)')],
      ['Isover datasheets: Vario Xtra "~25 m at low RH, ~0.3 m at high RH" (RH not stated).',
       'DIBt third point: cup 80/93 % = 86.5 % mean (stated as 87 % in 2023, 90 % in 2018).'])
panel(1, 'B  Polyamide film lineage (Fraunhofer / Saint-Gobain)',
      ['Lab measurements on bare films (markers = measured cup climates)', ''],
      [('dibt872_xtrasafe_init', ORANGE, None, 'o', 2, 'Reference: Vario XtraSafe, DIBt initial'),
       ('ibp1995_pa_50um', MAGENTA, DA, 'd', 3, 'PA film 50 µm, IBP-Mitteilung 268 (1995)'),
       ('kuenzel2001_pa_film', MAGENTA, None, 'o', 3, 'PA retarder (Vario KM), Künzel 2001 Bild 3'),
       ('patent_vario_pa6_50um', VIOLET, None, 'd', 3, '"Vario" PA6 film 50 µm, US 9,719,246 Fig. 2'),
       ('patent_pa666evoh_50um', GREEN, None, 'o', 3, 'PA666/EVOH 70/30 film 50 µm, US 9,719,246 Fig. 2')],
      ['Patent: blend gives ~4x higher dry sd than PA6 and a steep step at 67–72 %.',
       'Vario Xtra is sold as PA/EVOH-based (SE) — consistent with, not proof of, this blend.'])
panel(2, 'C  Comparators: pro clima and CertainTeed',
      ['DIBt approval points (markers) and manufacturer graphs', ''],
      [('dibt872_xtrasafe_init', ORANGE, None, 'o', 2, 'Reference: Vario XtraSafe, DIBt initial'),
       ('dibt853_intello_init', BLUE, None, 's', 3, 'INTELLO / PLUS, DIBt Z-9.1-853, initial'),
       ('proclima_intello_graph', BLUE, DA, None, 3, 'INTELLO, pro clima brochure graph (50–100 %)'),
       ('dibt852_dbplus_init', AQUA, None, 'd', 3, 'DB+, DIBt Z-9.1-852, initial'),
       ('certainteed_membrain_schematic', VIOLET, DA, None, 3, 'MemBrain, CertainTeed schematic (perm → sd)')],
      ['INTELLO aged: 55 / 2.0 / 0.30 m; DB+ aged: 2.8 / 1.4 / 0.40 m (not drawn).',
       'MemBrain curve is a marketing schematic vs "cavity RH" — low confidence.'])

img.save(PNG)
print('wrote', CSV, PNG, img.size)
