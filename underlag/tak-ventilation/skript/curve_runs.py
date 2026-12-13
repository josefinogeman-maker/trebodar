"""Print dark vertical runs per column inside a plot box, skipping gridline rows/cols.
usage: python3 -I curve_runs.py img x0 y0 x1 y1 step skiprows(comma ranges a-b) skipcols"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L'); px=im.load()
x0,y0,x1,y1,step=map(int,sys.argv[2:7])
def rng(s):
    out=set()
    for p in s.split(','):
        if p: a,b=map(int,p.split('-')); out|=set(range(a,b+1))
    return out
sr=rng(sys.argv[7]); sc=rng(sys.argv[8])
for x in range(x0,x1,step):
    if x in sc: continue
    runs=[];s=None
    for y in range(y0,y1):
        d=px[x,y]<128 and y not in sr
        if d and s is None: s=y
        if not d and s is not None:
            runs.append((s,y-1)); s=None
    if s is not None: runs.append((s,y1-1))
    if runs: print(x,runs)
