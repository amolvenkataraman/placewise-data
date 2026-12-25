# statistik-austria-gemeinden: Gliederung Österreichs in Gemeinden 2021, Statistik Austria

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Statistik Austria. The borders of the 2,095 Gemeinden on 1 January 2021.

## Where it comes from

- Publisher's page: https://data.statistik.gv.at/web/meta.jsp?dataset=OGDEXT_GEM_1 (opened 2026-12-25)
- The file read is a copy on GitHub, ginseng666/GeoJSON-TopoJSON-Austria at commit
  `81df08cced08b02a873f6375e17424e053a99ac0` (2021-08-18), `2021/simplified-95/gemeinden_95_geo.json`, simplified by its
  author to 5% of the vertices.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). The publisher's page (read 2026-12-25):

> Lizenz Creative Commons Namensnennung 4.0 International

The copy's README asks for its author too: "All files CC BY 4.0, Flooh Perlot", "Original file 2021: CC BY 4.0 Statistik
Austria - data.statistik.gv.at". The registry's credit names both.

## Upstream

Statistik Austria. The copy was compared with COD-AB's file of 2024: the same 2,093 units after the one merger, and the same
Gemeinde at 97.3% of 39,985 places; the rest lie beside a border, where the simplified line differs.

## Coverage

All of Austria.

## Quirks and how packbuild uses it

- `aut-municipal` shows the Gemeinden as towns; `aut-states` joins them into Länder by the first digit of their number.
- Vienna is one unit: the 23 districts drawn over it are left out.
- Matrei am Brenner is made from its three former Gemeinden, which joined on 1 January 2022.
- The publisher's newer files may be had from its own service; the network here allows only its web page.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `gemeinden/gemeinden_95_geo.json` | 2026-12-25 | 9,698,971 | `bc9aefd4c0c08920107b5bbcab1eebff2c027812ee444b64387caf33317cd5ae` | yes |
<!-- lock:end -->
