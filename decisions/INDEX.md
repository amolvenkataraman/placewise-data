# Decision register: index

All entries, with the default label proposed, the views whose answer differs from `de_facto`, and
the questions the maintainer must settle. Status of every entry in this first batch (proposed
2026-12-15, for gate G1, revised the same day to the maintainer's G1 answers): **proposed**.
Format: [README.md](README.md). Each row's Sandbox link opens the entry's place and views
(`http://127.0.0.1:8771/#decision=<id>`, from [index.json](index.json)).

View codes are Natural Earth's (`KO` is South Korea). "Flag" means `Result.disputed` is set.

## Settled by the G1 answers

1. Default English labels: CLDR `en`, with " & " → " and " and "St." → "Saint" ([0001](0001-default-english-labels.md)).
2. Every disputed area is flagged, whoever holds it; `UNFLAGGED_HOLDERS` is retired ([0003](0003-disputed-flag.md)).
3. A view may show its government's official geographic name (US "Gulf of America", "Lake America";
   AR "Malvinas Islands"; CN "Zangnan"), never a characterising term: IN loses "Pakistan-occupied
   Kashmir", PK gets no term, "Azad Kashmir" everywhere ([0001](0001-default-english-labels.md) rule 7,
   [0007](0007-jammu-and-kashmir.md), [0009](0009-azad-kashmir.md)).
4. Islands take the administrator's name (Dokdo, Senkaku Islands, Southern Kuril Islands); Sea of
   Japan (East Sea) and Persian Gulf (Arabian Gulf) are dual; Gulf of Mexico and Lake Ontario
   single, US names under US.
5. **Stable de facto control; the longer claim for fragile disputes**
   ([0043](0043-default-assignment-of-disputed-areas.md)). It changed three outcomes: 0014 (post-2022
   Ukraine), 0027 (Abyei), 0032 (Scarborough Shoal); every other assignment entry was checked and
   keeps its answer.

## Needs a closer look

The entries the register is least sure of; each is also in its section below.

| Id | Title | Why | Sandbox |
|---|---|---|---|
| [0043](0043-default-assignment-of-disputed-areas.md) | Default assignment rule | New rule text: is the stable/fragile line where the maintainer wants it (Scarborough, Western Sahara are the nearest cases)? | [Sandbox](http://127.0.0.1:8771/#decision=0043) |
| [0014](0014-crimea.md) | Occupied Ukraine | Changed by 0043: four oblasts Ukraine de facto, flagged as whole oblasts (no licensed line of control); RU view Russia for the **whole** oblasts, not only the occupied parts | [Sandbox](http://127.0.0.1:8771/#decision=0014) |
| [0027](0027-abyei.md) | Abyei | Changed by 0043: no country → **Sudan** (longer claim, since 1956); the pre-1905 Bahr el Ghazal link argues the other way; `B13` views fall back to de facto | [Sandbox](http://127.0.0.1:8771/#decision=0027) |
| [0032](0032-south-china-sea-islands.md) | Scarborough Shoal | Changed by 0043: no country → **China / Hainan** (stable control since 2012); TW then answers China too | [Sandbox](http://127.0.0.1:8771/#decision=0032) |
| [0026](0026-halaib-and-bir-tawil.md) | Bir Tawil | No country on land (no claimant at all): `Result.country` empty | [Sandbox](http://127.0.0.1:8771/#decision=0026) |
| [0015](0015-kosovo.md) | Kosovo under GB | Corrects Natural Earth's view data (Serbia → Kosovo; the UK recognised Kosovo in 2008) | [Sandbox](http://127.0.0.1:8771/#decision=0015) |
| [0017](0017-western-sahara.md) | Western Sahara under US | Corrects Natural Earth's view data (→ Morocco, per Proclamation 10126) | [Sandbox](http://127.0.0.1:8771/#decision=0017) |
| [0021](0021-somaliland.md) | Somaliland under IL | Corrects Natural Earth's view data (→ Somaliland); Israel's own statement not yet cited | [Sandbox](http://127.0.0.1:8771/#decision=0021) |

## Rules

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0001](0001-default-english-labels.md) | Default English labels | CLDR `en` default value, with " & " → " and " and "St. " → "Saint " (settled at G1); overrides only for status descriptors (HK, MO, PS, MM, CD, CG), units without a CLDR code, or CLDR errors; dual names only for long-standing water-body disputes; contested islands take the administrator's name | A view's government's official geographic name for a place it contests or renamed; never a characterising term (G1) | Congos: today's long names (proposed) or CLDR's "Congo (DRC)"? Cabo Verde override later? (With the normalisation, 8 ISO labels change: BQ, CV "Cape Verde", GS, PN, ST, TF, UM, VC.) | [Sandbox](http://127.0.0.1:8771/#decision=0001) |
| [0002](0002-views-and-admin1-under-a-view.md) | Views, and admin-1 under a view | Natural Earth's 31 views; no admin-1 from another country | Today CN gives "Syria / HaZafon" (Golan), "China / Okinawa" (Senkaku), JP "Japan / Sakhalin" (Kurils): fixed | Natural Earth's `UN` and `WB` columns are empty (`-99` everywhere): drop a UN view for 0.3.0? | [Sandbox](http://127.0.0.1:8771/#decision=0002) |
| [0003](0003-disputed-flag.md) | When `disputed` is set | Every Natural Earth disputed area, in every view, whoever holds it (settled at G1) | Retires `UNFLAGGED_HOLDERS` (India-held areas unflagged even under CN); flags Abkhazia, Transnistria, Essequibo, Hala'ib, Abyei, which no view moves | None | [Sandbox](http://127.0.0.1:8771/#decision=0003) |
| [0043](0043-default-assignment-of-disputed-areas.md) | Default assignment of disputed areas | Stable de facto control; the longer claim for fragile disputes (G1); no country where claims cannot be ordered | Views per Natural Earth; worked examples Crimea (RU Russia, UA Ukraine) and post-2022 Ukraine | Stable/fragile line (see Needs a closer look) | [Sandbox](http://127.0.0.1:8771/#decision=0043) |

## South Asia

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0007](0007-jammu-and-kashmir.md) | Indian-administered J&K and Ladakh (and Junagadh) | India; area "Jammu and Kashmir"; flag (new) | PK, TR: Pakistan, no admin-1; name "Jammu and Kashmir" in every view (Pakistan's "Indian Illegally Occupied ..." not used, G1) | None | [Sandbox](http://127.0.0.1:8771/#decision=0007) |
| [0008](0008-gilgit-baltistan.md) | Gilgit-Baltistan | Pakistan / Gilgit-Baltistan (admin-1 renamed from NE's pre-2009 "Northern Areas") | IN, RU, NP: India / Ladakh | None | [Sandbox](http://127.0.0.1:8771/#decision=0008) |
| [0009](0009-azad-kashmir.md) | Azad Kashmir | Pakistan / Azad Kashmir | IN, RU, NP: India / Jammu and Kashmir, name "Azad Kashmir" (IN's "Pakistan-occupied Kashmir" removed, G1) | None | [Sandbox](http://127.0.0.1:8771/#decision=0009) |
| [0010](0010-aksai-chin-and-shaksgam.md) | Aksai Chin and the Shaksgam Valley | China / Xinjiang; "Shaksgam Valley" (alias "Trans-Karakoram Tract") | IN: India / Ladakh (existing); TW: Taiwan, no admin-1 | Accept Natural Earth's Xinjiang/Tibet admin-1 split | [Sandbox](http://127.0.0.1:8771/#decision=0010) |
| [0011](0011-siachen-glacier.md) | Siachen Glacier | India / Ladakh (existing `DE_FACTO_UNITS`, restated as "who holds the ground") | Every view giving India: Ladakh; PK, TR: Pakistan / Gilgit-Baltistan | PK/TR admin-1 needs a Pakistani source; US view (`B45`) falls back to India | [Sandbox](http://127.0.0.1:8771/#decision=0011) |
| [0012](0012-arunachal-pradesh.md) | Arunachal Pradesh / Zangnan (+ Demchok, middle-sector valleys) | India / Arunachal Pradesh; flag (new) | CN: China / Tibet, "Zangnan" (G1); TW: Taiwan | Demchok given to China by NE's US, GB, IL columns: keep? | [Sandbox](http://127.0.0.1:8771/#decision=0012) |
| [0013](0013-kalapani-lipulekh.md) | Kalapani, Lipulekh, Limpiyadhura | India / Uttarakhand; "Kalapani" (NE: "Near Om Parvat"); flag (new) | NP: Nepal / Sudurpashchim (CLDR still "Province 7") | NE polygon may not cover all of Nepal's claim; Sudurpashchim rename needs a source | [Sandbox](http://127.0.0.1:8771/#decision=0013) |

## China, SARs, Taiwan and seas

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0004](0004-taiwan.md) | Taiwan, Kinmen and Matsu | Taiwan (CLDR; ISO's "Taiwan, Province of China" an alias only) | CN (and RU NP PK EG MA ID BD): China / "Taiwan" (`CN-TW`); Kinmen, Matsu / Fujian | CN-view admin-1 for Taiwan proper and Kinmen/Matsu: as proposed, or none? Should the other views giving China follow CN's admin-1? | [Sandbox](http://127.0.0.1:8771/#decision=0004) |
| [0005](0005-hong-kong.md) | Hong Kong | Hong Kong (CLDR short; not "Hong Kong SAR China") | CN: China / Hong Kong, districts as admin-2 (existing `VIEW_UNITS`, reshaped) | Districts to admin-2 under CN needs engine admin-2 support | [Sandbox](http://127.0.0.1:8771/#decision=0005) |
| [0006](0006-macao.md) | Macao | Macao (alias Macau; admin-1 renamed from NE's "Macau") | CN: China / Macao (existing) | None | [Sandbox](http://127.0.0.1:8771/#decision=0006) |
| [0029](0029-senkaku-diaoyu.md) | Senkaku / Diaoyu | Japan / Okinawa; "Senkaku Islands" (G1; NE shows "Pinnacle Is.") | CN: China / Taiwan, "Diaoyu Islands"; TW: Taiwan / Yilan, "Diaoyutai Islands" | CN-view admin-1 Taiwan or none? TW name and admin-1 need the ROC's statement cited | [Sandbox](http://127.0.0.1:8771/#decision=0029) |
| [0030](0030-dokdo-takeshima.md) | Dokdo / Takeshima | South Korea / North Gyeongsang; "Dokdo" (G1) | JP: Japan / Shimane, "Takeshima" | None | [Sandbox](http://127.0.0.1:8771/#decision=0030) |
| [0031](0031-kuril-islands.md) | Kuril Islands / Northern Territories | Russia / Sakhalin; "Southern Kuril Islands" (G1) | JP: Japan / Hokkaido, "Northern Territories"; CN, TW: Japan / Hokkaido | CLDR's "Hokkaidō" macron | [Sandbox](http://127.0.0.1:8771/#decision=0031) |
| [0032](0032-south-china-sea-islands.md) | Spratly, Paracel, Scarborough | Spratlys: no country (today "Wake Island", an NE error); Paracels: China / Hainan; Scarborough: **China / Hainan** (was: no country; changed by 0043) | CN: China / Hainan, "Nansha", "Xisha", "Huangyan Island"; VN: Vietnam / Khánh Hòa, Da Nang, "Truong Sa", "Hoang Sa"; TW: Taiwan / Kaohsiung | Scarborough China (proposed) or no country? Paracels vs NE's `PFA`? A PH view later? | [Sandbox](http://127.0.0.1:8771/#decision=0032) |
| [0033](0033-sea-of-japan.md) | Sea of Japan / East Sea | Sea of Japan (East Sea) (G1) | JP: Sea of Japan; KO: East Sea | None | [Sandbox](http://127.0.0.1:8771/#decision=0033) |

## Europe, Middle East, Africa

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0014](0014-crimea.md) | Crimea and occupied Ukraine | Crimea: Russia / Crimea (stable since 2014); Donetsk, Luhansk, Zaporizhzhia, Kherson: **Ukraine**, flagged (fragile: longer claim, 0043) | RU: Russia for Crimea and the four oblasts; UA and every other view: Ukraine | RU view for the whole oblasts or only NE's DPR/LPR areas? Oblast names vs CLDR's "Donechchyna" ... (see Needs a closer look) | [Sandbox](http://127.0.0.1:8771/#decision=0014) |
| [0015](0015-kosovo.md) | Kosovo | Kosovo | RU ES CN IN NP PS MA AR VN ID GR UA: Serbia / Kosovo-Metohija; GB corrected to Kosovo | Approve the GB correction (NE says Serbia; the UK recognised Kosovo in 2008)? | [Sandbox](http://127.0.0.1:8771/#decision=0015) |
| [0016](0016-northern-cyprus.md) | Northern Cyprus and the buffer zone | Northern Cyprus (today "Turkish Republic of Northern Cyprus") | All views but TR: Cyprus | Cypriot district under the 30 Cyprus views | [Sandbox](http://127.0.0.1:8771/#decision=0016) |
| [0017](0017-western-sahara.md) | Western Sahara | West of the berm Morocco, east "Western Sahara"; name Western Sahara | FR IN PS SA MA TR ID PL NL and US (corrected per Proclamation 10126): Morocco; 21 views: Western Sahara | Approve the US correction? 2015 Moroccan regions need a source | [Sandbox](http://127.0.0.1:8771/#decision=0017) |
| [0018](0018-golan-heights.md) | Golan Heights (+ Shebaa Farms) | Israel / Northern District | 16 views: Syria / Quneitra; US: Israel (Proclamation 9852) | Views NE gives "B16" (EU states, UK, Japan ...): fall back to Israel (proposed), Syria, or none? | [Sandbox](http://127.0.0.1:8771/#decision=0018) |
| [0019](0019-west-bank-east-jerusalem-gaza.md) | West Bank, East Jerusalem, Gaza | West Bank, Gaza: Palestine; East Jerusalem: Israel; all flagged | PS, ID: East Jerusalem Palestine; PK, SA, BD: also NE's area "Israel" to Palestine | Accept NE's 1:10m line (no Area C, nothing after 2023)? | [Sandbox](http://127.0.0.1:8771/#decision=0019) |
| [0020](0020-palestine-name.md) | Palestine (label) | Palestine (CLDR short; not "Palestinian Territories" or "State of Palestine") | None | None | [Sandbox](http://127.0.0.1:8771/#decision=0020) |
| [0021](0021-somaliland.md) | Somaliland | Somaliland (de facto unit) | All views but TW: Somalia; IL corrected to Somaliland | IL correction needs Israel's own statement cited (gov.il blocks scripts) | [Sandbox](http://127.0.0.1:8771/#decision=0021) |
| [0022](0022-transnistria.md) | Transnistria | Moldova; flag (new) | None | Keep NE's distinction from N. Cyprus and Somaliland (de facto units)? | [Sandbox](http://127.0.0.1:8771/#decision=0022) |
| [0023](0023-abkhazia-and-south-ossetia.md) | Abkhazia and South Ossetia | Georgia; flag (new) | None proposed | RU view as separate countries (needs the units promoted to countries)? | [Sandbox](http://127.0.0.1:8771/#decision=0023) |
| [0026](0026-halaib-and-bir-tawil.md) | Hala'ib and Bir Tawil | Hala'ib: Egypt, flagged; Bir Tawil: **no country** (today a pseudo-country "Bir Tawil") | None | Empty country on land for Bir Tawil: acceptable? | [Sandbox](http://127.0.0.1:8771/#decision=0026) |
| [0027](0027-abyei.md) | Abyei | **Sudan**, no admin-1, flagged (was: no country; changed by 0043) | None (`B13` views fall back to de facto) | Sudan (proposed) or no country? (see Needs a closer look) | [Sandbox](http://127.0.0.1:8771/#decision=0027) |
| [0028](0028-ilemi-triangle.md) | Ilemi Triangle | Kenya / Turkana | RU ES CN TW: South Sudan | NE's two overlapping rows disagree in RU, ES | [Sandbox](http://127.0.0.1:8771/#decision=0028) |
| [0034](0034-persian-gulf.md) | Persian Gulf / Arabian Gulf | Persian Gulf (Arabian Gulf) (G1) | SA, EG, MA, PS: Arabian Gulf | Which views are "Arab views"? Arab governments' usage not yet cited | [Sandbox](http://127.0.0.1:8771/#decision=0034) |

## Americas

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0024](0024-falklands-malvinas.md) | Falkland Islands / Islas Malvinas | Falkland Islands (G1) | AR: Argentina / Tierra del Fuego, "Malvinas Islands" (G1) | AR-view admin-1 needs Argentina's provincial law cited | [Sandbox](http://127.0.0.1:8771/#decision=0024) |
| [0025](0025-essequibo.md) | Essequibo | Guyana; "Essequibo"; flag (new) | None (no VE view) | A curated VE view later? | [Sandbox](http://127.0.0.1:8771/#decision=0025) |
| [0035](0035-gulf-of-mexico.md) | Gulf of Mexico / Gulf of America | Gulf of Mexico (single, G1) | US: Gulf of America (whole gulf, per GNIS and GNS) | Later US renames: a new entry each time (proposed)? | [Sandbox](http://127.0.0.1:8771/#decision=0035) |
| [0036](0036-lake-ontario.md) | Lake Ontario / Lake America | Lake Ontario (single, G1) | US: Lake America (EO 14422, 2026) | None | [Sandbox](http://127.0.0.1:8771/#decision=0036) |

## Country names

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0037](0037-north-macedonia.md) | North Macedonia | North Macedonia | None | None | [Sandbox](http://127.0.0.1:8771/#decision=0037) |
| [0038](0038-czechia.md) | Czechia | Czechia | None | None | [Sandbox](http://127.0.0.1:8771/#decision=0038) |
| [0039](0039-turkiye.md) | Türkiye | Türkiye (alias Turkey) | None | CLDR's "Türkiye" or "Turkey" by common usage? | [Sandbox](http://127.0.0.1:8771/#decision=0039) |
| [0040](0040-eswatini.md) | Eswatini | Eswatini | None | None | [Sandbox](http://127.0.0.1:8771/#decision=0040) |
| [0041](0041-myanmar.md) | Myanmar / Burma | Myanmar (CLDR short; not "Myanmar (Burma)") | None proposed | US view "Burma"? (would widen 0001's rule 7) | [Sandbox](http://127.0.0.1:8771/#decision=0041) |
| [0042](0042-cote-d-ivoire.md) | Côte d'Ivoire | Côte d'Ivoire (ASCII apostrophe; CLDR has U+2019) | None | Fold U+2019 to U+0027? | [Sandbox](http://127.0.0.1:8771/#decision=0042) |

## Language policy (proposed 2026-12-15, placewise-data#1)

The local-use lists of `datasets/languages/` ([research/languages.md](../research/languages.md)).
Nothing here changes a label today: placewise names places in English until #14 lands; the lists
decide which name `local` gives then, and what coverage counts as local now.

| Id | Title | Default | Notable per-view differences | Open questions for the maintainer | Sandbox |
|---|---|---|---|---|---|
| [0044](0044-local-languages-rule.md) | Local languages for place names (rule) | The languages place names are written in there, most used first; area, else admin-1, else country; English only where it is itself in local use | Only areas change with a view (0048) | Gulf states' English signs: not listed (proposed) | [Sandbox](http://127.0.0.1:8771/#decision=0044) |
| [0045](0045-indian-states-languages.md) | India's states and union territories | The state's own language(s), then English; Hindi only where it is the state's (Tamil Nadu: ta, en) | None | Manipur script; Jammu and Kashmir, Ladakh and Delhi orders | [Sandbox](http://127.0.0.1:8771/#decision=0045) |
| [0046](0046-chinese-scripts-and-autonomous-regions.md) | Chinese in CN, HK, MO, TW; autonomous regions | CN zh-Hans; HK zh-Hant-HK, en; MO zh-Hant-MO, pt; TW zh-Hant-TW; zh-Hans an alternate for mainland readers; Tibet bo first, Xinjiang ug first | None: the list does not follow the CN view | Xinjiang order; autonomous prefectures at admin-2 | [Sandbox](http://127.0.0.1:8771/#decision=0046) |
| [0047](0047-order-of-co-official-languages.md) | Order of co-official languages | The more used for place names first (Brussels fr, nl; Valencia es, ca; South Tyrol de, it, lld; Aosta fr, it) | None | Brussels, Valencia, Russia's republics, Kazakhstan, Morocco's French | [Sandbox](http://127.0.0.1:8771/#decision=0047) |
| [0048](0048-disputed-areas-languages.md) | Disputed areas | The people's own list, holder recorded (Crimea ru, uk, crh) | A claimant's own view puts its official naming language first: CN (Arunachal, SCS islands), IN, JP, UA, RU, AR, VN, TW, NP, PK, MA, ES, PT | Occupied Donetsk/Luhansk de facto order; the two "W. Sahara" areas; Northern Cyprus Turkish only | [Sandbox](http://127.0.0.1:8771/#decision=0048) |

## Labels that change from today if this batch is approved

- Countries: Spratly Islands unit no longer "Wake Island" (no country); Scarborough no longer a
  pseudo-country (China); Bir Tawil no longer a pseudo-country (no country); Abyei stays Sudan,
  now with no admin-1 (was South Kordufan) and flagged; "Turkish Republic of Northern Cyprus" →
  "Northern Cyprus"; with 0001's normalisation, eight ISO names (BQ, CV, GS, PN, ST, TF, UM, VC).
- Admin-1: "Northern Areas" → "Gilgit-Baltistan"; Macao's "Macau" → "Macao"; Israel's "HaZafon" →
  "Northern District"; under views that move an area, no more admin-1 of another country.
- Disputed-area names: Natural Earth's abbreviations ("W. Sahara", "N. Cyprus", "Pinnacle Is.",
  "Near Om Parvat") → "Western Sahara", "Northern Cyprus", "Senkaku Islands", "Kalapani"; the
  claimant state names "Donetsk People's Republic", "Luhansk People's Republic" → "Donetsk",
  "Luhansk".
- Water: "Sea of Japan" → "Sea of Japan (East Sea)"; "Persian Gulf" → "Persian Gulf (Arabian Gulf)".
- Disputed-area names under views: IN no longer shows "Pakistan-occupied Kashmir" ("Azad Kashmir").
- Flags: India-held disputed areas, the areas no view moves, and the whole of Donetsk, Luhansk,
  Zaporizhzhia and Kherson oblasts are flagged.
