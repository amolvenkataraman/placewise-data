# India's districts in the India pack (India Post's directory)

Since data 2026.12 the India pack's districts are the India Post directory's
(`research/sources/indiapost-pincode-directory.md`, copy of May 2024), not the Local Government
Directory's (`research/sources/lgd-directory.md`): each PIN area takes the district most of its
offices are filed under, a PIN area without offices its neighbour's by longest shared border, and
a district is the union of its PIN areas. Ids are `indiapost:district:<ISO 3166-2>:<slug>`, the
slug being the shown name in lower-case ASCII with hyphens.

The directory's names are as the Department of Posts files them, upper case. A district whose
name, folded (upper case, letters and digits only), is a curated district's name, former name or
alias in the same state (`datasets/names/ind.json`) shows the curated name; any other shows the
directory's in title case. The tables below were generated from the 2026.12 build and the
2026.11.1 pack (the last with LGD).

## Directory names outdated by a rename (17)

The directory still uses the name before an official rename. Each has a curated entry with the
former name and the year of the change (blank: no single year is cited).

| State | India Post | Shown | Renamed | Id | Source |
|---|---|---|---|---|---|
| IN-AP | Y.S.R. | YSR Kadapa | 2023 | `indiapost:district:IN-AP:ysr-kadapa` | https://en.wikipedia.org/wiki/YSR_Kadapa_district |
| IN-AS | KARIMGANJ | Sribhumi | 2024 | `indiapost:district:IN-AS:sribhumi` | https://en.wikipedia.org/wiki/Sribhumi_district |
| IN-KA | RAMANAGARA | Bengaluru South | 2025 | `indiapost:district:IN-KA:bengaluru-south` | https://en.wikipedia.org/wiki/Bengaluru_South_district |
| IN-MH | AHMEDNAGAR | Ahilyanagar | 2024 | `indiapost:district:IN-MH:ahilyanagar` | https://www.deccanherald.com/india/maharashtra/maharashtras-ahmednagar-officially-renamed-to-ahilyanagar-3220795 |
| IN-MH | AURANGABAD | Chhatrapati Sambhajinagar | 2023 | `indiapost:district:IN-MH:chhatrapati-sambhajinagar` | https://en.wikipedia.org/wiki/Chhatrapati_Sambhajinagar_district |
| IN-MH | OSMANABAD | Dharashiv | 2023 | `indiapost:district:IN-MH:dharashiv` | https://en.wikipedia.org/wiki/Dharashiv_district |
| IN-MP | EAST NIMAR | Khandwa |  | `indiapost:district:IN-MP:khandwa` | https://en.wikipedia.org/wiki/Khandwa_district |
| IN-MP | HOSHANGABAD | Narmadapuram | 2022 | `indiapost:district:IN-MP:narmadapuram` | https://en.wikipedia.org/wiki/Narmadapuram_district |
| IN-MZ | SAIHA | Siaha | 2016 | `indiapost:district:IN-MZ:siaha` | https://en.wikipedia.org/wiki/Siaha_district |
| IN-PY | PONDICHERRY | Puducherry | 2006 | `indiapost:district:IN-PY:puducherry` | https://en.wikipedia.org/wiki/Puducherry_district |
| IN-SK | EAST DISTRICT | Gangtok | 2021 | `indiapost:district:IN-SK:gangtok` | https://en.wikipedia.org/wiki/Gangtok_district |
| IN-SK | WEST DISTRICT | Gyalshing | 2021 | `indiapost:district:IN-SK:gyalshing` | https://en.wikipedia.org/wiki/List_of_districts_of_Sikkim |
| IN-SK | NORTH DISTRICT | Mangan | 2021 | `indiapost:district:IN-SK:mangan` | https://en.wikipedia.org/wiki/List_of_districts_of_Sikkim |
| IN-SK | SOUTH DISTRICT | Namchi | 2021 | `indiapost:district:IN-SK:namchi` | https://en.wikipedia.org/wiki/List_of_districts_of_Sikkim |
| IN-TN | TUTICORIN | Thoothukkudi | 1997 | `indiapost:district:IN-TN:thoothukkudi` | https://en.wikipedia.org/wiki/Thoothukudi_district |
| IN-TS | WARANGAL URBAN | Hanumakonda | 2021 | `indiapost:district:IN-TS:hanumakonda` | https://en.wikipedia.org/wiki/Hanumakonda_district |
| IN-TS | WARANGAL RURAL | Warangal | 2021 | `indiapost:district:IN-TS:warangal` | https://en.wikipedia.org/wiki/Warangal_district |

## Directory spellings the dataset corrects (32)

Not renames: the directory spells or orders the name differently from the state's own usage. The
directory's spelling is an alias of the shown name.

| State | India Post | Shown | Id |
|---|---|---|---|
| IN-AP | ANANTAPUR | Ananthapuramu | `indiapost:district:IN-AP:ananthapuramu` |
| IN-AP | SPSR NELLORE | Sri Potti Sriramulu Nellore | `indiapost:district:IN-AP:sri-potti-sriramulu-nellore` |
| IN-AP | VISAKHAPATANAM | Visakhapatnam | `indiapost:district:IN-AP:visakhapatnam` |
| IN-CG | Gaurella Pendra Marwahi | Gaurela-Pendra-Marwahi | `indiapost:district:IN-CG:gaurela-pendra-marwahi` |
| IN-GJ | AHMADABAD | Ahmedabad | `indiapost:district:IN-GJ:ahmedabad` |
| IN-GJ | DOHAD | Dahod | `indiapost:district:IN-GJ:dahod` |
| IN-HP | LAHUL AND SPITI | Lahaul and Spiti | `indiapost:district:IN-HP:lahaul-and-spiti` |
| IN-HR | CHARKI DADRI | Charkhi Dadri | `indiapost:district:IN-HR:charkhi-dadri` |
| IN-KA | CHAMARAJANAGARA | Chamarajanagar | `indiapost:district:IN-KA:chamarajanagar` |
| IN-KA | DAVANGERE | Davanagere | `indiapost:district:IN-KA:davanagere` |
| IN-OD | ANUGUL | Angul | `indiapost:district:IN-OD:angul` |
| IN-OD | BALESHWAR | Balasore | `indiapost:district:IN-OD:balasore` |
| IN-OD | JAJAPUR | Jajpur | `indiapost:district:IN-OD:jajpur` |
| IN-OD | SONEPUR | Subarnapur | `indiapost:district:IN-OD:subarnapur` |
| IN-PB | FIROZEPUR | Ferozepur | `indiapost:district:IN-PB:ferozepur` |
| IN-TN | KANCHIPURAM | Kancheepuram | `indiapost:district:IN-TN:kancheepuram` |
| IN-TN | VILLUPURAM | Viluppuram | `indiapost:district:IN-TN:viluppuram` |
| IN-UK | RUDRA PRAYAG | Rudraprayag | `indiapost:district:IN-UK:rudraprayag` |
| IN-UK | UDAM SINGH NAGAR | Udham Singh Nagar | `indiapost:district:IN-UK:udham-singh-nagar` |
| IN-UK | UTTAR KASHI | Uttarkashi | `indiapost:district:IN-UK:uttarkashi` |
| IN-UP | KUSHI NAGAR | Kushinagar | `indiapost:district:IN-UP:kushinagar` |
| IN-UP | SANT KABEER NAGAR | Sant Kabir Nagar | `indiapost:district:IN-UP:sant-kabir-nagar` |
| IN-UP | SHRAVASTI | Shrawasti | `indiapost:district:IN-UP:shrawasti` |
| IN-UP | SIDDHARTH NAGAR | Siddharthnagar | `indiapost:district:IN-UP:siddharthnagar` |
| IN-WB | COOCHBEHAR | Cooch Behar | `indiapost:district:IN-WB:cooch-behar` |
| IN-WB | DINAJPUR DAKSHIN | Dakshin Dinajpur | `indiapost:district:IN-WB:dakshin-dinajpur` |
| IN-WB | MALDAH | Malda | `indiapost:district:IN-WB:malda` |
| IN-WB | 24 PARAGANAS NORTH | North 24 Parganas | `indiapost:district:IN-WB:north-24-parganas` |
| IN-WB | MEDINIPUR WEST | Paschim Medinipur | `indiapost:district:IN-WB:paschim-medinipur` |
| IN-WB | MEDINIPUR EAST | Purba Medinipur | `indiapost:district:IN-WB:purba-medinipur` |
| IN-WB | 24 PARAGANAS SOUTH | South 24 Parganas | `indiapost:district:IN-WB:south-24-parganas` |
| IN-WB | DINAJPUR UTTAR | Uttar Dinajpur | `indiapost:district:IN-WB:uttar-dinajpur` |

Other directory spellings differ from LGD's but are in use and are kept: Dang (LGD Dangs),
Narsinghpur (Narsimhapur), Kendrapara (Kendrapada), Barabanki (Bara Banki), Maharajganj
(Mahrajganj), Kabirdham (Kabeerdham), Agar Malwa (Agar-Malwa), Khandwa and Khargone (LGD adds
"(East Nimar)" and "(West Nimar)"), and the short forms Kanker, Dantewada, Balrampur and Baloda
Bazar (LGD: Uttar Bastar Kanker, Dakshin Bastar Dantewada, Balrampur-Ramanujganj,
Balodabazar-Bhatapara).

## Districts the directory lacks (56)

LGD lists these districts (2026.11.1 pack), most created since 2017; the directory files their PIN
areas under the district they were carved from, so a point in them answers that district (Noklak
and Shamator, Nagaland, had no PIN area of their own in LGD's tables either). They come back when
India Post updates its district column, or with an accepted source that draws them.

| State | District (LGD) | Answers as |
|---|---|---|
| IN-AP | Alluri Sitharama Raju | Visakhapatnam |
| IN-AP | Anakapalli | Visakhapatnam |
| IN-AP | Annamayya | Chittoor |
| IN-AP | Bapatla | Guntur |
| IN-AP | Dr. B.R. Ambedkar Konaseema | East Godavari |
| IN-AP | Eluru | West Godavari |
| IN-AP | Kakinada | East Godavari |
| IN-AP | Markapuram | Prakasam |
| IN-AP | NTR | Krishna |
| IN-AP | Nandyal | Kurnool |
| IN-AP | Palnadu | Guntur |
| IN-AP | Parvathipuram Manyam | Vizianagaram |
| IN-AP | Polavaram | East Godavari |
| IN-AP | Sri Sathya Sai | Ananthapuramu |
| IN-AP | Tirupati | Chittoor |
| IN-AR | Bichom | West Kameng |
| IN-AR | Kamle | Lower Subansiri |
| IN-AR | Keyi Panyor | Lower Subansiri |
| IN-AS | Bajali | Barpeta |
| IN-AS | Tamulpur | Baksa |
| IN-CG | Khairagarh-Chhuikhadan-Gandai | Rajnandgaon |
| IN-CG | Manendragarh-Chirmiri-Bharatpur(M C B) | Korea |
| IN-CG | Mohla-Manpur-Ambagarh Chouki | Rajnandgaon |
| IN-CG | Sakti | Janjgir-Champa |
| IN-CG | Sarangarh-Bilaigarh | Raigarh |
| IN-DL | Outer North | North West |
| IN-GA | Kushavati | South Goa |
| IN-GJ | Vav-Tharad | Banas Kantha |
| IN-HR | Hansi | Hisar |
| IN-KA | Vijayanagara | Ballari |
| IN-LA | Changthang | Leh Ladakh |
| IN-LA | Drass | Kargil |
| IN-LA | Nubra | Leh Ladakh |
| IN-LA | Sankoo | Kargil |
| IN-LA | Sham | Leh Ladakh |
| IN-LA | Zanskar | Kargil |
| IN-ML | Eastern West Khasi Hills | West Khasi Hills |
| IN-MP | Maihar | Satna |
| IN-MP | Mauganj | Rewa |
| IN-MP | Pandhurna | Chhindwara |
| IN-NL | Chumoukedima | Dimapur |
| IN-NL | Meluri | Phek |
| IN-NL | Niuland | Dimapur |
| IN-NL | Noklak | (none) |
| IN-NL | Shamator | (none) |
| IN-NL | Tseminyu | Kohima |
| IN-RJ | Balotra | Barmer |
| IN-RJ | Beawar | Ajmer |
| IN-RJ | Deeg | Bharatpur |
| IN-RJ | Didwana-Kuchaman | Nagaur |
| IN-RJ | Khairthal-Tijara | Alwar |
| IN-RJ | Kotputli-Behror | Alwar |
| IN-RJ | Phalodi | Jodhpur |
| IN-RJ | Salumbar | Udaipur |
| IN-SK | Pakyong | Gangtok |
| IN-SK | Soreng | Gyalshing |

In all: 733 districts against LGD's 786 (2026.11.1). On 110,228 India points of the golden corpus,
the district name changed at 11,688: 8,226 in a district the directory lacks, 1,423 another
spelling or long form, 1,140 capitalisation only (Lahaul and Spiti), and 899 PIN areas the
directory files under another district than LGD's villages did.
