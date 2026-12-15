---
id: "0008"
title: Gilgit-Baltistan
status: proposed
places:
  - area:Gilgit-Baltistan
  - iso:PK-GB
  - iso:IN-LA
views: [de_facto, IN, RU, NP]
labels:
  de_facto: "Pakistan / Gilgit-Baltistan: Gilgit-Baltistan"
  IN: "India / Ladakh: Gilgit-Baltistan"
  RU: "India / Ladakh: Gilgit-Baltistan"
  NP: "India / Ladakh: Gilgit-Baltistan"
focus: {lat: 35.8, lon: 74.6, zoom: 6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0008: Gilgit-Baltistan

## Question

What does Gilgit-Baltistan answer by default and under the views that give it to India, and what
is its admin-1 called? Records the existing `VIEW_ADMIN1["IN"]` row.

## Places affected

- `area:Gilgit-Baltistan`, admin-1 `iso:PK-GB` (de facto) and `iso:IN-LA` (IN view). Quick-link:
  South Asia, Kashmir.

## Current behaviour

- De facto (2026.11 packs, Gilgit 35.92, 74.31): Pakistan / **"Northern Areas"**, `disputed`
  "Gilgit-Baltistan". "Northern Areas" is Natural Earth's admin-1 `name_en`, the region's name
  before 2009.
- `IN`: India / Ladakh (`VIEW_ADMIN1["IN"]`), `disputed` "Gilgit-Baltistan".
- `RU`, `NP` (Natural Earth gives `IND`): India / "Northern Areas" (the Pakistani admin-1 under
  India).

## Options considered

1. **Admin-1 "Gilgit-Baltistan"** (proposed): CLDR `en` subdivision `pkgb`, and the region's
   official name since 2009.
2. **Keep "Northern Areas"**: out of date by 17 years.

## Sources

- Unicode CLDR 49 `en` subdivisions (see [0001](0001-default-english-labels.md#sources)): `pkgb`
  "Gilgit-Baltistan".
- Natural Earth 1:10m disputed areas, archived (SHA-256 in 0001): "Gilgit-Baltistan",
  `ADM0_A3` PAK, `NOTE_BRK` "Admin. by Pakistan; Claimed by India", `IND` in RU, IN and NP.
- *Gilgit-Baltistan (Empowerment and Self-Governance) Order, 2009*, Gazette text from the Ministry of
  Kashmir Affairs and Northern Areas (9 September 2009), Government of Gilgit-Baltistan copy via the
  Internet Archive,
  https://web.archive.org/web/20221205122602/https://gilgitbaltistan.gov.pk/system/files/GovernanceOrder-converted.pdf
  (retrieved 2026-12-15), Art. 96(2)(b): "a reference to the expression "Northern Areas" shall mean
  and be construed as reference to "Gilgit-Baltistan.""
- placewise `src/placewise/constants/worldviews.py` (`VIEW_ADMIN1`) at master `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rule 3 (CLDR `en` subdivision names) and
[0002](0002-views-and-admin1-under-a-view.md) (a view that agrees with another answers the same
admin-1).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Pakistani
administration since 1947-48, Line of Control since 1972), so de facto Pakistan. Outcome unchanged.

## Rationale

The admin-1 rename is a correction, not a contested call: Pakistan renamed the region, and CLDR
follows. India's view puts the area in Ladakh (India's 2019 map), which the existing table does;
RU and NP, which Natural Earth gives to India, should answer the same admin-1 rather than a
Pakistani one.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Pakistan | Gilgit-Baltistan (`iso:PK-GB`) | Gilgit-Baltistan | set |
| `IN`, `RU`, `NP` | India | Ladakh (`iso:IN-LA`) | Gilgit-Baltistan | set |

## Open questions

- None. (The admin-1 rename goes in `datasets/names/admin1.json` citing this entry.)
