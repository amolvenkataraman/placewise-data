# Decision register: index

All entries, with the default label proposed, the views whose answer differs from `de_facto`, and
the questions the maintainer must settle. Status of every entry in this first batch (proposed
2026-12-15, for gate G1): **proposed**. Format: [README.md](README.md).

View codes are Natural Earth's (`KO` is South Korea). "Flag" means `Result.disputed` is set.

## Rules

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0001](0001-default-english-labels.md) | Default English labels | CLDR `en` default value, with " & " → " and " and "St. " → "Saint "; overrides only for status descriptors (HK, MO, PS, MM, CD, CG), units without a CLDR code, or CLDR errors; dual names for contested water bodies; contested islands take the administrator's name | View names only for places that view's government contests or renamed | Accept the two normalisations? (Without them 16 labels change to "St. Lucia", "Antigua & Barbuda" ...; with them 8 still change: BQ, CV "Cape Verde", GS, PN, ST, TF, UM, VC.) Cabo Verde override later? Congos: today's long names (proposed) or CLDR's "Congo (DRC)"? |
| [0002](0002-views-and-admin1-under-a-view.md) | Views, and admin-1 under a view | Natural Earth's 31 views; no admin-1 from another country | Today CN gives "Syria / HaZafon" (Golan), "China / Okinawa" (Senkaku), JP "Japan / Sakhalin" (Kurils): fixed | Natural Earth's `UN` and `WB` columns are empty (`-99` everywhere): drop a UN view for 0.3.0? |
| [0003](0003-disputed-flag.md) | When `disputed` is set | Every Natural Earth disputed area, in every view | Retires `UNFLAGGED_HOLDERS` (India-held areas unflagged even under CN); flags Abkhazia, Transnistria, Essequibo, Hala'ib, Abyei, which no view moves | Retire the India exemption (proposed) or keep it as a deliberate exception? |

## South Asia

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0007](0007-jammu-and-kashmir.md) | Indian-administered J&K and Ladakh (and Junagadh) | India; area "Jammu and Kashmir"; flag (new) | PK, TR: Pakistan, no admin-1; PK name "Indian Illegally Occupied Jammu and Kashmir" | Pakistan's official term under PK, for symmetry with IN's "Pakistan-occupied Kashmir"? Decide with 0009 |
| [0008](0008-gilgit-baltistan.md) | Gilgit-Baltistan | Pakistan / Gilgit-Baltistan (admin-1 renamed from NE's pre-2009 "Northern Areas") | IN, RU, NP: India / Ladakh | None |
| [0009](0009-azad-kashmir.md) | Azad Kashmir / Pakistan-occupied Kashmir | Pakistan / Azad Kashmir | IN: India / Jammu and Kashmir, "Pakistan-occupied Kashmir" (existing); RU, NP: India / Jammu and Kashmir | "Azad Kashmir" or "Pakistan-administered Kashmir" by default? |
| [0010](0010-aksai-chin-and-shaksgam.md) | Aksai Chin and the Shaksgam Valley | China / Xinjiang; "Shaksgam Valley" (alias "Trans-Karakoram Tract") | IN: India / Ladakh (existing); TW: Taiwan, no admin-1 | Accept Natural Earth's Xinjiang/Tibet admin-1 split |
| [0011](0011-siachen-glacier.md) | Siachen Glacier | India / Ladakh (existing `DE_FACTO_UNITS`, restated as "who holds the ground") | Every view giving India: Ladakh; PK, TR: Pakistan / Gilgit-Baltistan | PK/TR admin-1 needs a Pakistani source; US view (`B45`) falls back to India |
| [0012](0012-arunachal-pradesh.md) | Arunachal Pradesh / Zangnan (+ Demchok, middle-sector valleys) | India / Arunachal Pradesh; flag (new) | CN: China / Tibet, "Zangnan"; TW: Taiwan | "Zangnan" or "South Tibet" under CN? Demchok given to China by NE's US, GB, IL columns: keep? |
| [0013](0013-kalapani-lipulekh.md) | Kalapani, Lipulekh, Limpiyadhura | India / Uttarakhand; "Kalapani" (NE: "Near Om Parvat"); flag (new) | NP: Nepal / Sudurpashchim (CLDR still "Province 7") | NE polygon may not cover all of Nepal's claim; Sudurpashchim rename needs a source |

## China, SARs, Taiwan and seas

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0004](0004-taiwan.md) | Taiwan, Kinmen and Matsu | Taiwan (CLDR; ISO's "Taiwan, Province of China" an alias only) | CN (and RU NP PK EG MA ID BD): China / "Taiwan" (`CN-TW`); Kinmen, Matsu / Fujian | CN-view admin-1 for Taiwan proper and Kinmen/Matsu: as proposed, or none? Should the other views giving China follow CN's admin-1? |
| [0005](0005-hong-kong.md) | Hong Kong | Hong Kong (CLDR short; not "Hong Kong SAR China") | CN: China / Hong Kong, districts as admin-2 (existing `VIEW_UNITS`, reshaped) | Districts to admin-2 under CN needs engine admin-2 support |
| [0006](0006-macao.md) | Macao | Macao (alias Macau; admin-1 renamed from NE's "Macau") | CN: China / Macao (existing) | None |
| [0029](0029-senkaku-diaoyu.md) | Senkaku / Diaoyu | Japan / Okinawa; "Senkaku Islands" (NE shows "Pinnacle Is.") | CN: China / Taiwan, "Diaoyu Islands"; TW: Taiwan / Yilan, "Diaoyutai Islands" | Islands: administrator's name (proposed) or dual names, for 0024, 0029-0032 together |
| [0030](0030-dokdo-takeshima.md) | Dokdo / Takeshima | South Korea / North Gyeongsang; "Dokdo" | JP: Japan / Shimane, "Takeshima" | "Dokdo" or the third-party "Liancourt Rocks" by default? |
| [0031](0031-kuril-islands.md) | Kuril Islands / Northern Territories | Russia / Sakhalin; "Southern Kuril Islands" | JP: Japan / Hokkaido, "Northern Territories"; CN, TW: Japan / Hokkaido | Area name; CLDR's "Hokkaidō" macron |
| [0032](0032-south-china-sea-islands.md) | Spratly, Paracel, Scarborough | Spratlys: no country (today "Wake Island", an NE error); Paracels: China / Hainan; Scarborough: no country (today a pseudo-country) | CN: China / Hainan, "Nansha", "Xisha", "Huangyan Island"; VN: Vietnam / Khánh Hòa, Da Nang, "Truong Sa", "Hoang Sa"; TW: Taiwan / Kaohsiung | Paracels de facto China? Scarborough no country or China? CN view adds Scarborough (not in NE)? A PH view later? |
| [0033](0033-sea-of-japan.md) | Sea of Japan / East Sea | Sea of Japan (East Sea) | JP: Sea of Japan; KO: East Sea | Parentheses or slash? |

## Europe, Middle East, Africa

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0014](0014-crimea.md) | Crimea and occupied Ukraine | Russia / Crimea (existing) | All views but RU: Ukraine / Crimea | Occupied areas since 2022: no licensed line; "Ukraine, flagged" until one is found? RU view: Russia for the four oblasts Russia claims? |
| [0015](0015-kosovo.md) | Kosovo | Kosovo | RU ES CN IN NP PS MA AR VN ID GR UA: Serbia / Kosovo-Metohija; GB corrected to Kosovo | Approve the GB correction (NE says Serbia; the UK recognised Kosovo in 2008)? |
| [0016](0016-northern-cyprus.md) | Northern Cyprus and the buffer zone | Northern Cyprus (today "Turkish Republic of Northern Cyprus") | All views but TR: Cyprus | Cypriot district under the 30 Cyprus views |
| [0017](0017-western-sahara.md) | Western Sahara | West of the berm Morocco, east "Western Sahara"; name Western Sahara | FR IN PS SA MA TR ID PL NL and US (corrected per Proclamation 10126): Morocco; 21 views: Western Sahara | Approve the US correction? 2015 Moroccan regions need a source |
| [0018](0018-golan-heights.md) | Golan Heights (+ Shebaa Farms) | Israel / Northern District | 16 views: Syria / Quneitra; US: Israel (Proclamation 9852) | Views NE gives "B16" (EU states, UK, Japan ...): fall back to Israel (proposed), Syria, or none? |
| [0019](0019-west-bank-east-jerusalem-gaza.md) | West Bank, East Jerusalem, Gaza | West Bank, Gaza: Palestine; East Jerusalem: Israel; all flagged | PS, ID: East Jerusalem Palestine; PK, SA, BD: also NE's area "Israel" to Palestine | Accept NE's 1:10m line (no Area C, nothing after 2023)? |
| [0020](0020-palestine-name.md) | Palestine (label) | Palestine (CLDR short; not "Palestinian Territories" or "State of Palestine") | None | None |
| [0021](0021-somaliland.md) | Somaliland | Somaliland (de facto unit) | All views but TW: Somalia; IL corrected to Somaliland | IL correction needs Israel's own statement cited (gov.il blocks scripts) |
| [0022](0022-transnistria.md) | Transnistria | Moldova; flag (new) | None | Keep NE's distinction from N. Cyprus and Somaliland (de facto units)? |
| [0023](0023-abkhazia-and-south-ossetia.md) | Abkhazia and South Ossetia | Georgia; flag (new) | None proposed | RU view as separate countries (needs the units promoted to countries)? |
| [0026](0026-halaib-and-bir-tawil.md) | Hala'ib and Bir Tawil | Hala'ib: Egypt, flagged; Bir Tawil: **no country** (today a pseudo-country "Bir Tawil") | None | Empty country on land for Bir Tawil: acceptable? |
| [0027](0027-abyei.md) | Abyei | **No country**, flagged (today Sudan) | RU, CN: Sudan | No country (proposed) or Sudan, as NE's de facto column says? |
| [0028](0028-ilemi-triangle.md) | Ilemi Triangle | Kenya / Turkana | RU ES CN TW: South Sudan | NE's two overlapping rows disagree in RU, ES |
| [0034](0034-persian-gulf.md) | Persian Gulf / Arabian Gulf | Persian Gulf (Arabian Gulf) | SA, EG, MA, PS: Arabian Gulf | Dual name, or "Persian Gulf" alone as the UN writes it? Which views are "Arab views"? |

## Americas

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0024](0024-falklands-malvinas.md) | Falkland Islands / Islas Malvinas | Falkland Islands | AR: Argentina / Tierra del Fuego, "Malvinas Islands" | Default single or the UN's dual name? "Malvinas Islands" or "Islas Malvinas" under AR? |
| [0025](0025-essequibo.md) | Essequibo | Guyana; "Essequibo"; flag (new) | None (no VE view) | A curated VE view later? |
| [0035](0035-gulf-of-mexico.md) | Gulf of Mexico / Gulf of America | Gulf of Mexico | US: Gulf of America (whole gulf, per GNIS and GNS) | Single default (proposed) or dual? |
| [0036](0036-lake-ontario.md) | Lake Ontario / Lake America | Lake Ontario | US: Lake America (EO 14422, 2026) | Not in the brief's list: confirm it is wanted |

## Country names

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer |
|---|---|---|---|---|
| [0037](0037-north-macedonia.md) | North Macedonia | North Macedonia | None | None |
| [0038](0038-czechia.md) | Czechia | Czechia | None | None |
| [0039](0039-turkiye.md) | Türkiye | Türkiye (alias Turkey) | None | CLDR's "Türkiye" or "Turkey" by common usage? |
| [0040](0040-eswatini.md) | Eswatini | Eswatini | None | None |
| [0041](0041-myanmar.md) | Myanmar / Burma | Myanmar (CLDR short; not "Myanmar (Burma)") | None proposed | US view "Burma"? (would widen 0001's rule 7) |
| [0042](0042-cote-d-ivoire.md) | Côte d'Ivoire | Côte d'Ivoire (ASCII apostrophe; CLDR has U+2019) | None | Fold U+2019 to U+0027? |

## Labels that change from today if this batch is approved

- Countries: Spratly Islands unit no longer "Wake Island" (no country); Scarborough and Bir Tawil no
  longer pseudo-countries; Abyei no country; "Turkish Republic of Northern Cyprus" → "Northern
  Cyprus"; with 0001's normalisation, eight ISO names (BQ, CV, GS, PN, ST, TF, UM, VC).
- Admin-1: "Northern Areas" → "Gilgit-Baltistan"; Macao's "Macau" → "Macao"; Israel's "HaZafon" →
  "Northern District"; under views that move an area, no more admin-1 of another country.
- Disputed-area names: Natural Earth's abbreviations ("W. Sahara", "N. Cyprus", "Pinnacle Is.",
  "Near Om Parvat") → "Western Sahara", "Northern Cyprus", "Senkaku Islands", "Kalapani".
- Water: "Sea of Japan" → "Sea of Japan (East Sea)"; "Persian Gulf" → "Persian Gulf (Arabian Gulf)".
- Flags: India-held disputed areas and the areas no view moves are flagged.
