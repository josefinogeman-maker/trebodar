"""Convert yellow-curve centre points (/tmp/yel.json from yellow_curve.py) of the Isover SE
'Ånggenomgångsmotstånd' chart (KM Duplex UV, via Georgsdottir 2012 Fig.10) to Z and sd.
Axis calibration from gridlines: x 0%->116.5 px, 100%->552.5 px; y Z=0 ->202.5 px, 200000 ->42.5 px.
sd = Z * 25e-6 m (Isover's own conversion: Z 200e3 s/m <-> sd 5 m)."""
import json
pts=[p for p in json.load(open('/tmp/yel.json')) if p[0]>=120 and p[3]-p[2]<15]
rh=lambda x:(x-116.5)/436*100
Z=lambda y:(202.5-y)/160*200000
print('RH range %.1f-%.1f'%(rh(pts[0][0]),rh(pts[-1][0])))
for target in [15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90]:
    c=[p for p in pts if abs(rh(p[0])-target)<0.6]
    if not c: continue
    y=sum(p[1] for p in c)/len(c)
    z=Z(y); print('RH %2d  Z %7.0f s/m  sd %.2f m  (band %d px)'%(target,z,z*25e-6,max(p[3]-p[2] for p in c)))
