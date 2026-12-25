# eea-natda: Nationally designated areas for public access (vector data), July 2026

## What it is

The European Environment Agency's inventory of nationally designated protected areas (NatDA,
formerly CDDA), public version 24 (2026), titled "Nationally designated areas for public access
(vector data) - July 2026", DOI 10.2909/028003e7-7585-4d69-92fc-7f81e0cc2340, issued 2026-07-10.
It is what the 38 Eionet countries report, and the official European source behind the World
Database on Protected Areas (WDPA).

## Where it comes from

- Landing page (EEA SDI catalogue):
  https://sdi.eea.europa.eu/catalogue/srv/eng/catalog.search#/metadata/028003e7-7585-4d69-92fc-7f81e0cc2340
  (the DOI resolves to the catalogue's API record).
- Download packbuild uses: `sites`:
  https://sdi.eea.europa.eu/datashare/public.php/dav/files/8ribwpg4cZNkC3T/NatDA_2026_v01_public_EuropeEPSG3035.gpkg
  (the continental-Europe GeoPackage, about 1.7 GB, EPSG:3035).

On 2026-12-15 the whole `sdi.eea.europa.eu` host answered HTTP 503 with a page headed "Temporary
disruption to European Environment Agency online services", and the Internet Archive was also
offline. The metadata below was therefore read from the copy of the SDI record harvested by the
European data portal (catalogue `eea-sdi`, record modified 2026-11-15):
https://data.europa.eu/api/hub/repo/datasets/028003e7-7585-4d69-92fc-7f81e0cc2340.ttl and
https://data.europa.eu/api/hub/search/datasets/028003e7-7585-4d69-92fc-7f81e0cc2340. The
download link could not be checked. The host was still down later on 2026-12-15, the same
outage page for the GeoPackage URL, the share page (`/datashare/s/8ribwpg4cZNkC3T`) and the
catalogue. That is an outage, not a browser check: the file is a plain Nextcloud WebDAV GET, so it
needs no browser recipe, only `python -m packbuild.sources fetch eea-natda` once the host is back.
On 2026-12-25 it still answered 503 with the same page.

While it is down, packbuild reads the outlines from placewise's own 2026.11.1 pack, which was built from
this file (`published_pack`, https://github.com/amolvenkataraman/placewise-data/releases/tag/2026.11.1;
[0071](../../decisions/0071-eur-parks-carried-over.pkl), proposed).

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "European Environment Agency (EEA),
Nationally designated areas for public access (vector data) - July 2026,
https://doi.org/10.2909/028003e7-7585-4d69-92fc-7f81e0cc2340 (CC BY 4.0)". The terms support both.

> License CC-BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Copyright holder: European
> Environment Agency (EEA).

The record's `dct:license` on the dataset and each distribution, in the European data portal's
harvest of the EEA SDI record,
https://data.europa.eu/api/hub/repo/datasets/028003e7-7585-4d69-92fc-7f81e0cc2340.ttl (retrieved
2026-12-15; the same text as the registry quotes from the SDI record). Access rights:
`LimitationsOnPublicAccess/noLimitations`.

The DOI's DataCite metadata (https://api.datacite.org/dois/10.2909/028003e7-7585-4d69-92fc-7f81e0cc2340,
retrieved 2026-12-15) confirms the title and year but has an empty `rightsList`.

The EEA's general reuse policy:

> Unless otherwise indicated, the European Environment Agency (EEA) is the owner of copyrights and
> database rights in this website and its contents, and EEA materials are published under the CC-BY
> license. [...] Information, documents and material available on this website and for which the
> EEA holds the rights of use are public and may be re-used without prior permission, free of
> charge, for commercial or non-commercial purposes, provided that the EEA is always acknowledged as
> the original source of the material and that the original meaning or message of the content is
> not distorted. Such acknowledgment must be included in each copy of the material.

> The re-use of certain data may be subject to different conditions, and if so the item concerned
> is accompanied by a copyright mark or other mention of the specific conditions relating to it.

> The above-mentioned permissions do not apply to content supplied by third parties. Therefore, for
> material where the copyright lies with a third party, one should consult the accompanying notice
> and seek permission for reproduction directly from the copyright holder.

https://www.eea.europa.eu/en/legal-notice (retrieved 2026-12-15)

Points to note:

- The dataset-specific licence (CC BY 4.0, EEA as copyright holder) governs. The legal notice's
  "original meaning or message [...] not distorted" wording is a general website term; CC BY 4.0
  has no such condition, and placewise's use (outlines simplified to 10 m, names) does not distort
  the data's meaning in any case.
- The sites are reported by national authorities, but the record names the EEA as copyright
  holder and the EEA withholds from the public version the sites it has no permission to
  distribute, so the third-party paragraph does not bite on the public version.

- **Checked again on 2026-12-25, not first hand.** The EEA's pages, the European data portal and the
  Internet Archive could not be opened from the build machine. A search engine's copy of the SDI record
  gives the same licence line for the July 2026 edition, and its copy of the legal notice the same CC-BY
  policy. It also shows the May 2024 edition's record
  (https://sdi.eea.europa.eu/catalogue/datahub/api/records/616ef48f-7196-4e30-b201-6c97808fa68a)
  naming several national agencies as copyright holders beside the EEA. Someone should open the July
  2026 record once and see whether it does too.

## Coverage

The 38 Eionet countries (EU 27 plus Iceland, Liechtenstein, Norway, Switzerland, Türkiye and the
Western Balkans, Kosovo included), continental Europe only in the EPSG:3035 file (overseas
entities are in the separate `NatDA_2026_v01_public` file). The record says:

> The EEA does not have permission to distribute some or all sites reported by Estonia, Ireland and
> Türkiye.

(record description, data.europa.eu, retrieved 2026-12-15). Türkiye has no sites in the public
version, and the United Kingdom is absent since 2021. Vintage: July 2026, version 24.

## Quirks and how packbuild uses it

From the registry (`sources/parks.json`):

- Feeds `eur-parks/parks_national`, `parks_state` and `parks_regional`.
- The GeoPackage is read with sqlite3 and unprojected by `packbuild/projection.py` (ETRS89 used as
  WGS84); its ProtectedSite outlines are joined to DesignatedArea and DesignationType and
  simplified to 10 m.
- Each new version has a new catalogue record and share link (look up "Nationally designated areas
  for public access (vector data)").
- Ids are `eea:<natDAId>` (the site code, which is also its WDPA id); names are the national ones
  as reported, English where Wikidata has an English label for the WDPA id (`wikidata`).
- Natura 2000 is not used: it repeats these sites under habitat names.
- WDPA itself is in `DENIED_SOURCES`; this is the EEA's own release, under its own licence.

- `published_pack` is read by `packbuild.parks eur --from-pack`: the same rows, with nine names whose
  accents were garbled repaired. Its English names are Wikidata's (CC0).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `published_pack/eur-parks-2026.11.1.tar.xz` | 2026-12-25 | 19,756,500 | `7f4ee0df405eddfd39a2c03c303674de77d54f2fd63a1ecfd6bbf94362bbca4d` | yes |
| `sites/NatDA_2026_v01_public_EuropeEPSG3035.gpkg` | - | - | - | no |
<!-- lock:end -->
