---
updates: irregular
---

# cldr: Unicode CLDR (cldr-json 49.0.0)

## What it is

The Unicode Common Locale Data Repository (CLDR), published by Unicode, Inc., in its JSON form
(`unicode-org/cldr-json`), release 49.0.0 (tag commit `a4b67247b446fd51b475991017a2481911210c60`,
GitHub release published 2026-10-22; cldr.unicode.org lists CLDR 49 dated 2026-10-22).

## Where it comes from

- Landing page: https://cldr.unicode.org (downloads: https://cldr.unicode.org/index/downloads)
- Repository: https://github.com/unicode-org/cldr-json
- Downloads packbuild uses (all pinned to the `49.0.0` tag on raw.githubusercontent.com):
  - `measurement_data`: .../cldr-json/49.0.0/cldr-json/cldr-core/supplemental/measurementData.json
  - `week_data`: .../cldr-core/supplemental/weekData.json
  - `likely_subtags`: .../cldr-core/supplemental/likelySubtags.json
  - `available_locales`: .../cldr-core/availableLocales.json
  - `currencies_en`: .../cldr-numbers-full/main/en/currencies.json
  - `currency_data`: .../cldr-core/supplemental/currencyData.json
  - `territory_info`: .../cldr-core/supplemental/territoryInfo.json
  - `dates`: .../cldr-dates-full/main/ (a prefix: `<locale>/ca-gregorian.json` per territory's
    likely locale)

  (prefix: `https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/`)

## Terms

Registry licence id: `Unicode-3.0`. Registry credit line: "Unicode Common Locale Data Repository
(CLDR), Copyright © 2015-2024 Unicode, Inc., Unicode License v3". The terms support the id.

> All Unicode Data Files and Unicode Software are subject to the terms and conditions of the free
> and open-source Unicode License v3, unless otherwise indicated by specific restriction,
> permission, or license identified at the point of release or in such software, data file, or
> other documentation.

https://www.unicode.org/copyright.html (retrieved 2026-12-15). The same page defines "Data Files"
to include "all computer data files under [...] https://github.com/unicode-org/".

> For license information, see the Unicode Terms of Use.

https://cldr.unicode.org/index/downloads (retrieved 2026-12-15)

> Permission is hereby granted, free of charge, to any person obtaining a copy of data files and
> any associated documentation (the "Data Files") or software and any associated documentation (the
> "Software") to deal in the Data Files or Software without restriction, including without
> limitation the rights to use, copy, modify, merge, publish, distribute, and/or sell copies of the
> Data Files or Software, and to permit persons to whom the Data Files or Software are furnished to
> do so, provided that either (a) this copyright and permission notice appear with all copies of
> the Data Files or Software, or (b) this copyright and permission notice appear in associated
> Documentation.

> Except as contained in this notice, the name of a copyright holder shall not be used in
> advertising or otherwise to promote the sale, use or other dealings in these Data Files or
> Software without prior written authorization of the copyright holder.

https://www.unicode.org/license.txt (retrieved 2026-12-15; headed "UNICODE LICENSE V3",
"Copyright © 1991-2026 Unicode, Inc.")

The `LICENSE` file in cldr-json at tag 49.0.0
(https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/LICENSE, retrieved 2026-12-15) is
the same Unicode License V3 with "Copyright © 2015-2024 Unicode, Inc.", which is where the registry's
year range comes from; the packages' `package.json` says `"license": "Unicode-3.0"`.

Points to note:

- The condition is the whole "copyright and permission notice", not only a credit line. The
  registry credit line names the licence but is not the notice: the full text of the licence
  (from the 49.0.0 `LICENSE` file) must go with the packs or in their documentation. Until
  2026-12-15 nothing in placewise carried it: neither ATTRIBUTION.md nor the generated
  `src/placewise/constants/countries/currency_codes.py`, which is derived from CLDR
  `currencyData` and ships in the package. Since then ATTRIBUTION.md prints the full notice
  wherever a CLDR source is listed, and packbuild.currency_codes writes it into the generated
  module as a comment (a country-to-currency-code table may be too factual to attract copyright,
  but the safe course is to ship the notice). No other file placewise ships holds CLDR data; the
  world pack's country facts are covered by the pack's ATTRIBUTION.md.
- Non-endorsement clause: Unicode's name may not be used to promote placewise.
- The licence opens with a click-wrap style "NOTICE TO USER" (acceptance by use); it adds no
  further condition.

## Coverage

Supplemental data for every territory (currency, measurement system, first day of the week,
likely subtags, the languages spoken with their population share and official status) and
resolved locale data for the locales used (English currency names and symbols; the Gregorian short
date pattern of each territory's likely locale). Vintage: CLDR 49 (October 2026).

## Quirks and how packbuild uses it

From the registry (`sources/countries.json`):

- Feeds `world/country_facts` and the generated `constants/countries/currency_codes.py`.
- Currency per territory: the first current legal tender in `currencyData` (an ISO 4217 code),
  with its English name and symbols; also the package's offline `currency_codes` table.
- Measurement system (CLDR "UK" is read as imperial-mixed) and first day of the week, falling back
  to CLDR's world default (001) as CLDR does.
- Short date pattern of each territory's likely locale (`likelySubtags` "und-XX"), read from
  `<dates><locale>/ca-gregorian.json`; cldr-json locale files are resolved, so a regional locale
  already carries what it inherits.
- CLDR has no driving side (that comes from `wikidata`).
- `territoryInfo` seeds the curated language policy dataset (`datasets/languages/`, see
  `research/languages.md`): per territory, each language's `_populationPercent` and
  `_officialStatus` (`official`, `de_facto_official`, `official_regional`, `official_minority`).
  Its tags are CLDR's (`zh_Hant`, with underscores) and its regional languages are listed per
  country, not per subdivision. `packbuild.languages seed` writes the candidate order; the dataset
  is curated from it by hand, and placewise reads only the dataset.

## Names (placewise#14)

`sources/names.json` adds `common`: `https://unicode.org/Public/cldr/49/cldr-common-49.zip` (37 MB,
the release's XML), read in place: territory names of every locale (`common/main/*.xml`, with
`alt="short"` and `alt="variant"` forms and `draft` levels), subdivision names
(`common/subdivisions/*.xml`, 101 locales), `languageAlias` (supplementalMetadata.xml),
`likelySubtags.xml` and territoryInfo's official languages (supplementalData.xml). One download
instead of one cldr-json file per locale; it is the same release (49) as the cldr-json 49.0.0 files.

Its `LICENSE` differs from cldr-json's in two ways that matter before anything from it ships:

> Copyright © 2001–2026 Unicode, Inc.

so a pack built from it must carry that year range, not cldr-json's 2015-2024 (the registry credit
and `UNICODE_NOTICE` in placewise's `constants/licences.py` pin cldr-json's); and the file opens
with terms for the LDML specification (UTS #35) "made available in this repository", which forbid
public redistribution of the specification. The data files are covered by the second part: "All
other content in this repo is released under UNICODE LICENSE V3", and each XML file says
`SPDX-License-Identifier: Unicode-3.0`. The prototype reads only data files.

Most subdivision names outside `en` are `draft="provisional"` (214,448 of the 275,767 candidate
rows CLDR gives; `research/names-coverage.md`); the prototype keeps the draft level in the source
(`cldr~provisional`) and ranks those below Wikidata and GeoNames.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `available_locales/availableLocales.json` | 2026-12-15 | 9,609 | `f96e42e059182a3ae1329f7e5d380442e84753c2a2c12119cc1c5c468ff6f620` | yes |
| `common/cldr-common-49.zip` | 2026-12-15 | 37,372,589 | `78403d8d6fb1fed6e208bf9001bf5be00bb5abfd9f8110dae062bf49309d6a89` | yes |
| `currencies_en/currencies.json` | 2026-12-15 | 71,418 | `50c29c39b6d54444e2e0e72245c22e75ff567d85060da9a531e3590aa4064f66` | yes |
| `currency_data/currencyData.json` | 2026-12-15 | 71,167 | `c187138fb1a91508056924caa7e11a63d4d579c2f34176949afa817f7ed63715` | yes |
| `dates/af-NA/ca-gregorian.json` | 2026-12-15 | 18,776 | `790bde016accf09c1df53c613d72d9ddce514563805e2680c64a70641bfaeea9` | yes |
| `dates/ak/ca-gregorian.json` | 2026-12-15 | 17,540 | `acc0aab915dcb7db7b7bc3a7c7d0c5b1955c6ca1bd00e0ac76b2c50348ac064d` | yes |
| `dates/am/ca-gregorian.json` | 2026-12-15 | 19,515 | `fd472ff644bb6ca6ddc5f27c1bee0612f3d1715f816f7fb57169afa18f3743f9` | yes |
| `dates/ar-AE/ca-gregorian.json` | 2026-12-15 | 21,031 | `6ddc94354cca6306abac1daad11c7d1fbfa2c074f40de4ff2a571cb86beb174c` | yes |
| `dates/ar-BH/ca-gregorian.json` | 2026-12-15 | 21,046 | `8707a2d9cb1b64218a14b20c14780369a08e129251bbd75cd030cae6330bc9c3` | yes |
| `dates/ar-DZ/ca-gregorian.json` | 2026-12-15 | 21,014 | `9ff4df5f2e5902f9424416ce03c562456701a8877232e18232d35178f30eb4ed` | yes |
| `dates/ar-EG/ca-gregorian.json` | 2026-12-15 | 21,046 | `8faaf5289107366fe78d93bfc6f5999391b39d922fb3927b370c498d416eff31` | yes |
| `dates/ar-EH/ca-gregorian.json` | 2026-12-15 | 21,046 | `ff6b5bc36c4a57c7e0f2e6f2a432de2d426b3517d4efe58c122f0b8ebac3e5dc` | yes |
| `dates/ar-IQ/ca-gregorian.json` | 2026-12-15 | 21,167 | `6ec8281fd1c84e46c8abea726818c1498e47e0abb8cc8432510c664d8bc23466` | yes |
| `dates/ar-JO/ca-gregorian.json` | 2026-12-15 | 21,166 | `bb860cff52efc524b53397750213142396dfc598c96244521a30ba5d30aa0c96` | yes |
| `dates/ar-KM/ca-gregorian.json` | 2026-12-15 | 21,042 | `dcfc4a96b7ce38e386b9b07c8eaed9acc77a53388066044e5edc830a98b2b948` | yes |
| `dates/ar-KW/ca-gregorian.json` | 2026-12-15 | 21,046 | `45fe8bfd8d34fda9152b59dc794a14d336ad75090c54a4ee9f0cff1fc8ee4d68` | yes |
| `dates/ar-LB/ca-gregorian.json` | 2026-12-15 | 21,166 | `0c007242a44518c8b778b977bfc5808d20824d4743665d1426072bdd5fb71511` | yes |
| `dates/ar-LY/ca-gregorian.json` | 2026-12-15 | 21,038 | `db817da8bf8d73fd6cfe2a008e2ab99d309ef1022294d361a6f3f976a5a6944c` | yes |
| `dates/ar-MA/ca-gregorian.json` | 2026-12-15 | 21,002 | `d11ff68852516d3dab3b5dea170a9cac584080a6982c1428c0fe935277432ea9` | yes |
| `dates/ar-MR/ca-gregorian.json` | 2026-12-15 | 21,022 | `ebba6795bd4da2ca462517cc09457dbdde87c205123bf1c48c54231efbba246c` | yes |
| `dates/ar-OM/ca-gregorian.json` | 2026-12-15 | 21,046 | `b0b0fe43fbcc7897af7755f704cccc04fbf177177aec640a9c9932fff0bbbd7d` | yes |
| `dates/ar-PS/ca-gregorian.json` | 2026-12-15 | 21,166 | `63d114f499de02177e02768a4a7e1ea2ff489f0a3e1a52b21817f4d95120a3d3` | yes |
| `dates/ar-QA/ca-gregorian.json` | 2026-12-15 | 21,046 | `326c98ba139ce7dc82cba0febba9350cb02eb7c648396aa74c9aa841e32590c5` | yes |
| `dates/ar-SA/ca-gregorian.json` | 2026-12-15 | 21,038 | `ffb788d15cf6307aa8f27e964717163f805a0d16c8eea44a3f136198e3382bc9` | yes |
| `dates/ar-SD/ca-gregorian.json` | 2026-12-15 | 21,046 | `46c6c6990cfd6a12b06bcfd71e9a033bac813a089aed553162e31509288c3a32` | yes |
| `dates/ar-SS/ca-gregorian.json` | 2026-12-15 | 21,046 | `007c6a78daa29a8da624c7affba08f2ea270ebebcb1dcc50be633d031df1b1ac` | yes |
| `dates/ar-SY/ca-gregorian.json` | 2026-12-15 | 21,166 | `90cb1176a8ece02d82666a05d6aac8252be11757327efde30ea94011ac5ad219` | yes |
| `dates/ar-TD/ca-gregorian.json` | 2026-12-15 | 21,046 | `f908bdedb0a203924f14d83caf68fe2d1cbb90aae7b395c63a16abfd746a536d` | yes |
| `dates/ar-TN/ca-gregorian.json` | 2026-12-15 | 21,014 | `303d044fbc0d2e261e77fe2d70c73ea681e8ae78d85b61489c2a89394e0ee3ed` | yes |
| `dates/ar-YE/ca-gregorian.json` | 2026-12-15 | 21,046 | `957a53014fac90e3127a45513e349391674b40d449c83113ee82f05cff4dade5` | yes |
| `dates/az-Latn/ca-gregorian.json` | 2026-12-15 | 19,419 | `a73873689437d896e597ca60639dccd12740304675a6ed4764f6eb44a3e48767` | yes |
| `dates/bg/ca-gregorian.json` | 2026-12-15 | 21,691 | `bf1ad8d524643fdff7a3bcdf1fada64ad56c64c1c7be84efa760b485524f911b` | yes |
| `dates/bm/ca-gregorian.json` | 2026-12-15 | 17,359 | `d133e31ac5603000f0962744b28e030ec45e4ccaf458cb47d83505f0c3607941` | yes |
| `dates/bn/ca-gregorian.json` | 2026-12-15 | 20,952 | `fea291cc4c1d433abec9bfa4458420d16889fe199797405d3da7392dc2768308` | yes |
| `dates/bs-Latn/ca-gregorian.json` | 2026-12-15 | 19,465 | `af016978564ebf6f30e94c05f214d47d6c4c3471ff2ca953a1019db163bbec8c` | yes |
| `dates/ca-AD/ca-gregorian.json` | 2026-12-15 | 20,063 | `33b8389fa348f2d46d415275f3061b53175dd4d5b124b3b53095e7ed6bdcf312` | yes |
| `dates/cs/ca-gregorian.json` | 2026-12-15 | 20,115 | `c7f5c695efbb2bf29e5d51cdb18d63c0ce1948de5b5a74b3e40db427e23a5fbe` | yes |
| `dates/da/ca-gregorian.json` | 2026-12-15 | 18,877 | `1d658e17c90a4632d9bff8f8a91a50bb27f4f4e388f0a24eb12392491e7fedb5` | yes |
| `dates/de-AT/ca-gregorian.json` | 2026-12-15 | 19,598 | `9cc3ee609e8fd390c092990f8a61bd0dc3e6a5dee6ba04798c5be32817711367` | yes |
| `dates/de-CH/ca-gregorian.json` | 2026-12-15 | 19,586 | `bd210114b87074934038180bcc081f6748d6bf6bd3b49ef1f09be098fef8f17c` | yes |
| `dates/de-LI/ca-gregorian.json` | 2026-12-15 | 19,595 | `b31e41e6dab70f10269e7c0c53b9a1f936b269f13615481545f291591cc35d5e` | yes |
| `dates/de/ca-gregorian.json` | 2026-12-15 | 19,563 | `f3552b08e094f33fdebfca68e2c13e8f2b257e6359081bf88b968d00c3f038e9` | yes |
| `dates/dz/ca-gregorian.json` | 2026-12-15 | 20,230 | `7794025da7bc7f80b5c954993243c3b9da75de68df3388800b1f8e8a97ae2285` | yes |
| `dates/el-CY/ca-gregorian.json` | 2026-12-15 | 19,072 | `b87b6f6aa087413f884aa66d44e390d84ecf6acc5e492d8f28a661e8b6e4d405` | yes |
| `dates/el/ca-gregorian.json` | 2026-12-15 | 19,042 | `b21a4302ba333f366def8f1f7f3c7a7c6c4c444a021ae0d167ef03d96cbbd814` | yes |
| `dates/en-AG/ca-gregorian.json` | 2026-12-15 | 22,016 | `165240ed0f01abb8a1da5032d7cae1e8dab748f28d7bb54169e7106b2de831cd` | yes |
| `dates/en-AI/ca-gregorian.json` | 2026-12-15 | 22,004 | `a54a43709c99d86ecdc841724906053c71306a19c9530203bc62f7e23ec5db12` | yes |
| `dates/en-AU/ca-gregorian.json` | 2026-12-15 | 21,965 | `e5430b7f04b2408ff3df929fe92b60ab54cbb2b32d91fb871936a571a7e67f96` | yes |
| `dates/en-BB/ca-gregorian.json` | 2026-12-15 | 22,016 | `347a8fea64b4f71400d7c005368f8c635ef0736c45d64203a6d6a733e8c32319` | yes |
| `dates/en-BM/ca-gregorian.json` | 2026-12-15 | 22,016 | `ed9ea6383c2400c7102a5f2875b3191689f3943b8f19320b941c344def43a57d` | yes |
| `dates/en-BS/ca-gregorian.json` | 2026-12-15 | 22,016 | `c2296695dd004b90ba9daaf9354f3fd73817e4b24b48267d7400bbd3324f956d` | yes |
| `dates/en-BW/ca-gregorian.json` | 2026-12-15 | 22,018 | `48fb4d74458938cd7aa867a85c8f66a26d5d5869963ae8b20f6ba669f77d51b5` | yes |
| `dates/en-BZ/ca-gregorian.json` | 2026-12-15 | 22,016 | `2744dcbe5ca252f9d120ae097afbae8a366d77764d9a3aebc70e4bb2b47fce6d` | yes |
| `dates/en-CA/ca-gregorian.json` | 2026-12-15 | 21,423 | `d821b600ef5f47a2e5ce7103e17558b168824b182564f06116b3bfc23b24f85e` | yes |
| `dates/en-CK/ca-gregorian.json` | 2026-12-15 | 22,004 | `d77b78ed2730aefb77397d706747ee70ccd16f7a7e7f626a7dbfef3cd61b83e8` | yes |
| `dates/en-CX/ca-gregorian.json` | 2026-12-15 | 22,004 | `4976e38e896bb5e01a3bdfde774f5b46054ec480df4e6c8d0581bf989f0b86db` | yes |
| `dates/en-DM/ca-gregorian.json` | 2026-12-15 | 22,016 | `28627a97f35512cc5d49b0a50d4554ab5e9221b1b71527c551ac6dd801155672` | yes |
| `dates/en-FJ/ca-gregorian.json` | 2026-12-15 | 22,016 | `4e38e89e2f7d3e814b9e4cd682993a00c4cfadbb7ccc35326dec35378c34d709` | yes |
| `dates/en-FK/ca-gregorian.json` | 2026-12-15 | 22,004 | `478c4d86a7831fd1d0b07663295cccce303ffe3f9c962a931751b9904a24b41f` | yes |
| `dates/en-FM/ca-gregorian.json` | 2026-12-15 | 22,016 | `47a5923ec9c899a49e8ba9a015555c615603d641207a581749d42810aa6e3ecf` | yes |
| `dates/en-GB/ca-gregorian.json` | 2026-12-15 | 22,019 | `4fe598c72479e96d52e03868a1427a3238d6295e515616c6c16a385c2ad4b2c3` | yes |
| `dates/en-GD/ca-gregorian.json` | 2026-12-15 | 22,016 | `dd8cd046c079a7c36d085000ab23bcc7571ba43ca370043d4daa775a36b205df` | yes |
| `dates/en-GG/ca-gregorian.json` | 2026-12-15 | 22,004 | `35a0199c47e609ddcf2da51233344c16f50fb1a847c9ed0be6ec2cfb68f72da1` | yes |
| `dates/en-GI/ca-gregorian.json` | 2026-12-15 | 22,004 | `ec33cebd4103bd767c259a1aa4df29042d7eed027782e1ba9c00919b9d561673` | yes |
| `dates/en-GM/ca-gregorian.json` | 2026-12-15 | 22,016 | `740d2a4ff3bd73ae72139cea1f81c06d1e9903b138d707948516d4a302ee60d3` | yes |
| `dates/en-GS/ca-gregorian.json` | 2026-12-15 | 22,004 | `e4b5b5635e54c03736346e6a183282fc6a2a01cb20d9e9fdbbfd9cea99b170d2` | yes |
| `dates/en-GU/ca-gregorian.json` | 2026-12-15 | 21,024 | `e58d942732940406f2245041d7e794a2df75e8c9e8ae1629772a871df4406592` | yes |
| `dates/en-GY/ca-gregorian.json` | 2026-12-15 | 22,016 | `70c981ff4b3cb7ef639e125864355cc3af2a9abe26e69d74c74ebca0256657d7` | yes |
| `dates/en-IE/ca-gregorian.json` | 2026-12-15 | 21,986 | `773ff790ec3e1c568ef042ec6c35a556ff59acf4dff7a7aef15cfe3b32789346` | yes |
| `dates/en-IM/ca-gregorian.json` | 2026-12-15 | 22,004 | `32e6ed90d1386333b460b21d00d8f6de67d9dc342323a2fc7451aba7ea384183` | yes |
| `dates/en-IO/ca-gregorian.json` | 2026-12-15 | 22,004 | `0f2ce0e26f708e134dee7a7b317cf8d482eff6c3bea44078c388957f97602c5a` | yes |
| `dates/en-JE/ca-gregorian.json` | 2026-12-15 | 22,004 | `0c4d88df74a38afd8c3429898e20c4348fa1c5994573212c6da5fc46b043bfe1` | yes |
| `dates/en-JM/ca-gregorian.json` | 2026-12-15 | 22,016 | `302acbbb2eccb4c0ae07e63889f680d595ba2c58963c8102c7b91410bd55e0c5` | yes |
| `dates/en-KI/ca-gregorian.json` | 2026-12-15 | 22,016 | `c6dcf9e1b3d746d28b466a3df23e06476f6c67f9b38b198955c18d68782c2f23` | yes |
| `dates/en-KN/ca-gregorian.json` | 2026-12-15 | 22,016 | `9f327c1b6c286169b690ae8b56ae94568dea338072ae103ae8d73b33570d74f8` | yes |
| `dates/en-KY/ca-gregorian.json` | 2026-12-15 | 22,016 | `2de7f05c9593e6916562e7acd07d5d9f497c7367c308b98a6ff7668e3437d5ea` | yes |
| `dates/en-LC/ca-gregorian.json` | 2026-12-15 | 22,016 | `7918bbecc1b7fda56c3033d83beabcc15f75557b72ad66ec3bdd6ce28ff1cea6` | yes |
| `dates/en-LR/ca-gregorian.json` | 2026-12-15 | 22,016 | `aa5d3e7f826fd4114f02ade73279af5705ad6bf3ddfeb50c804ca41f226d7f0d` | yes |
| `dates/en-MH/ca-gregorian.json` | 2026-12-15 | 21,024 | `c0b482157566fcd949d0a7af935aeffaef91931795d20b5b0a9cd482cec8ee1b` | yes |
| `dates/en-MP/ca-gregorian.json` | 2026-12-15 | 21,024 | `b1ceebe5a300c8e167fb2fcf17a1fcabd2400ebffa23dd8a9677629d020aead2` | yes |
| `dates/en-MS/ca-gregorian.json` | 2026-12-15 | 22,004 | `ee222268e254ca546bc6199fb857e065689444b8de3f5ff4cca61c2d3277f818` | yes |
| `dates/en-MW/ca-gregorian.json` | 2026-12-15 | 22,016 | `d558b6ecd7c51187c9f669894116e30080f595ba155eb1d78cbc1920f69ac26f` | yes |
| `dates/en-NF/ca-gregorian.json` | 2026-12-15 | 22,004 | `b78e17dba7235bdb54f501801800445791b02b35b58028019f1e648c64217170` | yes |
| `dates/en-NG/ca-gregorian.json` | 2026-12-15 | 22,004 | `56f5674afe157b81b89e62f20584f02be06fb13a501e3d48a0147a037d1c5665` | yes |
| `dates/en-NR/ca-gregorian.json` | 2026-12-15 | 22,004 | `98f9e43e6bfbf1adfcf3ccf48a4643ec960816ffa3f69357e662e66120dd62e9` | yes |
| `dates/en-NU/ca-gregorian.json` | 2026-12-15 | 22,004 | `e7d3cb3418ef5e47ef6e3b9b08fdf0b227b19b69620e1eeeea233620eacef3df` | yes |
| `dates/en-NZ/ca-gregorian.json` | 2026-12-15 | 22,000 | `10fb35b378dee2485c5ebfa8cff3c0df19809b25f9ed0380bfd85050b1eedb97` | yes |
| `dates/en-PN/ca-gregorian.json` | 2026-12-15 | 22,004 | `7cfbf6bfeb337738f346f8aafe47b953168e94a4a81701faf4084598f8e07658` | yes |
| `dates/en-SB/ca-gregorian.json` | 2026-12-15 | 22,016 | `c37b6c5cfc4d1e0a316848eee9630f9ce0eac06fb5e261ced385e29a09a57717` | yes |
| `dates/en-SG/ca-gregorian.json` | 2026-12-15 | 21,998 | `f2c37bab8651a76173995354fdc39f2976c423eecc513fac86fa0159a645cc1f` | yes |
| `dates/en-SH/ca-gregorian.json` | 2026-12-15 | 22,004 | `da5b53973ab63932c24254526f6647378e74f47dbaac35ac007de43ff7684769` | yes |
| `dates/en-SL/ca-gregorian.json` | 2026-12-15 | 22,016 | `580e4bee72dc1e301357e6f3d8d8501951ddf9468d3ef6c1ae15b0030b56c3b4` | yes |
| `dates/en-SX/ca-gregorian.json` | 2026-12-15 | 22,004 | `864d7b97342e0c02a84790257bcd212b65490226c6a02d042fdcd91b22030fd3` | yes |
| `dates/en-SZ/ca-gregorian.json` | 2026-12-15 | 22,016 | `34ee3e538398db7a03f773af7ae8371aa8be2bc994f8fbf19d7d483b006c23f0` | yes |
| `dates/en-TC/ca-gregorian.json` | 2026-12-15 | 22,016 | `6e429cd363a69332dc92209f8c0cfb00d203b34e3b1ae5cba5a70eb74915301d` | yes |
| `dates/en-TT/ca-gregorian.json` | 2026-12-15 | 22,016 | `d8fb70a049524610b099c9372aa47fa4958f5c82151884bb9d16efa8de97a9e3` | yes |
| `dates/en-UM/ca-gregorian.json` | 2026-12-15 | 21,024 | `e7b9352404647153c338c8e26bfe113d72fff92341ede77bfbcbc137bb6cad37` | yes |
| `dates/en-VC/ca-gregorian.json` | 2026-12-15 | 22,016 | `9c612216d082097b7d56010279440a5cc751913e05bf75a1a7de4a93ade3a64d` | yes |
| `dates/en-VG/ca-gregorian.json` | 2026-12-15 | 22,016 | `fec29026608778227966906a179fd09017cf000e563b8b646266b8c328fdeef7` | yes |
| `dates/en-VI/ca-gregorian.json` | 2026-12-15 | 21,024 | `a56f1ec73e82de1e507e8f4e25377c70ed61f489a868a75ae51c263a5aa0bb7e` | yes |
| `dates/en-ZA/ca-gregorian.json` | 2026-12-15 | 22,014 | `5076876dc9db0a4122451590789dd13243547614296cce5fde2d1e2c8a9f93fa` | yes |
| `dates/en-ZM/ca-gregorian.json` | 2026-12-15 | 22,004 | `99589b2d16a6afa96e7fed935dc37c6250394e40775ee52243bb3b7138a8d347` | yes |
| `dates/en/ca-gregorian.json` | 2026-12-15 | 20,994 | `af4b5ba655c60273905d86bdd45dae8c75e991ad54878add76cee0b420294f94` | yes |
| `dates/es-AR/ca-gregorian.json` | 2026-12-15 | 19,944 | `bd9adcf3074d9c0b8217f2c15b359c14997432624d6b7c3383dfe47d43ef2529` | yes |
| `dates/es-BO/ca-gregorian.json` | 2026-12-15 | 19,971 | `cc168d641d6dc32aef7494b6628b87b2c3bd98c242fc54d7fe4712fc3b355c19` | yes |
| `dates/es-CL/ca-gregorian.json` | 2026-12-15 | 19,999 | `a3d0282e7b16a1fa61b330df96a73584a141325844175c708c4128e365e98afd` | yes |
| `dates/es-CO/ca-gregorian.json` | 2026-12-15 | 19,973 | `f16662a78608b7ca6aa6bf2101bbf98ea69c9f003dff52b29e03fad3b23ac5da` | yes |
| `dates/es-CR/ca-gregorian.json` | 2026-12-15 | 19,966 | `5fe90c8dff6e2243896596a1d31f13e008682655d429bf8f61f98e8ba20df0fe` | yes |
| `dates/es-CU/ca-gregorian.json` | 2026-12-15 | 19,934 | `6dde5d13e1c37bcfb34725d1f1360ee9aeb4c40fbb7a98578333eac0c638320f` | yes |
| `dates/es-DO/ca-gregorian.json` | 2026-12-15 | 19,931 | `130630f99bc5bfef2d62a52f7de0a5c2e44dba54a494a86084a4c5fed73a160d` | yes |
| `dates/es-EC/ca-gregorian.json` | 2026-12-15 | 19,966 | `2f9494053202bcb1559f15864c15e3a01265ef4f69de1203ee598701d575e13a` | yes |
| `dates/es-GQ/ca-gregorian.json` | 2026-12-15 | 19,690 | `dc9e32e5208c87970c2f800547dd3b3a617018b7a4f1c61bf026beac1d583226` | yes |
| `dates/es-GT/ca-gregorian.json` | 2026-12-15 | 19,987 | `06ed99723f2d33ba64590d1b1d75a2ee0bd7dfbd28c8f587f12d5b084de305bf` | yes |
| `dates/es-HN/ca-gregorian.json` | 2026-12-15 | 19,969 | `c302212b336f2d26d92964533303f9e48b266309bc78a74560a9cf046cd65cef` | yes |
| `dates/es-MX/ca-gregorian.json` | 2026-12-15 | 20,116 | `66e39ed96a2923fa4a00a4cf8898fb3bf170c2deb6fe0bd79114eeb692ad175a` | yes |
| `dates/es-NI/ca-gregorian.json` | 2026-12-15 | 19,966 | `9eecb548104055c1cf3fcf0eb96896fdd8137677bc0e786ee774c863699807dd` | yes |
| `dates/es-PA/ca-gregorian.json` | 2026-12-15 | 19,927 | `3fb8ce5b5ea1e84d3e42765c7c195e58439b2c7d6ee6c6b84d7d918866718a07` | yes |
| `dates/es-PE/ca-gregorian.json` | 2026-12-15 | 19,990 | `0392ddb6d8a71c9f32b0d2d232a5ea8cc3c2fb9560df7a3d18a6bea3ef06eef1` | yes |
| `dates/es-PR/ca-gregorian.json` | 2026-12-15 | 19,979 | `720a4f73d70cb8480d6aa53d9324723eca2e7d2bf87c5467de618f459186e40c` | yes |
| `dates/es-SV/ca-gregorian.json` | 2026-12-15 | 19,966 | `f6751aa5530d81a48a638c2626f43b7d1fef4aef0b663db201f7fdf0365c965a` | yes |
| `dates/es-UY/ca-gregorian.json` | 2026-12-15 | 19,976 | `c236e82fed427ca3e3c3b3d7086f3e45fc2682f96d9fda0b46fadb6bf14aa757` | yes |
| `dates/es-VE/ca-gregorian.json` | 2026-12-15 | 19,964 | `6c5d22c0252107d1e1c6655cc355d4c136a8d5e9d7849e56ed6639dee2aa5593` | yes |
| `dates/es/ca-gregorian.json` | 2026-12-15 | 19,660 | `7c71a54a232254006ddf14a5905af158c12d01be979266805f0db54a28b3bcb3` | yes |
| `dates/et/ca-gregorian.json` | 2026-12-15 | 18,977 | `b2402325dadacd12483e13360d2ad91ca7da2134fb14d4ca5bc6afb8f944eaed` | yes |
| `dates/fa-AF/ca-gregorian.json` | 2026-12-15 | 19,679 | `e88369ee3e1097e16bf81282120b42bccd7106723d9187c1f3241ab64eeb004b` | yes |
| `dates/fa/ca-gregorian.json` | 2026-12-15 | 19,718 | `e6879c86485ed6abe9997c52ced5b9a202bdce72b8ce2fe237feaec9d62466d9` | yes |
| `dates/fi/ca-gregorian.json` | 2026-12-15 | 20,602 | `dd23c76f66a0ab68d184fd88b40bc0539f2bf81e3789aa86a4bcf3fba9aa984b` | yes |
| `dates/fil/ca-gregorian.json` | 2026-12-15 | 19,264 | `e9d66621fbaa6739b47086d339e8bf58fbe4622e6b18fb4527d7f74be2af27f5` | yes |
| `dates/fo/ca-gregorian.json` | 2026-12-15 | 17,432 | `d588a8e3e38f080106fe708f4ee42e2af52d99989697691bf3b67a4690dcb4e7` | yes |
| `dates/fr-BF/ca-gregorian.json` | 2026-12-15 | 19,670 | `2ef6b4bea29e8a1a07c8f1a89521e502fbcb5bc343319d4981b64e60b38aba09` | yes |
| `dates/fr-BJ/ca-gregorian.json` | 2026-12-15 | 19,670 | `68a76f570e8f00e6e6d83ed7085b5f4d33f1220b9c85844dd1d07cadf7abefda` | yes |
| `dates/fr-BL/ca-gregorian.json` | 2026-12-15 | 19,670 | `da85465ff68c8967aa68058372dd79331cc42a212ef587990941e1e75f11da1e` | yes |
| `dates/fr-CD/ca-gregorian.json` | 2026-12-15 | 19,672 | `0c07f7e7946f8d0509fba6f020b0a1a01884230e9b063fbbdcb2ea77434fb4dc` | yes |
| `dates/fr-CG/ca-gregorian.json` | 2026-12-15 | 19,670 | `25dd2aae5362e2888f0b4cf6d69a1ee7606988e75fbdca0804baae59c9680712` | yes |
| `dates/fr-CI/ca-gregorian.json` | 2026-12-15 | 19,670 | `12fef23d1c3f2b46d2646de1b1107cc44941f242a97847ebc0d122717235e269` | yes |
| `dates/fr-CM/ca-gregorian.json` | 2026-12-15 | 19,612 | `e61f8f22226426fcc5a7ca79f3f5295576d6f7a478db5f9312f1bc003b5b6893` | yes |
| `dates/fr-DJ/ca-gregorian.json` | 2026-12-15 | 19,682 | `8c53c18870fe0b4bf66d7a0f6138ee7cb96dcf63ccc911daa97218bfb2dbb4f0` | yes |
| `dates/fr-GA/ca-gregorian.json` | 2026-12-15 | 19,670 | `335d3c5a70f0e6e858130bc9a22d312433c75faea47e8d58de1f091b5434d6eb` | yes |
| `dates/fr-GF/ca-gregorian.json` | 2026-12-15 | 19,670 | `bff800efa80acfebc6b9f1d83f67096ad3539fd6f6fd86f2058f352ca609a80a` | yes |
| `dates/fr-GN/ca-gregorian.json` | 2026-12-15 | 19,670 | `9bf4d7a70ecb0bccb7d8738abdad9bd0bdb8642781969b4db9e75ec05bc35819` | yes |
| `dates/fr-GP/ca-gregorian.json` | 2026-12-15 | 19,670 | `ddc90a279e20874291f37739babbef769eae6a993a991137089edbe3f5cc5cd0` | yes |
| `dates/fr-LU/ca-gregorian.json` | 2026-12-15 | 19,670 | `61c28ab45387f25925c4603412542bc3d1ce415a9d5f9a09e77714a3c5e4fc75` | yes |
| `dates/fr-MC/ca-gregorian.json` | 2026-12-15 | 19,670 | `302b1590a747676437ea2823e375ed6255e387c542940ac4cc20b2d143b46aed` | yes |
| `dates/fr-MF/ca-gregorian.json` | 2026-12-15 | 19,670 | `aad3f6d30be0a2f639a89aba96a33ae0ea57b59a574d173e4b0c01ab76408ceb` | yes |
| `dates/fr-MQ/ca-gregorian.json` | 2026-12-15 | 19,670 | `dd6acfaf533d664d6428dde1fbfe535a02f20aca1a58b0191ac50bb86115e309` | yes |
| `dates/fr-MU/ca-gregorian.json` | 2026-12-15 | 19,670 | `3c6ccf767bc283b129ee8dcaea5b3d70b00e70bbce5feb3606650400c6660330` | yes |
| `dates/fr-NC/ca-gregorian.json` | 2026-12-15 | 19,670 | `a4e36bf1174b65ded0f9bcca246f252d0dda2236dce251dcb021b025e4b82519` | yes |
| `dates/fr-PF/ca-gregorian.json` | 2026-12-15 | 19,670 | `d3e029a3adc1431d3832f615c01eb79bf228bca1843c533c171bfec61d2dd322` | yes |
| `dates/fr-PM/ca-gregorian.json` | 2026-12-15 | 19,670 | `3b45d4af0dd5f0d104d8f28b3e496346dd272af27207f56377fd2b8f08bb1d2e` | yes |
| `dates/fr-RE/ca-gregorian.json` | 2026-12-15 | 19,655 | `ccbe3f359561f491910ab6095d7b809fd0f0cea345068bbfd3d2b0317e6d92b5` | yes |
| `dates/fr-SC/ca-gregorian.json` | 2026-12-15 | 19,670 | `f1aa5834e81002f16ca0fe6dca61ae326e79a7da8c6c48c3f3783520263057ed` | yes |
| `dates/fr-TG/ca-gregorian.json` | 2026-12-15 | 19,670 | `6be52a76ec13a95b9e6decf201f489f795b7419d31ae7ba7e583f83d9bf138b7` | yes |
| `dates/fr-WF/ca-gregorian.json` | 2026-12-15 | 19,670 | `afcee770debb95e916a186cb37b13fb5cf527389db28270b62ede506534803c0` | yes |
| `dates/fr-YT/ca-gregorian.json` | 2026-12-15 | 19,670 | `667d80dd2125f8470ac7fbf7b2ce6da7ace3c23d6744861f85fefa0d6e8c1a73` | yes |
| `dates/fr/ca-gregorian.json` | 2026-12-15 | 19,640 | `8abdc66eaf000f18dd4903aee02287118a05c37fd67c89a7acaa0a61dc98b66d` | yes |
| `dates/ha-NE/ca-gregorian.json` | 2026-12-15 | 17,427 | `28de51d03bc6d9d3ac1936c9c431e80aa9124d1caa534b877b462f818e8f16eb` | yes |
| `dates/he/ca-gregorian.json` | 2026-12-15 | 19,892 | `23a39cdb5c73823334349d0de263146b788493c72518c79623e9ec5019f40c0d` | yes |
| `dates/hi/ca-gregorian.json` | 2026-12-15 | 20,401 | `0276b7a5905fec5f380bcb22f746081e0240a452a8b6035c802da823a8d0b819` | yes |
| `dates/hr/ca-gregorian.json` | 2026-12-15 | 19,653 | `f27413ac65f800844f376d99c0cc6ff633f03f31ec7882d634c6d39bf236a8cd` | yes |
| `dates/hu/ca-gregorian.json` | 2026-12-15 | 19,505 | `196a1a3cdc1db7a6c0c905f2ed47dbcdbc7423df1a5c3737fdad2b68b2c29529` | yes |
| `dates/hy/ca-gregorian.json` | 2026-12-15 | 20,040 | `89a7073e24613634c998c59df46cd6eac5fc0570b623251a744ac8884b4b7fbe` | yes |
| `dates/id/ca-gregorian.json` | 2026-12-15 | 18,323 | `06ac0e047658bf1bd1c479f3a0e73267b90d6ee49af47e46264198e9e0c0118a` | yes |
| `dates/is/ca-gregorian.json` | 2026-12-15 | 19,034 | `997efddbabcfc1e1220abd39e902369fb78f88bc77bb637e3710fa6fbf8ce2b5` | yes |
| `dates/it-SM/ca-gregorian.json` | 2026-12-15 | 19,111 | `1a8c32dbdb188d7cb8b4fe31ed4ba3830a22323e6e66a1747369fcd5ce07ea03` | yes |
| `dates/it-VA/ca-gregorian.json` | 2026-12-15 | 19,111 | `20d5301318aecfa619deb88af69381564d17bd38b658b14901a360f5c25a3f29` | yes |
| `dates/it/ca-gregorian.json` | 2026-12-15 | 19,081 | `c64788c05c0e231ba88212591cef1f96a9e23353bc5352f520b3b0eef2cba9e7` | yes |
| `dates/ja/ca-gregorian.json` | 2026-12-15 | 19,404 | `2b24156ac6cf7a02fa7e8fb680225e07fc6fe3589aa6c95b9cf02a596e237434` | yes |
| `dates/ka/ca-gregorian.json` | 2026-12-15 | 21,274 | `35289296308bad832a98cf5df05dae3d3a0076d8a3ff871b11225f4f799118cc` | yes |
| `dates/kl/ca-gregorian.json` | 2026-12-15 | 17,176 | `fc000001a3728c0d519b70efb0c390936b0050d58ecc1b2030dd5acca400c4de` | yes |
| `dates/km/ca-gregorian.json` | 2026-12-15 | 20,582 | `39fe789cf266b40fdd7ae0ba093dac191fd26127531e61f0b2454199e831e941` | yes |
| `dates/ko-KP/ca-gregorian.json` | 2026-12-15 | 20,168 | `a8a656aaa604933c668f2899de16883909547b5d2f9e88b732c46b1e66ece016` | yes |
| `dates/ko/ca-gregorian.json` | 2026-12-15 | 20,138 | `4529762675b680cc82d7facd4412acd1c3d5f734d7b7c05490dbca2c80d8b502` | yes |
| `dates/ky/ca-gregorian.json` | 2026-12-15 | 19,959 | `710a18585f47d227b57240169e717ef464d8ce92053bf3efbbdf6813f3cff1c9` | yes |
| `dates/lo/ca-gregorian.json` | 2026-12-15 | 20,519 | `0fcb83e8e7633d748d6da7178f05bf78e6129041c5315eaca8135faed913e23e` | yes |
| `dates/lt/ca-gregorian.json` | 2026-12-15 | 20,109 | `eaed703d9a8bd2c37f230ebf6dccfb7097a0b3391787e6e382c8f76115958c97` | yes |
| `dates/lv/ca-gregorian.json` | 2026-12-15 | 19,897 | `f024921b601f091f486cfaca40f15c2245caa50fc6abf41bbca981c7367df23f` | yes |
| `dates/mg/ca-gregorian.json` | 2026-12-15 | 17,354 | `6042be9cf39121b87966a3984ac295510c3d82e0326ed0aa65c2c1d90cef55db` | yes |
| `dates/mk/ca-gregorian.json` | 2026-12-15 | 22,039 | `c7251276f985ba6cca43dd1253cc8e16f6cba59065edf8a00bc0b4fc3f7d8b5c` | yes |
| `dates/mn/ca-gregorian.json` | 2026-12-15 | 20,990 | `76883caa2290d05b368c91a77c71e64d6bcd89b98868183583c1a4bfa0b77281` | yes |
| `dates/ms-BN/ca-gregorian.json` | 2026-12-15 | 18,486 | `ea2160225f9d123026d6366b860f4fb7236bf06f2898d5a1a26b7672214ffc91` | yes |
| `dates/ms/ca-gregorian.json` | 2026-12-15 | 18,464 | `cfd232fab6f585cc41958d35887c887ea76afd86642eeabeb5d88e053197ca73` | yes |
| `dates/mt/ca-gregorian.json` | 2026-12-15 | 17,900 | `028b3474554f25f64db88e8265ebdb6e2407806f98986c40858787cac34c7359` | yes |
| `dates/my/ca-gregorian.json` | 2026-12-15 | 20,491 | `4b75a49bdc1396da7e897b56c2e8fccaa64f8de768203ff210eeb9e1dc9f39ff` | yes |
| `dates/nb-SJ/ca-gregorian.json` | 2026-12-15 | 18,963 | `7ed8e4918340352f76452c8b0304f463a5c9de22922a3465345e4a25a2ab6ddc` | yes |
| `dates/nb/ca-gregorian.json` | 2026-12-15 | 18,933 | `d06dc5217255c6d0696b1b3e22fecb6052923c93e9a1b507a609de989459ad5f` | yes |
| `dates/ne/ca-gregorian.json` | 2026-12-15 | 21,932 | `d2930325303560231c1d58e6ea5ae08b69f60b83373f98bb5d33b0225bacd5ce` | yes |
| `dates/nl-AW/ca-gregorian.json` | 2026-12-15 | 18,779 | `e84ea45d583a108f97eafb9ae1f36791ff521204be9115f197539c2322558cfe` | yes |
| `dates/nl-BE/ca-gregorian.json` | 2026-12-15 | 18,757 | `89aa1c3890c1a949f17a39a7d8cfb016ea491a12cfb1eba915655a991136d688` | yes |
| `dates/nl-SR/ca-gregorian.json` | 2026-12-15 | 18,779 | `1a30a5fa40f5a60c45f8e829b2905ed3655225ce1a3fd06172f817f5b72ea33e` | yes |
| `dates/nl/ca-gregorian.json` | 2026-12-15 | 18,749 | `c8a74a22acdd54791f24e28e49dfb98673134665480e094b0e68fa737f796627` | yes |
| `dates/no/ca-gregorian.json` | 2026-12-15 | 18,933 | `11ac9bde3f4fb3d5c7446b5bc5f9fdf57bad8e3a0839f1dc4c7a6d9595a96255` | yes |
| `dates/pl/ca-gregorian.json` | 2026-12-15 | 19,861 | `d9bfd609e1b8f8d8ce773b4b769e24a0fbc664ede12b6b6fd3fd6bd4aeea2fd2` | yes |
| `dates/pt-AO/ca-gregorian.json` | 2026-12-15 | 20,165 | `8bd0d2e8e0629a91d32699311711794e36cf6eaaa8e07dd8454e87b113890272` | yes |
| `dates/pt-CV/ca-gregorian.json` | 2026-12-15 | 20,165 | `ad18be6fa487cff979948d0127fb2292f645146735eb4c73e9e00bfe1f2f679d` | yes |
| `dates/pt-GW/ca-gregorian.json` | 2026-12-15 | 20,165 | `f5050588e93bccd62f475c643dd557d6ed7071cad6954fd1f97d977ebac0de2c` | yes |
| `dates/pt-MZ/ca-gregorian.json` | 2026-12-15 | 20,165 | `8e8e4fa30fbe3efac2291c0e3b24cd1478b68127cc72c3a33d33183a6cb55ae4` | yes |
| `dates/pt-PT/ca-gregorian.json` | 2026-12-15 | 20,165 | `869a8e2fe919f5f80725ae1c0eb1c87a0b6e53ecc397b6ca4056982262b2708c` | yes |
| `dates/pt-ST/ca-gregorian.json` | 2026-12-15 | 20,165 | `a8e3f53e2f57a2afbc36c9b171856574672966aa652db08b52361ea8cd2561e3` | yes |
| `dates/pt-TL/ca-gregorian.json` | 2026-12-15 | 20,165 | `d5bc9500fa05812d18291d2f2bf3aeb712cd33887b8590b8ded111de0a3ae9c8` | yes |
| `dates/pt/ca-gregorian.json` | 2026-12-15 | 19,801 | `da4193d51c9b6624b7d2133070be96d2ee9f09bcdac6fe0a039e3dc6d5fb1fa3` | yes |
| `dates/rn/ca-gregorian.json` | 2026-12-15 | 17,455 | `88130988b81944394b2719b17b2aedf79aa81c6be51f3479d453a9ecd74d3f7e` | yes |
| `dates/ro-MD/ca-gregorian.json` | 2026-12-15 | 19,435 | `5fe1fa1f8efac77a1986b38d8774c34bb5547ecdeb741caec65e5ef88db7efdd` | yes |
| `dates/ro/ca-gregorian.json` | 2026-12-15 | 19,491 | `07850084ac3780323d3cdaf4f2d831b6e75928232746ef3e132bde6caddd7c32` | yes |
| `dates/ru-BY/ca-gregorian.json` | 2026-12-15 | 20,377 | `c8aff12d40345b5e4dd93d56c5b26fb9641dd76b81aecaf8c9c03bc15a768578` | yes |
| `dates/ru-KZ/ca-gregorian.json` | 2026-12-15 | 20,377 | `ce43976465ff404e919221feb02e1b4ed4d936b651b52b9ebbb964149d7b0ad6` | yes |
| `dates/ru/ca-gregorian.json` | 2026-12-15 | 20,347 | `df85076fd595be45c39ed6ac593f0dcf3ad906c74253115c146a905c4ecd5328` | yes |
| `dates/rw/ca-gregorian.json` | 2026-12-15 | 17,518 | `e745800e0f65caacc8304dfb1404e03cfdcebfbb376e69b344e4e02f93e7fc2c` | yes |
| `dates/sg/ca-gregorian.json` | 2026-12-15 | 17,386 | `c26b5d3c65df813873a5e9321de587ceb086ee64e3deeba17a50fe57f69aff93` | yes |
| `dates/si/ca-gregorian.json` | 2026-12-15 | 21,147 | `b4e0bccae9ab60c05590e168463bf380801793d337f8002ded6ef8f221882d33` | yes |
| `dates/sk/ca-gregorian.json` | 2026-12-15 | 19,632 | `9256dc89e68f62113c17d3f81e7bfa387b0bc9133651bce3e988268ea2a0ce72` | yes |
| `dates/sl/ca-gregorian.json` | 2026-12-15 | 19,233 | `703c8ed456152d940d5c91552009a92911f58db2c5ae91b8294973571120284f` | yes |
| `dates/sn/ca-gregorian.json` | 2026-12-15 | 17,143 | `664f8ed76ab74df1e8a51a5ae776000964ee307167fa95b920a78761a46f5c1d` | yes |
| `dates/so/ca-gregorian.json` | 2026-12-15 | 17,542 | `fde1978fd5e63ca79645e6463612a3bf22c088d4a9c1c85932bc60788d5a1078` | yes |
| `dates/sq/ca-gregorian.json` | 2026-12-15 | 19,597 | `5bf6c169a7078bd41481cbd91580d1b49f5936f38e988a5108e08805610aaf2f` | yes |
| `dates/sr-Cyrl/ca-gregorian.json` | 2026-12-15 | 19,882 | `6d309e6b466f40c284e1c89404519fcd28c9050489277d7f045b6bab149e0fcb` | yes |
| `dates/sr-Latn-ME/ca-gregorian.json` | 2026-12-15 | 19,350 | `d6a5e056ca6e088caab4ce8327c97031f14bc8fa41de7e145da807e5f3161f3d` | yes |
| `dates/st-LS/ca-gregorian.json` | 2026-12-15 | 17,304 | `54df1ce0155dacfd141e6fbdb32a4ac3b3a4353c9608a107ca76d8486474a129` | yes |
| `dates/sv-AX/ca-gregorian.json` | 2026-12-15 | 18,972 | `f62e207aa49fa8a7707984426d195359e10457bfd87679bdca48066bc7d7e5f3` | yes |
| `dates/sv/ca-gregorian.json` | 2026-12-15 | 18,948 | `81f6f6827f3f8e0db53c00a4aa21e8ff824242fee295c453d89d70c87cb8a7e5` | yes |
| `dates/sw-KE/ca-gregorian.json` | 2026-12-15 | 19,396 | `d0af26cea39631c63e0193d9bed458efb9a938cf9e71247ff1a1de176d8fdff0` | yes |
| `dates/sw-UG/ca-gregorian.json` | 2026-12-15 | 19,390 | `b71178b2f310189411a348fb5bb36edc22c5ad38dd61ff86062de8d96a5b4a8a` | yes |
| `dates/sw/ca-gregorian.json` | 2026-12-15 | 19,360 | `c02c2a033ed7b1196c803d43b3692c5839fef8c5bbf638eff230fcebf4dd63b0` | yes |
| `dates/tg/ca-gregorian.json` | 2026-12-15 | 17,531 | `0144d1d7ff414fc3025486761664174918de3211808f8843a10527792d184fea` | yes |
| `dates/th/ca-gregorian.json` | 2026-12-15 | 23,180 | `3b78cac22c6c03dfbde34e92adfe19ca5a8a6aac12db19fa92ca20e8d387689c` | yes |
| `dates/ti-ER/ca-gregorian.json` | 2026-12-15 | 18,005 | `6d0164e7de60e7f5d60309eaa203a99fb0179cdfb0e1df96bfbb659570052739` | yes |
| `dates/tk/ca-gregorian.json` | 2026-12-15 | 18,446 | `8c28f4b4bb31083f1c66b39d6d3106298e9e222c49a16b3852d9223887b10679` | yes |
| `dates/to/ca-gregorian.json` | 2026-12-15 | 17,357 | `dc7e1b495660222e6dac326a2b74940ba8d228e22b314d383511071e9f8a9529` | yes |
| `dates/tr/ca-gregorian.json` | 2026-12-15 | 19,551 | `1e5380cd5fc55f7d99125f2a9f28f5137c882c43585ada14a613f0af5fbc137a` | yes |
| `dates/uk/ca-gregorian.json` | 2026-12-15 | 20,944 | `05e627e2c608cd4fc87c1d4f9bcc1d6a9c9dc24b8f9111cb6eb26d18867bee65` | yes |
| `dates/ur/ca-gregorian.json` | 2026-12-15 | 19,582 | `994fd4c3f881abaeda12437a7d20c4fbb3d345cfbd2ac7dbc1550d1f17683147` | yes |
| `dates/uz-Latn/ca-gregorian.json` | 2026-12-15 | 19,025 | `d25acfc8e2720fbe325793eb8228f9de168784bdd416c162f6049c6464b8b191` | yes |
| `dates/vi/ca-gregorian.json` | 2026-12-15 | 19,190 | `9507538dab476623d46823658daffaee17fddc114f1ad5ba541701ee59a4d1c5` | yes |
| `dates/wo/ca-gregorian.json` | 2026-12-15 | 17,347 | `86f11d08acd95300c23d0d7071ce21da90bfec9eeaa845b30bc8b4f7dd731c7b` | yes |
| `dates/zh-Hans/ca-gregorian.json` | 2026-12-15 | 19,285 | `7851ee245f2a80c76ec11235be44e7310351af3de550bea540d7a79a1973bf5f` | yes |
| `dates/zh-Hant-HK/ca-gregorian.json` | 2026-12-15 | 19,493 | `b9f58088e1cf82a232ccb0353079fda0488da3111f4dde04a77a4755894f30a4` | yes |
| `dates/zh-Hant-MO/ca-gregorian.json` | 2026-12-15 | 19,493 | `970687abcb943d805ee41d01af904adf96ff29ce1cf3b1b775585216e3972c08` | yes |
| `dates/zh-Hant/ca-gregorian.json` | 2026-12-15 | 19,424 | `c387c7751521d62e12d2e395dd1a79b051bdfd47627bb2bfaf7de7594edd1119` | yes |
| `likely_subtags/likelySubtags.json` | 2026-12-15 | 222,356 | `95447c75a7e54f7f9900f696ca96881aa2f6fab26d3c1f897f5f3c2a21e876fb` | yes |
| `measurement_data/measurementData.json` | 2026-12-15 | 920 | `63bb5907d0561f3026872a29f12098fb16021b6367ca70dbb5e3081e34cf879f` | yes |
| `territory_info/territoryInfo.json` | 2026-12-15 | 187,760 | `c8aa7654c87de234118f14ada0e1466eb09467bed4048da7eab3e7e63ffe335d` | yes |
| `week_data/weekData.json` | 2026-12-15 | 11,204 | `41f6cf7ae9b1123375f08a074e4a869406ea6b33a51ac51bd3d4b9f9581e1701` | yes |
<!-- lock:end -->
