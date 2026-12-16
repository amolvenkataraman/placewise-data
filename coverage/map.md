# Coverage by country: details behind the map

The map in the README colours each country by what a placewise lookup answers there, for at least 90% of its people (data 2026.12, computed 2026-12-15, from [`computed/2026.12.json`](computed/2026.12.json)). This file holds what the map leaves out: how each level is decided, admin depth, names in local languages, and every country's row.

## The six levels

| Level | Colour | What a lookup gives | Countries | People |
|---|---|---|---|---|
| Most extras | `#1d6b37` | accurate, with 6 or more of the 9 extras | 2 | 4.8% |
| Some extras | `#7fc466` | accurate, with 3 to 5 of the 9 extras | 0 | 0.0% |
| Accurate | `#3a78d0` | official state and city boundaries: every point answers accurately | 0 | 0.0% |
| Approximate | `#f3c234` | a city, but with known limits: the nearest point, Natural Earth state lines | 197 | 86.0% |
| Region only | `#ef8628` | country and state or province; no city for most people | 38 | 9.3% |
| No data | `#d1352b` | not measured, or nothing below the country | 20 | 0.0% |

How a country's level is decided, in order (the first rule that holds wins):

1. **No data**: the report has no number for it (no population cell falls in it), or admin 1 answers for under 90% of its people.
2. **Region only**: a city answers for under 90% of its people.
3. **Approximate**: a city answers for 90% or more, but with the known limits placewise's README lists: the city is the nearest GeoNames point rather than a municipal boundary, state lines are Natural Earth's 1:10m outlines, or (India) states and districts are unions of PIN-code areas.
4. **Accurate**: every point answers from official boundaries, the state or province (`usa/states`, `can/provinces`) and the city (`usa/places`, `can/csd`, `ind/cities`), with fewer than 3 of the 9 extras below.
5. **Some extras**: accurate, and 3 to 5 of the extras.
6. **Most extras**: accurate, and 6 or more of the extras.

The extras: counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports. Counties and districts and postcodes count when they answer for 90% of people; the others when the packs hold any in the country.

Not counted as city boundaries: `world-towns`' built-up outlines (GHS-SMOD), which trace where buildings are rather than a city's legal limit, and admin 2 units even where they are municipalities, while the engine names the city from points there.

## Admin depth

The deepest admin level placewise answers for 90% of a country's people, every level above it included.

| Deepest level | Countries |
|---|---|
| admin 3 | 2 |
| admin 2 | 136 |
| admin 1 | 99 |
| country | 4 |

## Names in a local language

A level counts when 90% of the country's people get its name in a language of the place's local-use list in [`datasets/languages/`](../datasets/languages/), the region's legal standard. placewise downloads English names by default; these are the local names it can give when asked.

| Level named locally | Countries | People |
|---|---|---|
| admin 1 | 83 | 37.3% |
| admin 2 | 108 | 58.7% |
| city | 63 | 33.6% |

## Every country

Best first. Local names: the share of people whose admin 1, admin 2 and city come with a local-language name.

| Country | Code | Level | Admin depth | City answered | Local names (admin 1 / admin 2 / city) | Extras |
|---|---|---|---|---|---|---|
| Canada | CA | Most extras | admin 3 | 98% | 99% / 78% / 78% | counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports |
| United States of America | US | Most extras | admin 2 | 100% | 100% / 99% / 100% | counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports |
| Afghanistan | AF | Approximate | admin 2 | 95% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Akrotiri Sovereign Base Area | WSB | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Albania | AL | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Algeria | DZ | Approximate | admin 1 | 96% | 0% / 0% / 0% | postcodes, lakes and rivers, landmarks, airports |
| American Samoa | AS | Approximate | admin 1 | 100% | 100% / 68% / 100% | postcodes, airports |
| Andorra | AD | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Angola | AO | Approximate | admin 2 | 98% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Anguilla | AI | Approximate | admin 1 | 100% | 99% / 0% / 100% | postcodes, landmarks, airports |
| Antigua and Barbuda | AG | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Argentina | AR | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Armenia | AM | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Aruba | AW | Approximate | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Australia | AU | Approximate | admin 2 | 99% | 100% / 93% / 99% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Austria | AT | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Azerbaijan | AZ | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Bahrain | BH | Approximate | admin 1 | 100% | 0% / 85% / 0% | landmarks, airports |
| Bangladesh | BD | Approximate | admin 2 | 98% | 0% / 0% / 5% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Barbados | BB | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Belarus | BY | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Belgium | BE | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Belize | BZ | Approximate | admin 1 | 100% | 100% / 0% / 97% | landmarks, airports |
| Benin | BJ | Approximate | admin 2 | 97% | 0% / 1% / 2% | counties and districts, lakes and rivers, landmarks, airports |
| Bermuda | BM | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Bhutan | BT | Approximate | admin 1 | 99% | 0% / 0% / 23% | lakes and rivers, landmarks, airports |
| Bosnia and Herzegovina | BA | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Botswana | BW | Approximate | admin 2 | 94% | 100% / 100% / 94% | counties and districts, lakes and rivers, landmarks, airports |
| Brazil | BR | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| British Virgin Islands | VG | Approximate | admin 1 | 99% | 100% / 0% / 99% | landmarks, airports |
| Brunei | BN | Approximate | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Bulgaria | BG | Approximate | admin 2 | 100% | 0% / 2% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Burundi | BI | Approximate | admin 2 | 100% | 100% / 100% / 100% | counties and districts, lakes and rivers, landmarks, airports |
| Cambodia | KH | Approximate | admin 2 | 99% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Cameroon | CM | Approximate | admin 2 | 92% | 100% / 100% / 91% | counties and districts, lakes and rivers, landmarks, airports |
| Cape Verde | CV | Approximate | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Cayman Islands | KY | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Chile | CL | Approximate | admin 2 | 99% | 0% / 97% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Colombia | CO | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Comoros | KM | Approximate | admin 1 | 100% | 0% / 64% / 0% | landmarks, airports |
| Costa Rica | CR | Approximate | admin 2 | 99% | 0% / 98% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Croatia | HR | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Cuba | CU | Approximate | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Curaçao | CW | Approximate | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Cyprus | CY | Approximate | admin 1 | 100% | 0% / 85% / 0% | postcodes, park outlines, landmarks, airports |
| Czech Republic | CZ | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Denmark | DK | Approximate | admin 2 | 100% | 0% / 92% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Dhekelia Cantonment | ESB | Approximate | admin 1 | 100% | 0% / 29% / 18% | postcodes |
| Djibouti | DJ | Approximate | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Dominica | DM | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Dominican Republic | DO | Approximate | admin 2 | 100% | 0% / 94% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| East Timor | TL | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts, landmarks, airports |
| Ecuador | EC | Approximate | admin 2 | 99% | 0% / 98% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Egypt | EG | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| El Salvador | SV | Approximate | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Equatorial Guinea | GQ | Approximate | admin 2 | 99% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Estonia | EE | Approximate | admin 2 | 100% | 0% / 90% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Eswatini | SZ | Approximate | admin 2 | 99% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Faroe Islands | FO | Approximate | admin 1 | 100% | 0% / 73% / 0% | postcodes, landmarks, airports |
| Federated States of Micronesia | FM | Approximate | admin 1 | 99% | 100% / 41% / 99% | landmarks, airports |
| Finland | FI | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| France | FR | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| French Polynesia | PF | Approximate | admin 1 | 93% | 0% / 0% / 0% | postcodes, landmarks, airports |
| Gabon | GA | Approximate | admin 1 | 95% | 0% / 1% / 0% | lakes and rivers, landmarks, airports |
| Georgia | GE | Approximate | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Germany | DE | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Gibraltar | GI | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, airports |
| Greece | GR | Approximate | admin 1 | 100% | 0% / 88% / 0% | park outlines, lakes and rivers, landmarks, airports |
| Grenada | GD | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Guam | GU | Approximate | admin 1 | 100% | 100% / 89% / 100% | postcodes, landmarks, airports |
| Guantanamo Bay Naval Base | USG | Approximate | admin 1 | 100% | 0% / 0% / 0% | none |
| Guatemala | GT | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Guernsey | GG | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Guinea-Bissau | GW | Approximate | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Haiti | HT | Approximate | admin 2 | 100% | 0% / 91% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Honduras | HN | Approximate | admin 2 | 99% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Hong Kong | HK | Approximate | admin 1 | 100% | 100% / 0% / 95% | lakes and rivers, landmarks, airports |
| Hungary | HU | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Iceland | IS | Approximate | admin 2 | 96% | 0% / 0% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| India | IN | Approximate | admin 2 | 99% | 100% / 99% / 99% | counties and districts, postcodes, curated regions, lakes and rivers, landmarks, airports |
| Indonesia | ID | Approximate | admin 2 | 96% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Iran | IR | Approximate | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Iraq | IQ | Approximate | admin 2 | 99% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Ireland | IE | Approximate | admin 2 | 100% | 100% / 97% / 100% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Isle of Man | IM | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Israel | IL | Approximate | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Italy | IT | Approximate | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Ivory Coast | CI | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Jamaica | JM | Approximate | admin 1 | 100% | 100% / 87% / 100% | landmarks, airports |
| Japan | JP | Approximate | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Jersey | JE | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Jordan | JO | Approximate | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Kazakhstan | KZ | Approximate | admin 2 | 93% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Kenya | KE | Approximate | admin 2 | 92% | 100% / 99% / 92% | counties and districts, lakes and rivers, landmarks, airports |
| Kosovo | XK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Kuwait | KW | Approximate | admin 2 | 99% | 0% / 0% / 0% | counties and districts, landmarks, airports |
| Kyrgyzstan | KG | Approximate | admin 2 | 97% | 0% / 97% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Latvia | LV | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Lebanon | LB | Approximate | admin 1 | 100% | 0% / 89% / 0% | landmarks, airports |
| Lesotho | LS | Approximate | admin 2 | 100% | 100% / 100% / 100% | counties and districts, lakes and rivers, landmarks, airports |
| Libya | LY | Approximate | admin 2 | 98% | 0% / 95% / 0% | counties and districts, landmarks, airports |
| Liechtenstein | LI | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Lithuania | LT | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Luxembourg | LU | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Macau | MO | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks, airports |
| Malaysia | MY | Approximate | admin 2 | 98% | 0% / 0% / 1% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Maldives | MV | Approximate | admin 1 | 94% | 0% / 0% / 0% | landmarks, airports |
| Malta | MT | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, park outlines, landmarks, airports |
| Marshall Islands | MH | Approximate | admin 1 | 98% | 100% / 7% / 98% | landmarks, airports |
| Mauritius | MU | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Mexico | MX | Approximate | admin 2 | 100% | 0% / 99% / 1% | counties and districts, postcodes, metro areas, lakes and rivers, landmarks, airports |
| Moldova | MD | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Monaco | MC | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, landmarks |
| Mongolia | MN | Approximate | admin 2 | 95% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Montenegro | ME | Approximate | admin 1 | 100% | 0% / 0% / 0% | park outlines, lakes and rivers, landmarks, airports |
| Montserrat | MS | Approximate | admin 1 | 100% | 100% / 0% / 100% | airports |
| Morocco | MA | Approximate | admin 1 | 99% | 0% / 0% / 0% | postcodes, lakes and rivers, landmarks, airports |
| Nauru | NR | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Netherlands | NL | Approximate | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| New Caledonia | NC | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, lakes and rivers, airports |
| New Zealand | NZ | Approximate | admin 1 | 99% | 100% / 0% / 99% | postcodes, lakes and rivers, landmarks, airports |
| Nicaragua | NI | Approximate | admin 1 | 96% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Nigeria | NG | Approximate | admin 2 | 97% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Niue | NU | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Norfolk Island | NF | Approximate | admin 1 | 100% | 100% / 32% / 100% | postcodes, airports |
| North Korea | KP | Approximate | admin 2 | 94% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| North Macedonia | MK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Northern Mariana Islands | MP | Approximate | admin 1 | 98% | 100% / 53% / 98% | postcodes, airports |
| Norway | NO | Approximate | admin 1 | 100% | 0% / 85% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Pakistan | PK | Approximate | admin 2 | 97% | 100% / 98% / 97% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Palau | PW | Approximate | admin 1 | 100% | 100% / 46% / 100% | landmarks, airports |
| Palestine | PS | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, landmarks |
| Panama | PA | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Paraguay | PY | Approximate | admin 2 | 95% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| People's Republic of China | CN | Approximate | admin 1 | 93% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Peru | PE | Approximate | admin 2 | 99% | 0% / 97% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Philippines | PH | Approximate | admin 1 | 100% | 100% / 89% / 100% | postcodes, lakes and rivers, landmarks, airports |
| Pitcairn Islands | PN | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks |
| Poland | PL | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Portugal | PT | Approximate | admin 2 | 100% | 0% / 94% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Puerto Rico | PR | Approximate | admin 2 | 100% | 100% / 95% / 100% | counties and districts, postcodes, metro areas, landmarks, airports |
| Qatar | QA | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, landmarks, airports |
| Republic of the Congo | CG | Approximate | admin 2 | 91% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Romania | RO | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Russia | RU | Approximate | admin 1 | 99% | 0% / 1% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Rwanda | RW | Approximate | admin 2 | 100% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Saint Barthélemy | BL | Approximate | admin 1 | 100% | 0% / 0% / 0% | airports |
| Saint Helena | SH | Approximate | admin 1 | 100% | 100% / 74% / 100% | landmarks, airports |
| Saint Kitts and Nevis | KN | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Saint Lucia | LC | Approximate | admin 2 | 100% | 100% / 91% / 100% | counties and districts, landmarks, airports |
| Saint Martin | MF | Approximate | admin 1 | 100% | 0% / 0% / 50% | postcodes, airports |
| Saint Pierre and Miquelon | PM | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, airports |
| Saint Vincent and the Grenadines | VC | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Samoa | WS | Approximate | admin 1 | 100% | 100% / 63% / 100% | landmarks, airports |
| San Marino | SM | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Saudi Arabia | SA | Approximate | admin 2 | 90% | 0% / 0% / 0% | counties and districts, landmarks, airports |
| Senegal | SN | Approximate | admin 2 | 96% | 0% / 96% / 3% | counties and districts, lakes and rivers, landmarks, airports |
| Serbia | RS | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Seychelles | SC | Approximate | admin 2 | 100% | 100% / 92% / 100% | counties and districts, landmarks, airports |
| Sierra Leone | SL | Approximate | admin 2 | 97% | 100% / 92% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Singapore | SG | Approximate | admin 2 | 100% | 100% / 99% / 100% | counties and districts, postcodes, landmarks, airports |
| Sint Maarten | SX | Approximate | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Slovakia | SK | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Slovenia | SI | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| South Africa | ZA | Approximate | admin 2 | 98% | 100% / 99% / 98% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| South Korea | KR | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Spain | ES | Approximate | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Sri Lanka | LK | Approximate | admin 2 | 95% | 0% / 94% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Suriname | SR | Approximate | admin 1 | 94% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Sweden | SE | Approximate | admin 2 | 99% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Switzerland | CH | Approximate | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Syria | SY | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| São Tomé and Príncipe | ST | Approximate | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Taiwan | TW | Approximate | admin 3 | 100% | 0% / 98% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Tajikistan | TJ | Approximate | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Thailand | TH | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| The Bahamas | BS | Approximate | admin 1 | 99% | 100% / 0% / 99% | lakes and rivers, landmarks, airports |
| The Gambia | GM | Approximate | admin 2 | 100% | 100% / 97% / 99% | counties and districts, landmarks, airports |
| Togo | TG | Approximate | admin 2 | 95% | 0% / 95% / 11% | counties and districts, lakes and rivers, landmarks, airports |
| Tonga | TO | Approximate | admin 1 | 99% | 100% / 32% / 99% | lakes and rivers, landmarks, airports |
| Trinidad and Tobago | TT | Approximate | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Tunisia | TN | Approximate | admin 2 | 100% | 0% / 94% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Turkey | TR | Approximate | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Turkish Republic of Northern Cyprus | CYN | Approximate | admin 1 | 100% | 0% / 83% / 0% | postcodes, landmarks |
| Turkmenistan | TM | Approximate | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Turks and Caicos Islands | TC | Approximate | admin 1 | 97% | 100% / 0% / 97% | landmarks, airports |
| Tuvalu | TV | Approximate | admin 1 | 95% | 100% / 0% / 95% | landmarks, airports |
| Uganda | UG | Approximate | admin 2 | 97% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Ukraine | UA | Approximate | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| United Arab Emirates | AE | Approximate | admin 1 | 98% | 0% / 0% / 0% | landmarks, airports |
| United Kingdom | GB | Approximate | admin 2 | 100% | 100% / 97% / 100% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| United States Virgin Islands | VI | Approximate | admin 1 | 100% | 100% / 72% / 100% | postcodes, landmarks, airports |
| Uruguay | UY | Approximate | admin 2 | 99% | 0% / 2% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Uzbekistan | UZ | Approximate | admin 2 | 97% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Venezuela | VE | Approximate | admin 2 | 98% | 0% / 97% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Vietnam | VN | Approximate | admin 2 | 100% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Wallis and Futuna | WF | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes, airports |
| Yemen | YE | Approximate | admin 2 | 99% | 0% / 98% / 0% | counties and districts, landmarks, airports |
| Åland | AX | Approximate | admin 1 | 100% | 0% / 0% / 0% | postcodes |
| Bolivia | BO | Region only | admin 2 | 88% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Burkina Faso | BF | Region only | admin 2 | 81% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Central African Republic | CF | Region only | admin 2 | 65% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Chad | TD | Region only | admin 2 | 68% | 0% / 100% / 3% | counties and districts, lakes and rivers, landmarks, airports |
| Cook Islands | CK | Region only | admin 1 | 61% | 100% / 0% / 61% | landmarks, airports |
| Democratic Republic of the Congo | CD | Region only | admin 2 | 60% | 0% / 100% / 3% | counties and districts, lakes and rivers, landmarks, airports |
| Eritrea | ER | Region only | admin 2 | 82% | 100% / 94% / 81% | counties and districts, landmarks, airports |
| Ethiopia | ET | Region only | admin 2 | 74% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Falkland Islands | FK | Region only | admin 1 | 89% | 100% / 0% / 89% | landmarks, airports |
| Fiji | FJ | Region only | admin 1 | 85% | 100% / 84% / 85% | landmarks, airports |
| Ghana | GH | Region only | admin 2 | 89% | 100% / 0% / 85% | counties and districts, lakes and rivers, landmarks, airports |
| Greenland | GL | Region only | admin 1 | 84% | 0% / 0% / 0% | postcodes, lakes and rivers, landmarks, airports |
| Guinea | GN | Region only | admin 2 | 83% | 0% / 99% / 3% | counties and districts, lakes and rivers, landmarks, airports |
| Guyana | GY | Region only | admin 1 | 89% | 100% / 84% / 88% | lakes and rivers, landmarks, airports |
| Kiribati | KI | Region only | admin 1 | 75% | 100% / 2% / 75% | landmarks, airports |
| Laos | LA | Region only | admin 2 | 80% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Liberia | LR | Region only | admin 2 | 84% | 100% / 94% / 79% | counties and districts, lakes and rivers, landmarks, airports |
| Madagascar | MG | Region only | admin 2 | 73% | 100% / 98% / 73% | counties and districts, lakes and rivers, landmarks, airports |
| Malawi | MW | Region only | admin 2 | 77% | 100% / 100% / 76% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Mali | ML | Region only | admin 2 | 64% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Mauritania | MR | Region only | admin 2 | 83% | 0% / 4% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Mozambique | MZ | Region only | admin 2 | 64% | 0% / 98% / 2% | counties and districts, lakes and rivers, landmarks, airports |
| Myanmar | MM | Region only | admin 2 | 84% | 0% / 96% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Namibia | NA | Region only | admin 2 | 84% | 100% / 94% / 80% | counties and districts, lakes and rivers, landmarks, airports |
| Nepal | NP | Region only | admin 2 | 90% | 0% / 0% / 9% | counties and districts, lakes and rivers, landmarks, airports |
| Niger | NE | Region only | admin 2 | 75% | 0% / 100% / 5% | counties and districts, lakes and rivers, landmarks, airports |
| Oman | OM | Region only | admin 2 | 90% | 0% / 92% / 0% | counties and districts, landmarks, airports |
| Papua New Guinea | PG | Region only | admin 2 | 63% | 100% / 91% / 63% | counties and districts, lakes and rivers, landmarks, airports |
| Solomon Islands | SB | Region only | admin 1 | 56% | 100% / 65% / 56% | landmarks, airports |
| Somalia | SO | Region only | admin 2 | 79% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Somaliland | SOL | Region only | admin 2 | 79% | 0% / 0% / 0% | counties and districts, landmarks |
| South Sudan | SS | Region only | admin 2 | 40% | 100% / 100% / 40% | counties and districts, lakes and rivers, landmarks, airports |
| Sudan | SD | Region only | admin 2 | 65% | 100% / 100% / 65% | counties and districts, lakes and rivers, landmarks, airports |
| Tanzania | TZ | Region only | admin 2 | 84% | 100% / 99% / 84% | counties and districts, lakes and rivers, landmarks, airports |
| Vanuatu | VU | Region only | admin 1 | 74% | 100% / 76% / 74% | lakes and rivers, landmarks, airports |
| Western Sahara | EH | Region only | admin 1 | 85% | 0% / 0% / 0% | landmarks, airports |
| Zambia | ZM | Region only | admin 2 | 74% | 100% / 100% / 73% | counties and districts, lakes and rivers, landmarks, airports |
| Zimbabwe | ZW | Region only | admin 2 | 59% | 100% / 100% / 59% | counties and districts, lakes and rivers, landmarks, airports |
| Ashmore and Cartier Islands | ATC | No data | – | – | – | – |
| Australian Indian Ocean Territories | IOA | No data | – | – | – | – |
| Baikonur | KAB | No data | – | – | – | – |
| Bajo Nuevo Bank | BJN | No data | – | – | – | – |
| Bir Tawil | BRT | No data | country | – | – / – / – | none |
| Brazilian Island | BRI | No data | – | – | – | – |
| British Indian Ocean Territory | IO | No data | – | – | – | – |
| Clipperton Island | CLP | No data | – | – | – | – |
| Coral Sea Islands | CSI | No data | – | – | – | – |
| French Southern and Antarctic Lands | TF | No data | – | – | – | – |
| Heard Island and McDonald Islands | HM | No data | – | – | – | – |
| Scarborough Shoal | SCR | No data | – | – | – | – |
| Serranilla Bank | SER | No data | country | – | – / – / – | none |
| Siachen Glacier | KAS | No data | – | – | – | – |
| South Georgia and the South Sandwich Islands | GS | No data | – | – | – | – |
| Southern Patagonian Ice Field | SPI | No data | country | 0% | 0% / 100% / 0% | counties and districts |
| Spratly Islands | PGA | No data | – | – | – | – |
| United Nations Buffer Zone in Cyprus | CNM | No data | country | 100% | 0% / 100% / 0% | counties and districts, postcodes |
| United States Minor Outlying Islands | UM | No data | – | – | – | – |
| Vatican City | VA | No data | – | – | – | – |

Generated by `python -m packbuild.coverage map` with the map; do not edit by hand.
