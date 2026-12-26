---
updates: weekly
---

# nrcan-cgndb: Canadian Geographical Names Database (CGNDB)

## What it is

Publisher: Natural Resources Canada (NRCan), Canada Centre for Mapping and Earth Observation.
Dataset: "Canadian Geographical Names - CGN", the weekly extract of the Canadian Geographical
Names Data Base, the authoritative database of names approved by the Geographical Names Board of
Canada (GNBC) and its provincial and territorial members. The build reads the national
English-format CSV.

## Where it comes from

Landing page: https://open.canada.ca/data/en/dataset/e27c6eba-3c5d-4051-9db2-082dc6411c2c (Open
Government Portal record; first published 2017-04-20, frequency weekly).

Download URL packbuild uses:

| Key | URL |
|---|---|
| populated_places | https://ftp.maps.canada.ca/pub/nrcan_rncan/vector/geobase_cgn_toponyme/prov_csv_eng/cgn_canada_csv_eng.zip |

The directory listing showed the file dated 2026-12-02 on 2026-12-15; a HEAD request answered
HTTP 200.

## Terms

Registry licence id: `OGL-Canada-2.0`. Registry credit: "Contains information licensed under the
Open Government Licence – Canada (Canadian Geographical Names Database, Natural Resources Canada)."

Portal record (CKAN API):

> license_title: Open Government Licence - Canada
> license_url: https://open.canada.ca/en/open-government-licence-canada

https://open.canada.ca/data/api/3/action/package_show?id=e27c6eba-3c5d-4051-9db2-082dc6411c2c
(retrieved 2026-12-15). The record's `attribution` field is empty: NRCan specifies no attribution
statement of its own.

ISO metadata on the FTP site:

> © Department of Natural Resources Canada. All rights reserved. © Le ministère des Ressources naturelles Canada. Tous droits réservés

> Open Government Licence - Canada (http://open.canada.ca/en/open-government-licence-canada) Licence du gouvernement ouvert - Canada (http://ouvert.canada.ca/fr/licence-du-gouvernement-ouvert-canada)

(`useLimitation` elements of)
https://ftp.maps.canada.ca/pub/nrcan_rncan/vector/geobase_cgn_toponyme/metadata/cgn_CA_20201125_nap.xml
(retrieved 2026-12-15). The "All rights reserved" line states Crown copyright; the licence line
grants the rights.

Open Government Licence - Canada, version 2.0, operative clauses:

> The Information Provider grants you a worldwide, royalty-free, perpetual, non-exclusive licence to use the Information, including for commercial purposes, subject to the terms below.
>
> You are free to:
> Copy, modify, publish, translate, adapt, distribute or otherwise use the Information in any medium, mode or format for any lawful purpose.
>
> You must, where you do any of the above:
> Acknowledge the source of the Information by including any attribution statement specified by the Information Provider(s) and, where possible, provide a link to this licence.
>
> If the Information Provider does not provide a specific attribution statement, or if you are using Information from several information providers and multiple attributions are not practical for your product or application, you must use the following attribution statement:
> Contains information licensed under the Open Government Licence – Canada.

> This licence does not grant you any right to use:
> Personal Information;
> third party rights the Information Provider is not authorized to license;
> the names, crests, logos, or other official symbols of the Information Provider; and
> Information subject to other intellectual property rights, including patents, trade-marks and official marks.

https://open.canada.ca/en/open-government-licence-canada (retrieved 2026-12-15).

Assessment: the licence id is supported by the portal record and the dataset's own metadata. The
credit is the licence's default statement plus the dataset and provider, which fits since NRCan
gives no statement of its own; packs should also link the licence URL ("where possible").

## Coverage

Canada: the Canadian landmass and waters. Official names in the language they were decided in
(English, French, or Indigenous languages), not translated. Refreshed weekly; the archived copy
fixes the edition.

## Quirks and how packbuild uses it

- The Canada pack keeps generic category "Populated Place" (hamlets, communities, towns, urban
  communities, neighbourhoods, Montreal's boroughs: about 26,000 points) without railway points,
  post offices, stations and former or vacated places.
- The "Relevance at Scale" field is used as a prominence.
- Coordinates are NAD83, used as WGS84. Points only, no boundaries or populations.
- The portal record carries a content advisory that the database contains historical terms that
  are racist, offensive and derogatory, which naming authorities are addressing.
- Feeds `can/populated_places`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `populated_places/cgn_canada_csv_eng.zip` | 2026-12-15 | 16,269,502 | `ad6ca6171bbd1592ce2f2d8f1752e035910ac6c25099c785db9672bd5f252f97` | yes |
<!-- lock:end -->
