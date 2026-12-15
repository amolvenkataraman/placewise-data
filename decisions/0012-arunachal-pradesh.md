---
id: "0012"
title: Arunachal Pradesh / Zangnan (and the other India-held areas China claims)
status: proposed
places:
  - area:Arunachal Pradesh
  - area:Demchok
  - area:Samdu Valleys
  - area:Tirpani Valleys
  - area:Bara Hotii Valleys
  - iso:IN-AR
  - iso:CN-XZ
views: [de_facto, CN, TW]
labels:
  de_facto: "India / Arunachal Pradesh: Arunachal Pradesh"
  CN: "China / Tibet: Zangnan"
  TW: "Taiwan: Arunachal Pradesh"
focus: {lat: 28.0, lon: 94.0, zoom: 6}
points:
  - {name: "Arunachal Pradesh (Daporijo)", lat: 28.0, lon: 94.0}
  - {name: "Demchok", lat: 32.887, lon: 79.318}
  - {name: "Samdu Valleys", lat: 32.0683, lon: 78.5873}
  - {name: "Tirpani Valleys", lat: 31.2541, lon: 79.1208}
  - {name: "Bara Hotii Valleys", lat: 30.7213, lon: 80.1167}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0012: Arunachal Pradesh / Zangnan

## Question

What do Arunachal Pradesh and the smaller India-held areas China claims (Demchok, and the middle
sector's Samdu, Tirpani and Bara Hotii valleys) answer by default and per view, and what is
Arunachal called under the CN view?

## Places affected

- `area:Arunachal Pradesh`, `area:Demchok`, `area:Samdu Valleys`, `area:Tirpani Valleys`,
  `area:Bara Hotii Valleys`; admin-1 `iso:IN-AR` Arunachal Pradesh, `iso:CN-XZ` Tibet. Quick-link:
  South Asia, Arunachal.

## Current behaviour

- De facto (2026.11 packs, Itanagar 27.08, 93.6): India / Arunachal Pradesh, `disputed` **not set**
  (`UNFLAGGED_HOLDERS`, [0003](0003-disputed-flag.md)).
- `CN`: **China / Arunachal Pradesh** (an Indian state under China; see
  [0002](0002-views-and-admin1-under-a-view.md)), still not flagged.
- `TW`: Taiwan (Natural Earth `TWN`).
- Demchok: Natural Earth gives China under US RU CN GB IL, Taiwan under TW, Pakistan under PK and
  TR. Samdu, Tirpani and Bara Hotii: China under RU and CN, Taiwan under TW.

## Options considered

CN-view name of Arunachal:
1. **"Zangnan"** (chosen at G1): the name the PRC government uses (藏南, "South Tibet").
2. **"South Tibet"**: the English gloss of Zangnan, used in Chinese state media.
3. **"Arunachal Pradesh"** under every view: neutral by default, but ignores a geographic name one
   view's government officially uses for an area it claims. ("Zangnan" names the place; it is not
   a characterising term like the "Pakistan-occupied Kashmir" removed from the IN view in
   [0009](0009-azad-kashmir.md).)

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Arunachal Pradesh `ADM0_A3` IND, `NOTE_BRK`
  "Admin. by India; Claimed by China", `CHN` in CN, `TWN` in TW; Demchok `CHN` in US RU CN GB IL,
  `TWN` in TW, `PAK` in PK TR; Samdu, Tirpani and Bara Hotii Valleys `CHN` in RU CN, `TWN` in TW.
- Unicode CLDR 49 `en` subdivisions (see 0001): `inar` "Arunachal Pradesh", `cnxz` "Tibet".
- PRC Ministry of Civil Affairs, Announcement No. 566 on the fourth batch of standardised place names
  in "Zangnan" (signed 30 March 2024), as reposted by the Tibet Autonomous Region Civil Affairs
  Department, https://mzt.xizang.gov.cn/zxzx/tzgg/202404/t20240403_410404.html (retrieved
  2026-12-15): "我部会同有关部门对我国藏南地区部分地名进行了标准化处理" (the Ministry has standardised
  some place names in China's Zangnan region). The ministry's own page (mca.gov.cn) timed out.
- Ministry of External Affairs of India, *Official Spokesperson's response to media queries on
  renaming places in Arunachal Pradesh by China* (2 April 2024),
  https://www.mea.gov.in/response-to-queries.htm?dtl/37761/Official_Spokespersons_response_to_media_queries_on_renaming_places_in_Arunachal_Pradesh_by_China
  (retrieved 2026-12-15): "Assigning invented names will not alter the reality that Arunachal
  Pradesh is, has been, and will always be an integral and inalienable part of India."

## Rule chosen

[0043](0043-default-assignment-of-disputed-areas.md) (stable de facto control: India has
administered the area since before 1962); Natural Earth's views; [0001](0001-default-english-labels.md)
rule 7 (a view's government's official geographic name under that view, G1 answer 3, which names
"Zangnan" as its example); [0002](0002-views-and-admin1-under-a-view.md) for the
admin-1.

## Rationale

India administers the area; the CN view answers China and the PRC's own name for it, with the PRC
admin-1 that claims it (the Tibet Autonomous Region), as the IN view does for Kashmir's
assignment. The smaller
areas follow Natural Earth's columns; the US, GB and IL columns giving Demchok to China are
Natural Earth's, kept as is (no contrary source was checked).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | India | Arunachal Pradesh (`iso:IN-AR`) | Arunachal Pradesh | set ([0003](0003-disputed-flag.md)) |
| `CN` | China | Tibet (`iso:CN-XZ`) | Zangnan | set |
| `TW` | Taiwan | none | Arunachal Pradesh | set |

Demchok, Samdu, Tirpani, Bara Hotii: the view's country from Natural Earth; admin-1 the Indian
state de facto (Ladakh, Uttarakhand, Himachal Pradesh), Tibet under CN, none under other views
that move them; names unchanged; `disputed` set.

## Open questions

- CN-view label: settled at G1 ("Zangnan").
- Demchok under US, GB and IL (Natural Earth: China): keep Natural Earth's columns (proposed)?
