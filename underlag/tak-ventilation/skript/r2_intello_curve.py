"""Digitise pro clima INTELLO sd(mean RH) curve, System INTELLO brochure p.7 (rendered 200 dpi).
usage: python3 -I r2_intello_curve.py img"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); px=im.load(); W,H=im.size
# plot box approx (100 dpi coords x2): x 200..660, y 960..1310
X0,X1,Y0,Y1=190,670,950,1320
def dark(c): return c[0]<110 and c[1]<110 and c[2]<110
# axis ticks: find y-axis label gridlines: dashed blue lines; use dark axis line instead
cols=[x for x in range(X0,X1) if sum(dark(px[x,y]) for y in range(Y0,Y1))>150]
rows=[y for y in range(Y0,Y1) if sum(dark(px[x,y]) for x in range(X0,X1))>200]
print('dark cols',cols[:5],'dark rows',rows[-5:])
def yel(c): return c[0]>170 and c[1]>180 and c[2]<90
pts=[]
for x in range(X0,X1):
    ys=[y for y in range(Y0,Y1) if yel(px[x,y])]
    if ys and max(ys)-min(ys)<40: pts.append((x,sum(ys)/len(ys)))
print('yellow x range',pts[0][0],pts[-1][0],len(pts))
import json; json.dump(pts,open('/tmp/intello.json','w'))
# --- calibrated read (axis from visual check of crop: x50%->215 px, x100%->640 px; sd0->1289, sd5->988)
pts=[]
for x in range(215,645):
    ys=[y for y in range(960,1300) if yel(px[x,y]) and not (1096<=y<=1134)]
    if ys and max(ys)-min(ys)<45: pts.append((x,sum(ys)/len(ys)))
rh=lambda x:50+(x-215)/425*50
sd=lambda y:(1289-y)/301*5
for t in range(62,101,2):
    c=[p for p in pts if abs(rh(p[0])-t)<0.4]
    if c: print('RH %d  sd %.2f m'%(t,sd(sum(p[1] for p in c)/len(c))))
