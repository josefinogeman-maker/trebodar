"""Digitise yellow curve in Isover Z(RH) chart (Lund 2012 thesis Fig 10).
usage: python3 -I yellow_curve.py img"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; px=im.load()
def gray(c): return abs(c[0]-c[1])<12 and abs(c[1]-c[2])<12 and 120<c[0]<215
rows=[(y,sum(1 for x in range(W) if gray(px[x,y]))) for y in range(H)]
print('gray rows',[r for r in rows if r[1]>200])
cols=[(x,sum(1 for y in range(H) if gray(px[x,y]))) for x in range(W)]
print('gray cols',[c for c in cols if c[1]>100])
def yel(c): return c[0]>200 and c[1]>170 and c[2]<120
pts=[]
for x in range(W):
    ys=[y for y in range(H) if yel(px[x,y])]
    if ys: pts.append((x,sum(ys)/len(ys),min(ys),max(ys)))
print('yellow cols',pts[0][0],pts[-1][0])
import json; json.dump(pts,open('/tmp/yel.json','w'))
