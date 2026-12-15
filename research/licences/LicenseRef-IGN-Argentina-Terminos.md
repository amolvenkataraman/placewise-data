---
id: LicenseRef-IGN-Argentina-Terminos
family: restricted
verdict: refused
---

# LicenseRef-IGN-Argentina-Terminos

"Términos y Condiciones de uso de la información descargada del sitio web del Instituto Geográfico
Nacional" and its "Política de licenciamiento de datos": the terms of Argentina's Instituto
Geográfico Nacional (IGN) for every file downloaded from ign.gob.ar, including the Capas SIG
(departamentos, provincias, municipios). Not a Creative Commons licence; SPDX has no identifier for
it. No CC licence was found anywhere on the pages read.

## Text

- Canonical text: https://www.ign.gob.ar/descargas/tyc1.html, the "Términos y Condiciones" link
  at the foot of the Capas SIG page
  https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG (both retrieved
  2026-12-15, HTTP 200). Undated, no version.
- The departamentos layer's own metadata,
  https://www.ign.gob.ar/capas-sig/metadata/departamento.pdf (retrieved 2026-12-15; "Fecha de
  creación: 27-03-2019", "Última actualización: 09-09-2019").
- The map templates' "Instrucciones y licencia de uso",
  https://www.ign.gob.ar/archivos/sig250/Instrucciones-y-licencia-de-uso_Continental_QGIS.pdf
  (retrieved 2026-12-15), which repeats the same terms for those templates.
- https://www.ign.gob.ar/AreaServicios/Biblioteca/citar (retrieved 2026-12-15) has no licence
  text. No fetch failed.

## Conditions

All quotes: https://www.ign.gob.ar/descargas/tyc1.html (retrieved 2026-12-15).

Summary box:

> Términos y Condiciones de Uso:
> - Debe reconocerse la autoría del Instituto Geográfico Nacional de la República Argentina.
> - Se debe compartir de manera libre y gratuita.
> - Se permite su uso comercial únicamente en el caso de obras derivadas en que la información sea
> utilizada como insumo para generar un nuevo producto.
> - El IGN no se responsabiliza por las consecuencias de la utilización de la información
> descargada.

Scope:

> Los presentes Términos y Condiciones son aplicables a toda persona física o jurídica, que
> descargue, utilice, reutilice y/o redistribuya información descargada del sitio web del Instituto
> Geográfico Nacional de la República Argentina.

"Política de licenciamiento de datos":

> I. Usos permitidos de la información descargada del sitio web
> Los presentes términos y condiciones permiten la utilización de la información descargada de la
> página web del Instituto Geográfico Nacional de acuerdo a las siguientes condiciones:
> 1. Debe citarse la fuente de los documentos objeto de la reutilización: "FUENTE: Instituto
> Geográfico Nacional de la República Argentina".
> 2. No se podrá indicar, insinuar o sugerir que el Instituto Geográfico Nacional, participa,
> patrocina o apoya la utilización o reutilización de la misma.
> 3. Deben conservarse, y por tanto no alterarse ni suprimirse los metadatos sobre la fecha de
> actualización y las condiciones de reutilización aplicables incluidos, en su caso, en el
> documento puesto a disposición para su utilización o reutilización.
> 4. En el caso de que se generen productos derivados, deberá además mencionarse la fecha de los
> datos originales del IGN.
> 5. Los datos descargados deben compartirse de manera libre y gratuita.
> 6. Se permite su uso comercial únicamente en el caso de obras derivadas en que la información sea
> utilizada como insumo para generar un nuevo producto.
> La reutilización puede incluir la copia, difusión, modificación, adaptación, extracción,
> reordenamiento y combinación de la información contenida en el sitio, siempre que su utilización
> no desnaturalice el sentido de la información.

The departamentos metadata, under "LIMITACIONES DE USO":

> Libre uso de la información, cumpliendo con la cita adecuada del Instituto Geográfico Nacional.

departamento.pdf (retrieved 2026-12-15)

## Attribution-only?

No. Conditions 1 to 4 are attribution, non-endorsement, keeping metadata and dating derivatives,
all within the `attribution` family, and "no desnaturalice el sentido" is a non-misrepresentation
rule (treated as in `LicenseRef-StatCan-Open-Licence.md`). Two conditions go further:

1. **Condition 5: the data must be shared "de manera libre y gratuita"** (freely and free of
   charge). This forbids charging for the data and, read literally, binds every redistribution of
   a pack.
2. **Condition 6: commercial use only in derivative works** that use the data "como insumo para
   generar un nuevo producto". Commercial redistribution of the data as such is forbidden. This is
   a field-of-use limit, narrower than a plain non-commercial clause.

The layer metadata says only "Libre uso ... cumpliendo con la cita adecuada", which reads as
attribution-only. But the site terms state that they apply to anyone who uses or redistributes
"información descargada del sitio web", so they govern the layers too, and the stricter text has to
be assumed.

## Share-alike?

No (condition 5 is a free-of-charge rule, not a same-licence rule).

## Other conditions

- Disputes go to the federal courts in the Ciudad Autónoma de Buenos Aires.
- The map templates add that international, interprovincial and maritime limits must not be
  modified ("no deben modificarse los límites internacionales, interprovinciales y de espacios
  marítimos") and that published maps need IGN approval under the Ley de la Carta (Ley 22.963).
  These apply to the templates and printed maps, not to the Capas SIG, but show the legal context:
  Argentina regulates how its official limits are depicted.

## Required notice

If it were accepted:

```
FUENTE: Instituto Geográfico Nacional de la República Argentina, <capa>, <fecha de los datos originales>.
```

## Compatibility

- **Attribution-only packs:** no, on placewise's rule. A placewise pack is a new product built from
  the data, so condition 6 arguably permits it, and packs are free today, so condition 5 is met
  today. But both conditions would pass to every app and redistributor, who could not sell the
  data or a pack, and placewise cannot attach that limit to an attribution-only pack.
- **`-sa` packs:** no. ODbL and CC BY-SA allow commercial redistribution; conditions 5 and 6 forbid it.

## Verdict and reasoning

Family `restricted`, verdict **refused**. The decisive clauses are "5. Los datos descargados deben
compartirse de manera libre y gratuita" and "6. Se permite su uso comercial únicamente en el caso
de obras derivadas". They are conditions beyond attribution, notices and non-endorsement: a
no-charge rule and a field-of-use limit on commercial use. The layer metadata's attribution-only
wording conflicts with the site terms; a written statement from IGN (bdgi@ign.gob.ar or
contacto@ign.gob.ar) that the Capas SIG are under the metadata's "libre uso" with citation only, or
under CC BY 4.0, would reopen this.

## Sources using it

None. Candidates:

| Candidate | Note |
|---|---|
| IGN Capas SIG "Departamento" (WFS `ign:departamento`, https://wms.ign.gob.ar/geoserver/ign/ows) | not registered (refused) |
| `ocha-cod-ab` ARG (upstream: Instituto Geográfico Nacional and UNHCR, 2020-05-04) | in use under CC BY 3.0 IGO; the IGN terms above raise the same upstream question as for SALB, for the reviewer to weigh |
