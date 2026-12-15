---
id: "0030"
title: Dokdo / Takeshima
status: proposed
places:
  - area:Dokdo
  - iso:KR-47
  - iso:JP-32
views: [de_facto, JP, KO]
labels:
  de_facto: "South Korea / North Gyeongsang: Dokdo"
  JP: "Japan / Shimane: Takeshima"
  KO: "South Korea / North Gyeongsang: Dokdo"
focus: {lat: 37.2427, lon: 131.8611, zoom: 12}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0030: Dokdo / Takeshima

## Question

What are the islets administered by South Korea and claimed by Japan called by default and per
view, and which admin-1?

## Places affected

- `area:Dokdo` (Natural Earth `NAME_EN` "Liancourt Rocks"), admin-1 `iso:KR-47` North Gyeongsang
  and, under JP, `iso:JP-32` Shimane. Quick-link: Dokdo/Takeshima.

## Current behaviour

- De facto (2026.11 packs, 37.241, 131.866): South Korea, **no admin-1** (the islets are outside
  Natural Earth's admin-1 polygons), `disputed` "Dokdo".
- `JP`: Japan, no admin-1, `disputed` "Dokdo".
- Natural Earth gives its own unit `KOD` in 28 views (falls back to de facto, South Korea).

## Options considered

1. **The administrator's name by default, the claimant's under its view** (chosen at G1): "Dokdo"; JP
   "Takeshima". As [0029](0029-senkaku-diaoyu.md).
2. **"Liancourt Rocks"** by default: the third-party English name (Natural Earth's `NAME_EN`),
   neutral between the two.
3. **Dual name**, "Dokdo (Takeshima)".

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Dokdo", `NAME_EN` "Liancourt Rocks", `ADM0_A3`
  KOR, `NOTE_BRK` "Admin. by South Korea; Claimed by Japan", `KOD` in 28 views, `JPN` in JP (KO,
  South Korea's view, gives KOR).
- Unicode CLDR 49 `en` subdivisions (see 0001): `kr47` "North Gyeongsang", `jp32` "Shimane".
- Cabinet Secretariat of Japan, https://www.cas.go.jp/jp/ryodo_eg/taiou/index.html (retrieved
  2026-12-15): "Takeshima is an inherent territory of Japan, although it has been illegally occupied
  by the Republic of Korea (ROK)."
- Ministry of Foreign Affairs of the Republic of Korea, *Dokdo, Beautiful Island of Korea*,
  https://dokdo.mofa.go.kr/eng/ (retrieved 2026-12-15): "Dokdo is an integral part of Korea's
  territory historically, geographically, and under international law."

## Rule chosen

As [0029](0029-senkaku-diaoyu.md): the administrator's name by default; each claimant's name under
its view (G1 answer 4, which names "Dokdo"). [0043](0043-default-assignment-of-disputed-areas.md):
stable de facto control (Korean administration since 1954), so de facto South Korea.

## Rationale

The same rule as the Senkakus and the Falklands, applied in the other direction: here the
administrator is South Korea, so the default name is Korea's, and Japan's view shows Japan's.
"Liancourt Rocks" is the most neutral English name but is used by neither party; if the maintainer
prefers third-party names for islets, this entry should switch to option 2 and the Senkakus would
switch to "Pinnacle Islands" for consistency. The admin-1 is the one each government administers or
claims the islets from: North Gyeongsang (Ulleung County) and Shimane (Oki).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | South Korea | North Gyeongsang (`iso:KR-47`) | Dokdo | set |
| `JP` | Japan | Shimane (`iso:JP-32`) | Takeshima | set |

## Open questions

- None. (Settled at G1: "Dokdo" by default; "Liancourt Rocks" stays an alias.)
