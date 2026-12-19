# India's 56 districts missing from India Post's directory: a profile (0.3.0)

**Decided 2026-12-16** (the maintainer): (d) in the attribution-only `ind` pack, whose districts stay
India Post's, the 56 answering their parent district (a documented gap), and (b) OpenStreetMap's
whole current set of Indian districts in the opt-in `ind-sa` pack (`osm-sa-study.md`, "Decision";
placewise's docs/share-alike.md). The profile below is what the decision rests on.

`ind-districts.md` lists 56 districts that the Local Government
Directory (LGD) has and India Post's directory (May 2024) lacks. A point in one of them answers
with the district it was carved from. This profile measures how much that matters, what each
district would take to fix, and how accurate each fix would be. Nothing here changes a pack.

## Summary

- **People affected: 46.6 million, 3.33% of India's 1,400 million** (GHS-POP 2020, 1 km), in 55
  of the 56 districts. Changthang (Ladakh) has no outline in any source we can measure. Hansi
  (Haryana) is measured approximately, as the union of OpenStreetMap's Hansi, Narnaund and Bass
  tehsils. The 55 cover 210,900 km² of land.
- **They are concentrated**: Andhra Pradesh's 15 hold 24.9 M people (53%) and Rajasthan's 8 hold
  9.9 M (21%). The 22 districts of a million people or more hold 79% of the total. The 20
  districts of the north-east and Ladakh together hold 1.7 M (4%).
- **PIN areas do not follow the new lines.** Of the 1,368 PIN areas that reach into a new
  district, 595 lie wholly (≥ 95% of their land) inside it and 500 are cut. Assigning whole PIN
  areas to the new district by majority of people, the best a PIN-based fix can do, still answers
  **4.6 M people wrong (9.8% of those affected; 0.33% of India)**. In six small districts (Bichom,
  Kamle, Keyi Panyor, Nubra, Niuland, Shamator) no PIN area has a majority inside, so they stay
  with their parent anyway.
- **Gazettes**: the creating notification's text is fetchable from here for 37 of 56, but rarely
  from a state gazette portal. The portals of Andhra Pradesh, Karnataka, Chhattisgarh, Gujarat,
  Haryana, Madhya Pradesh, Rajasthan, Assam, Meghalaya and Arunachal Pradesh time out, refuse or do
  not resolve from this machine. Of the 37, 12 come straight from government sites (Goa, Delhi,
  Nagaland, Sikkim, Ladakh), 14 from the archive.org mirror of the Andhra Pradesh and Karnataka
  gazettes, and 11 from the LGD officers' Zenodo uploads (Rajasthan, Madhya Pradesh). Two more
  (Bichom, Keyi Panyor) have only the Bill and Ordinance, and 17 have only a notification number
  (RBI lead-bank circulars, news). Most list the new district's tehsils, mandals or villages. None
  mentions post offices or PIN codes.
- **Wikidata (CC0)** has an item for all 56. 38 have a seat (P36) with a point, and 44 link at
  least as many sub-districts as LGD counts. The 12 short ones are mostly the newest districts
  (Ladakh's six, Outer North, Kushavati, Hansi, Meluri), plus Niuland and Tamulpur. Of the 52
  seats or item points that can be checked, 50 fall inside OpenStreetMap's outline.
- **Options** (detail below), with people answered wrong relative to OpenStreetMap's outlines:
  (d) leave as parent 46.6 M (100%); (a) curated PIN reassignment, at best 4.6 M (9.8%), about
  1,400 curated PIN calls; (b) OSM in `ind-sa`, 0 for users who opt in and 46.6 M for everyone
  else; (c) both. **Cleanest: (b), which for 0.3.0 means (d) in the attribution-only `ind` pack
  until `-sa` packs ship.** Ask India Post for a newer directory first, since it may close the gap
  for free.

## Method

Measured on 2026-12-16 with `scripts/ind_new_districts/` (see Reproduce), from archived inputs
only:

- **Outlines**: OpenStreetMap's admin_level 5 for India (source `openstreetmap`, the 2026-12-15
  `india.osm.pbf` cut to boundaries, as in `osm-sa-study.md`). These are ODbL: **measured, never
  shipped**. This document publishes only per-district totals, which are Produced Works under the
  ODbL. It publishes no PIN-to-district list derived from them (see option (a)).
  54 of the 56 match an OSM district by name (folded; three by hand: Manendragarh-Chirimiri-
  Bharatpur, Mohla-Manpur-Ambagarh Chowki, "Outer North Delhi"). Hansi has no OSM district, so its
  outline is approximated by the OSM tehsils Hansi, Narnaund and Bass (LGD lists Bass, Hansi, Kheri
  Jalab and Narnaund). Changthang has no OSM district or tehsils (Durbuk, Nyoma) and Leh's own
  relation does not assemble, so it is not measured.
- **People and land**: GHS-POP R2023A 2020 (`ghsl-pop`), as packbuild coverage reads it
  (`packbuild.coverage.grid`), at **1 km cells** (`block=1`, finer than the 2 km coverage default
  because PIN areas are small). A cell counts wholly where its centre falls. Land is the cells'
  land area.
- **PIN areas and their districts**: India Post's PIN boundaries and directory
  (`indiapost-pincode-boundary`, `indiapost-pincode-directory`). Each PIN area's district is
  computed exactly as the `ind` pack does it (`packbuild.ind.districts.assign`: the district most
  of its offices are filed under, with curated names). PIN areas are whole: there is no de facto
  cut, which matters only at the borders of Ladakh and Arunachal Pradesh, where hardly anyone
  lives.
- **Parents**: the India Post districts the new district's people are filed under today (shares
  of its people, ≥ 1%). This can differ from LGD's "carved from" (Kamle's people are 59% Upper
  Subansiri in the directory).
- **PIN classes**: a PIN area is *inside* if ≥ 95% of its land is in the new district, *outside*
  if ≤ 5%, otherwise *cut*. The table counts the PIN areas of all parent districts together.
- **Majority rule**: each PIN area goes to the new district holding most of its people (by land
  if it has none), if that beats the rest of the PIN area. *People wrong* is the sum of people
  inside the new district whose PIN area stays with the parent (2.42 M in all) and people outside
  it whose PIN area moves in (2.15 M), against OSM's outline.
- **Wikidata**: live SPARQL (CC0) on the OSM relations' `wikidata` tags (two items found by
  label: Hansi `Q137640204`, Changthang `Q130265766`). It reads the seat (P36) and its point, the
  item's point (P625), inception (P571), P150, and the items whose P131 is the district and whose
  type is a tehsil, mandal, taluk, circle, block or subdivision. **LGD's** sub-district counts
  (October 2026; LGD's terms are refused, so this is a cross-check, never a source) show whether
  Wikidata's lists are complete.
- **Gazettes**: searched per district, and each official URL fetched with curl from this machine
  (2026-12-16; no VPN or proxy). No downloaded notification is kept in the repository.

Credits: contains information from OpenStreetMap (https://www.openstreetmap.org/), which is made
available here under the Open Database License (ODbL),
https://opendatacommons.org/licenses/odbl/1-0/ (© OpenStreetMap contributors). GHS-POP R2023A
comes from the European Commission's Joint Research Centre under CC BY 4.0; it was summed per
district and PIN area, and only the totals are published. India Post's PIN boundaries and directory
come from the Department of Posts under GODL-India. Wikidata is CC0.

The per-district numbers are in
[`coverage/computed/ind-new-districts.json`](../coverage/computed/ind-new-districts.json).

## Per district

People and land are measured inside OSM's outline. "≈": approximate outline. "n/m": not measured.
The gazette column gives "yes" when the notification's text was fetched here, "number only" when
only its number was found in a secondary source (usually RBI's lead-bank circulars), and the
mirror or upload it came from. In "Wikidata", the figure in brackets is LGD's sub-district count.

| State | District | Parent(s): India Post district, share of people | People | Land km² | Parents' PIN areas: inside / cut / outside | PIN areas moved by majority | People wrong under majority | Gazette notification | Wikidata: seat; sub-districts (LGD count) |
|---|---|---|---:|---:|---|---:|---:|---|---|
| IN-AP | Alluri Sitharama Raju | Visakhapatnam 99% | 626 k | 6,599 | 7 / 10 / 72 | 10 | 119 k (19%) | yes: AP G.O.Ms.No.176, 2 Apr 2022 (Gazette No. 475); archive.org mirror, scan+OCR; mandals | Paderu; 11 (11) |
| IN-AP | Anakapalli | Visakhapatnam 98% | 2,094 k | 4,046 | 28 / 12 / 49 | 37 | 169 k (8%) | yes: G.O.Ms.No.178 (No. 477); mirror, scan+OCR; mandals | Anakapalle; 24 (24) |
| IN-AP | Annamayya | Chittoor 77%; YSR Kadapa 23% | 1,538 k | 6,502 | 25 / 14 / 146 | 33 | 73 k (5%) | yes: G.O.Ms.No.196 (No. 495); mirror, scan+OCR; mandals | Madanapalle, Rayachoti; 25 (25) |
| IN-AP | Bapatla | Guntur 56%; Prakasam 44% | 1,300 k | 2,881 | 25 / 25 / 163 | 42 | 112 k (9%) | yes: G.O.Ms.No.187 (No. 486); mirror, scan+OCR; mandals | Bapatla; 20 (20) |
| IN-AP | Dr. B.R. Ambedkar Konaseema | East Godavari 100% | 1,466 k | 2,023 | 30 / 20 / 78 | 44 | 95 k (6%) | yes: G.O.Ms.No.180 (No. 479, as Konaseema); mirror, scan+OCR; mandals | Amalapuram; 19 (19) |
| IN-AP | Eluru | West Godavari 70%; Krishna 30% | 2,093 k | 6,569 | 37 / 30 / 163 | 52 | 165 k (8%) | yes: G.O.Ms.No.183 (No. 482); mirror, scan+OCR; mandals | Eluru; 29 (28) |
| IN-AP | Kakinada | East Godavari 100% | 2,224 k | 3,054 | 24 / 18 / 86 | 37 | 134 k (6%) | yes: G.O.Ms.No.179 (No. 478); mirror, scan+OCR; mandals | Kakinada; 21 (21) |
| IN-AP | Markapuram | Prakasam 99% | 1,250 k | 10,124 | 30 / 15 / 55 | 39 | 74 k (6%) | number only: probably G.O.Ms.No.524, 30 Dec 2025 (unconfirmed); text not found | Markapur; 21 (21) |
| IN-AP | NTR | Krishna 100% | 2,319 k | 3,304 | 28 / 15 / 75 | 38 | 145 k (6%) | yes: G.O.Ms.No.185 (No. 484); mirror, scan+OCR; mandals | Vijayawada; 21 (20) |
| IN-AP | Nandyal | Kurnool 99% | 1,943 k | 9,777 | 37 / 12 / 37 | 45 | 69 k (4%) | yes: G.O.Ms.No.192 (No. 491); mirror, scan+OCR; mandals | Nandyal; 31 (30) |
| IN-AP | Palnadu | Guntur 100% | 2,296 k | 7,337 | 35 / 14 / 64 | 41 | 74 k (3%) | yes: G.O.Ms.No.188 (No. 487); mirror, scan+OCR; mandals | Narasaraopet; 28 (28) |
| IN-AP | Parvathipuram Manyam | Vizianagaram 76%; Srikakulam 24% | 1,047 k | 3,654 | 19 / 12 / 98 | 24 | 91 k (9%) | yes: G.O.Ms.No.175 (No. 474); mirror, scan+OCR; mandals | Parvathipuram; 15 (15) |
| IN-AP | Polavaram | East Godavari 99% | 275 k | 6,147 | 9 / 8 / 111 | 13 | 25 k (9%) | number only: G.O.Ms.No.517, 30 Dec 2025 (news); text not found | Rampachodavaram; 12 (12) |
| IN-AP | Sri Sathya Sai | Ananthapuramu 99% | 2,037 k | 9,003 | 44 / 5 / 46 | 48 | 47 k (2%) | yes: G.O.Ms.No.194 (No. 493); mirror, scan+OCR; mandals | Puttaparthi; 32 (32) |
| IN-AP | Tirupati | Chittoor 62%; SPSR Nellore 27%; YSR Kadapa 12% | 2,390 k | 10,035 | 47 / 30 / 189 | 59 | 99 k (4%) | yes: G.O.Ms.No.198 (No. 497); mirror, scan+OCR; mandals | Tirupati; 36 (36) |
| IN-AR | Bichom | East Kameng 93%; West Kameng 7% | 12 k | 1,661 | 0 / 2 / 5 | 0 | 12 k (100%) | Bill only: AR Act Law/Legn-5/2024, 23 Feb 2024 (Act 2 of 2024) not fetched (India Code serves HTML); Bill (Gazette No. 44) and Ordinance 2 of 2024 via PRS, text; villages by circle | no seat, no point; 3 (3) |
| IN-AR | Kamle | Upper Subansiri 59%; Lower Subansiri 26%; Kurung Kumey 6%; Papum Pare 6%; Lakhimpur 4% | 26 k | 1,902 | 0 / 3 / 25 | 0 | 26 k (100%) | number only: AR Re-organisation of Districts (Amendment) Act 2017 (Act 11 of 2017); text not found | no seat; item point; 5 (5) |
| IN-AR | Keyi Panyor | Lower Subansiri 95%; Papum Pare 5% | 36 k | 850 | 0 / 3 / 7 | 0 | 36 k (100%) | Bill only: same Act as Bichom; Bill via PRS, text; circles | no seat, no point; 4 (4) |
| IN-AS | Bajali | Barpeta 94%; Baksa 3%; Nalbari 2% | 261 k | 409 | 2 / 10 / 51 | 5 | 120 k (46%) | number only: Assam ECF-No.367433/32, 11 Oct 2023 (recreation; RBI); dpns.assam.gov.in times out | Pathsala; 2 (2) |
| IN-AS | Tamulpur | Baksa 90%; Kamrup 6%; Udalguri 2% | 491 k | 857 | 4 / 6 / 49 | 5 | 77 k (16%) | number only: Assam ECF.No.367433/27, 7 Sep 2023 (recreation; RBI); gazette host times out | no seat; item point; 1 (2) |
| IN-CG | Khairagarh-Chhuikhadan-Gandai | Rajnandgaon 99%; Durg 1% | 415 k | 2,344 | 2 / 3 / 28 | 4 | 86 k (21%) | number only: one of three CG notifications of 1 Sep 2022 (RBI); not matched, text not found | no seat; item point; 4 (4) |
| IN-CG | Manendragarh-Chirmiri-Bharatpur(M C B) | Korea 98%; Korba 2% | 485 k | 4,493 | 11 / 4 / 16 | 13 | 42 k (9%) | number only: one of two CG notifications of 8 Sep 2022 (RBI); not matched | Manendragarh; 6 (6) |
| IN-CG | Mohla-Manpur-Ambagarh Chouki | Rajnandgaon 99% | 332 k | 2,496 | 0 / 4 / 10 | 4 | 52 k (16%) | number only: one of three CG notifications of 1 Sep 2022 (RBI); not matched | no seat; item point; 5 (5) |
| IN-CG | Sakti | Janjgir Champa 100% | 819 k | 1,648 | 4 / 5 / 11 | 8 | 103 k (13%) | number only: one of two CG notifications of 8 Sep 2022 (RBI); not matched | Sakti; 9 (9) |
| IN-CG | Sarangarh-Bilaigarh | Raigarh 63%; Baloda Bazar 37% | 715 k | 2,208 | 5 / 3 / 24 | 7 | 34 k (5%) | number only: one of three CG notifications of 1 Sep 2022 (RBI); not matched | Sarangarh; 6 (6) |
| IN-DL | Outer North | North West (Delhi) 41%; North (Delhi) 35%; West (Delhi) 23% | 1,897 k | 370 | 4 / 6 / 20 | 7 | 705 k (37%) | yes: Delhi F.223/SDM-II(HQ)/Land/2025/285, 25 Dec 2025; revenue.delhi.gov.in, text; tehsils and villages | no seat; item point; 0 (3) |
| IN-GA | Kushavati | South Goa 100% | 208 k | 1,567 | 4 / 5 / 35 | 7 | 42 k (20%) | yes: Goa 16/29/1/2023-Rev-I/3259, 31 Dec 2025; goaprintingpress.gov.in, text; talukas and villages | no seat; item point; 0 (4) |
| IN-GJ | Vav-Tharad | Banas Kantha 100% | 1,108 k | 4,616 | 5 / 5 / 19 | 7 | 146 k (13%) | number only: GHM/2025/210/M/RD/RCO/e-file/15/2025/5360/L1, 24 Sep 2025 (RBI); text not found | Tharad; 10 (8) |
| IN-HR | Hansi ≈ | Hisar 97%; Bhiwani 3% | 583 k | 1,311 | 2 / 9 / 25 | 6 | 63 k (11%) | number only: 682-ARIC-03-2025/7392, 19 Dec 2025 (RBI); text not found | no seat, no point; 0 (4) |
| IN-KA | Vijayanagara | Ballari 100% | 1,520 k | 5,681 | 18 / 12 / 25 | 28 | 21 k (1%) | yes: RD/04/LRD/2019, 8 Feb 2021; archive.org mirror, text PDF; taluks | Hosapete; 6 (6) |
| IN-LA | Changthang | Leh Ladakh (directory) | n/m | n/m | n/m | n/m | n/m | yes: Ladakh S.O. 180, 27 Apr 2026; ladakh.gov.in, text; 24 villages | no seat; item point; 0 (2) |
| IN-LA | Drass | Kargil 98%; Leh Ladakh 2% | 23 k | 1,674 | 0 / 2 / 11 | 1 | 2 k (9%) | yes: Ladakh S.O. 180; ladakh.gov.in, text; villages | no seat; item point; 0 (1) |
| IN-LA | Nubra | Leh Ladakh 100% | 24 k | 19,113 | 0 / 4 / 3 | 0 | 24 k (100%) | yes: Ladakh S.O. 180, 27 Apr 2026; ladakh.gov.in, text; villages | no seat; item point; 0 (2) |
| IN-LA | Sankoo | Kargil 100% | 70 k | 1,944 | 0 / 4 / 2 | 2 | 25 k (36%) | number only: Ladakh S.O. 284, 16 Oct 2026 (press release); not on ladakh.gov.in's list | no seat; item point; 1 (2) |
| IN-LA | Sham | Leh Ladakh 88%; Kargil 12% | 20 k | 4,540 | 0 / 5 / 8 | 1 | 7 k (36%) | yes: Ladakh S.O. 180; ladakh.gov.in, text; villages | no seat; item point; 0 (2) |
| IN-LA | Zanskar | Kargil 100% | 17 k | 7,770 | 0 / 3 / 3 | 1 | 1 k (3%) | yes: Ladakh S.O. 180; ladakh.gov.in, text; villages | no seat; item point; 0 (1) |
| IN-ML | Eastern West Khasi Hills | West Khasi Hills 92%; Ri Bhoi 4%; South West Khasi Hills 3% | 147 k | 1,233 | 0 / 4 / 10 | 1 | 62 k (42%) | number only: Meghalaya HPL.84/2021/253, 9 Nov 2021 (district site); megpns.gov.in times out | Mairang; 2 (2) |
| IN-MP | Maihar | Satna 98%; Katni 1% | 880 k | 2,441 | 1 / 8 / 28 | 7 | 160 k (18%) | yes: MP Rajpatra No. 309, 5 Oct 2023; Zenodo (LGD upload), scan; tehsils | Maihar; 3 (3) |
| IN-MP | Mauganj | Rewa 100% | 620 k | 1,894 | 3 / 7 / 19 | 6 | 115 k (18%) | yes: MP Rajpatra No. 251, 13 Aug 2023; Zenodo (LGD upload), scan; tehsils | Mauganj; 3 (3) |
| IN-MP | Pandhurna | Chhindwara 99% | 408 k | 2,038 | 6 / 4 / 15 | 7 | 20 k (5%) | yes: MP Rajpatra No. 308, 5 Oct 2023; Zenodo (LGD upload), scan; tehsils | Pandhurna; 2 (2) |
| IN-NL | Chumoukedima | Dimapur 99% | 310 k | 740 | 2 / 4 / 2 | 4 | 150 k (48%) | yes: Nagaland GAB-VCOM/DIST.ADMIN/2019(Pt.-1)/118, 20 Dec 2021; ipr.nagaland.gov.in, scan+OCR; sub-divisions, villages | Chümoukedima; 3 (3) |
| IN-NL | Meluri | Phek 100% | 23 k | 892 | 1 / 0 / 3 | 1 | 1 k (5%) | number only: Nagaland GAB-I/Adm-1/CREATION/21, 2 Nov 2024 (RBI); text not found | no seat; item point; 0 (4) |
| IN-NL | Niuland | Dimapur 100% | 6 k | 85 | 0 / 2 / 6 | 0 | 6 k (100%) | number only: probably Nagaland .../117, 20 Dec 2021 (RBI series); text not found | no seat; item point (outside OSM outline); 1 (4) |
| IN-NL | Noklak | Kiphire 52%; Tuensang 48% | 53 k | 975 | 1 / 2 / 2 | 2 | 12 k (23%) | number only: Nagaland GAB-6/ZBTO/67/2009, 21 Dec 2017 (RBI); text not found | Noklak; 4 (4) |
| IN-NL | Shamator | Kiphire 68%; Tuensang 32% | 14 k | 197 | 0 / 2 / 3 | 0 | 14 k (100%) | yes: Nagaland GAB-UCOM/DIST.ADMIN/2019(Pt.-1), 20 Jan 2022; ipr.nagaland.gov.in, scan+OCR; sub-divisions, circles | no seat; item point; 5 (5) |
| IN-NL | Tseminyu | Kohima 94%; Wokha 4%; Dimapur 2% | 56 k | 290 | 0 / 2 / 17 | 1 | 11 k (20%) | yes: Nagaland .../116, 20 Dec 2021; ipr.nagaland.gov.in, scan+OCR; the former sub-division | Tseminyu; 3 (3) |
| IN-RJ | Balotra | Barmer 100% | 1,262 k | 10,211 | 13 / 3 / 12 | 15 | 100 k (8%) | yes: RJ प. 9(18)राज-1/2022-(2), 5 Aug 2023; Zenodo (LGD upload), text; tehsils | Balotra; 9 (9) |
| IN-RJ | Beawar | Ajmer 52%; Pali 39%; Bhilwara 8% | 1,292 k | 4,463 | 14 / 16 / 106 | 25 | 152 k (12%) | yes: RJ ...-(3); Zenodo, text; tehsils | Beawar; 7 (7) |
| IN-RJ | Deeg | Bharatpur 100% | 1,263 k | 2,174 | 8 / 5 / 20 | 11 | 80 k (6%) | yes: RJ ...-(4); Zenodo, text; tehsils | Deeg; 9 (9) |
| IN-RJ | Didwana-Kuchaman | Nagaur 100% | 1,871 k | 6,826 | 20 / 11 / 21 | 27 | 88 k (5%) | yes: RJ ...-(5); Zenodo, text; tehsils | Didwana; 8 (8) |
| IN-RJ | Khairthal-Tijara | Alwar 100% | 1,145 k | 2,021 | 8 / 9 / 30 | 12 | 68 k (6%) | yes: RJ ...-(10); Zenodo, text; tehsils | Khairthal; 7 (7) |
| IN-RJ | Kotputli-Behror | Alwar 54%; Jaipur 46% | 1,537 k | 2,924 | 16 / 8 / 104 | 21 | 54 k (4%) | yes: RJ ...-(10); Zenodo, text; tehsils | Kotputli; 8 (8) |
| IN-RJ | Phalodi | Jodhpur 94%; Jaisalmer 5% | 883 k | 9,590 | 4 / 11 / 43 | 8 | 177 k (20%) | yes: RJ ...-(9); Zenodo, text; tehsils | Phalodi; 8 (8) |
| IN-RJ | Salumbar | Udaipur 100% | 701 k | 2,648 | 7 / 8 / 25 | 10 | 145 k (21%) | yes: RJ ...-(12); Zenodo, text; tehsils | Salumbar; 5 (5) |
| IN-SK | Pakyong | Gangtok 82%; Namchi 18% | 97 k | 424 | 4 / 4 / 6 | 4 | 34 k (35%) | yes: Sikkim Act 15 of 2021, Gazette Extraordinary No. 367, 13 Dec 2021; sikkim.gov.in, scan; sub-divisions, circles | Pakyong (outside OSM outline); 3 (3) |
| IN-SK | Soreng | Gyalshing 91%; Namchi 7%; Darjeeling 2% | 49 k | 318 | 1 / 1 / 47 | 1 | 7 k (15%) | yes: same Act; sikkim.gov.in, scan; sub-divisions, circles | Soreng; 2 (2) |

Notes:

- **Outer North (Delhi)** is one of 13 districts that Delhi's reorganisation of 25 December 2025
  made out of 11. India Post's Delhi districts are the old ones, so all of Delhi's districts
  changed, not only this one. It is the largest single error under the majority rule (705 k
  people), because Delhi's PIN areas cross the new lines.
- **Ladakh's six** are all from 2026. Changthang, Drass, Nubra, Sham and Zanskar were created by
  S.O. 180 of 27 April 2026, which lists their revenue villages. Sankoo was added by S.O. 284 of
  16 October 2026. India Post still files them under Leh Ladakh and Kargil.
- **Bajali and Tamulpur (Assam)** were created in 2021 and 2022, merged back into Barpeta and Baksa
  on 1 January 2023, and created again later in 2023. Their outlines may have changed between the
  two creations; OSM's are not dated.
- **Pakyong**: Wikidata's seat point lies outside OSM's outline; **Niuland**: the item's point
  does. One of each pair is off; neither is checked further here.
- Small districts in the north-east are mostly one or two cut PIN areas, so no PIN rule can draw
  them.

## Totals

| | Districts | People | Share of India | Majority rule: people wrong |
|---|---:|---:|---:|---:|
| Andhra Pradesh | 15 | 24.90 M | 1.78% | 6.0% |
| Rajasthan | 8 | 9.95 M | 0.71% | 8.7% |
| Chhattisgarh | 5 | 2.77 M | 0.20% | 11.4% |
| Madhya Pradesh | 3 | 1.91 M | 0.14% | 15.4% |
| Delhi | 1 | 1.90 M | 0.14% | 37.1% |
| Karnataka | 1 | 1.52 M | 0.11% | 1.4% |
| Gujarat | 1 | 1.11 M | 0.08% | 13.2% |
| Assam | 2 | 0.75 M | 0.05% | 26.2% |
| Haryana (≈) | 1 | 0.58 M | 0.04% | 10.8% |
| Nagaland | 6 | 0.46 M | 0.03% | 42.1% |
| Goa | 1 | 0.21 M | 0.01% | 20.1% |
| Ladakh (5 of 6) | 5 | 0.15 M | 0.01% | 38.4% |
| Meghalaya | 1 | 0.15 M | 0.01% | 42.0% |
| Sikkim | 2 | 0.15 M | 0.01% | 28.3% |
| Arunachal Pradesh | 3 | 0.07 M | 0.01% | 100% |
| **All measured** | **55** | **46.58 M** | **3.33%** | **9.8% (4.57 M)** |

India's people in PIN areas: 1,399.8 M. PIN areas reaching into a new district: 1,368 (595
inside, 500 cut, 273 only touching it). PIN areas the majority rule moves: 831.

## Options

Accuracy is measured against OSM's outlines, the only complete outlines we have. OSM itself agrees
with India Post's districts for 94.6% of people where both answer, and its India districts are
otherwise unchecked (`osm-sa-study.md`).

### (a) Curated PIN reassignment in the attribution-only `ind` pack

A placewise-data table (CC BY 4.0) that re-files PIN areas, or post offices, into the new
districts. The build would then draw each new district as a union of PIN areas, like the others.

- **Accuracy**: at best 9.8% of affected people wrong (4.6 M; 0.33% of India). Six districts get
  no PIN area and stay with their parent. That best case assumes the table matches the
  population majority against the true lines. A table built without those lines will do worse.
- **Licence constraint**: the table **must not be derived from OSM's outlines**. A PIN-to-district
  table computed by intersecting PIN areas with OSM's districts systematically extracts what OSM
  holds. It would be a Derivative Database (ODbL 4.4(b); the Geocoding Guideline's "systematically
  reverse engineering" applies "regardless of whether [it] uses Direct or Indirect hits"), and it
  could not go into an attribution-only pack. OSM can only *measure* the finished table, once,
  without the table being tuned to it (`licences/ODbL-1.0.md`, "How ODbL applies to placewise").
  LGD's village-to-PIN tables would make this easy, but its terms are refused.
- **Work**: large. For each district, list its tehsils or mandals from the gazette (text available
  for 37 of 56). Then, per post office in the parent districts, find its village's tehsil:
  Wikidata P131 chains (CC0) where they exist, else by hand. Take each PIN area's majority, and
  record a decision per district. That means about 1,400 PIN areas to look at (1,368 touch a new
  district, 500 of them cut), many of them through scanned Telugu or Devanagari notifications.
  Doing only Andhra Pradesh and Rajasthan (23 districts, 34.9 M people, 75% of those affected,
  with gazettes that list mandals and tehsils) would leave 14.1 M people wrong in all (30%):
  2.35 M wrongly filed there and 11.7 M elsewhere left with the parent.
- **Risk**: every reassignment is a curated call that goes stale when India Post updates its
  directory, and it contradicts the directory the pack cites.

### (b) OpenStreetMap in `ind-sa` (opt-in)

India's admin 2 from OSM's admin_level 5, in the separate share-alike pack, for users who opt in.

- **Accuracy**: for users who opt in, 0 wrong against OSM by construction, for 54 of 56 (not
  Hansi or Changthang). For everyone else nothing changes: 46.6 M people answered with the parent.
- **Licence constraint**: `ind-sa` must carry **OSM's whole India admin 2 (782 units)**, answering
  for all of India when installed. It must not carry only the 54 districts that India Post lacks.
  A layer that fills only the gaps of the attribution-only districts in the same country is the
  Horizontal Layers guideline's "complement" case, and share-alike would arguably reach the `ind`
  districts. The cost: opted-in users get OSM's districts everywhere in India, which differ from
  India Post's for about 5.4% of people.
- **Work**: small for the data (the study pack `ind-sa` already exists). The rest is the `-sa`
  shipping work that D10 / placewise#28 needs anyway: notices, the opt-in setting, release
  plumbing.

### (c) Both

(a) in `ind`, (b) in `ind-sa`. Users who opt in get OSM. Everyone else gets (a)'s at best 9.8%
wrong. The work is the sum of (a) and (b), and the licence constraints of both hold. In
particular, (a)'s table must stay independent of the OSM layer that ships beside it.

### (d) Leave as parent

What the pack does now: the 56 answer with the district India Post files them under.

- **Accuracy**: 46.6 M people (3.33% of India) get the parent district's name. That is wrong
  against today's administrative map, but it is exactly what the cited source says.
- **Work**: none beyond what `ind-districts.md` already records: the gap is documented, and each
  name could be added as an alias of its parent's region if wanted. It closes by itself when
  India Post updates its `District` column.

### Comparison

| Option | People wrong (vs OSM), attribution-only users | Users who opt in to `-sa` | Districts fixed | Work | Licence risk |
|---|---|---|---|---|---|
| (a) curated PIN reassignment | ≥ 4.6 M (≥ 9.8%; 0.33% of India) | same | 49 of 56 at best | large: ~1,400 PIN calls, gazettes partly unavailable | high if OSM guides the table; none otherwise |
| (a) for AP and RJ only | ≥ 14.1 M (≥ 30%) | same | 23 | medium | as (a) |
| (b) OSM in `ind-sa` | 46.6 M (100%) | 0 (54 of 56) | 54, for opt-in users | small (the `-sa` pipeline) | none, if whole-level |
| (c) both | ≥ 4.6 M | 0 | 54 | large | as (a) |
| (d) leave as parent | 46.6 M (100%) | 46.6 M | 0 | none | none |

**Cleanest: (b)**. It makes no curated calls, puts no OSM-derived data in an attribution-only
pack, and answers exactly where OSM is right. For the attribution-only `ind` pack, (b) *is* (d):
it stays as the directory files it. **For 0.3.0, if `-sa` packs are not in the release, ship (d)
and document it.** Before anything else, take the one cheap step `ind-districts.md` already
recommends: download the current India Post directory from data.gov.in by hand. If India Post has
updated its `District` column since May 2024, part of the gap closes with no new source and no
curated calls. (a) is worth it only if attribution-only users must get the new districts. Then
start with Andhra Pradesh, whose 15 gazettes are fetchable and hold half the people.

## Reproduce

```
export UV_CACHE_DIR=/var/mnt/scratch/dev/placewise-work/cache/uv PACKBUILD_ARCHIVE=/var/mnt/scratch/dev/placewise-work/raw
cd <placewise>; export PYTHONPATH=$PWD PACKBUILD_DATASETS=<placewise-data>/datasets
S=<placewise-data>/scripts/ind_new_districts; mkdir -p /tmp/indprof
uv run --group osm python $S/osm_dump.py <osm-cut>/ind-7938e8205c75.osm.pbf /tmp/indprof/osm_ind.pkl
uv run --group osm python $S/prepare.py <placewise-data> <lgd>/districts.31Oct2026.csv <lgd>/subdistricts.31Oct2026.csv
uv run --group osm python $S/hq.py
uv run --group osm python $S/label.py     # 1 km cells x PIN areas x OSM outlines, ~2 min
uv run python $S/metrics.py               # /tmp/indprof/profile.json
```

The OSM cut is `packbuild.osm.study.cut_of("ind", ...)` of the archived extract. The LGD CSVs
come from the archived `lgd-directory` 7z files (measurement only).
