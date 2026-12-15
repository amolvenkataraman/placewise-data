# Maritime areas and official-boundary views (placewise#20, data#9)

Sources for worldview 2.0's maritime and island disputes, and for "official-boundary views": a view
that uses a country's own published boundary where it differs from Natural Earth's de facto line, at
a larger scale than 1:10m. State on 2026-12-15. The licence rule is placewise#28.

## Maritime

**Chosen: `marineregions-eez`**: the Flanders Marine Institute Maritime Boundaries Geodatabase,
CC BY 4.0. EEZ v12 includes overlapping claims and joint regimes with every claimant, plus the
boundaries v12, territorial seas, contiguous zones, internal and archipelagic waters v4, extended
continental shelves v02 and high seas v2. It is fetched from VLIZ's WFS, which needs no download
form, so no personal details are sent. The licence was verified on the disclaimer page and in the
layer abstracts. Details are in `sources/marineregions-eez.md`.

What the archived EEZ v12 layer holds: 285 polygons, of which 229 are `200NM`, 35
`Overlapping claim` and 21 `Joint regime`, with up to three sovereigns and territories per
polygon (`sovereign1..3`, `iso_sov1..3`, `iso_ter1..3`).

| Dispute (placewise#20) | As archived |
|---|---|
| South China Sea (Spratly, Paracel, Scarborough) | **one** "Overlapping claim: South China Sea" polygon, `sovereign1` China and no other sovereign named. It does not give each claimant's area, so the CN/VN/PH views need curated rules (D8) |
| Senkaku / Diaoyu | "Overlapping claim Senkaku Islands: Taiwan / Japan / China" |
| Liancourt Rocks (Dokdo/Takeshima) | "Overlapping claim Liancourt Rocks: Japan / South Korea" |
| Kurils | "Overlapping claim Kuril Islands: Japan / Russia" |
| Taiwan | "Overlapping claim Taiwan: Taiwan / China" |
| Crimea | "Overlapping claim Ukraine: Ukraine / Russia" |
| Falklands/Malvinas, South Georgia and South Sandwich | UK / Argentina overlapping claims |
| Western Sahara | "Overlapping claim Western Sahara: Western Sahara / Morocco" |
| Abu Musa and the Tunbs; Halaib; Gibraltar; Ceuta, Melilla and the plazas | each its own overlapping claim |
| Essequibo waters | only "Overlapping claim: Guyana / Trinidad and Tobago / Venezuela" offshore; nothing on land |
| Aegean | no overlapping claim; Greek and Turkish EEZs as Marine Regions draws them |

Alternatives, and why not:

- **IHO Sea Areas** (Marine Regions): CC BY-NC-SA 4.0. Refused (`marineregions-iho` is denied).
- **Natural Earth maritime indicator lines** (public domain): lines only, 1:10m. A drawing fallback
  only.
- **UN DOALOS deposited charts and coordinates**: official per-state claims, published as documents
  with no single geodataset and no stated licence. Use them to check a decision, not to build packs.
- **NOAA / US maritime limits**: US waters only (public domain). Possible later for the US view of
  US waters.

## Official-boundary views

A view can use a country's own boundary where (a) it differs from Natural Earth's de facto line and
(b) a licensable dataset publishes it. Natural Earth's `ADM0_A3_XX` fields already give 31 points of
view at 1:10m. What follows adds larger-scale, official geometry.

| Country / view | Official boundary differs on | Licensable source | Licence | State |
|---|---|---|---|---|
| **USA** | lines the US does not recognise; the US view of disputed sectors | **`lsib`**: State Department LSIB 11.4 (2025-02-24), "the only international boundary lines approved for U.S. Government use" | public domain (17 U.S.C. 105) | registered, archiving |
| **JPN** | Northern Territories (Kurils), Takeshima | **`mlit-ksj-n03`**: N03 has the six Northern Territories villages under Hokkaido and Takeshima under Okinoshima town | CC BY 4.0 | registered, archiving |
| **IND** | Jammu and Kashmir and Ladakh in full (incl. Gilgit-Baltistan, Aksai Chin, Shaksgam), Arunachal Pradesh | **none licensable found**. COD-AB IND (source "Survey of India (SOI)", FAO, 2023-10-23) is *not* India's view: as archived, its admin 1 splits Kashmir the GAUL way (`XJK.001` Siachen Glacier, `XJK.002` Azad Kashmir, `XJK.003` Gilgit Baltistan, `XJK.004` Jammu and Kashmir; no Ladakh) and carries GAUL's disputed `XAC` Aksai Chin and `XAP` Arunachal Pradesh beside `IND.003` "Arunchal Pradesh". The Survey of India's own data (onlinemaps.surveyofindia.gov.in) could not be read (TLS certificate error, 2026-12-15), and needs registration | - | **gap**. The IN view keeps Natural Earth `ADM0_A3_IN` plus the curated India tables; the LGD-based `ind` pack already gives India's internal units |
| **UKR** | Crimea and Sevastopol as Ukraine (de jure) | **`ocha-cod-ab` (`ukr`)**: State Scientific Production Enterprise "Kartographia", 2025-09-01; oblasts, raions, hromadas, with the Autonomous Republic of Crimea (`UKR.001`, srcid UA01) and Sevastopol (`UKR.027`, UA85) as Ukrainian units; a point in Simferopol falls in `UKR.001` as archived; Ukrainian names in `adm1_name1` | CC BY 3.0 IGO | archived. The existing Crimea rule (`iso:UA-43`) can take its geometry from here |
| **PAK** | Kashmir: Pakistan shows Jammu and Kashmir as disputed or claimed | `ocha-cod-ab` (`pak`): WFP (2024-09-11), admin 1 to 4 | CC BY 3.0 IGO | archived. Shows Pakistan's administrative units (incl. AJK and Gilgit-Baltistan). The Survey of Pakistan publishes no open geodata (none found), so there is **no licensable official claim line** |
| **CHN** | South Tibet / Arunachal, Aksai Chin, Taiwan, the nine-dash line | none: the standard map service (bzdt.ch.mnr.gov.cn) is images for unmodified display with a review number, and NGCC data forbids redistribution (`china-family.md`) | restricted | **dead end**. The CN view stays on Natural Earth `ADM0_A3_CN` plus D8 data |
| **KOR** | Dokdo | `ocha-cod-ab` (`kor`) has no Dokdo: no unit within 5 km of 37.24N 131.87E as archived. Korean national data (KOGL Type 1) needs a VWorld or SGIS login | - | **gap**; Dokdo stays a curated assignment (D8) |
| **ARG** | Malvinas/Falklands, South Georgia and South Sandwich, Antarctic sector | IGN Argentina "Unidades Territoriales" (datos.gob.ar `ign-unidades-territoriales`, provinces and departamentos incl. Tierra del Fuego, Antártida e Islas del Atlántico Sur) | not verified: datos.gob.ar did not answer (2026-12-15); IGN describes its open data as reusable with attribution | **candidate**, not registered |
| **MAR** | Western Sahara as Morocco | `ocha-cod-ab` (`mar` in the global set): FAO contribution, provenance flagged | CC BY 3.0 IGO | candidate (provenance) |
| **RUS** | Crimea, the four annexed oblasts | Rosreestr / Rosstat publish no open boundary geodata | - | **dead end**. The RU view stays on Natural Earth `ADM0_A3_RU` |
| **PSE / ISR** | West Bank, Gaza, East Jerusalem, Golan | COD-AB PSE (OCHA oPt) is UN-view, not a state's official view; Israel's Survey (MAPI) publishes no open boundary data found | - | the UN/OCHA geometry is a candidate for a "UN" reference, not an official national view |
| **GEO, AZE, MDA, CYP, SRB** | Abkhazia, South Ossetia; Karabakh; Transnistria; northern Cyprus; Kosovo | COD-AB per country where the upstream is national. GEO is SALB (refused: non-commercial) | CC BY 3.0 IGO | not examined per country; COD-ABs generally draw the de jure state |

Summary: official geometry that can be licensed exists for **USA (LSIB), JPN (N03) and UKR
(Kartographia via COD-AB)**, and probably ARG (IGN, licence to verify). IN, CN, PK, RU and KR (for
Dokdo) have none. Their views keep using Natural Earth's per-view fields at 1:10m,
plus the curated assignments in `datasets/worldviews/` (D8).
