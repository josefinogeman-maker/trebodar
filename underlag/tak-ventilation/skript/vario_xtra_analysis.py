"""Vario Xtra sd(RH): digitise WUFI mu-curve, write CSV, compute roof scenarios, draw chart.

Run: python3 -I vario_xtra_analysis.py WUFI_IMG.png OUT_CSV OUT_PNG
WUFI_IMG = embedded WUFI screenshot extracted from Eriksson (2017), Lund TVBH-5097, Fig. 3
Calibration (pixels, found by gridline detection): RH=0 at x=82, RH=1 at x=333;
mu=1e5 at y=42, 4 decades down to mu=10 at y=217.6.
"""
import csv
import math
import sys

from PIL import Image, ImageDraw, ImageFont

IMG, OUT_CSV, OUT_PNG = sys.argv[1:4]

# ---------------------------------------------------------------- digitise
X0, X1, YTOP, YBOT, NDEC, TOPLOG = 82, 333, 42, 217.6, 4, 5
im = Image.open(IMG).convert("RGB")
px = im.load()
W, H = im.size


def is_purple(c):
    r, g, b = c
    return r > 100 and b > 100 and g < 90 and abs(r - b) < 90


pts = []
for x in range(X0, X1 + 1):
    ys = [y for y in range(H) if is_purple(px[x, y])]
    if not ys:
        continue
    yc = sum(ys) / len(ys)
    rh = (x - X0) / (X1 - X0)
    logmu = TOPLOG - (yc - YTOP) / (YBOT - YTOP) * NDEC
    pts.append((rh, logmu))


def mu_at(rh):
    """log-linear interpolation of digitised curve; rh as fraction."""
    rh = min(max(rh, pts[0][0]), pts[-1][0])
    for (r0, l0), (r1, l1) in zip(pts, pts[1:]):
        if r0 <= rh <= r1:
            t = 0 if r1 == r0 else (rh - r0) / (r1 - r0)
            return 10 ** (l0 + t * (l1 - l0))
    return 10 ** pts[-1][1]


D_CALC = 0.001  # m, assumed WUFI calculation thickness -> sd = mu * 1 mm (ASSUMPTION)


def sd_at(rh):
    return mu_at(rh) * D_CALC


grid = [0, 10, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
with open(OUT_CSV, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["mean_RH_percent", "mu_digitised", "sd_m_assuming_1mm", "sd_m_scaled_to_25m_max",
                "data_type", "source"])
    mumax = mu_at(0.0)
    for g in grid:
        mu = mu_at(g / 100)
        w.writerow([g, round(mu, -1 if mu > 100 else 0), round(mu * D_CALC, 3),
                    round(mu / mumax * 25.0, 3),
                    "read from graph (WUFI screenshot); sd columns are derived",
                    "Eriksson 2017 Lund TVBH-5097 Fig.3 (WUFI 'Isover Vario Xtra Safe')"])
    w.writerow([])
    w.writerow(["# official anchor points"])
    w.writerow(["low RH (unspecified)", 27000, 25.0, 25.0, "official (Isover SE produktblad 2024-05; mu from byggkatalogen)",
                "Zv ~800e3 s/m, sd ~25 m"])
    w.writerow(["high RH (unspecified)", 40, 0.3, 0.3, "official (Isover SE produktblad 2024-05)",
                "Zv ~12e3 s/m, sd ~0.3 m; mu 40 at high RH per byggkatalogen"])
print("digitised table (RH%, mu, sd@1mm):")
for g in grid:
    print(f"  {g:3d}  {mu_at(g/100):8.0f}  {sd_at(g/100):7.3f}")

# ---------------------------------------------------------------- physics


def psat(t):
    """Saturation vapour pressure over water/ice, Pa (EN ISO 13788 Annex E form)."""
    if t >= 0:
        return 610.5 * math.exp(17.269 * t / (237.3 + t))
    return 610.5 * math.exp(21.875 * t / (265.5 + t))


DELTA0 = 2.0e-10  # kg/(m s Pa), vapour permeability of still air (approx., 20-23 C)


def flux_g_per_m2day(dp, sd_total):
    return DELTA0 * dp / sd_total * 86400 * 1000


SD_INSUL = 0.5   # 450 mm mineral wool, mu ~1.1  (estimate)
SD_GYPSUM = 0.15  # 13 mm gypsum (~0.1 m) + diffusion-open paint (~0.05 m) (estimate)

scen = [
    # name, T_in, RH_in, T_membrane, T_raspont, RH_cavity_at_raspont
    ("W1 winter, normal use (Jan, 35% in)", 21, 0.35, 20.6, 3.0, 0.58),
    ("W2 winter, humid household (50% in)", 21, 0.50, 20.6, 3.0, 0.62),
    ("W3 winter, construction moisture (18C/75% in)", 18, 0.75, 17.7, 3.0, 0.75),
    ("W4 winter, severe construction moisture (18C/85% in)", 18, 0.85, 17.7, 3.0, 0.85),
    ("S1 summer SE slope, daily mean", 23, 0.60, 23.2, 27.0, 0.50),
    ("S2 summer SE slope, sunny midday peak", 24, 0.60, 24.5, 45.0, 0.45),
    ("S3 summer NW slope, daily mean", 22, 0.60, 22.2, 21.0, 0.55),
    ("S5 summer NW slope, sunny afternoon peak", 23, 0.60, 23.5, 35.0, 0.50),
    ("S4 summer clear night (reversal)", 22, 0.60, 22.0, 12.0, 0.75),
]
print("\nscenario table")
rows = []
for name, tin, rhin, tm, tr, rhr in scen:
    pin = rhin * psat(tin)
    pcav = rhr * psat(tr)
    rh_out_face = pcav / psat(tm)  # upper-bound: cavity pv uniform up to membrane
    rh_out_clip = min(rh_out_face, 1.0)
    mean = (rhin + rh_out_clip) / 2
    sd = sd_at(mean)
    sdtot = sd + SD_INSUL + SD_GYPSUM
    dp = pin - pcav  # + = outward (into roof), - = inward (drying)
    g = flux_g_per_m2day(dp, sdtot)
    rows.append((name, pin, pcav, rh_out_face, mean, sd, dp, g))
    print(f"{name:55s} p_in={pin:6.0f} p_cav={pcav:6.0f} RHface={rh_out_face*100:5.0f}% "
          f"meanRH={mean*100:4.0f}% sd={sd:6.2f} m dp={dp:6.0f} Pa g={g:7.2f} g/m2d")

# sensitivity: summer midday flux if official sd 0.3 m applied instead of WUFI-curve sd
for nm, pin, pcav, sd_off in (("S2 SE midday", 0.60 * psat(24), psat(24.5), 0.3), ("S5 NW peak", 0.60 * psat(23), 0.5 * psat(35), 0.3)):
    print(f"{nm}: with sd_membrane=0.3 m, flux = {flux_g_per_m2day(pin - pcav, sd_off + SD_INSUL + SD_GYPSUM):.1f} g/m2d")
# condensation-limited S2: vapour pressure at membrane face capped at psat(T_membrane)
g_cap = flux_g_per_m2day(0.60 * psat(24) - psat(24.5), sd_at(0.80) + SD_GYPSUM)
print(f"S2 condensation-capped flux through membrane+gypsum: {g_cap:.1f} g/m2d")
# cup-test consistency check of official endpoints (23 C)
p23 = psat(23)
print(f"psat(23)={p23:.0f}; dry cup 0/50 dp={0.5*p23:.0f} Pa -> g(sd=25)={flux_g_per_m2day(0.5*p23,25):.2f}; "
      f"wet cup 50/93 dp={0.43*p23:.0f} Pa -> g(sd=0.3)={flux_g_per_m2day(0.43*p23,0.3):.1f} g/m2d")
# sensitivity: winter flux for fixed sd values
print("\nWinter outward flux for 270 Pa difference with various sd (g/m2 day, and per 120 days):")
for sdv in (25, 12, 6, 2, 0.3):
    g = flux_g_per_m2day(270, sdv + SD_INSUL + SD_GYPSUM)
    print(f"  sd={sdv:5.1f} m: {g:6.2f} g/m2d  -> {g*120:7.0f} g/m2 per 120 d")
# raspont moisture capacity
rasp_mass = 0.023 * 450  # kg dry wood per m2 (23 mm, ~450 kg/m3)
print(f"\nraspont dry mass ~{rasp_mass:.1f} kg/m2 -> 1 %-point MC = {rasp_mass*10:.0f} g/m2")

# ---------------------------------------------------------------- chart (PIL, no matplotlib)
S = 2  # supersample
WW, HH = 1400, 880
img = Image.new("RGB", (WW * S, HH * S), "#ffffff")
d = ImageDraw.Draw(img)
FR = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
FB = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
f_title = ImageFont.truetype(FB, 26 * S)
f_sub = ImageFont.truetype(FR, 17 * S)
f_ax = ImageFont.truetype(FR, 16 * S)
f_lab = ImageFont.truetype(FR, 15 * S)
f_labb = ImageFont.truetype(FB, 15 * S)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8a8a"
L, R, T, B = 110, 1360, 120, 760
YMIN, YMAX = -2, 2  # log10 sd: 0.01 .. 100 m


def X(rh):
    return (L + (R - L) * rh / 100) * S


def Y(sd):
    return (B - (B - T) * (math.log10(sd) - YMIN) / (YMAX - YMIN)) * S


# operating bands (estimates)
bands = [(25, 36, "#dbe9fb", "Winter, normal use", "mean RH ~25-36 %"),
         (42, 60, "#f2f2f2", "Winter, construction", "moisture: ~42-60 %"),
         (55, 82, "#fde3d3", "Summer, SE slope", "daily mean to midday: ~55-82 %")]
for a, b_, col, l1, l2 in bands[:1] + bands[2:]:
    d.rectangle([X(a), T * S, X(b_), B * S], fill=col)
# construction band as hatched outline (overlaps summer band)
a, b_ = 42, 60
hatch = Image.new("L", img.size, 0)
hd = ImageDraw.Draw(hatch)
x_a, x_b = int(X(a)), int(X(b_))
for k in range(x_a - (B - T) * S, x_b, 16 * S):
    hd.line([k, B * S, k + (B - T) * S, T * S], fill=255, width=2 * S)
mask = Image.new("L", img.size, 0)
ImageDraw.Draw(mask).rectangle([x_a, T * S, x_b, B * S], fill=255)
from PIL import ImageChops
hatch = ImageChops.multiply(hatch, mask)
img.paste(Image.new("RGB", img.size, "#b8b8b8"), (0, 0), hatch)
d = ImageDraw.Draw(img)
d.line([x_a, T * S, x_a, B * S], fill=GREY, width=1 * S)
d.line([x_b, T * S, x_b, B * S], fill=GREY, width=1 * S)

# grid
for e in range(YMIN, YMAX + 1):
    for m in range(1, 10):
        v = m * 10 ** e
        if v > 10 ** YMAX:
            break
        yy = Y(v)
        d.line([L * S, yy, R * S, yy], fill=GRID if m > 1 else "#cfcfcf", width=(1 if m > 1 else 2) * S // 1)
for g in range(0, 101, 10):
    d.line([X(g), T * S, X(g), B * S], fill=GRID, width=1 * S)
# axes
d.line([L * S, B * S, R * S, B * S], fill=INK2, width=2 * S)
d.line([L * S, T * S, L * S, B * S], fill=INK2, width=2 * S)
for e in range(YMIN, YMAX + 1):
    v = 10 ** e
    lab = f"{v:g}"
    tw = d.textlength(lab, font=f_ax)
    d.text((L * S - tw - 10 * S, Y(v) - 9 * S), lab, fill=INK2, font=f_ax)
for g in range(0, 101, 10):
    lab = f"{g}"
    tw = d.textlength(lab, font=f_ax)
    d.text((X(g) - tw / 2, (B + 10) * S), lab, fill=INK2, font=f_ax)
d.text((L * S, (B + 38) * S), "Mean relative humidity across the membrane (%)", fill=INK2, font=f_ax)
d.text((18 * S, (T - 32) * S), "sd (m), log scale", fill=INK2, font=f_ax)

# band labels
d.text((X(25) + 4 * S, (T + 8) * S), bands[0][3], fill=INK, font=f_labb)
d.text((X(25) + 4 * S, (T + 27) * S), bands[0][4], fill=INK2, font=f_lab)
d.text((X(61) + 6 * S, (T + 8) * S), bands[2][3], fill=INK, font=f_labb)
d.text((X(61) + 6 * S, (T + 27) * S), "~55-82 %", fill=INK2, font=f_lab)
d.rectangle([X(42) + 4 * S, (B - 78) * S, X(42) + 236 * S, (B - 30) * S], fill="#ffffff", outline=GREY)
d.text((X(42) + 10 * S, (B - 72) * S), "Winter with construction", fill=INK, font=f_labb)
d.text((X(42) + 10 * S, (B - 53) * S), "moisture: ~42-60 % (hatched)", fill=INK2, font=f_lab)

# curve
sm = []
for i in range(len(pts)):
    win = [pts[j][1] for j in range(max(0, i - 2), min(len(pts), i + 3))]
    sm.append((pts[i][0], sum(win) / len(win)))
line = [(X(r * 100), Y(10 ** l * D_CALC)) for r, l in sm]
d.line(line, fill=BLUE, width=3 * S, joint="curve")
# direct label
d.text((X(3), Y(28) - 30 * S), "Vario Xtra (Safe), WUFI mu-curve x 1 mm", fill=INK, font=f_labb)

# official anchors
for rh, sd, lab, dx in ((10, 25.0, "Isover: sd ~25 m (\"low RH\", RH not stated)", 10), (90, 0.3, "Isover: sd ~0.3 m (\"high RH\", RH not stated)", -330)):
    cx, cy = X(rh), Y(sd)
    rr = 7 * S
    d.ellipse([cx - rr - 2 * S, cy - rr - 2 * S, cx + rr + 2 * S, cy + rr + 2 * S], fill="#ffffff")
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=INK, width=3 * S)
    d.text((cx + dx * S, cy + 10 * S), lab, fill=INK, font=f_lab)

# pro clima Intello published points (context)
intello = [(25, 25.0), (60, 4.0), (70, 2.0), (90, 0.25)]
for rh, sd in intello:
    cx, cy = X(rh), Y(sd)
    rr = 6 * S
    d.rectangle([cx - rr - 2 * S, cy - rr - 2 * S, cx + rr + 2 * S, cy + rr + 2 * S], fill="#ffffff")
    d.rectangle([cx - rr, cy - rr, cx + rr, cy + rr], fill=ORANGE)

# legend
lx, ly = L + 760, 70
d.line([lx * S, (ly + 9) * S, (lx + 34) * S, (ly + 9) * S], fill=BLUE, width=3 * S)
d.text(((lx + 42) * S, ly * S), "Vario Xtra (graph-read)", fill=INK, font=f_lab)
d.ellipse([(lx + 235) * S, (ly + 2) * S, (lx + 249) * S, (ly + 16) * S], outline=INK, width=3 * S)
d.text(((lx + 257) * S, ly * S), "Isover stated*", fill=INK, font=f_lab)
d.rectangle([(lx + 375) * S, (ly + 3) * S, (lx + 387) * S, (ly + 15) * S], fill=ORANGE)
d.text(((lx + 395) * S, ly * S), "Intello (pro clima)", fill=INK, font=f_lab)

d.text((L * S, 18 * S), "Isover Vario Xtra: sd vs mean RH, with estimated operating ranges", fill=INK, font=f_title)
d.text((L * S, 52 * S), "Resö roof (30°, SE/NW, metal on bitumen underlay). Curve read from WUFI screenshot; operating ranges are estimates.",
       fill=INK2, font=f_sub)
d.text((L * S, (HH - 50) * S),
       "Sources: Eriksson 2017 (LTH TVBH-5097) Fig. 3 (WUFI 'Isover Vario Xtra Safe'); Isover SE produktblad 2024-05; pro clima INTELLO system brochure 2016.",
       fill=INK2, font=ImageFont.truetype(FR, 13 * S))
d.text((L * S, (HH - 30) * S),
       "sd = mu x 1 mm is an assumption. *Isover gives no RH for its two values; plotted at nominal 10 % / 90 %.",
       fill=INK2, font=ImageFont.truetype(FR, 13 * S))
img = img.resize((WW, HH), Image.LANCZOS)
img.save(OUT_PNG)
print("wrote", OUT_CSV, OUT_PNG)
