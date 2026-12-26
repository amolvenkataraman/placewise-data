---
updates: unknown
---

# molit-legal-dong: nationwide legal-dong code list, Ministry of Land, Infrastructure and Transport (Korea)

## What it is

국토교통부_전국 법정동: every current legal-dong (법정동) code of the Republic of Korea, 10 digits,
with the names of its province (시도명), city, county or district (시군구명), town or
neighbourhood (읍면동명) and village (리명), a sequence number and the creation date, in Korean.
UTF-8 CSV with a BOM, 20,562 rows (file `국토교통부_전국_법정동_20260729.csv`, edition
2026-07-29).

## Where it comes from

- Landing page: https://www.data.go.kr/data/15063424/fileData.do
- Download (`legal_dong`):
  https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003687312&fileDetailSn=1
  (no login). The portal gives a new `atchFileId` with each edition; the current one is returned by
  a POST to `https://www.data.go.kr/tcs/dss/selectFileDataDownload.do` with
  `publicDataPk=15063424`, `publicDataDetailPk=uddi:5176efd5-da6e-42a0-b2cf-8512f74503ea`,
  `fileDetailSn=1`, `publicDataTyCode=PR0051`. A new edition means a new registry URL.

## Terms

Registry licence id: `LicenseRef-public-domain`, basis: statute (Copyright Act of the Republic of
Korea, article 24-2) plus the publisher's no-restriction statement. The dataset page:

> 이용허락범위 제한 없음

("scope of permitted use: no restriction"), https://www.data.go.kr/data/15063424/fileData.do
(retrieved 2026-12-15). data.go.kr shows either a KOGL type (공공누리 제1-4유형) or this label;
this dataset carries no KOGL type, so no source indication is required either.

Copyright Act, article 24-2 (Free Use of Public Works), paragraph 1 (Korea Copyright Commission's
English text, https://www.copyright.or.kr/eng/laws-and-treaties/copyright-law/chapter02/section04.do,
retrieved 2026-12-15): "A work produced as part of official duties and already made public by the
State or a local government" (or one whose economic rights it holds in full under a contract) may
be used without permission, except where it contains national-security information, personal or
confidential business information, information other Acts restrict, or is registered and managed as
state property. A code list of administrative units contains none of those. MOLIT is a central
government ministry.

This basis (a non-US statute plus a portal's no-restriction label) is not one of the two that
`licences/LicenseRef-public-domain.md` lists; that analysis names it as its third, accepted by the
maintainer on 2026-12-20.

## Coverage

South Korea: 17 provinces and metropolitan cities, about 250 cities, counties and districts, and
every 읍면동 and 리. Korean names only; no romanisation (the MOIS English road-name address
database, data.go.kr 15050414, has romanised names but no scriptable download).

## Quirks and how packbuild uses it

Names prototype only (placewise#14). Rows with only 시도명 are provinces, joined to admin-1 by their
Korean name (from Wikidata, GeoNames or CLDR) within Korea; rows with a 시군구명 and no 읍면동 are
cities, counties and districts, joined by name within their province ("수원시 장안구" is tried
whole and as "장안구"). Kind `official`, tag `ko`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `legal_dong/fileDownload.do` | 2026-12-15 | 1,450,210 | `e5657d4b53a16f72e42e9c0d91e84ff2d647e70dc56b9408da6fd057d0da45c3` | yes |
<!-- lock:end -->
