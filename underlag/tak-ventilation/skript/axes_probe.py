"""Find long dark horizontal/vertical lines (frame/gridlines) and dark blobs in a crop.
usage: python3 -I axes_probe.py img x0 y0 x1 y1 [thr]"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L'); px=im.load()
x0,y0,x1,y1=map(int,sys.argv[2:6]); thr=int(sys.argv[6]) if len(sys.argv)>6 else 110
W=x1-x0;H=y1-y0
rows=[sum(1 for x in range(x0,x1) if px[x,y]<thr) for y in range(y0,y1)]
cols=[sum(1 for y in range(y0,y1) if px[x,y]<thr) for x in range(x0,x1)]
print('rows',[(y0+i,v) for i,v in enumerate(rows) if v>0.6*W])
print('cols',[(x0+i,v) for i,v in enumerate(cols) if v>0.6*H])
