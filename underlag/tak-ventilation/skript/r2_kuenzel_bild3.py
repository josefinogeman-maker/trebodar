# Digitise Kuenzel (Fraunhofer publica) Bild 3 top panel: sd [m] vs RH [%], linear axes.
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('L')
W, H = im.size
px = im.load()
dark = lambda x, y: px[x, y] < 100
# restrict to top panel region (approx fraction of page)
x0, x1 = 800, 1800
y0, y1 = 600, 1130
YR=(570,1160)
# vertical lines: columns with long dark runs
cols = [x for x in range(x0, x1) if sum(dark(x, y) for y in range(y0, y1)) > 0.8*(y1-y0)]
rows = [y for y in range(*YR) if sum(dark(x, y) for x in range(860, 1750)) > 0.6*890]
def groups(v):
    g=[];cur=[v[0]]
    for a in v[1:]:
        if a-cur[-1]<=2: cur.append(a)
        else: g.append(sum(cur)/len(cur)); cur=[a]
    g.append(sum(cur)/len(cur)); return g
gc, gr = groups(cols), groups(rows)
print('vlines', gc); print('hlines', gr)
# x: 0..100 step 20 -> gc[0]..gc[-1]; y: 6 (top) .. 0 (bottom)
xa, xb = gc[0], gc[-1]; ya, yb = gr[0], gr[-1]
rh = lambda x: (x-xa)/(xb-xa)*100
sd = lambda y: (yb-y)/(yb-ya)*6
# find ring markers: white pixel whose neighbourhood ring at r=~R is dark all around
import math
R=None
best=[]
for r in range(4, 12):
    for y in range(int(ya)-12, int(yb)+3):
        for x in range(int(xa)-5, int(xb)+5):
            if dark(x,y): continue
            n=0
            for k in range(16):
                a=2*math.pi*k/16
                xx=int(round(x+r*math.cos(a))); yy=int(round(y+r*math.sin(a)))
                if 0<=xx<W and 0<=yy<H and dark(xx,yy): n+=1
            # inner should be white
            inner = all(not dark(int(round(x+(r-3)*math.cos(2*math.pi*k/8))), int(round(y+(r-3)*math.sin(2*math.pi*k/8)))) for k in range(8)) if r>4 else True
            if n>=15 and inner: best.append((x,y,r))
# cluster
pts=[]
for x,y,r in best:
    for p in pts:
        if abs(p[0]-x)<10 and abs(p[1]-y)<10: p[3].append((x,y)); break
    else: pts.append([x,y,r,[(x,y)]])
for p in sorted(pts):
    xs=[a for a,b in p[3]]; ys=[b for a,b in p[3]]
    cx=sum(xs)/len(xs); cy=sum(ys)/len(ys)
    print('marker px (%.1f,%.1f) -> RH %.1f %%, sd %.3f m  (n=%d)'%(cx,cy,rh(cx),sd(cy),len(xs)))
