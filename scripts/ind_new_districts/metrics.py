import json, numpy as np, collections
z = np.load("/tmp/indprof/cells.npz")
pop, area, pin_of, new_of = z["pop"], z["area"], z["pin_of"], z["new_of"]
P = json.load(open("/tmp/indprof/pins.json"))
new = json.load(open("/tmp/indprof/new56.json"))
npin = len(P["pincode"])
dist = np.array(P["district"] + [""])  # index -1 -> ""
dist_of = dist[pin_of]
india = pin_of >= 0
tot_pop = float(pop[india].sum())
print("India pop in PIN areas", tot_pop)
# per PIN totals
pin_pop = np.bincount(pin_of[india], weights=pop[india], minlength=npin)
pin_area = np.bincount(pin_of[india], weights=area[india], minlength=npin)
K = len(new)
# PIN x new-district matrix (pop, area) for cells in a new district
m = india & (new_of >= 0)
key = pin_of[m].astype(np.int64) * K + new_of[m]
pp = collections.Counter(); pa = collections.Counter()
for k, p, a in zip(key, pop[m], area[m]):
    pp[k] += p; pa[k] += a
# plurality assignment per PIN: new district k if its people there exceed the rest of the PIN
share_pop = collections.defaultdict(dict); share_area = collections.defaultdict(dict)
for k in pa:
    i, d = divmod(k, K)
    share_pop[i][d] = pp[k]; share_area[i][d] = pa[k]
assign = np.full(npin, -1)
for i in share_area:
    tp, ta = pin_pop[i], pin_area[i]
    rest_p = tp - sum(share_pop[i].values()); rest_a = ta - sum(share_area[i].values())
    if tp > 0:
        best = max(share_pop[i], key=share_pop[i].get)
        if share_pop[i][best] > rest_p and all(share_pop[i][best] >= v for v in share_pop[i].values()):
            assign[i] = best
    else:
        best = max(share_area[i], key=share_area[i].get)
        if share_area[i][best] > rest_a:
            assign[i] = best
lab_osm = np.where(m, new_of, -1)
lab_pin = np.where(india, assign[np.clip(pin_of, 0, None)], -1)
out = []
for k, r in enumerate(new):
    inD = india & (new_of == k)
    if not inD.any():
        out.append(dict(name=r["name"], state=r["state"], measured=False)); continue
    p, a = float(pop[inD].sum()), float(area[inD].sum())
    # parents: India Post districts of the people inside
    par = collections.Counter()
    for d, q in zip(dist_of[inD], pop[inD]): par[d] += q
    parents = [(d, q / p) for d, q in par.most_common() if p and q / p >= 0.01]
    # PIN areas touching D: classify by share of the PIN's land inside D
    touch = [i for i in share_area if k in share_area[i]]
    parent_ids = {d for d, _ in parents}
    parent_pins = [i for i in range(npin) if P["district"][i] in parent_ids]
    def cls(i):
        s = share_area[i].get(k, 0.0) / pin_area[i] if pin_area[i] else 0.0
        return "inside" if s >= 0.95 else ("outside" if s <= 0.05 else "cut")
    c_touch = collections.Counter(cls(i) for i in touch)
    c_parent = collections.Counter(cls(i) if i in share_area else "outside" for i in parent_pins)
    cut_pins = [i for i in touch if cls(i) == "cut"]
    # majority rule error for D: people in D answered elsewhere + people outside D answered D
    miss = float(pop[inD & (lab_pin != k)].sum())
    extra = float(pop[india & (lab_pin == k) & (new_of != k)].sum())
    out.append(dict(name=r["name"], state=r["state"], measured=True, pop=p, area_km2=a,
        parents=[(d, round(s, 4)) for d, s in parents], pins_touching=len(touch),
        touch=dict(c_touch), parent_pins=len(parent_pins), parent_cls=dict(c_parent),
        people_in_cut_pins=float(sum(pin_pop[i] for i in cut_pins)),
        majority_pins=int((assign == k).sum()), miss=miss, extra=extra, wrong=miss + extra,
        wrong_share=(miss + extra) / p if p else None))
tot_new = sum(o["pop"] for o in out if o["measured"])
wrong = sum(o["wrong"] for o in out if o["measured"])
summary = dict(india_pop=tot_pop, new_pop=tot_new, new_share=tot_new / tot_pop, majority_wrong=wrong,
    majority_wrong_share_of_new=wrong / tot_new, pins_reassigned=int((assign >= 0).sum()),
    unassigned_pop_in_new=float(pop[m & (lab_pin == -1)].sum()))
json.dump(dict(summary=summary, districts=out), open("/tmp/indprof/profile.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
for o in out:
    if o["measured"]:
        print(f'{o["state"]} {o["name"][:26]:26} pop={o["pop"]/1e6:6.3f}M area={o["area_km2"]:8.0f} parents={[(d.split(":")[-1],s) for d,s in o["parents"]]} touch={o["touch"]} parent={o["parent_cls"]} wrong={o["wrong_share"]:.3f}')
    else: print(o["state"], o["name"], "not measured")
