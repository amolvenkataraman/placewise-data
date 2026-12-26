---
updates: continuous
---

# openstreetmap: OpenStreetMap (country extracts by OpenStreetMap France and Geofabrik)

## What it is

The OpenStreetMap database, as country extracts in the OSM PBF format: every node, way and
relation inside a country's polygon, as of the extract's replication timestamp. placewise uses its
administrative boundaries (`boundary=administrative` relations, admin_level 4 to 9) and its places
(`place=city|town|village|hamlet|suburb|quarter|neighbourhood` nodes), with their `name` and
`name:<lang>` tags. Registered for the OpenStreetMap study (data#10, `../osm-sa-study.md`), where it
is measured beside the attribution-only sources. Since the maintainer's decision of 2026-12-16
(`../osm-sa-study.md`, "Decision") it also feeds the **opt-in share-alike packs** (`chn-sa`, `ind-sa`,
`rus-sa`, `dza-sa`, `world-country-sa`; placewise's `packbuild/osm/sa.py`), and no other pack.

## Where it comes from

- Landing page: https://www.openstreetmap.org/ (copyright and licence:
  https://www.openstreetmap.org/copyright).
- Extracts, not the planet. The planet file (some 85 GB) and its history are never fetched.
  - OpenStreetMap France, https://download.openstreetmap.fr/extracts/ (daily, cut by polygon;
    `<region>.state.txt` gives the replication timestamp: `china.state.txt` read
    `timestamp=2026-12-15T00:31:47Z`), wherever it has the country. It served 20 MB/s here.
  - Geofabrik, https://download.geofabrik.de/ (daily), for the countries OpenStreetMap France does
    not cut (Taiwan, Iran, Jordan, Albania, Kosovo, Turkmenistan, Cuba, Tajikistan, South Korea).
    It served 0.5-0.8 MB/s per connection, so the large countries come from OpenStreetMap France.
  - The US as OpenStreetMap France's four census regions (`us-midwest`, `us-northeast`, `us-south`,
    `us-west`); neither host serves the whole US at a usable speed.
- The registry's downloads (`src/placewise/sources/coverage.json` in placewise), one per extract:
  `chn`, `hkg`, `mac`, `twn` (the China family); `rus`, `irn`, `dza`, `are`, `isr_pse`, `jor`, `geo`,
  `alb`, `kos`, `nic`, `tkm` (no licensable admin 2: `../admin2-sources.md`); `mar`, `cub`, `tjk`
  (admin 2 publish-blocked: COD-AB provenance); `kor`, `bra`, `mex` (large markets); `ind`, `jpn`,
  `deu`, `fra`, `can` and the four US regions (large markets with a national reference for the
  quality check). 30 files, 48.5 GB (45.2 GiB) in the archive, inside the study's 60 GB budget.

## Terms

Registry licence id: `ODbL-1.0` (family share-alike; [analysis](../licences/ODbL-1.0.md)). Registry
credit line: "© OpenStreetMap contributors, https://www.openstreetmap.org/copyright. Contains
information from OpenStreetMap (https://www.openstreetmap.org/), which is made available here under
the Open Database License (ODbL): https://opendatacommons.org/licenses/odbl/1-0/". The registry's
`derived_database` (the offer ODbL 4.6 requires) points at the recipe, placewise's
`packbuild/osm`.

> OpenStreetMap is open data, licensed under the Open Data Commons Open Database License (ODbL) by
> the OpenStreetMap Foundation (OSMF). In summary: You are free to copy, distribute, transmit and
> adapt our data, as long as you credit OpenStreetMap and its contributors. If you alter or build
> upon our data, you may distribute the result only under the same license.

> Where you use OpenStreetMap data, you are required to do the following two things: Provide
> credit to OpenStreetMap by displaying our attribution notice. Make clear that the data is
> available under the Open Database License.

> If you are distributing OSM in data form, please name and link directly to the license(s).

https://www.openstreetmap.org/copyright (retrieved 2026-12-15). Individual contents are under the
Database Contents License 1.0 (DbCL), which grants the same rights for the contents as the ODbL
for the database.

The hosts add no terms of their own. Geofabrik's pages: "Data processed by Geofabrik GmbH and
created by OpenStreetMap Contributors | License: ODbL 1.0"
(https://download.geofabrik.de/asia/taiwan.html, retrieved 2026-12-15). OpenStreetMap France's
download host is a plain index of the extracts.

The copyright page also lists the open data imported into OpenStreetMap (StatCan and NRCan for
Canada, Geoscape for Australia, and others). Those sources' notices travel with a `-sa` pack's
ATTRIBUTION.md as OSMF's own page lists them.

## Coverage

The extracts' administrative relations and places, per country, are counted in
`../../coverage/computed/osm-sa-study.json` (`osm_admin_levels` per country; the `-sa` study packs'
features). admin_level means different things per country; placewise's `packbuild/osm/levels.py`
maps them to placewise's admin 2 and 3 after the OpenStreetMap wiki's table, checked against the
measured coverage of every level (`osm_levels`).

## Quirks and how packbuild uses it

- `packbuild.osm.extract.cut` keeps the administrative relations and the place nodes and every way
  and node they use (pyosmium's BackReferenceWriter, as `osmium tags-filter`): a 1.8 GB China
  extract becomes 74 MB. The cut is a derived file in packbuild's cache, never in the archive.
  libosmium assembles each relation into a multipolygon; a relation the extract's polygon cuts
  through does not assemble and is skipped (only units on the country's edge).
- Each unit and place is given to the country the engine answers at a point inside it (Natural
  Earth, de facto), so the China extract's Hong Kong and Macao units count for HK and MO.
- `name=*` is OpenStreetMap's name in the local language(s) ("the primary name: in general, the
  most prominent signposted name or the most common name in the local language(s)",
  https://wiki.openstreetmap.org/wiki/Key:name, retrieved 2026-12-15); the study counts it as a local
  name, and `name:en` as English.
- `packbuild.osm.sa` leaves out a unit OpenStreetMap tags `claimed_by` a country other than the
  one the engine answers de facto there. Russia's extract holds Crimea twice: Russia's municipal
  units (`claimed_by=RU`, `disputed_by=UA`) and Ukraine's raions (`claimed_by=UA`,
  `disputed_by=RU`, with `katotth` codes); only the Russian ones ship in `rus-sa`, and the worldview
  tables keep them out of every view that reports Crimea in Ukraine (decision 0014).
- In archive mode packbuild's cache must be on the archive's file system: archive.link hard-links
  the archived file into the cache and copies it where it cannot (set `$PACKBUILD_CACHE`).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `alb/albania-latest.osm.pbf` | 2026-12-15 | 54,763,857 | `c5045f9f267bb12eac126527b72ec1f7cd91702ef8dc5ac171ba1ea61dcb8430` | yes |
| `are/united_arab_emirates.osm.pbf` | 2026-12-15 | 88,341,229 | `8853e005de563ab2422d2ad932717a1631d2ac51bf03257b1bfe81588beeb9ff` | yes |
| `bra/brazil.osm.pbf` | 2026-12-15 | 2,360,038,515 | `88f9178c86ea7e122d500d952d7c47525c9ecdd084f385cf77592a7695b8a445` | yes |
| `can/canada.osm.pbf` | 2026-12-15 | 6,648,228,660 | `72201ba5835fcd75ef2452cec4ac5e65719b233ddf497cae30b2c953f4a78755` | yes |
| `chn/china.osm.pbf` | 2026-12-15 | 1,820,084,763 | `4fb1684267bdb73b9b987c3ac9bb677ed3c7eb45f32154151aa30db37f3a80e0` | yes |
| `cub/cuba-latest.osm.pbf` | 2026-12-15 | 63,688,373 | `e61f6de8e3937f65493cce083993633a3faac1877900ee16051a1cd10e88b031` | yes |
| `deu/germany.osm.pbf` | 2026-12-15 | 5,958,611,581 | `457d6fa21c9d39505850718f0d75ae1ad29af9be28efd8ce5a0fb4a3868b8645` | yes |
| `dza/algeria.osm.pbf` | 2026-12-15 | 327,289,520 | `c2acbccf72a7ae9bc0133c9ee8e796a309fd454e8fa7642dcfbb5ebbcc24b551` | yes |
| `fra/france.osm.pbf` | 2026-12-15 | 5,918,655,579 | `9fb7eeed1cb5f7ab9c3801b0804524c6f49bff5dcbaa043d222cadc229b3faa1` | yes |
| `geo/georgia.osm.pbf` | 2026-12-15 | 115,373,074 | `ab0b44ae4a2c9b1d930a387d9765651cd17a2e595c6f3f980c59255ea5ebea28` | yes |
| `hkg/hong_kong.osm.pbf` | 2026-12-15 | 44,176,279 | `688dc8cb73f8cc5dcf131306f003a04570d5282b57ef0e891901258c30e713d2` | yes |
| `ind/india.osm.pbf` | 2026-12-15 | 1,988,402,132 | `7938e8205c75e9cf74913ca1fc1d5f95b420edfae9cb0409088c3d8184e21721` | yes |
| `irn/iran-latest.osm.pbf` | 2026-12-15 | 230,554,799 | `c44b4cead44d8fd471472e44f06c9711fc02a47ea0466290cd68c7c9c3e559da` | yes |
| `isr_pse/israel_and_palestine.osm.pbf` | 2026-12-15 | 154,296,280 | `7ec4ae4a4b4e0eaf409eaa9c71debe03fd86eaa895eac5024fcef43970cb66dc` | yes |
| `jor/jordan-latest.osm.pbf` | 2026-12-15 | 32,001,829 | `9a20a2830246fbe138196fe63df13d6d31c5379e972b61a18619faf7579687f7` | yes |
| `jpn/japan.osm.pbf` | 2026-12-15 | 2,909,397,567 | `c280f694a17bda3b27a5834fd91be21a32931c4731c96f190bae12b1ee8f6d64` | yes |
| `kor/south-korea-latest.osm.pbf` | 2026-12-15 | 294,184,832 | `0d86b774da1f7847977c7499ef9d01450e8742e12022f75070e77b997612acbf` | yes |
| `kos/kosovo-latest.osm.pbf` | 2026-12-15 | 30,945,278 | `73ed3df5835ccb3e372a9b0c53999321ee5bf3a147949b941965aae3457bbfd9` | yes |
| `mac/macau.osm.pbf` | 2026-12-15 | 3,662,818 | `d8668b20ebe33a283077522c9ac8aaa3c142ae0851eecd4d46484ed3f19caeb7` | yes |
| `mar/morocco.osm.pbf` | 2026-12-15 | 277,788,125 | `cef59ee3754be9093f8612ff9e77227d62ea9fd706bf8c6594543b4e4e7e9397` | yes |
| `mex/mexico.osm.pbf` | 2026-12-15 | 761,405,038 | `f933ec8d38951d863f16c22fd6e7e336c441be4d46ccae479bd5f978225ce6ba` | yes |
| `nic/nicaragua.osm.pbf` | 2026-12-15 | 67,981,743 | `5cc14db969df787014e184fdc83def0f25b05eb4f4316148a55816aceb2ef1c2` | yes |
| `rus/russia.osm.pbf` | 2026-12-15 | 4,676,608,097 | `fe751b6790b5f7236a7ba69d117909083c9564d538d93ad923eb6c961cbf9a95` | yes |
| `tjk/tajikistan-latest.osm.pbf` | 2026-12-15 | 48,795,848 | `9793b27180eecb2db34881030f7c259515e12598305d146d5257dccb9ad867f4` | yes |
| `tkm/turkmenistan-latest.osm.pbf` | 2026-12-15 | 25,254,503 | `2cf7dcc50eaa49c37c807800042676f6264b63df714f957fd52c16e15cd3e84c` | yes |
| `twn/taiwan-latest.osm.pbf` | 2026-12-15 | 334,682,648 | `2f2a4e33350f2a802d136758198cef18b9e07a7f10bc373a20775addc9bf2370` | yes |
| `usa_midwest/us-midwest.osm.pbf` | 2026-12-15 | 2,826,409,098 | `c5f81c1344a044cae0f213ca7da1c9870b65c8c684c338963ce52d62272ba242` | yes |
| `usa_northeast/us-northeast.osm.pbf` | 2026-12-15 | 2,007,111,180 | `51677016666a42ff1b8306c58afdff48bb8fb86eed399cb8ea78669caeac0829` | yes |
| `usa_south/us-south.osm.pbf` | 2026-12-15 | 4,635,720,124 | `634cb4db7ac3bd90c70ee37b5ebb7238a056b66815f31c75325fb15c907c7320` | yes |
| `usa_west/us-west.osm.pbf` | 2026-12-15 | 3,802,789,310 | `684d352aa9eb85acd024aa7648a35601075818dda6ce5e55855a7c62f3939cd5` | yes |
<!-- lock:end -->
