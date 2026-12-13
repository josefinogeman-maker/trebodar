import json, sys, urllib.request, os
outdir = sys.argv[1]
base = "https://re.jrc.ec.europa.eu/api/v5_2/PVcalc?lat=58.80&lon=11.18&peakpower=1&loss=14&outputformat=json&raddatabase=PVGIS-SARAH2"
cases = {"SE30": (30,-45), "NW30": (30,135), "S30": (30,0), "Horizontal": (0,0), "SW30":(30,45), "NE30":(30,-135)}
res = {}
for name,(ang,asp) in cases.items():
    url = f"{base}&angle={ang}&aspect={asp}"
    raw = urllib.request.urlopen(url, timeout=60).read()
    with open(os.path.join(outdir, name+".json"), "wb") as f: f.write(raw)
    d = json.loads(raw)
    months = [m["H(i)_m"] for m in d["outputs"]["monthly"]["fixed"]]
    res[name] = (months, d["outputs"]["totals"]["fixed"]["H(i)_y"], url)
print("Case        " + " ".join(f"{m:>6}" for m in ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]) + "   Year  May-Sep")
for n,(m,y,u) in res.items():
    print(f"{n:<11} " + " ".join(f"{v:6.1f}" for v in m) + f" {y:7.1f} {sum(m[4:9]):7.1f}")
for n,(m,y,u) in res.items(): print(n, u)
# monthly mean temperature (ERA5) and horizontal irradiation by year
url = "https://re.jrc.ec.europa.eu/api/v5_2/MRcalc?lat=58.80&lon=11.18&horirrad=1&avtemp=1&outputformat=json&startyear=2010&endyear=2020"
raw = urllib.request.urlopen(url, timeout=60).read()
open(os.path.join(outdir,"MRcalc_temp.json"),"wb").write(raw)
d = json.loads(raw)
from collections import defaultdict
T = defaultdict(list)
for r in d["outputs"]["monthly"]:
    T[r["month"]].append(r["T2m"])
print("ERA5 T2m monthly mean 2010-2020:", [round(sum(v)/len(v),1) for k,v in sorted(T.items())], "annual", round(sum(sum(v)/len(v) for v in T.values())/12,1))
print(url)
