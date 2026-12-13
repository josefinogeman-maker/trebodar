"""Digitise a WUFI mu(RH) screenshot (purple curve on log-y axis).

Usage: python3 -I digitize_wufi_curve.py IMAGE.png
Prints: detected axis frame, then purple-curve pixel centroid per column,
converted to RH and mu using calibration from gridlines.
"""
import sys
from PIL import Image

img = Image.open(sys.argv[1]).convert("RGB")
W, H = img.size
px = img.load()


def is_purple(c):
    r, g, b = c
    return r > 100 and b > 100 and g < 90 and abs(r - b) < 90


def is_dark(c):
    r, g, b = c
    return r < 110 and g < 110 and b < 110 and not is_purple(c)


# find vertical gridlines: columns with many dark pixels
col_dark = [sum(1 for y in range(H) if is_dark(px[x, y])) for x in range(W)]
row_dark = [sum(1 for x in range(W) if is_dark(px[x, y])) for y in range(H)]
print("size", W, H)
print("columns with dark count > 0.4*H:", [(x, col_dark[x]) for x in range(W) if col_dark[x] > 0.4 * H])
print("rows with dark count > 0.5*W:", [(y, row_dark[y]) for y in range(H) if row_dark[y] > 0.5 * W])

curve = {}
for x in range(W):
    ys = [y for y in range(H) if is_purple(px[x, y])]
    if ys:
        curve[x] = (sum(ys) / len(ys), min(ys), max(ys))
print("purple columns:", min(curve) if curve else None, max(curve) if curve else None)
if len(sys.argv) >= 6:
    # calibration: x0 x1 (pixel for RH=0 and RH=1), ytop ybot with decades
    x0, x1, ytop, ybot, ndec, toplog = map(float, sys.argv[2:8])
    for x in sorted(curve):
        rh = (x - x0) / (x1 - x0)
        yc = curve[x][0]
        logmu = toplog - (yc - ytop) / (ybot - ytop) * ndec
        print(f"x={x:3d} RH={rh:5.3f} y={yc:6.1f} mu={10**logmu:9.0f}")
