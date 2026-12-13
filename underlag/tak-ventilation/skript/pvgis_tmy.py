import json, sys, urllib.request, os
outdir=sys.argv[1]
url="https://re.jrc.ec.europa.eu/api/v5_2/tmy?lat=58.80&lon=11.18&outputformat=json"
raw=urllib.request.urlopen(url,timeout=90).read()
open(os.path.join(outdir,"tmy.json"),"wb").write(raw)
d=json.loads(raw); rows=d["outputs"]["tmy_hourly"]
from collections import defaultdict
agg=defaultdict(lambda: defaultdict(list))
sig=5.67e-8
for r in rows:
    m=int(r["time(UTC)"][4:6])
    T=r["T2m"]; IR=r["IR(h)"]
    if IR<=0: continue
    Tsky=(IR/sig)**0.25-273.15
    agg[m]["T"].append(T); agg[m]["RH"].append(r["RH"]); agg[m]["WS"].append(r["WS10m"])
    agg[m]["dT"].append(T-Tsky)
    night = r["G(h)"]==0
    if night:
        agg[m]["dTn"].append(T-Tsky)
        agg[m]["clear"].append(1 if T-Tsky>15 else 0)
print("month  T  RH  WS10  mean(Ta-Tsky) night(Ta-Tsky) frac_night_hours_with_Ta-Tsky>15K")
allv=defaultdict(list)
for m in range(1,13):
    a=agg[m]; f=lambda k: sum(a[k])/len(a[k])
    print(m, round(f("T"),1), round(f("RH")), round(f("WS"),1), round(f("dT"),1), round(f("dTn"),1), round(f("clear"),2))
    for k in a: allv[k]+=a[k]
print("year", *[round(sum(allv[k])/len(allv[k]),2) for k in ["T","RH","WS","dT","dTn","clear"]])
print("months used:", d["outputs"].get("months_selected"))
print(url)
