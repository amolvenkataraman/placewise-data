import json, pickle, sys, re
sys.path.insert(0, __import__("os").path.dirname(__file__))
import pip
osm = {a.osm_id: a for a in pickle.load(open("/tmp/indprof/osm_ind.pkl", "rb"))}
new = json.load(open("/tmp/indprof/new56.json"))
for r in new:
    w = r["wd"]; pt = w.get("hq_coord") or w.get("coord")
    src = "hq" if w.get("hq_coord") else ("item" if w.get("coord") else None)
    r["hq_check"] = None
    if pt and r.get("osm_id"):
        lon, lat = map(float, re.findall(r"[-\d.]+", pt))
        r["hq_check"] = [src, pip.point_in(pip.rings_of(osm[r["osm_id"]].polygons), lon, lat)]
    print(r["name"][:30], r["hq_check"])
json.dump(new, open("/tmp/indprof/new56.json", "w"), indent=0, ensure_ascii=False)
