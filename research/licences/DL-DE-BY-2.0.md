---
id: DL-DE-BY-2.0
family: attribution
verdict: accepted
---

# DL-DE-BY-2.0: Datenlizenz Deutschland – Namensnennung – Version 2.0

## Text

- Canonical URL: https://www.govdata.de/dl-de/by-2-0 (retrieved 2026-12-15). The page carries
  the German text and an English translation ("Data licence Germany – attribution – version
  2.0"). The German text is the licence; the English is a translation.
- Publisher: GovData (Federal and Länder open data portal). SPDX id `DL-DE-BY-2.0`. In DCAT-AP.de
  metadata it appears as `http://www.dcat-ap.de/def/licenses/dl-by-de/2.0` (code `dl-by-de/2.0`).

## Conditions

Grant, clause (1):

> (1) Jede Nutzung ist unter den Bedingungen dieser „Datenlizenz Deutschland – Namensnennung –
> Version 2.0" zulässig.
>
> Die bereitgestellten Daten und Metadaten dürfen für die kommerzielle und nicht kommerzielle
> Nutzung insbesondere
> 1. vervielfältigt, ausgedruckt, präsentiert, verändert, bearbeitet sowie an Dritte übermittelt
>    werden;
> 2. mit eigenen Daten und Daten Anderer zusammengeführt und zu selbständigen neuen Datensätzen
>    verbunden werden;
> 3. in interne und externe Geschäftsprozesse, Produkte und Anwendungen in öffentlichen und nicht
>    öffentlichen elektronischen Netzwerken eingebunden werden.

> (1) Any use will be permitted provided it fulfils the requirements of this "Data licence Germany
> – attribution – Version 2.0".
>
> The data and meta-data provided may, for commercial and non-commercial use, in particular
> 1. be copied, printed, presented, altered, processed and transmitted to third parties;
> 2. be merged with own data and with the data of others and be combined to form new and
>    independent datasets;
> 3. be integrated in internal and external business processes, products and applications in
>    public and non-public electronic networks.

https://www.govdata.de/dl-de/by-2-0 (retrieved 2026-12-15)

Attribution, clause (2):

> (2) Bei der Nutzung ist sicherzustellen, dass folgende Angaben als Quellenvermerk enthalten sind:
> 1. Bezeichnung des Bereitstellers nach dessen Maßgabe,
> 2. der Vermerk „Datenlizenz Deutschland – Namensnennung – Version 2.0" oder „dl-de/by-2-0" mit
>    Verweis auf den Lizenztext unter www.govdata.de/dl-de/by-2-0 sowie
> 3. einen Verweis auf den Datensatz (URI).
>
> Dies gilt nur soweit die datenhaltende Stelle die Angaben 1. bis 3. zum Quellenvermerk
> bereitstellt.

> (2) The user must ensure that the source note contains the following information:
> 1. the name of the provider,
> 2. the annotation "Data licence Germany – attribution – Version 2.0" or "dl-de/by-2-0" referring
>    to the licence text available at www.govdata.de/dl-de/by-2-0, and
> 3. a reference to the dataset (URI).
>
> This applies only if the entity keeping the data provides the pieces of information 1-3 for the
> source note.

https://www.govdata.de/dl-de/by-2-0 (retrieved 2026-12-15)

Changes, clause (3):

> (3) Veränderungen, Bearbeitungen, neue Gestaltungen oder sonstige Abwandlungen sind im
> Quellenvermerk mit dem Hinweis zu versehen, dass die Daten geändert wurden.

> (3) Changes, editing, new designs or other amendments must be marked as such in the source note.

https://www.govdata.de/dl-de/by-2-0 (retrieved 2026-12-15)

## Attribution-only?

Yes. The conditions are a source note (provider name as the provider specifies it, the licence
name or `dl-de/by-2-0` with the licence URL, the dataset URI) and a statement that the data was
changed. Note that the German "nach dessen Maßgabe" (as the provider specifies) is stronger than
the English "the name of the provider": the provider's own wording must be used.

## Share-alike?

No.

## Other conditions

None. The licence text has no warranty disclaimer, non-endorsement clause or governing-law clause;
it is three clauses long.

## Required notice

```
<provider's source note exactly as the provider specifies it>, <dataset name>,
<dataset URI>; Datenlizenz Deutschland – Namensnennung – Version 2.0 (dl-de/by-2-0),
https://www.govdata.de/dl-de/by-2-0; Daten geändert (data changed by placewise).
```

The "data changed" marker is mandatory for placewise, since every pack simplifies, reprojects or
re-encodes the data. For BKG products the provider's source note usually has the form
`© GeoBasis-DE / BKG (<year>)`; copy the exact wording from the product's own documentation
into the source record rather than relying on this example.

## Compatibility

- Attribution-only packs: yes. The licence has no compatibility clause, but its only duties
  (source note, change marker) can be met in any attribution file.
- `-sa` packs: yes, on the same basis.

## Verdict and reasoning

Accepted, family `attribution`. Any commercial or non-commercial use, merging and redistribution
is allowed; the conditions are a source note with three named elements and a change marker.

## Sources using it

None yet. Candidates: BKG (Bundesamt für Kartographie und Geodäsie) open products such as VG250 /
VG5000 administrative areas and GeoNames-DE gazetteer (GN250), which BKG publishes under
dl-de/by-2-0 (check each product page: some BKG products use dl-de/zero-2-0 instead, which would
need its own analysis).
