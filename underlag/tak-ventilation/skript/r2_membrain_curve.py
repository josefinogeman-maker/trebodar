"""Digitise blue MemBrain curve, CertainTeed 'MemBrain Technical Notes' p.13 (rendered 200 dpi, crop offset 80,850).
Calibration (crop px): x 0%->112, 100%->630; y 0 perm->432, 40 perm->24. Converts US perm -> sd [m]:
sd = delta_air / W ; delta_air(23C) ~ 1.95e-10 kg/(m s Pa); 1 US perm = 57.2e-12 kg/(m2 s Pa) -> sd = 3.41/perm."""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB').crop((80,850,760,1360)); px=im.load(); W,H=im.size
def blue(c): return c[2]>150 and c[0]<60 and 90<c[1]<160
rh=lambda x:(x-112)/518*100; perm=lambda y:(432-y)/408*40
for t in range(10,96,5):
    x=int(round(112+t*5.18))
    ys=[y for y in range(20,430) if blue(px[x,y])]
    # skip gridline columns (vertical blue lines are lighter); use pixels forming the thick curve
    ys=[y for y in ys if sum(1 for dx in (-3,3) if blue(px[x+dx,y]) or any(blue(px[x+dx,y+dy]) for dy in range(-6,7)))==2]
    if not ys: continue
    # take run nearest bottom-left consistent band: choose cluster with most pixels
    runs=[];s=ys[0];p=ys[0]
    for y in ys[1:]:
        if y!=p+1: runs.append((s,p)); s=y
        p=y
    runs.append((s,p)); r=max(runs,key=lambda a:a[1]-a[0])
    yc=(r[0]+r[1])/2; P=max(perm(yc),0.01)
    print('RH %2d  perm %.2f  sd %.2f m  run %s'%(t,P,3.41/P,r))
