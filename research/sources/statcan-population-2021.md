---
updates: multiyear
---

# statcan-population-2021: Statistics Canada 2021 Census population and dwelling counts

## What it is

Publisher: Statistics Canada. Product: Census of Population 2021, population and dwelling
counts, three data tables (100% data, reference date May 11, 2021):

| Table | Title | Released | DOI |
|---|---|---|---|
| 98-10-0002-01 | Population and dwelling counts: Canada and census subdivisions (municipalities) | 2022-02-09 | https://doi.org/10.25318/9810000201-eng |
| 98-10-0005-01 | Population and dwelling counts: Canada, provinces and territories, census metropolitan areas and census agglomerations | 2022-02-09 | https://doi.org/10.25318/9810000501-eng |
| 98-10-0019-01 | Population and dwelling counts: Canada and forward sortation areas © | 2023-03-29 | https://doi.org/10.25318/9810001901-eng |

## Where it comes from

Landing page: https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000201

Download URLs packbuild uses (full-table CSV zips):

| Key | URL |
|---|---|
| csd | https://www150.statcan.gc.ca/n1/tbl/csv/98100002-eng.zip |
| cma | https://www150.statcan.gc.ca/n1/tbl/csv/98100005-eng.zip |
| fsa | https://www150.statcan.gc.ca/n1/tbl/csv/98100019-eng.zip |

A HEAD request for `98100002-eng.zip` answered HTTP 200 on 2026-12-15, but the table pages on
www150.statcan.gc.ca answered scripts with HTTP 403 (browser check) the same day, so they were
read from Internet Archive copies:

- http://web.archive.org/web/20261212022746/https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000201
- http://web.archive.org/web/20261106021430/https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810000501
- http://web.archive.org/web/20261015103220/https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=9810001901

## Terms

Registry licence id: `LicenseRef-StatCan-Open-Licence`. Registry credit: "Adapted from Statistics
Canada, Census of Population 2021, Population and dwelling counts (tables 98-10-0002-01,
98-10-0005-01 and 98-10-0019-01), reference date May 11, 2021. This does not constitute an
endorsement by Statistics Canada of this product. This data includes information copied with
permission from Canada Post Corporation. Postal code is an official mark of Canada Post
Corporation."

The table pages give a "How to cite" line ("Statistics Canada. Table 98-10-0002-01 Population and
dwelling counts: Canada and census subdivisions (municipalities)", with the DOI) and no licence
text of their own; Statistics Canada data tables come under the Statistics Canada Open Licence,
which defines its subject matter to include "data files, databases, [...] tables":

> "Information" means the compilation of non-confidential results from any Statistics Canada activities, including data files, databases, public use microdata files, publications, tables, graphs, maps, reports and text for which Statistics Canada is the owner or a licensee of all intellectual property rights and made available to you in accordance with this licence [...]

> Subject to this licence, Statistics Canada grants you a worldwide, royalty-free, non-exclusive licence to:
> use, reproduce, publish, freely distribute, or sell the Information;
> use, reproduce, publish, freely distribute, or sell Value-added Products; and,
> sublicence any or all such rights, under terms consistent with this licence.
> In doing any of the above, you shall:
> reproduce the Information accurately;
> not use the Information in a way that suggests that Statistics Canada endorses you or your use of the Information;
> not misrepresent the Information or its source; [...]

> (b) Where any Information is contained within a Value-added Product, you shall include on such Value-added Product the following notice:
> Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product.

> Intellectual property rights that third parties may have in the Information shall remain their property.

https://www.statcan.gc.ca/en/terms-conditions/open-licence (date modified 2025-07-10; retrieved
2026-12-15, live).

Table 98-10-0019-01's footnote on its FSA dimension carries the Canada Post notice:

> © This data includes information copied with permission from Canada Post Corporation.
> OM: Postal code is an official mark of Canada Post Corporation.

Archived table page for 98-10-0019-01 (link above; retrieved 2026-12-15), from the footnote data
embedded in the page.

Assessment: the licence id is supported. The registry credit is the licence's Value-added Product
notice with the three tables named, followed by table 98-10-0019-01's Canada Post notice (added
2026-12-15; before then the credit left it out and relied on the FSA boundary file's credit, which
carries the same notice, appearing in the same pack). The credit now stands on its own. The remarks on Canada Post material in statcan-fsa-2021 apply
here too.

## Coverage

Canada: population and dwelling counts for Canada, provinces and territories, census divisions,
census subdivisions, CMAs and CAs (whole and by provincial part), and 1,643 forward sortation
areas. 2021 Census (with 2016 comparisons in the first two tables). Reference date 2021-05-11.

## Quirks and how packbuild uses it

- Full-table CSV downloads, joined to the 2021 boundaries on DGUID.
- 98-10-0002-01 covers Canada, provinces and territories, CDs and CSDs; 98-10-0005-01 CMAs and
  CAs; 98-10-0019-01 FSAs.
- 63 CSDs (incompletely enumerated Indian reserves and settlements) have no count (symbol
  `..`); they are stored as null, not zero.
- Feeds `can/provinces`, `can/cd`, `can/csd`, `can/cma`, `can/fsa`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `cma/98100005-eng.zip` | 2026-12-15 | 23,676 | `d289e3647cdddede1b61beb08931fd975caa311bc2f690c1dc96e7724d4ceac7` | yes |
| `csd/98100002-eng.zip` | 2026-12-15 | 551,875 | `36ab6c8f3f6b82d70d9dea927cb5cf04f6fbf9b543a7ad543695e6ea70d22876` | yes |
| `fsa/98100019-eng.zip` | 2026-12-15 | 124,531 | `ff65fc06b0d3435d6588592c225e0f90c41a34156269dac0c596c8f63045eaac` | yes |
<!-- lock:end -->
