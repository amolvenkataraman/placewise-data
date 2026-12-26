---
updates: irregular
---

# geoboundaries-igo: geoBoundaries gbOpen, boundaries under CC BY 3.0 IGO

## What it is

Three geoBoundaries gbOpen ADM2 files (build of 2 November 2026) whose stated licence is CC BY 3.0
IGO and whose upstream is an older OCHA Common Operational Dataset on HDX. They are the best
licensable admin 2 for their countries, where OCHA's current COD-AB cannot be used
(`research/admin2-sources.md`):

| Key | Country | Units | Upstream (geoBoundaries `boundarySource`, `licenseSource`) | Why not COD-AB |
|---|---|---|---|---|
| `egy_adm2` | Egypt | 365 (kism / markaz) | OCHA ROMENA/HDX, CAPMAS; https://data.humdata.org/dataset/egypt-administrative-boundaries-levels-0-3 | today's COD-AB EGY gives "CAPMAS; SALB": UN SALB's terms are refused |
| `uzb_adm2` | Uzbekistan | 193 drawn (199 listed) | OCHA ROCCA; https://data.humdata.org/dataset/ubbekistan-update | today's COD-AB UZB is an FAO contribution citing only "HDX COD-AB (OCHA)" (provenance flagged) |
| `cpv_adm2` | Cabo Verde | 32 municipalities | OCHA ROWCA; https://data.humdata.org/dataset/cape-verde-administrative-boundaries | today's COD-AB CPV is SALB |

## Where it comes from

`https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/<ISO>/ADM2/geoBoundaries-<ISO>-ADM2-all.zip`,
listed in the archived gbOpen metadata (`geoboundaries` `metadata`). No form, no login.

## Terms

Registry licence id: `CC-BY-3.0-IGO` (`licences/CC-BY-3.0-IGO.md`, accepted). geoBoundaries'
`boundaryLicense` for each file is "Creative Commons Attribution 3.0 Intergovernmental
Organisations (CC BY 3.0 IGO)", the licence HDX gave the OCHA datasets they come from (API metadata,
retrieved 2026-12-15). The credit names geoBoundaries, the OCHA office and national agency, the
licence and the URI, as CC BY 3.0 IGO asks.

Caveat for Egypt: the 2020 HDX dataset names CAPMAS as source. OCHA's later switch of COD-AB EGY to
"CAPMAS; SALB" suggests SALB was involved in a later revision, not in the 2020 one; the 2020
geometry is used on HDX's licence statement of the time. Kept on that statement (maintainer,
2026-12-20).

## Coverage

Measured by `python -m packbuild.admin2` (`coverage/computed/admin2-sources.md`). Egypt is the
largest gain of this delivery among countries with no other licensable admin 2 (about 107 million
people).

## Quirks and how packbuild uses it

- Read by no pack yet; the admin 2 study (packbuild.admin2) measures it.
- Names are `shapeName` only (English or Latin-script transliterations); no local-script names.
- Uzbekistan: 199 units are listed, 193 have a polygon in the GeoJSON with distinct ids.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `cpv_adm2/geoBoundaries-CPV-ADM2-all.zip` | 2026-12-16 | 9,241,209 | `b0d915d0ebf76b717f3cfe9c59d71487b8da929200222ac10c5156bc01af2d0d` | yes |
| `egy_adm2/geoBoundaries-EGY-ADM2-all.zip` | 2026-12-16 | 6,562,767 | `34db6d4284a39963aa626a1005d2ab2d1e713c2d5ef4827cc63afd580cd0f5a4` | yes |
| `uzb_adm2/geoBoundaries-UZB-ADM2-all.zip` | 2026-12-16 | 1,021,099 | `5a3ba277acb15b6c20ee22d47cd8056c0fc527b8a4040162ed10bbf07bcea0f0` | yes |
<!-- lock:end -->
