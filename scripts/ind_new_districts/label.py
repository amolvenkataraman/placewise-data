"""Label India's 1 km GHS-POP cells with their PIN area (India Post) and the OSM new district."""
import json, pickle, sys, time
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__))
import pip
from packbuild.coverage import grid
from packbuild.sources.ind import indiapost
from packbuild.ind import districts as ind_districts, names as ind_names
from packbuild.regions_layer import feature_rings

A = "/var/mnt/scratch/dev/placewise-work/raw"
t = time.time()
pins = indiapost.pincodes(f"{A}/indiapost-pincode-boundary/2026-12-15/boundary_mirror/All_India_pincode_Boundary-19312.geojson",
                          f"{A}/indiapost-pincode-directory/2026-12-15/directory_mirror/pincode.csv")
c = pins.columns
rings = [feature_rings([f]) for f in pins.features]
a = ind_districts.assign(c["pincode"], rings, list(zip(c["district"], c["state_code"], strict=True)), ind_names.load())
print("pins", len(rings), time.time() - t, flush=True)
lat, lon, pop, area = [], [], [], []
for b in grid.blocks(grid.open_grid(f"{A}/ghsl-pop/2026-12-15/pop/GHS_POP_E2020_GLOBE_R2023A_54009_1000_V1_0.zip"), 1):
    k = (b.lat > 6) & (b.lat < 37.5) & (b.lon > 68) & (b.lon < 98)
    if k.any():
        lat.append(b.lat[k]); lon.append(b.lon[k]); pop.append(b.population[k]); area.append(b.area[k])
lat, lon, pop, area = map(np.concatenate, (lat, lon, pop, area))
G = pip.Grid(lat, lon)
pop, area = pop[G.order], area[G.order]
print("cells", len(lat), time.time() - t, flush=True)
pin_of = np.full(len(pop), -1, dtype=np.int32)
for i, rr in enumerate(rings):
    pin_of[G.inside([pip.closed(r) for r in rr])] = i
    if i % 2000 == 0:
        print(i, time.time() - t, flush=True)
osm = pickle.load(open("/tmp/indprof/osm_ind.pkl", "rb"))
byid = {x.osm_id: x for x in osm}
new = json.load(open("/tmp/indprof/new56.json"))
HANSI = (19978141, 19978142, 19978143)  # OSM tehsils Hansi, Narnaund, Bass (approximation)
new_of = np.full(len(pop), -1, dtype=np.int16)
for k, r in enumerate(new):
    if r.get("osm_id"):
        polys = byid[r["osm_id"]].polygons
    elif r["name"] == "Hansi":
        polys = [p for i in HANSI for p in byid[i].polygons]
    else:
        continue
    new_of[G.inside(pip.rings_of(polys))] = k
np.savez("/tmp/indprof/cells.npz", lat=G.lat, lon=G.lon, pop=pop, area=area, pin_of=pin_of, new_of=new_of)
json.dump({"pincode": c["pincode"], "district": a.district, "state": a.state, "dir_district": c["district"]},
          open("/tmp/indprof/pins.json", "w"))
print("done", time.time() - t)
