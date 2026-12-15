---
id: "0029"
title: Senkaku Islands / Diaoyu Islands
status: proposed
places:
  - area:Pinnacle Is.
  - iso:JP-47
  - iso:TW-ILA
views: [de_facto, CN, TW, JP]
labels:
  de_facto: "Japan / Okinawa: Senkaku Islands"
  CN: "China / Taiwan: Diaoyu Islands"
  TW: "Taiwan / Yilan: Diaoyutai Islands"
  JP: "Japan / Okinawa: Senkaku Islands"
focus: {lat: 25.7672, lon: 123.5294, zoom: 9}
points:
  - {name: "Uotsuri-jima / Diaoyu Dao", lat: 25.7672, lon: 123.5294}
  - {name: "Kuba-jima / Huangwei Yu", lat: 25.9233, lon: 123.6806}
  - {name: "Taisho-jima / Chiwei Yu", lat: 25.8966, lon: 124.5671}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0029: Senkaku Islands / Diaoyu Islands

## Question

What are the islands administered by Japan and claimed by China and Taiwan called by default and
per view, and which admin-1 does each view answer?

## Places affected

- `area:Pinnacle Is.` (Natural Earth's `BRK_NAME`; `NAME_EN` "Senkaku Islands"), admin-1
  `iso:JP-47` Okinawa and, under TW, `iso:TW-ILA` Yilan. Quick-link: Senkaku/Diaoyu.

## Current behaviour

- De facto (2026.11 packs, Uotsuri-shima 25.745, 123.475): Japan / Okinawa, `disputed` **"Pinnacle
  Is."** (Natural Earth's abbreviated English name, used by no party).
- `CN`: China / Okinawa (see [0002](0002-views-and-admin1-under-a-view.md)); `TW`: Taiwan /
  Okinawa.

## Options considered

1. **The administrator's name by default, each claimant's under its view** (chosen at G1): "Senkaku
   Islands"; CN "Diaoyu Islands"; TW "Diaoyutai Islands".
2. **Dual name by default**, "Senkaku Islands (Diaoyu Islands)", as for contested seas.
3. **"Pinnacle Islands"**: the old English descriptor Natural Earth uses; neutral but obscure.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Pinnacle Is.", `NAME_EN` "Senkaku Islands",
  `ADM0_A3` JPN, `NOTE_BRK` "Admin. by Japan; Claimed by China and Taiwan", `CHN` in CN, `TWN` in
  TW.
- Unicode CLDR 49 `en` subdivisions (see 0001): `jp47` "Okinawa", `twila` "Yilan".
- Cabinet Secretariat of Japan, Office of Policy Planning and Coordination on Territory and
  Sovereignty, *Japan's Response Respecting Law and Order in the International Community*,
  https://www.cas.go.jp/jp/ryodo_eg/taiou/index.html (retrieved 2026-12-15; Japan's MOFA site
  refused automated fetches): "The Senkaku Islands ... There exists no issue of territorial
  sovereignty to be resolved."
- PRC Ministry of Foreign Affairs, *Full Text: Diaoyu Dao, an Inherent Territory of China* (white
  paper, 26 September 2012),
  https://www.mfa.gov.cn/eng/zy/jj/diaodao_665718/pl/202406/t20240606_11378063.html (retrieved
  2026-12-15): "Diaoyu Dao is China's inherent territory in all historical, geographical and legal
  terms". The PRC's English name is "Diaoyu Dao" (the Diaoyu Islands); the ROC's "Diaoyutai" was
  not sourced in this batch.

## Rule chosen

Islands follow the de facto administrator's name by default (as [0024](0024-falklands-malvinas.md));
[0001](0001-default-english-labels.md) rule 7 for each view's name; the dual-name rule (6) is for
water bodies only (G1 answer 4: islands take the administrator's name by default, other names
under their views). [0043](0043-default-assignment-of-disputed-areas.md): stable de facto control
(Japanese administration since 1972), so de facto Japan.

## Rationale

One rule for every contested island group keeps the register consistent: the default view shows
the name used by whoever administers the islands, and each claimant's view shows its own. Option 2
would be defensible too, but then the Falklands, Dokdo and the Kurils would need dual names as
well; the maintainer's policy states dual names for water bodies only. Under the claimant views the
admin-1 is the claimant's: the ROC places the islands in Yilan County's Toucheng Township; the PRC
claims them as part of Taiwan, so CN answers its notional Taiwan admin-1 ([0004](0004-taiwan.md)).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Japan | Okinawa (`iso:JP-47`) | Senkaku Islands | set |
| `CN` | China | Taiwan (`iso:CN-TW`, as in 0004) | Diaoyu Islands | set |
| `TW` | Taiwan | Yilan (`iso:TW-ILA`) | Diaoyutai Islands | set |

## Open questions

- Islands' default names: settled at G1 (administrator's name, for this entry and 0024, 0030,
  0031, 0032).
- CN-view admin-1: Taiwan (following the PRC's position that the islands belong to Taiwan) or none?
- The TW-view name "Diaoyutai Islands" and admin-1 Yilan (Toucheng Township) are not sourced in this
  batch; cite the ROC's own statement before approval.
