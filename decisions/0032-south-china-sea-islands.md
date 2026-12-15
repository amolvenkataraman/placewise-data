---
id: "0032"
title: Spratly Islands, Paracel Islands and Scarborough Shoal
status: proposed
places:
  - ne:PGA
  - area:Spratly Is.
  - area:Paracel Is.
  - ne:SCR
  - area:Scarborough Reef
  - iso:CN-HI
  - iso:VN-34
  - iso:VN-DN
views: [de_facto, CN, TW, VN]
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0032: Spratly Islands, Paracel Islands and Scarborough Shoal

## Question

What do the three South China Sea island groups answer by default and per view, and what are they
called? Natural Earth draws two of them as pseudo-countries, and one with a wrong English name.

## Places affected

- `ne:PGA` / `area:Spratly Is.` (Natural Earth unit "Spratly Is.", `NAME_EN` **"Wake Island"**),
  `area:Paracel Is.`, `ne:SCR` / `area:Scarborough Reef` (`NAME_EN` "Scarborough Shoal"); admin-1
  `iso:CN-HI` Hainan, `iso:VN-34` Khánh Hòa, `iso:VN-DN` Da Nang. Quick-link: Spratly / Paracel /
  Scarborough.

## Current behaviour

- Spratlys (2026.11 packs, 10.38, 114.36), de facto and in every view but CN, TW, VN: country
  **"Wake Island"** (Natural Earth's `NAME_EN` for `PGA` is the name of a US atoll in the Pacific: a
  data error) / Spratly Islands, `disputed` "Spratly Is.". CN: China; VN: Vietnam; TW: Taiwan.
- Paracels (16.83, 112.33): China / Paracel Islands de facto; VN: Vietnam; TW: Taiwan; Natural
  Earth's other views give an indeterminate unit `PFA` (fallback China).
- Scarborough (15.15, 117.76): country **"Scarborough Shoal"** (pseudo-unit `SCR`) in every view,
  `disputed` not set (no view differs).

## Options considered

1. **Spratlys and Scarborough: no country, flagged; Paracels: China (administrator), flagged;
   claimant views as Natural Earth; English exonyms by default, each claimant's name under its
   view** (proposed).
2. **Keep Natural Earth's pseudo-countries** (fixing only "Wake Island"): `Result.country` would
   name a reef as if it were a state.
3. **Spratlys per feature**: each occupied feature answers its occupant (Vietnam, China, the
   Philippines, Malaysia, Taiwan). Correct de facto, but needs a feature-level source not in the
   lockfile.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): `PGA` `NAME` "Spratly Is.", `NAME_EN` "Wake
  Island", `NAME_LONG` "Spratly Islands", `TYPE` "Indeterminate", `NOTE_BRK` "Claimed by China,
  Taiwan, Malaysia, the Philippines, and Brunei", `CHN` in CN, `TWN` in TW, `VNM` in VN; Paracel
  Is. `ADM0_A3` CHN, `NOTE_BRK` "Admin. by China; Claimed by Vietnam and Taiwan", `PFA` in 28 views,
  `TWN` in TW, `VNM` in VN; `SCR` "Scarborough Reef", `NAME_EN` "Scarborough Shoal", `TYPE`
  "Indeterminate", no view differs.
- Unicode CLDR 49 `en` subdivisions (see 0001): `cnhi` "Hainan", `vn34` "Khánh Hòa", `vndn` "Da
  Nang".
- Permanent Court of Arbitration, *The South China Sea Arbitration (The Republic of the Philippines
  v. The People's Republic of China)*, Press Release No. 11 (12 July 2016),
  https://docs.pca-cpa.org/2016/07/PH-CN-20160712-Press-Release-No-11-English.pdf (retrieved
  2026-12-15): "A unanimous Award has been issued today by the Tribunal constituted under Annex VII
  to the United Nations Convention on the Law of the Sea." Case page https://pca-cpa.org/en/cases/7/
  (retrieved 2026-12-15): "Case number 2013-19".

## Rule chosen

[0001](0001-default-english-labels.md) rule 2b (Natural Earth pseudo-units get a curated answer)
and 2c (fix the "Wake Island" error); de facto where one state holds the whole group; the
administrator's or the international English name by default and the claimant's under its view,
as [0029](0029-senkaku-diaoyu.md).

## Rationale

No single state holds the Spratlys (features are held by several claimants), so the honest
country answer at this resolution is none, with every claimant listed; the Paracels are held
entirely by China, so de facto is China. Scarborough Shoal is controlled by China in practice but
claimed by the Philippines and Taiwan, and the 2016 arbitral award found against China's claim to
historic rights; with no Philippine view in Natural Earth, placewise answers no country and flags it
with all three claimants. "Spratly Islands", "Paracel Islands" and "Scarborough Shoal" are the
international English names, not any claimant's; under the CN, VN and TW views each government's
own name is shown, with the admin-1 each places the group in.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto`, Spratlys | none | none | Spratly Islands | set |
| `de_facto`, Paracels | China | Hainan (`iso:CN-HI`) | Paracel Islands | set |
| `de_facto`, Scarborough | none | none | Scarborough Shoal | set |
| `CN` | China (all three) | Hainan | Nansha Islands / Xisha Islands / Huangyan Island | set |
| `VN` | Vietnam (Spratlys, Paracels) | Khánh Hòa (`iso:VN-34`) / Da Nang (`iso:VN-DN`) | Truong Sa Islands / Hoang Sa Islands | set |
| `TW` | Taiwan (Spratlys, Paracels) | Kaohsiung (`iso:TW-KHH`) | Nansha Islands / Xisha Islands | set |

Scarborough under VN and TW: as `de_facto` except that TW lists itself as claimant.

## Open questions

- Paracels de facto China (proposed) vs Natural Earth's 28 views' "indeterminate" `PFA`?
- Scarborough: no country (proposed) or China, which controls access to the shoal in practice?
- A `PH` names-and-assignment view (curated, no Natural Earth column) for the Kalayaan Island Group
  and Bajo de Masinloc? Not proposed for 0.3.0.
- CN view Scarborough as China: Natural Earth's CN column does not move `SCR`; this is an
  addition by the register, to approve explicitly.
