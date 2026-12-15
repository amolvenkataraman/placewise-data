---
id: etalab-2.0
family: attribution
verdict: accepted
---

# etalab-2.0: Licence Ouverte / Open Licence 2.0

## Text

- Historic canonical URL: https://www.etalab.gouv.fr/licence-ouverte-open-licence/ . On
  2026-12-15 this URL answers `301 Moved Permanently` to the data.gouv.fr home page, not to the
  licence. The licence text now lives at
  https://www.data.gouv.fr/pages/legal/licences/etalab-2-0 (French, retrieved 2026-12-15); the
  older address `.../etalab-2.0` redirects there.
- PDFs: French https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf
  and English https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf (both
  retrieved 2026-12-15; both redirect to copies under `static.data.gouv.fr/resources/licence-ouverte-2-0/`).
- Publisher: Etalab (French Prime Minister's services, now under DINUM). SPDX id `etalab-2.0`.
- The French text governs (French law applies); English quotes are from Etalab's own translation.

## Conditions

Grant:

> The "Grantor" grants the "Reuser" the free, non-exclusive right to "Reuse" the "Information"
> subject of this licence, for commercial or non-commercial purposes, worldwide and for an
> unlimited period, in accordance with the conditions stated below.

https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf (retrieved 2026-12-15)

The condition (attribution, "mention de paternité"):

> Subject to:
> An acknowledgement of the authorship of the "Information": its source (at least, the name of the
> "Grantor") and the date of the most recent update of the reused "Information". Specifically, the
> "Reuser" may satisfy this condition by pointing, via a hypertext link, to the source of "the
> Information" and so supplying an actual acknowledgement of its authorship.
>
> For example:
> Ministry of xxx—Original data downloaded from http://www.data.gouv.fr/fr/datasets/xxx/, updated
> on 14 February 2017.

https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf (retrieved 2026-12-15)

> Sous réserve de :
> - mentionner la paternité de l'«Information» : sa source (a minima le nom du « Concédant ») et
>   la date de la dernière mise à jour de l'« Information » réutilisée.
>
> Le « Réutilisateur » peut notamment s'acquitter de cette condition en indiquant l'adresse (URL)
> renvoyant vers « l'Information » et assurant une mention effective de sa paternité.

https://www.data.gouv.fr/pages/legal/licences/etalab-2-0 (retrieved 2026-12-15)

Non-endorsement and non-misleading use:

> This acknowledgement of authorship does not confer any official status on the "Reuse" of the
> "Information", and must not suggest any sort of recognition or endorsement on the part of the
> "Grantor", or any other public entity, of the "Reuser" or of their "Reuse".

> The "Reuser" is solely responsible for the "Reuse" of the "Information". This "Reuse" must not
> mislead third parties as to the contents of the "Information", its source or its date of update.

https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf (retrieved 2026-12-15)

## Attribution-only?

Yes. The condition is attribution (grantor's name and the date of the last update of the data),
plus non-endorsement and a ban on misleading third parties about the data's content, source or
update date. The last is a non-misrepresentation rule that sits with attribution: a pack that
credits the source correctly and states that the data was transformed meets it.

## Share-alike?

No.

## Other conditions

None that restrict use.

- Personal data: reuse must respect data-protection law ("subject to compliance with the legal
  framework relating to personal data protection"). Boundary and place-name data have no personal
  data, so this does not bite.
- Governing law: "This licence is governed by French law."
- The practical point: the attribution must carry a date ("the date of the most recent update of
  the reused Information"). The source record must record the dataset's update date (or
  millésime) so ATTRIBUTION.md can print it.

## Required notice

```
<Grantor, e.g. IGN or INSEE> — <dataset name and edition>, original data downloaded from
<dataset URL>, updated on <date of last update>; transformed by placewise.
Licence Ouverte / Open Licence 2.0 (Etalab): https://www.data.gouv.fr/pages/legal/licences/etalab-2-0
```

The licence does not itself require the licence link; it is included so that users can find the
terms. "Transformed by placewise" keeps the reuse from misleading about content.

## Compatibility

- Attribution-only packs: yes. The licence says:

  > This licence has been designed to be compatible with any free licence that at least requires
  > an acknowledgement of authorship, and specifically with the previous version of this licence
  > as well as with the following licences: United Kingdom's "Open Government Licence" (OGL),
  > Creative Commons' "Creative Commons Attribution" (CC-BY) and Open Knowledge Foundation's "Open
  > Data Commons Attribution" (ODC-BY).

  https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf (retrieved 2026-12-15)

- `-sa` packs: yes ("any free licence that at least requires an acknowledgement of authorship"
  includes ODbL and CC BY-SA).

## Verdict and reasoning

Accepted, family `attribution`. Free reuse for any purpose; the only condition is crediting the
grantor with the data's update date, without implying endorsement or misleading about the data.

## Sources using it

| Source id | Note |
|---|---|
| `ign-admin-express` | IGN ADMIN EXPRESS COG CARTO 4.0, édition 2026-01-01 |

Other candidates: IGN BD TOPO extracts, INSEE Code officiel géographique (COG) lists, and La
Poste's base officielle des codes postaux on data.gouv.fr (check each dataset's licence field; most
IGN and INSEE open data is published under Licence Ouverte 2.0).

Dead link: the registry and placewise docs should stop citing
`https://www.etalab.gouv.fr/licence-ouverte-open-licence/` as the text URL; it now lands on the
data.gouv.fr home page.
