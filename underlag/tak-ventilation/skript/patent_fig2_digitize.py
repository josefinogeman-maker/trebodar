"""Digitise US9719246 Fig.2 markers. usage: python3 -I patent_fig2_digitize.py D1a.png"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L'); px=im.load()
OX,OY=100,1050  # crop offset used for visual approximations
def conv(x,y):
    rh=(x-203)/12.37
    sd=10**(2-(y-1111)/243.67)
    return rh,sd
def refine(cx,cy,r=20):
    sx=sy=n=0
    for x in range(cx-r,cx+r+1):
        for y in range(cy-r,cy+r+1):
            if px[x,y]<128: sx+=x;sy+=y;n+=1
    return (sx/n,sy/n) if n else (cx,cy)
circ=[(272,153),(359,214),(440,283),(750,402),(812,420),(875,427),(893,430),(936,440),(988,684),(1033,700),(1093,718),(1217,790)]
diam=[(272,405),(359,409),(441,431),(551,455),(613,459),(676,494),(812,498),(843,520),(876,551),(893,555),(1033,706)]
for name,pts in (('PA666/EVOH 70/30 (circles)',circ),('Vario PA6 (diamonds)',diam)):
    print(name)
    for (x,y) in pts:
        ax,ay=refine(x+OX,y+OY)
        rh,sd=conv(ax,ay); rh0,sd0=conv(x+OX,y+OY)
        print(f'  RH {rh:5.1f} %  sd {sd:6.2f} m   (visual guess RH {rh0:5.1f} sd {sd0:6.2f})')
