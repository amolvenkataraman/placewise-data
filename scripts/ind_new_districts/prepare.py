"""Step 2 of research/ind-new-districts-profile.md: the 56 districts (research/ind-districts.md),
matched to OpenStreetMap's admin_level 5 by folded name, Wikidata (CC0, live SPARQL) for their
seat and sub-districts, and LGD's sub-district counts (measurement only). Writes WORK/new56.json.

    PYTHONPATH=<placewise checkout> uv run --group osm python prepare.py <placewise-data> <LGD districts csv> <LGD subdistricts csv>
"""
import collections, csv, json, pickle, re, sys, unicodedata, urllib.parse, urllib.request

sys.path.insert(0, __import__("os").path.dirname(__file__))
import pip  # noqa: E402
from packbuild.osm.extract import representative_point  # noqa: E402

WORK = "/tmp/indprof"
DATA, LGD_D, LGD_S = sys.argv[1:4]
MANUAL = {"Manendragarh-Chirmiri-Bharatpur(M C B)": 14769062, "Mohla-Manpur-Ambagarh Chouki": 14769065, "Outer North": 21181211}
EXTRA_QID = {"Hansi": "Q137640204", "Changthang": "Q130265766"}  # no OSM district; found by label
LGD_STATE = {"IN-AP": "28", "IN-AR": "12", "IN-AS": "18", "IN-CG": "22", "IN-DL": "7", "IN-GA": "30", "IN-GJ": "24",
             "IN-HR": "6", "IN-KA": "29", "IN-LA": "37", "IN-ML": "17", "IN-MP": "23", "IN-NL": "13", "IN-RJ": "8", "IN-SK": "11"}


def fold(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
    s = re.sub(r"\(.*?\)", "", s.lower().replace("district", ""))
    return re.sub(r"[^a-z0-9]", "", s)


def sparql(q):
    req = urllib.request.Request("https://query.wikidata.org/sparql", data=urllib.parse.urlencode({"query": q, "format": "json"}).encode(),
                                 headers={"User-Agent": "research-script/0.1", "Accept": "application/sparql-results+json"})
    return json.load(urllib.request.urlopen(req, timeout=120))["results"]["bindings"]


sec = open(f"{DATA}/research/ind-districts.md").read().split("## Districts the directory lacks (56)")[1].split("In all:")[0]
rows = [dict(state=m[1], name=m[2], parent=m[3]) for m in re.finditer(r"^\| (IN-[A-Z]{2}) \| (.+?) \| (.+?) \|$", sec, re.M)]
areas = pickle.load(open(f"{WORK}/osm_ind.pkl", "rb"))
states = [(a.tags.get("ISO3166-2", "?"), pip.rings_of(a.polygons)) for a in areas if a.level == 4]
osm = []
for a in areas:
    if a.level == 5:
        lon, lat = representative_point(a.polygons)
        st = next((c for c, rr in states if pip.point_in(rr, lon, lat)), "?")  # AR, JK, LA: no state polygon in the cut
        osm.append(dict(osm_id=a.osm_id, state=st, name=a.tags.get("name"), wikidata=a.tags.get("wikidata"),
                        folds={fold(n) for n in (a.tags.get("name"), a.tags.get("name:en")) if n}))
for r in rows:
    c = [o for o in osm if o["osm_id"] == MANUAL[r["name"]]] if r["name"] in MANUAL else \
        [o for o in osm if o["state"] in (r["state"], "?") and fold(r["name"]) in o["folds"]]
    r.update(osm_id=c[0]["osm_id"], osm_name=c[0]["name"], osm_wikidata=c[0]["wikidata"]) if len(c) == 1 else r.update(osm_id=None)
    r["qid"] = r.get("osm_wikidata") or EXTRA_QID.get(r["name"])
qids = " ".join("wd:" + r["qid"] for r in rows)
main = sparql(f'''SELECT ?item ?itemLabel ?coord ?capLabel ?capcoord ?inception (COUNT(DISTINCT ?sub) AS ?nsub) WHERE {{
  VALUES ?item {{ {qids} }}
  OPTIONAL {{ ?item wdt:P625 ?coord }} OPTIONAL {{ ?item wdt:P571 ?inception }} OPTIONAL {{ ?item wdt:P150 ?sub }}
  OPTIONAL {{ ?item wdt:P36 ?cap . OPTIONAL {{ ?cap wdt:P625 ?capcoord }} ?cap rdfs:label ?capLabel FILTER(lang(?capLabel)="en") }}
  ?item rdfs:label ?itemLabel FILTER(lang(?itemLabel)="en") }} GROUP BY ?item ?itemLabel ?coord ?capLabel ?capcoord ?inception''')
kids = sparql(f'''SELECT ?item ?typeLabel (COUNT(DISTINCT ?c) AS ?n) WHERE {{ VALUES ?item {{ {qids} }}
  ?c wdt:P131 ?item . ?c wdt:P31 ?type . ?type rdfs:label ?typeLabel FILTER(lang(?typeLabel)="en") }} GROUP BY ?item ?typeLabel''')
by, kid = collections.defaultdict(list), collections.defaultdict(dict)
for b in main:
    by[b["item"]["value"].rsplit("/", 1)[1]].append(b)
for b in kids:
    kid[b["item"]["value"].rsplit("/", 1)[1]][b["typeLabel"]["value"]] = int(b["n"]["value"])
SUB = ("tehsil", "mandal", "taluka", "taluk", "subdivision", "circle", "block")
lgd = list(csv.DictReader(open(LGD_D, encoding="utf-8-sig")))
nsub = collections.Counter(s["District Code"] for s in csv.DictReader(open(LGD_S, encoding="utf-8-sig")))
for r in rows:
    bs = by.get(r["qid"], [])
    r["wd"] = dict(coord=next((b["coord"]["value"] for b in bs if "coord" in b), None),
                   hq=sorted({b["capLabel"]["value"] for b in bs if "capLabel" in b}),
                   hq_coord=next((b["capcoord"]["value"] for b in bs if "capcoord" in b), None),
                   nsub=max((int(b["nsub"]["value"]) for b in bs), default=0),
                   inception=next((b["inception"]["value"][:10] for b in bs if "inception" in b), None),
                   p131_children=kid.get(r["qid"], {}),
                   p131_subdistricts=sum(v for k, v in kid.get(r["qid"], {}).items()
                                         if any(s in k.lower() for s in SUB) and "revenue division" not in k))
    c = [x for x in lgd if x["State Code"] == LGD_STATE[r["state"]] and fold(x["District Name(In English)"]) == fold(r["name"])]
    r["lgd_code"] = c[0]["District Code"] if len(c) == 1 else None
    r["lgd_subdistricts"] = nsub[r["lgd_code"]] if r["lgd_code"] else None
json.dump(rows, open(f"{WORK}/new56.json", "w"), indent=0, ensure_ascii=False)
print(sum(1 for r in rows if r["osm_id"]), "of", len(rows), "matched in OpenStreetMap")
