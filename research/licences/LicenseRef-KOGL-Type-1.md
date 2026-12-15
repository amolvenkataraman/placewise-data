---
id: LicenseRef-KOGL-Type-1
family: attribution
verdict: accepted
---

# LicenseRef-KOGL-Type-1

Korea Open Government License (공공누리, "Gonggongnuri"), Type 1: source indication (제1유형:
출처표시). The Korean government's standard open licence for public works, set by a Ministry of
Culture, Sports and Tourism public notice and administered by the Korea Copyright Commission. Types
2 to 4 add non-commercial and no-change conditions; this analysis covers Type 1 only. SPDX has no
identifier for KOGL (checked against the SPDX License List 3.29.0, https://spdx.org/licenses/licenses.json,
retrieved 2026-12-15; https://spdx.org/licenses/KOGL-Type-1.html returns 404), so the id is
`LicenseRef-`.

## Text

- Canonical URLs: Korean, https://www.kogl.or.kr/info/licenseType1.do ; English,
  https://www.kogl.or.kr/info/licenseTypeEn.do ; the full terms, https://www.kogl.or.kr/info/license.do .
- **The live site could not be read on 2026-12-15.** curl (browser User-Agent):
  `https://www.kogl.or.kr/` and the two licence pages gave "Empty reply from server";
  `http://www.kogl.or.kr/` and `https://kogl.or.kr/` gave "Connection reset by peer". WebFetch on
  licenseType1.do failed with "socket hang up". archive.ph returned a CAPTCHA page. The Wayback
  Machine first answered "Temporarily Offline" (CDX API) and HTTP 429, then served the snapshots.
- **Text used here** (Wayback Machine, retrieved 2026-12-15):
  - Korean Type 1 page, snapshot 2026-12-10:
    https://web.archive.org/web/20261210104123/https://www.kogl.or.kr/info/licenseType1.do
  - English page with the Type 1 use terms (Attachment 1), snapshot 2026-12-05:
    https://web.archive.org/web/20261205145612/https://www.kogl.or.kr/info/licenseTypeEn.do
  - Full terms page (Korean), snapshot 2026-12-09:
    https://web.archive.org/web/20261209205143/https://www.kogl.or.kr/info/license.do

The Korean text is authoritative; the English page is the site's own translation.

## Conditions

The grant, Korean (licenseType1.do):

> 위 공공누리에 따라 이용자는 다음에서 제시하는 조건을 준수할 경우 공공저작물을 상업적 활용 여부에 관계없이 무료로 자유롭게
> 이용하고 2차적 저작물 작성 등 변형하여 이용할 수 있습니다.

English (licenseTypeEn.do, Attachment 1: Use Term for KOGL Type 1):

> According to above KOGL, user can use public works freely and without fee regardless of its
> commercial use, and can change or modify to create secondary works when user complies with the
> terms provided as follows:

Source indication, Korean:

> 출처 표시 의무
> 1. 이용자는 공공저작물을 이용할 경우, 다음과 같이 출처 또는 저작권자를 표시해야 합니다.
> ex) "본 저작물은 'OOO(기관명)'에서 'OO년' 작성하여 공공누리 제O유형으로 개방한 '저작물명(작성자:OOO)'을 이용하였으며,
> 해당 저작물은 'OOO(기관명), OOO(홈페이지 주소)'에서 무료로 다운받으실 수 있습니다."
> 2. 온라인에서 출처 웹사이트에 대한 하이퍼링크를 제공하는 것이 가능한 경우에는 링크를 제공하여야 합니다.
> 3 .이용자는 공공기관이 이용자를 후원한다거나 공공기관과 이용자가 특수한 관계에 있는 것처럼 제3자가 오인하게 하는 표시를 해서는 안됩니다.

English:

> 1. Source Indication Liability
> Users who use public works shall indicate source or copyright as follows:
> <Ex;:> "000(public institution's name)'s public work is used according to KOGL"
> The link shall be provided when online hyperlink for the source website is available.
> Marking shall not be used to misguide the third party that the user is sponsored by public
> institution or user has a special relationship with public institutions.

Moral rights, Korean only (licenseType1.do):

> 저작인격권의 존중
> 공공저작물을 변경 이용하는 경우에도 저작인격권을 존중하는 범위 내에서 이용하여야 합니다.

("Respect for moral rights: even when a public work is changed, it must be used within the bounds
of respecting the author's moral rights.") The examples it gives include "연구보고서의 연구성과나
통계수치 등을 수정하여 제3자로 하여금 착오를 불러일으킬 수 있는 경우" (altering research results or
statistics so that third parties may be misled).

Termination, Korean:

> 이용자는 공공누리의 이용허락의 조건 중 어느 하나라도 위반한 경우 이용허락이 자동으로 종료되며, 이용자는 즉시 공공저작물의 이용을 중단해야 합니다.

## Attribution-only?

Yes. The conditions are source indication in a suggested form, a link where possible, and
non-endorsement ("no special relationship"). The moral-rights clause is a non-misrepresentation
rule: it forbids changes that distort the work or mislead about its results. It is treated within
the `attribution` family, as the "not misrepresent" conditions of the Statistics Canada licence
(`LicenseRef-StatCan-Open-Licence.md`), NLOD 2.0 and Etalab 2.0 were. Adaptation and commercial
use are expressly granted.

## Share-alike?

No.

## Other conditions

- **Use-prohibited information** (English Attachment 1, item 2): personal information, credit
  information, military secrets, and "Information that is the object of other rights such as
  trademark right, design right, design right or patent right, etc., or that is owned by third
  party's copyright." These limit the licence's scope, like GODL's exemptions; administrative
  boundaries are none of them.
- **Changes to terms** (English): "Public institutions may change the license terms of public works.
  However, users who already use prior to the change shall be allowed to use according to the
  license terms before change even after it is changed." A pack built under Type 1 keeps it.
- **Automatic termination** on any breach, with no cure period (stricter than CC BY 4.0 and GODL).
- **Per-work marking.** KOGL applies to a work only where the institution has marked it with the
  Type 1 mark. Each source record must quote the mark on the dataset's own page.
- **Registration is not a licence condition.** The Korean national boundary downloads (NGII
  국토지리정보원, VWorld, SGIS) require an account to download. That is an access hurdle for
  packbuild's fetch step, recorded in `research/admin2-sources.md`, not a term of KOGL.

## Required notice

KOGL's example form, filled for a dataset:

```
This work uses '<dataset title>' (<year>), created by <institution> and released under KOGL Type 1 (Korea Open Government License, Type 1: Source Indication), available free of charge from <institution>, <URL>. https://www.kogl.or.kr/info/licenseType1.do
```

The short form from the English terms is also acceptable: "<institution>'s public work is used
according to KOGL Type 1". placewise's licence table line:

```
KOGL Type 1 (Korea Open Government License, Type 1: Source Indication), https://www.kogl.or.kr/info/licenseType1.do
```

Each credit line must name the institution and dataset, and link the source page where it is
shown online.

## Compatibility

- **Attribution-only packs:** compatible, with the notice.
- **`-sa` packs:** compatible. Type 1 places no terms on the licence of derivatives.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. The decisive clause is the grant: use "상업적 활용 여부에
관계없이 무료로 자유롭게 ... 2차적 저작물 작성 등 변형하여" (freely, without fee, regardless of commercial
use, including adaptation into secondary works), subject to source indication and non-endorsement.
The moral-rights clause is a non-misrepresentation rule, consistent with earlier analyses. The live
text should be re-checked when kogl.or.kr responds; this analysis rests on 2026-12 Wayback copies.

## Sources using it

None yet. Candidates:

| Candidate | Note |
|---|---|
| geoBoundaries KOR files declared under KOGL Type 1 (see `research/sources/geoboundaries.md`) | check per file: the current KOR ADM2 is CC BY 3.0 via citypopulation.de |
| NGII (국토지리정보원) administrative boundaries, Ministry of the Interior and Safety (행정안전부) 법정동/행정동 boundaries via VWorld or SGIS | login required to download; check each dataset's KOGL mark |
| `ocha-cod-ab` KOR (upstream gisdeveloper.co.kr, a redistribution of the national data) | already accepted under CC BY 3.0 IGO; a national source under KOGL would be a cleaner upstream |
