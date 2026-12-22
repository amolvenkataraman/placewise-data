# Coverage by country: details behind the map

The map in the README colours each country by what a placewise lookup answers there, for at least 90% of its people (data 2026.12.1, computed 2026-12-20, from [`computed/2026.12.1.json`](computed/2026.12.1.json)). This file holds what the map leaves out: how each level is decided, admin depth, names in local languages, and every country's row.

## The seven levels

| Level | Colour | What a lookup gives | Countries | People |
|---|---|---|---|---|
| Most extras | `#1d6b37` | accurate, with 4 or more of the 6 extras | 2 | 4.8% |
| Some extras | `#7fc466` | accurate, with 2 or 3 of the 6 extras | 0 | 0.0% |
| Accurate | `#2a5fb8` | official state and city boundaries: every point answers accurately | 0 | 0.0% |
| Mostly accurate | `#8cc3ee` | the city, town or village from municipal boundaries for 70% or more of people | 28 | 9.7% |
| Approximate | `#f3c234` | a city, but with known limits: the nearest point, Natural Earth state lines | 169 | 76.3% |
| Region only | `#ef8628` | country and state or province; no city for most people | 36 | 9.2% |
| No data | `#d1352b` | not measured, or nothing below the country | 22 | 0.0% |

How a country's level is decided, in order (the first rule that holds wins):

1. **No data**: the report has no number for it (no population cell falls in it), or admin 1 answers for under 90% of its people.
2. **Accurate**: a city answers for 90% or more, and every point answers from official boundaries, the state or province (`usa/states`, `can/provinces`) and the city (`usa/places`, `can/csd`). **Some extras** with 2 or 3 of the 6 extras below, **Most extras** with 4 or more.
3. **Mostly accurate**: the country's admin 2 units are municipalities, the city, town or village a person would name, and they answer for 70% or more of its people. A nearest-point geocoder names the wrong one near their edges; these boundaries don't. State lines can still be Natural Earth's.
4. **Region only**: a city answers for under 90% of its people.
5. **Approximate**: a city answers for 90% or more, but with the known limits placewise's README lists: the city is the nearest GeoNames point rather than a municipal boundary, state lines are Natural Earth's 1:10m outlines, or (India) states and districts are unions of PIN-code areas.

The countries whose admin 2 units are municipalities (from each source's record in [`research/admin2-sources.md`](../research/admin2-sources.md)); départements, Kreise, provinces and the like are not:

| Code | Layer | Units |
|---|---|---|
| BR | `bra/admin2` | municípios (IBGE via COD-AB) |
| MX | `mex/admin2` | municipios (INEGI via COD-AB) |
| JP | `jpn/admin2` | shi, machi, mura and Tokyo's special wards (MLIT N03) |
| CO | `col/admin2` | municipios (DANE via COD-AB) |
| AU | `aus/admin2` | local government areas (ABS) |
| TW | `twn/admin2` | townships, cities and districts (NLSC) |
| KR | `asia/admin2` | si, gun and gu (COD-AB) |
| NL | `western-europe/admin2` | gemeenten (COD-AB) |
| LU | `western-europe/admin2` | communes (COD-AB) |
| NO | `northern-europe/admin2` | kommuner (COD-AB) |
| SE | `northern-europe/admin2` | kommuner (COD-AB) |
| FI | `northern-europe/admin2` | kunnat (COD-AB) |
| DK | `northern-europe/admin2` | kommuner (COD-AB) |
| LT | `northern-europe/admin2` | savivaldybės (COD-AB) |
| LV | `northern-europe/admin2` | pagasti and towns (COD-AB) |
| EE | `northern-europe/admin2` | omavalitsused (COD-AB) |
| IS | `northern-europe/admin2` | sveitarfélög (COD-AB) |
| PT | `southern-europe/admin2` | concelhos (COD-AB) |
| HR | `southern-europe/admin2` | gradovi and općine (COD-AB) |
| RS | `southern-europe/admin2` | gradovi and opštine (COD-AB) |
| SI | `southern-europe/admin2` | naselja, the settlements (COD-AB) |
| BG | `eastern-europe/admin2` | obshtini (COD-AB) |
| GT | `world-country/admin2` | municipios (COD-AB) |
| CR | `world-country/admin2` | cantones (COD-AB) |
| PA | `world-country/admin2` | distritos (COD-AB) |
| HN | `world-country/admin2` | municipios (COD-AB) |
| EC | `south-america/admin2` | cantones (COD-AB) |
| PY | `south-america/admin2` | distritos (COD-AB) |

The extras: counties and districts, postcode areas, metro areas, curated regions, park outlines, city and county parks. Counties and districts count when they answer for 90% of people; metro areas and curated regions for 5% (less is a neighbour's metro area reaching over a border); postcode areas and parks when the packs hold any in the country. Below the greens, a country's extras show as stripes over its colour: light green for 2 or 3, dark green for 4 or more.

Available worldwide, so not counted: lakes and rivers, landmarks, airports, postcode points, time zones. The world packs hold them for nearly every country; postcode points give the nearest code, not the area a place is in.

Not counted as city boundaries: `world-towns`' built-up outlines (GHS-SMOD), which trace where buildings are rather than a city's legal limit.

## Admin depth

The deepest admin level placewise answers for 90% of a country's people, every level above it included.

| Deepest level | Countries |
|---|---|
| admin 3 | 10 |
| admin 2 | 152 |
| admin 1 | 73 |
| country | 1 |

## Names in a local language

A level counts when 90% of the country's people get its name in a language of the place's local-use list in [`datasets/languages/`](../datasets/languages/), the region's legal standard. placewise downloads English names by default; these are the local names it can give when asked.

| Level named locally | Countries | People |
|---|---|---|
| admin 1 | 83 | 37.3% |
| admin 2 | 115 | 61.0% |
| city | 64 | 34.1% |

## Every country

Best first. Local names: the share of people whose admin 1, admin 2 and city come with a local-language name.

| Country | Code | Level | Admin depth | City answered | Local names (admin 1 / admin 2 / city) | Extras |
|---|---|---|---|---|---|---|
| Canada | CA | Most extras | admin 3 | 98% | 99% / 97% / 98% | counties and districts, postcode areas, metro areas, curated regions, park outlines, city and county parks |
| United States of America | US | Most extras | admin 2 | 100% | 100% / 99% / 100% | counties and districts, postcode areas, metro areas, curated regions, park outlines, city and county parks |
| Australia | AU | Mostly accurate | admin 2 | 99% | 100% / 97% / 99% | counties and districts |
| Brazil | BR | Mostly accurate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Bulgaria | BG | Mostly accurate | admin 2 | 100% | 0% / 1% / 0% | counties and districts |
| Colombia | CO | Mostly accurate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Costa Rica | CR | Mostly accurate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Croatia | HR | Mostly accurate | admin 2 | 100% | 0% / 96% / 0% | counties and districts |
| Denmark | DK | Mostly accurate | admin 2 | 100% | 0% / 96% / 0% | counties and districts |
| Ecuador | EC | Mostly accurate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Estonia | EE | Mostly accurate | admin 2 | 100% | 0% / 97% / 0% | counties and districts |
| Finland | FI | Mostly accurate | admin 2 | 100% | 0% / 97% / 0% | counties and districts |
| Guatemala | GT | Mostly accurate | admin 2 | 99% | 0% / 100% / 0% | counties and districts |
| Honduras | HN | Mostly accurate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Iceland | IS | Mostly accurate | admin 1 | 96% | 0% / 0% / 0% | none |
| Japan | JP | Mostly accurate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| Latvia | LV | Mostly accurate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| Lithuania | LT | Mostly accurate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| Luxembourg | LU | Mostly accurate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Mexico | MX | Mostly accurate | admin 2 | 100% | 0% / 100% / 1% | counties and districts |
| Netherlands | NL | Mostly accurate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| Norway | NO | Mostly accurate | admin 1 | 100% | 0% / 89% / 0% | none |
| Panama | PA | Mostly accurate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Paraguay | PY | Mostly accurate | admin 2 | 95% | 0% / 100% / 0% | counties and districts |
| Portugal | PT | Mostly accurate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| Serbia | RS | Mostly accurate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Slovenia | SI | Mostly accurate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| South Korea | KR | Mostly accurate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Sweden | SE | Mostly accurate | admin 2 | 99% | 0% / 96% / 0% | counties and districts |
| Taiwan | TW | Mostly accurate | admin 3 | 100% | 0% / 99% / 0% | counties and districts |
| Afghanistan | AF | Approximate | admin 2 | 95% | 0% / 0% / 0% | counties and districts |
| Akrotiri Sovereign Base Area | WSB | Approximate | admin 1 | 100% | 0% / 7% / 0% | none |
| Albania | AL | Approximate | admin 3 | 100% | 0% / 0% / 0% | counties and districts |
| Algeria | DZ | Approximate | admin 3 | 96% | 0% / 0% / 0% | counties and districts |
| American Samoa | AS | Approximate | admin 1 | 100% | 100% / 89% / 100% | none |
| Andorra | AD | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Angola | AO | Approximate | admin 2 | 98% | 0% / 0% / 1% | counties and districts |
| Anguilla | AI | Approximate | admin 1 | 100% | 99% / 0% / 100% | none |
| Antigua and Barbuda | AG | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Argentina | AR | Approximate | admin 2 | 99% | 0% / 100% / 0% | counties and districts |
| Armenia | AM | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Aruba | AW | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Austria | AT | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Azerbaijan | AZ | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Bahrain | BH | Approximate | admin 1 | 100% | 0% / 79% / 0% | none |
| Bangladesh | BD | Approximate | admin 2 | 98% | 0% / 0% / 5% | counties and districts |
| Barbados | BB | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Belarus | BY | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Belgium | BE | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Belize | BZ | Approximate | admin 1 | 100% | 100% / 1% / 97% | none |
| Benin | BJ | Approximate | admin 2 | 96% | 0% / 1% / 1% | counties and districts |
| Bermuda | BM | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Bhutan | BT | Approximate | admin 2 | 99% | 0% / 1% / 15% | counties and districts |
| Bosnia and Herzegovina | BA | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Botswana | BW | Approximate | admin 2 | 94% | 100% / 100% / 94% | counties and districts |
| British Virgin Islands | VG | Approximate | admin 1 | 99% | 100% / 0% / 99% | none |
| Brunei | BN | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Burundi | BI | Approximate | admin 2 | 99% | 100% / 100% / 99% | counties and districts |
| Cambodia | KH | Approximate | admin 2 | 99% | 0% / 1% / 0% | counties and districts |
| Cameroon | CM | Approximate | admin 2 | 91% | 100% / 100% / 91% | counties and districts |
| Cape Verde | CV | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Cayman Islands | KY | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Chile | CL | Approximate | admin 2 | 99% | 0% / 98% / 0% | counties and districts |
| Comoros | KM | Approximate | admin 1 | 100% | 0% / 84% / 0% | none |
| Cuba | CU | Approximate | admin 2 | 99% | 0% / 0% / 0% | counties and districts |
| Curaçao | CW | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Cyprus | CY | Approximate | admin 2 | 100% | 0% / 96% / 0% | counties and districts |
| Czech Republic | CZ | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Dhekelia Cantonment | ESB | Approximate | admin 1 | 100% | 0% / 57% / 6% | none |
| Djibouti | DJ | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Dominica | DM | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Dominican Republic | DO | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| East Timor | TL | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts |
| Egypt | EG | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| El Salvador | SV | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Equatorial Guinea | GQ | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Eswatini | SZ | Approximate | admin 2 | 99% | 100% / 100% / 97% | counties and districts |
| Faroe Islands | FO | Approximate | admin 1 | 100% | 0% / 85% / 0% | none |
| Federated States of Micronesia | FM | Approximate | admin 1 | 99% | 100% / 66% / 99% | none |
| France | FR | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| French Polynesia | PF | Approximate | admin 1 | 93% | 0% / 0% / 0% | none |
| Gabon | GA | Approximate | admin 2 | 95% | 0% / 1% / 0% | counties and districts |
| Georgia | GE | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Germany | DE | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Gibraltar | GI | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Greece | GR | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts |
| Grenada | GD | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Guam | GU | Approximate | admin 2 | 100% | 100% / 96% / 100% | counties and districts |
| Guernsey | GG | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Guinea-Bissau | GW | Approximate | admin 1 | 99% | 0% / 0% / 0% | none |
| Haiti | HT | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts |
| Hong Kong | HK | Approximate | admin 2 | 100% | 100% / 98% / 99% | counties and districts |
| Hungary | HU | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| India | IN | Approximate | admin 3 | 99% | 100% / 100% / 99% | counties and districts, postcode areas, curated regions |
| Indonesia | ID | Approximate | admin 2 | 97% | 0% / 0% / 0% | counties and districts |
| Iran | IR | Approximate | admin 3 | 99% | 0% / 0% / 0% | counties and districts |
| Iraq | IQ | Approximate | admin 2 | 99% | 0% / 100% / 0% | counties and districts |
| Ireland | IE | Approximate | admin 2 | 100% | 100% / 98% / 100% | counties and districts |
| Isle of Man | IM | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Israel | IL | Approximate | admin 3 | 100% | 0% / 1% / 0% | counties and districts |
| Italy | IT | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| Ivory Coast | CI | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Jamaica | JM | Approximate | admin 2 | 100% | 100% / 96% / 100% | counties and districts |
| Jersey | JE | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Jordan | JO | Approximate | admin 3 | 100% | 0% / 0% / 0% | counties and districts |
| Kazakhstan | KZ | Approximate | admin 2 | 93% | 0% / 0% / 0% | counties and districts |
| Kenya | KE | Approximate | admin 2 | 92% | 100% / 99% / 92% | counties and districts |
| Kosovo | XK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Kuwait | KW | Approximate | admin 2 | 99% | 0% / 0% / 0% | counties and districts |
| Kyrgyzstan | KG | Approximate | admin 2 | 97% | 0% / 98% / 0% | counties and districts |
| Lebanon | LB | Approximate | admin 2 | 100% | 0% / 96% / 0% | counties and districts |
| Lesotho | LS | Approximate | admin 2 | 100% | 100% / 100% / 100% | counties and districts |
| Libya | LY | Approximate | admin 2 | 98% | 0% / 98% / 0% | counties and districts |
| Liechtenstein | LI | Approximate | admin 1 | 100% | 0% / 13% / 0% | none |
| Macau | MO | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Malaysia | MY | Approximate | admin 2 | 98% | 0% / 0% / 0% | counties and districts |
| Maldives | MV | Approximate | admin 1 | 95% | 0% / 0% / 0% | none |
| Malta | MT | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Marshall Islands | MH | Approximate | admin 1 | 98% | 100% / 15% / 98% | none |
| Mauritius | MU | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Moldova | MD | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Monaco | MC | Approximate | admin 1 | 100% | 0% / 22% / 0% | none |
| Mongolia | MN | Approximate | admin 2 | 95% | 0% / 100% / 0% | counties and districts |
| Montenegro | ME | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Montserrat | MS | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Morocco | MA | Approximate | admin 3 | 99% | 0% / 0% / 0% | counties and districts |
| Nauru | NR | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| New Caledonia | NC | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| New Zealand | NZ | Approximate | admin 2 | 99% | 100% / 0% / 99% | counties and districts |
| Nicaragua | NI | Approximate | admin 2 | 96% | 0% / 0% / 0% | counties and districts |
| Nigeria | NG | Approximate | admin 2 | 97% | 100% / 100% / 97% | counties and districts |
| Niue | NU | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Norfolk Island | NF | Approximate | admin 2 | 100% | 100% / 97% / 100% | counties and districts |
| North Korea | KP | Approximate | admin 2 | 94% | 0% / 0% / 0% | counties and districts |
| North Macedonia | MK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Northern Mariana Islands | MP | Approximate | admin 1 | 98% | 100% / 83% / 98% | none |
| Oman | OM | Approximate | admin 2 | 90% | 0% / 95% / 0% | counties and districts |
| Pakistan | PK | Approximate | admin 2 | 98% | 100% / 98% / 97% | counties and districts |
| Palau | PW | Approximate | admin 1 | 100% | 100% / 62% / 100% | none |
| Palestine | PS | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| People's Republic of China | CN | Approximate | admin 3 | 93% | 0% / 0% / 0% | counties and districts |
| Peru | PE | Approximate | admin 2 | 99% | 0% / 98% / 0% | counties and districts |
| Philippines | PH | Approximate | admin 2 | 100% | 100% / 93% / 100% | counties and districts |
| Pitcairn Islands | PN | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Poland | PL | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Puerto Rico | PR | Approximate | admin 2 | 100% | 100% / 98% / 100% | counties and districts, metro areas |
| Qatar | QA | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| Republic of the Congo | CG | Approximate | admin 2 | 92% | 0% / 1% / 0% | counties and districts |
| Romania | RO | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Russia | RU | Approximate | admin 2 | 99% | 0% / 1% / 0% | counties and districts |
| Rwanda | RW | Approximate | admin 2 | 100% | 100% / 100% / 99% | counties and districts |
| Saint Barthélemy | BL | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Saint Helena | SH | Approximate | admin 1 | 100% | 100% / 89% / 100% | none |
| Saint Kitts and Nevis | KN | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Saint Lucia | LC | Approximate | admin 2 | 100% | 100% / 90% / 100% | counties and districts |
| Saint Martin | MF | Approximate | admin 1 | 100% | 0% / 0% / 17% | none |
| Saint Pierre and Miquelon | PM | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Saint Vincent and the Grenadines | VC | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Samoa | WS | Approximate | admin 1 | 100% | 100% / 81% / 100% | none |
| San Marino | SM | Approximate | admin 1 | 100% | 0% / 13% / 0% | none |
| Saudi Arabia | SA | Approximate | admin 2 | 90% | 0% / 0% / 0% | counties and districts |
| Senegal | SN | Approximate | admin 2 | 96% | 0% / 98% / 3% | counties and districts |
| Seychelles | SC | Approximate | admin 1 | 100% | 100% / 78% / 100% | none |
| Sierra Leone | SL | Approximate | admin 2 | 96% | 100% / 97% / 96% | counties and districts |
| Singapore | SG | Approximate | admin 2 | 100% | 100% / 99% / 100% | counties and districts |
| Sint Maarten | SX | Approximate | admin 1 | 100% | 100% / 0% / 96% | none |
| Slovakia | SK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| South Africa | ZA | Approximate | admin 2 | 98% | 100% / 100% / 98% | counties and districts |
| Spain | ES | Approximate | admin 2 | 100% | 0% / 97% / 0% | counties and districts |
| Sri Lanka | LK | Approximate | admin 2 | 95% | 0% / 97% / 0% | counties and districts |
| Suriname | SR | Approximate | admin 1 | 94% | 0% / 0% / 0% | none |
| Switzerland | CH | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| Syria | SY | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| São Tomé and Príncipe | ST | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Tajikistan | TJ | Approximate | admin 2 | 99% | 0% / 0% / 0% | counties and districts |
| Thailand | TH | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts |
| The Bahamas | BS | Approximate | admin 1 | 99% | 100% / 0% / 99% | none |
| The Gambia | GM | Approximate | admin 2 | 100% | 100% / 98% / 99% | counties and districts |
| Togo | TG | Approximate | admin 2 | 95% | 0% / 97% / 11% | counties and districts |
| Tonga | TO | Approximate | admin 1 | 99% | 100% / 77% / 99% | none |
| Trinidad and Tobago | TT | Approximate | admin 1 | 100% | 100% / 0% / 100% | none |
| Tunisia | TN | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| Turkey | TR | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts |
| Turkish Republic of Northern Cyprus | CYN | Approximate | admin 2 | 100% | 0% / 94% / 0% | counties and districts |
| Turkmenistan | TM | Approximate | admin 1 | 99% | 0% / 0% / 0% | none |
| Turks and Caicos Islands | TC | Approximate | admin 1 | 97% | 100% / 0% / 97% | none |
| Tuvalu | TV | Approximate | admin 1 | 95% | 100% / 0% / 95% | none |
| Uganda | UG | Approximate | admin 2 | 98% | 100% / 100% / 97% | counties and districts |
| Ukraine | UA | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts |
| United Arab Emirates | AE | Approximate | admin 1 | 98% | 0% / 0% / 0% | none |
| United Kingdom | GB | Approximate | admin 2 | 100% | 100% / 98% / 100% | counties and districts |
| United States Virgin Islands | VI | Approximate | admin 1 | 100% | 100% / 89% / 100% | none |
| Uruguay | UY | Approximate | admin 2 | 99% | 0% / 1% / 0% | counties and districts |
| Uzbekistan | UZ | Approximate | admin 2 | 97% | 0% / 1% / 0% | counties and districts |
| Venezuela | VE | Approximate | admin 2 | 98% | 0% / 98% / 0% | counties and districts |
| Vietnam | VN | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts |
| Wallis and Futuna | WF | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Yemen | YE | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts |
| Åland | AX | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Bolivia | BO | Region only | admin 2 | 87% | 0% / 0% / 0% | counties and districts |
| Burkina Faso | BF | Region only | admin 2 | 81% | 0% / 100% / 0% | counties and districts |
| Central African Republic | CF | Region only | admin 2 | 67% | 0% / 100% / 0% | counties and districts |
| Chad | TD | Region only | admin 2 | 68% | 0% / 100% / 2% | counties and districts |
| Cook Islands | CK | Region only | admin 1 | 61% | 100% / 0% / 61% | none |
| Democratic Republic of the Congo | CD | Region only | admin 2 | 61% | 0% / 100% / 3% | counties and districts |
| Eritrea | ER | Region only | admin 2 | 82% | 100% / 95% / 81% | counties and districts |
| Ethiopia | ET | Region only | admin 2 | 74% | 0% / 0% / 0% | counties and districts |
| Falkland Islands | FK | Region only | admin 1 | 89% | 100% / 0% / 89% | none |
| Fiji | FJ | Region only | admin 1 | 86% | 100% / 89% / 86% | none |
| Ghana | GH | Region only | admin 2 | 89% | 100% / 0% / 86% | counties and districts |
| Greenland | GL | Region only | admin 1 | 84% | 0% / 0% / 0% | none |
| Guinea | GN | Region only | admin 2 | 83% | 0% / 100% / 3% | counties and districts |
| Guyana | GY | Region only | admin 2 | 89% | 100% / 96% / 89% | counties and districts |
| Kiribati | KI | Region only | admin 1 | 75% | 100% / 21% / 75% | none |
| Laos | LA | Region only | admin 2 | 80% | 0% / 100% / 0% | counties and districts |
| Liberia | LR | Region only | admin 2 | 84% | 100% / 97% / 80% | counties and districts |
| Madagascar | MG | Region only | admin 2 | 73% | 100% / 99% / 73% | counties and districts |
| Malawi | MW | Region only | admin 2 | 77% | 100% / 100% / 75% | counties and districts |
| Mali | ML | Region only | admin 2 | 64% | 0% / 100% / 0% | counties and districts |
| Mauritania | MR | Region only | admin 2 | 83% | 0% / 3% / 0% | counties and districts |
| Mozambique | MZ | Region only | admin 2 | 64% | 0% / 99% / 2% | counties and districts |
| Myanmar | MM | Region only | admin 2 | 84% | 0% / 98% / 0% | counties and districts |
| Namibia | NA | Region only | admin 2 | 83% | 100% / 99% / 80% | counties and districts |
| Nepal | NP | Region only | admin 2 | 89% | 0% / 0% / 9% | counties and districts |
| Niger | NE | Region only | admin 2 | 75% | 0% / 100% / 5% | counties and districts |
| Papua New Guinea | PG | Region only | admin 2 | 63% | 100% / 94% / 63% | counties and districts |
| Solomon Islands | SB | Region only | admin 1 | 56% | 100% / 75% / 56% | none |
| Somalia | SO | Region only | admin 2 | 79% | 0% / 1% / 1% | counties and districts |
| Somaliland | SOL | Region only | admin 2 | 79% | 0% / 0% / 0% | counties and districts |
| South Sudan | SS | Region only | admin 2 | 40% | 100% / 100% / 40% | counties and districts |
| Sudan | SD | Region only | admin 2 | 65% | 100% / 100% / 65% | counties and districts |
| Tanzania | TZ | Region only | admin 2 | 84% | 100% / 100% / 84% | counties and districts |
| Vanuatu | VU | Region only | admin 1 | 75% | 100% / 78% / 75% | none |
| Zambia | ZM | Region only | admin 2 | 74% | 100% / 100% / 73% | counties and districts |
| Zimbabwe | ZW | Region only | admin 2 | 59% | 100% / 100% / 59% | counties and districts |
| Ashmore and Cartier Islands | ATC | No data | – | – | – | – |
| Australian Indian Ocean Territories | IOA | No data | – | – | – | – |
| Baikonur | KAB | No data | – | – | – | – |
| Bajo Nuevo Bank | BJN | No data | – | – | – | – |
| Bir Tawil | BRT | No data | – | – | – | – |
| Brazilian Island | BRI | No data | – | – | – | – |
| British Indian Ocean Territory | IO | No data | – | – | – | – |
| Clipperton Island | CLP | No data | – | – | – | – |
| Coral Sea Islands | CSI | No data | – | – | – | – |
| French Southern and Antarctic Lands | TF | No data | – | – | – | – |
| Guantanamo Bay Naval Base | USG | No data | – | – | – | – |
| Heard Island and McDonald Islands | HM | No data | – | – | – | – |
| Scarborough Shoal | SCR | No data | – | – | – | – |
| Serranilla Bank | SER | No data | – | – | – | – |
| Siachen Glacier | KAS | No data | – | – | – | – |
| South Georgia and the South Sandwich Islands | GS | No data | – | – | – | – |
| Southern Patagonian Ice Field | SPI | No data | – | – | – | – |
| Spratly Islands | PGA | No data | – | – | – | – |
| United Nations Buffer Zone in Cyprus | CNM | No data | – | – | – | – |
| United States Minor Outlying Islands | UM | No data | – | – | – | – |
| Vatican City | VA | No data | – | – | – | – |
| Western Sahara | EH | No data | country | 16% | 0% / 0% / 0% | none |

Generated by `python -m packbuild.coverage map` with the map; do not edit by hand.
