# Coverage by country: details behind the map

The map in the README colours each country by what a placewise lookup answers there, for at least 90% of its people (data 2026.12, computed 2026-12-15, from [`computed/2026.12.json`](computed/2026.12.json)). This file holds what the map leaves out: how each level is decided, admin depth, names in local languages, and every country's row.

## The six levels

| Level | Colour | What a lookup gives | Countries | People |
|---|---|---|---|---|
| Everything | `#1d6b37` | city outlines and every extra placewise has | 2 | 4.8% |
| Lots of extras | `#7fc466` | city boundaries and most extras | 0 | 0.0% |
| City outlines | `#3a78d0` | the city's own boundary, with a few extras | 0 | 0.0% |
| City points | `#f3c234` | the nearest city as a point, as other reverse geocoders give | 197 | 86.0% |
| Region only | `#ef8628` | country and state or province; no city for most people | 38 | 9.3% |
| No data | `#d1352b` | not measured, or nothing below the country | 20 | 0.0% |

How a country's level is decided, in order (the first rule that holds wins):

1. **No data**: the report has no number for it (no population cell falls in it), or admin 1 answers for under 90% of its people.
2. **Region only**: a city answers for under 90% of its people.
3. **City points**: a city answers for 90% or more, but only as the nearest GeoNames point; no pack holds the country's official city boundaries.
4. **City outlines**: a pack holds official city boundaries (`usa/places`, `can/csd`, `ind/cities`), with fewer than 6 of the 9 extras below.
5. **Lots of extras**: city outlines and 6 to 8 of the extras.
6. **Everything**: city outlines and every extra.

The extras: counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports. Counties and districts and postcodes count when they answer for 90% of people; the others when the packs hold any in the country.

Not counted as city outlines: `world-towns`' built-up outlines (GHS-SMOD), which trace where buildings are rather than a city's legal limit, and admin 2 units even where they are municipalities, while the engine names the city from points there.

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
| Canada | CA | Everything | admin 3 | 98% | 99% / 78% / 78% | counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports |
| United States of America | US | Everything | admin 2 | 100% | 100% / 99% / 100% | counties and districts, postcodes, metro areas, curated regions, park outlines, city and county parks, lakes and rivers, landmarks, airports |
| Afghanistan | AF | City points | admin 2 | 95% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Akrotiri Sovereign Base Area | WSB | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Albania | AL | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Algeria | DZ | City points | admin 1 | 96% | 0% / 0% / 0% | postcodes, lakes and rivers, landmarks, airports |
| American Samoa | AS | City points | admin 1 | 100% | 100% / 68% / 100% | postcodes, airports |
| Andorra | AD | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Angola | AO | City points | admin 2 | 98% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Anguilla | AI | City points | admin 1 | 100% | 99% / 0% / 100% | postcodes, landmarks, airports |
| Antigua and Barbuda | AG | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Argentina | AR | City points | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Armenia | AM | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Aruba | AW | City points | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Australia | AU | City points | admin 2 | 99% | 100% / 93% / 99% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Austria | AT | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Azerbaijan | AZ | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Bahrain | BH | City points | admin 1 | 100% | 0% / 85% / 0% | landmarks, airports |
| Bangladesh | BD | City points | admin 2 | 98% | 0% / 0% / 5% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Barbados | BB | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Belarus | BY | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Belgium | BE | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Belize | BZ | City points | admin 1 | 100% | 100% / 0% / 97% | landmarks, airports |
| Benin | BJ | City points | admin 2 | 97% | 0% / 1% / 2% | counties and districts, lakes and rivers, landmarks, airports |
| Bermuda | BM | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Bhutan | BT | City points | admin 1 | 99% | 0% / 0% / 23% | lakes and rivers, landmarks, airports |
| Bosnia and Herzegovina | BA | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Botswana | BW | City points | admin 2 | 94% | 100% / 100% / 94% | counties and districts, lakes and rivers, landmarks, airports |
| Brazil | BR | City points | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| British Virgin Islands | VG | City points | admin 1 | 99% | 100% / 0% / 99% | landmarks, airports |
| Brunei | BN | City points | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Bulgaria | BG | City points | admin 2 | 100% | 0% / 2% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Burundi | BI | City points | admin 2 | 100% | 100% / 100% / 100% | counties and districts, lakes and rivers, landmarks, airports |
| Cambodia | KH | City points | admin 2 | 99% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Cameroon | CM | City points | admin 2 | 92% | 100% / 100% / 91% | counties and districts, lakes and rivers, landmarks, airports |
| Cape Verde | CV | City points | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Cayman Islands | KY | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Chile | CL | City points | admin 2 | 99% | 0% / 97% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Colombia | CO | City points | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Comoros | KM | City points | admin 1 | 100% | 0% / 64% / 0% | landmarks, airports |
| Costa Rica | CR | City points | admin 2 | 99% | 0% / 98% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Croatia | HR | City points | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Cuba | CU | City points | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Curaçao | CW | City points | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Cyprus | CY | City points | admin 1 | 100% | 0% / 85% / 0% | postcodes, park outlines, landmarks, airports |
| Czech Republic | CZ | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Denmark | DK | City points | admin 2 | 100% | 0% / 92% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Dhekelia Cantonment | ESB | City points | admin 1 | 100% | 0% / 29% / 18% | postcodes |
| Djibouti | DJ | City points | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Dominica | DM | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Dominican Republic | DO | City points | admin 2 | 100% | 0% / 94% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| East Timor | TL | City points | admin 2 | 100% | 0% / 95% / 0% | counties and districts, landmarks, airports |
| Ecuador | EC | City points | admin 2 | 99% | 0% / 98% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Egypt | EG | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| El Salvador | SV | City points | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Equatorial Guinea | GQ | City points | admin 2 | 99% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Estonia | EE | City points | admin 2 | 100% | 0% / 90% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Eswatini | SZ | City points | admin 2 | 99% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Faroe Islands | FO | City points | admin 1 | 100% | 0% / 73% / 0% | postcodes, landmarks, airports |
| Federated States of Micronesia | FM | City points | admin 1 | 99% | 100% / 41% / 99% | landmarks, airports |
| Finland | FI | City points | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| France | FR | City points | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| French Polynesia | PF | City points | admin 1 | 93% | 0% / 0% / 0% | postcodes, landmarks, airports |
| Gabon | GA | City points | admin 1 | 95% | 0% / 1% / 0% | lakes and rivers, landmarks, airports |
| Georgia | GE | City points | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Germany | DE | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Gibraltar | GI | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, airports |
| Greece | GR | City points | admin 1 | 100% | 0% / 88% / 0% | park outlines, lakes and rivers, landmarks, airports |
| Grenada | GD | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Guam | GU | City points | admin 1 | 100% | 100% / 89% / 100% | postcodes, landmarks, airports |
| Guantanamo Bay Naval Base | USG | City points | admin 1 | 100% | 0% / 0% / 0% | none |
| Guatemala | GT | City points | admin 2 | 99% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Guernsey | GG | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Guinea-Bissau | GW | City points | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Haiti | HT | City points | admin 2 | 100% | 0% / 91% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Honduras | HN | City points | admin 2 | 99% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Hong Kong | HK | City points | admin 1 | 100% | 100% / 0% / 95% | lakes and rivers, landmarks, airports |
| Hungary | HU | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Iceland | IS | City points | admin 2 | 96% | 0% / 0% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| India | IN | City points | admin 2 | 99% | 100% / 99% / 99% | counties and districts, postcodes, curated regions, lakes and rivers, landmarks, airports |
| Indonesia | ID | City points | admin 2 | 96% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Iran | IR | City points | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Iraq | IQ | City points | admin 2 | 99% | 0% / 100% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Ireland | IE | City points | admin 2 | 100% | 100% / 97% / 100% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Isle of Man | IM | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Israel | IL | City points | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Italy | IT | City points | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Ivory Coast | CI | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Jamaica | JM | City points | admin 1 | 100% | 100% / 87% / 100% | landmarks, airports |
| Japan | JP | City points | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Jersey | JE | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Jordan | JO | City points | admin 1 | 100% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Kazakhstan | KZ | City points | admin 2 | 93% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Kenya | KE | City points | admin 2 | 92% | 100% / 99% / 92% | counties and districts, lakes and rivers, landmarks, airports |
| Kosovo | XK | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Kuwait | KW | City points | admin 2 | 99% | 0% / 0% / 0% | counties and districts, landmarks, airports |
| Kyrgyzstan | KG | City points | admin 2 | 97% | 0% / 97% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Latvia | LV | City points | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Lebanon | LB | City points | admin 1 | 100% | 0% / 89% / 0% | landmarks, airports |
| Lesotho | LS | City points | admin 2 | 100% | 100% / 100% / 100% | counties and districts, lakes and rivers, landmarks, airports |
| Libya | LY | City points | admin 2 | 98% | 0% / 95% / 0% | counties and districts, landmarks, airports |
| Liechtenstein | LI | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Lithuania | LT | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Luxembourg | LU | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Macau | MO | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks, airports |
| Malaysia | MY | City points | admin 2 | 98% | 0% / 0% / 1% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Maldives | MV | City points | admin 1 | 94% | 0% / 0% / 0% | landmarks, airports |
| Malta | MT | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, park outlines, landmarks, airports |
| Marshall Islands | MH | City points | admin 1 | 98% | 100% / 7% / 98% | landmarks, airports |
| Mauritius | MU | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Mexico | MX | City points | admin 2 | 100% | 0% / 99% / 1% | counties and districts, postcodes, metro areas, lakes and rivers, landmarks, airports |
| Moldova | MD | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Monaco | MC | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, landmarks |
| Mongolia | MN | City points | admin 2 | 95% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Montenegro | ME | City points | admin 1 | 100% | 0% / 0% / 0% | park outlines, lakes and rivers, landmarks, airports |
| Montserrat | MS | City points | admin 1 | 100% | 100% / 0% / 100% | airports |
| Morocco | MA | City points | admin 1 | 99% | 0% / 0% / 0% | postcodes, lakes and rivers, landmarks, airports |
| Nauru | NR | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Netherlands | NL | City points | admin 2 | 100% | 0% / 98% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| New Caledonia | NC | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, lakes and rivers, airports |
| New Zealand | NZ | City points | admin 1 | 99% | 100% / 0% / 99% | postcodes, lakes and rivers, landmarks, airports |
| Nicaragua | NI | City points | admin 1 | 96% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Nigeria | NG | City points | admin 2 | 97% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Niue | NU | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Norfolk Island | NF | City points | admin 1 | 100% | 100% / 32% / 100% | postcodes, airports |
| North Korea | KP | City points | admin 2 | 94% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| North Macedonia | MK | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Northern Mariana Islands | MP | City points | admin 1 | 98% | 100% / 53% / 98% | postcodes, airports |
| Norway | NO | City points | admin 1 | 100% | 0% / 85% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Pakistan | PK | City points | admin 2 | 97% | 100% / 98% / 97% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Palau | PW | City points | admin 1 | 100% | 100% / 46% / 100% | landmarks, airports |
| Palestine | PS | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, landmarks |
| Panama | PA | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Paraguay | PY | City points | admin 2 | 95% | 0% / 100% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| People's Republic of China | CN | City points | admin 1 | 93% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Peru | PE | City points | admin 2 | 99% | 0% / 97% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Philippines | PH | City points | admin 1 | 100% | 100% / 89% / 100% | postcodes, lakes and rivers, landmarks, airports |
| Pitcairn Islands | PN | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks |
| Poland | PL | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Portugal | PT | City points | admin 2 | 100% | 0% / 94% / 0% | counties and districts, park outlines, lakes and rivers, landmarks, airports |
| Puerto Rico | PR | City points | admin 2 | 100% | 100% / 95% / 100% | counties and districts, postcodes, metro areas, landmarks, airports |
| Qatar | QA | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, landmarks, airports |
| Republic of the Congo | CG | City points | admin 2 | 91% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Romania | RO | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Russia | RU | City points | admin 1 | 99% | 0% / 1% / 0% | postcodes, park outlines, lakes and rivers, landmarks, airports |
| Rwanda | RW | City points | admin 2 | 100% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Saint Barthélemy | BL | City points | admin 1 | 100% | 0% / 0% / 0% | airports |
| Saint Helena | SH | City points | admin 1 | 100% | 100% / 74% / 100% | landmarks, airports |
| Saint Kitts and Nevis | KN | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Saint Lucia | LC | City points | admin 2 | 100% | 100% / 91% / 100% | counties and districts, landmarks, airports |
| Saint Martin | MF | City points | admin 1 | 100% | 0% / 0% / 50% | postcodes, airports |
| Saint Pierre and Miquelon | PM | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, airports |
| Saint Vincent and the Grenadines | VC | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Samoa | WS | City points | admin 1 | 100% | 100% / 63% / 100% | landmarks, airports |
| San Marino | SM | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, landmarks |
| Saudi Arabia | SA | City points | admin 2 | 90% | 0% / 0% / 0% | counties and districts, landmarks, airports |
| Senegal | SN | City points | admin 2 | 96% | 0% / 96% / 3% | counties and districts, lakes and rivers, landmarks, airports |
| Serbia | RS | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Seychelles | SC | City points | admin 2 | 100% | 100% / 92% / 100% | counties and districts, landmarks, airports |
| Sierra Leone | SL | City points | admin 2 | 97% | 100% / 92% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Singapore | SG | City points | admin 2 | 100% | 100% / 99% / 100% | counties and districts, postcodes, landmarks, airports |
| Sint Maarten | SX | City points | admin 1 | 100% | 100% / 0% / 100% | postcodes, landmarks, airports |
| Slovakia | SK | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Slovenia | SI | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| South Africa | ZA | City points | admin 2 | 98% | 100% / 99% / 98% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| South Korea | KR | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Spain | ES | City points | admin 2 | 100% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Sri Lanka | LK | City points | admin 2 | 95% | 0% / 94% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Suriname | SR | City points | admin 1 | 94% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Sweden | SE | City points | admin 2 | 99% | 0% / 95% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Switzerland | CH | City points | admin 2 | 100% | 0% / 100% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| Syria | SY | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| São Tomé and Príncipe | ST | City points | admin 1 | 100% | 0% / 0% / 0% | landmarks, airports |
| Taiwan | TW | City points | admin 3 | 100% | 0% / 98% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Tajikistan | TJ | City points | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Thailand | TH | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| The Bahamas | BS | City points | admin 1 | 99% | 100% / 0% / 99% | lakes and rivers, landmarks, airports |
| The Gambia | GM | City points | admin 2 | 100% | 100% / 97% / 99% | counties and districts, landmarks, airports |
| Togo | TG | City points | admin 2 | 95% | 0% / 95% / 11% | counties and districts, lakes and rivers, landmarks, airports |
| Tonga | TO | City points | admin 1 | 99% | 100% / 32% / 99% | lakes and rivers, landmarks, airports |
| Trinidad and Tobago | TT | City points | admin 1 | 100% | 100% / 0% / 100% | landmarks, airports |
| Tunisia | TN | City points | admin 2 | 100% | 0% / 94% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Turkey | TR | City points | admin 2 | 100% | 0% / 96% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Turkish Republic of Northern Cyprus | CYN | City points | admin 1 | 100% | 0% / 83% / 0% | postcodes, landmarks |
| Turkmenistan | TM | City points | admin 1 | 99% | 0% / 0% / 0% | lakes and rivers, landmarks, airports |
| Turks and Caicos Islands | TC | City points | admin 1 | 97% | 100% / 0% / 97% | landmarks, airports |
| Tuvalu | TV | City points | admin 1 | 95% | 100% / 0% / 95% | landmarks, airports |
| Uganda | UG | City points | admin 2 | 97% | 100% / 100% / 97% | counties and districts, lakes and rivers, landmarks, airports |
| Ukraine | UA | City points | admin 2 | 100% | 0% / 99% / 0% | counties and districts, postcodes, park outlines, lakes and rivers, landmarks, airports |
| United Arab Emirates | AE | City points | admin 1 | 98% | 0% / 0% / 0% | landmarks, airports |
| United Kingdom | GB | City points | admin 2 | 100% | 100% / 97% / 100% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| United States Virgin Islands | VI | City points | admin 1 | 100% | 100% / 72% / 100% | postcodes, landmarks, airports |
| Uruguay | UY | City points | admin 2 | 99% | 0% / 2% / 0% | counties and districts, postcodes, lakes and rivers, landmarks, airports |
| Uzbekistan | UZ | City points | admin 2 | 97% | 0% / 1% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Venezuela | VE | City points | admin 2 | 98% | 0% / 97% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Vietnam | VN | City points | admin 2 | 100% | 0% / 0% / 0% | counties and districts, lakes and rivers, landmarks, airports |
| Wallis and Futuna | WF | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes, airports |
| Yemen | YE | City points | admin 2 | 99% | 0% / 98% / 0% | counties and districts, landmarks, airports |
| Åland | AX | City points | admin 1 | 100% | 0% / 0% / 0% | postcodes |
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
