---
id: OGDL-Taiwan-1.0
family: attribution
verdict: accepted
---

# OGDL-Taiwan-1.0: Open Government Data License, version 1.0 (政府資料開放授權條款－第1版)

## Text

- Canonical URL: https://data.gov.tw/license (retrieved 2026-12-15). The page carries the
  Chinese text (enacted 中華民國104年7月27日, 27 July 2015) followed by the official English text
  "Open Government Data License, version 1.0". There is no separate English URL.
- Publisher: National Development Council, Taiwan (data.gov.tw). SPDX id `OGDL-Taiwan-1.0`.
- Where the two texts differ, the Chinese text is the enacted one; the English is quoted here for
  readability with the Chinese alongside for the operative clauses.

## Conditions

Grant:

> 2.1. The Data Providing Organization grants User a perpetual, worldwide, non-exclusive,
> irrevocable, royalty-free copyright license to reproduce, distribute, publicly transmit,
> publicly broadcast, publicly recite, publicly present, publicly perform, compile, adapt to the
> Open Data provided for any purpose, including but not limited to making all kinds of Derivative
> Works either as products or services.
>
> 2.2. User can sublicense the copyrights which he/she is granted through 2.1. to others.

> (一)各機關所提供之開放資料，授權使用者不限目的、時間及地域、非專屬、不可撤回、免授權金進行利用，……
> (二)使用者得再轉授權他人為前項之利用。

https://data.gov.tw/license (retrieved 2026-12-15)

Attribution (section 3.2 / 三(二)):

> 3.2. When User makes use of the Open Data and its Derivative Work, he/she must make an explicit
> notice of statement as attribution requested in the Exhibit below by the Data Providing
> Organization. If User fails to comply with the attribution requirement, the rights granted under
> this License shall be deemed to have been void ab initio.

> (二)使用者利用依本條款提供之開放資料，及後續之衍生物，應以符合附件所示「顯名聲明」要求之方式，明確標示原資料提供機關之相關聲明；未盡顯名標示義務者，視為自始未取得開放資料之授權。

https://data.gov.tw/license (retrieved 2026-12-15)

The Exhibit (附件：顯名聲明):

> a. Data Providing Organization/Agency [year] [distinguishing full name of the released Open Data
> and its version number]
> b. The Open Data is made available to the public under the Open Government Data License, User
> can make use of it when complying to the condition and obligation of its terms.
> c. Open Government Data License:https://data.gov.tw/license

> 1. 提供機關／單位 [年份] [開放資料釋出名稱與版本號]
> 2. 此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。
> 3. 政府資料開放授權條款：https://data.gov.tw/license

https://data.gov.tw/license (retrieved 2026-12-15)

Moral rights (3.1 / 三(一)):

> 3.1. By utilizing the Open Data provided under the License, User indicates his/her acceptance of
> this License and all its terms and conditions overall to do so, and shall make the reasonable
> efforts with respect to moral right protection of the third parties involved.

https://data.gov.tw/license (retrieved 2026-12-15)

## Attribution-only?

Yes. The one active duty is the attribution statement in the Exhibit, for the data and for
derivative works. The sanction is severe (rights "void ab initio" if attribution is missing), which
makes getting the notice right important but does not add a condition.

## Share-alike?

No. Derivative works and sublicensing are allowed on any terms.

## Other conditions

None that restrict use. For completeness:

- 2.4: no rights in patents or trademarks are granted.
- 3.1: respect third parties' moral rights ("reasonable efforts"), which restates copyright law.
- 5.1: the provider may stop supplying data; the user has no claim. Not a condition on the user.
- 6.3: the user is liable to the provider for damage caused by intentional or negligent misuse
  ("User shall be liable for the damages to the Data Providing Organization, if he/she has used
  the Open Data provided wrongfully due to an intentional or negligent misconduct"). This
  restates ordinary tort liability; it limits nothing placewise does.
- 7.1: governed by the laws of the Republic of China (Taiwan).

## Required notice

The Exhibit wording, filled in per dataset. ATTRIBUTION.md should carry both languages, or at
least the English with the licence URL:

```
<Data Providing Organization/Agency> <year> <full name of the Open Data release and its version number>
The Open Data is made available to the public under the Open Government Data License, User can
make use of it when complying to the condition and obligation of its terms.
Open Government Data License: https://data.gov.tw/license

<提供機關／單位> <年份> <開放資料釋出名稱與版本號>
此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。
政府資料開放授權條款：https://data.gov.tw/license
```

The agency name, year, release name and version must be copied exactly from the dataset's page
on data.gov.tw into the source record; this analysis does not fill them in.

## Compatibility

- Attribution-only packs: yes. Section 4.2 / 四(二):

  > 4.2. The License is compatible with the Creative Commons Attribution License 4.0
  > International. This means that when the Open Data is provided under the License, User
  > automatically satisfies the conditions of this License when he/she makes use of the Open Data
  > in compliance with the Creative Commons Attribution License 4.0 International thereafter.

  > (二)本條款與「創用CC授權 姓名標示 4.0 國際版本」相容，使用者依本條款利用開放資料，如後續以「創用CC授權 姓名標示 4.0 國際版本」規定之方式利用，視為符合本條款之規定。

  https://data.gov.tw/license (retrieved 2026-12-15)

  So a pack that complies with CC BY 4.0 for this data also complies with OGDL. Carrying the
  Exhibit wording anyway is the safe course, since the void-ab-initio sanction is tied to it.
- `-sa` packs: yes. CC BY 4.0-compatible data can go into an ODbL or CC BY-SA 4.0 pack.

## Verdict and reasoning

Accepted, family `attribution`. Free use for any purpose, sublicensable, no share-alike; the only
duty is the attribution statement, and the licence declares itself compatible with CC BY 4.0.

## Sources using it

| Source id | Note |
|---|---|
| `nlsc-taiwan-boundaries` | 內政部國土測繪中心 (National Land Surveying and Mapping Center, MOI): county, township and village boundaries, data.gov.tw datasets 7442, 7441 and 7438 (licence code 1, cost free). The credit fills the Exhibit with the agency, year and release names from data.gov.tw |
| `moi-place-name-romanization` | 內政部地政司 (Department of Land Administration, MOI): place name romanization data, data.gov.tw dataset 7064 (licence code 1). Names prototype only (placewise#14) |
