---
id: LicenseRef-INEGI-Terminos-de-Libre-Uso
family: attribution
verdict: accepted
---

# LicenseRef-INEGI-Terminos-de-Libre-Uso

Términos de Libre Uso de la Información del INEGI: the terms under which Mexico's Instituto Nacional
de Estadística y Geografía publishes its statistical and geographic information, including the
Marco Geoestadístico (state, municipality and locality boundaries). SPDX has no identifier for
them.

## Text

https://www.inegi.org.mx/inegi/terminos.html (retrieved 2026-12-15, HTTP 200 with a browser
User-Agent). The page carries two texts: "Términos de uso" for the website, and, under the heading
"Del libre uso de la información del INEGI", the Términos de Libre Uso. The website terms point to
the second: the user "Puede utilizar la información del INEGI con apego a lo dispuesto en los
'Términos de Libre Uso de la Información del INEGI'". The page carries no version or date. Spanish
is the only language published. No fetch failed.

## Conditions

All quotes: https://www.inegi.org.mx/inegi/terminos.html (retrieved 2026-12-15).

> Del libre uso de la información del INEGI
> El usuario:
> Puede hacer y distribuir copias de la información, sin alterar ni suprimir sus metadatos.
> Puede difundir y publicar la información.
> Puede adaptar y reordenar la información.
> Puede extraer total o parcialmente la información.
> Puede explotar comercialmente la información, utilizándola como insumo para generar otros
> productos o servicios.
> Debe otorgar los créditos correspondientes al INEGI como autor, y cuando técnicamente sea
> posible, mencionar la fuente de extracción de la información de la siguiente manera: "Fuente:
> INEGI, nombre del producto de donde se extrae la información" y en su caso fecha de
> actualización, ejemplo: "Fuente: INEGI, Censos Económicos 2009".
> Asegurarse de notificar al usuario final de cualquier análisis o transformación que haga a la
> información y que la misma no sea presentada de tal manera que sugiera que dicho análisis o
> transformación fue realizada por parte del INEGI.
> No debe aparentar que el uso que haga de la información representa una postura oficial del
> INEGI o que el mismo está avalado, integrado, patrocinado o apoyado por la fuente de origen.

Translation of the conditions: copies may be made and distributed "without altering or removing
its metadata"; the user must credit INEGI as author, citing "Fuente: INEGI, <product name>" and the
update date where applicable; must notify the end user of any analysis or transformation and not
present it as INEGI's; must not suggest an official INEGI position or endorsement.

## Attribution-only?

Yes. Each condition is of a kind the `attribution` family allows:

- **Credit** in a set form: attribution.
- **Keep metadata unaltered on copies:** a notice-keeping condition, like CC BY's "retain notices".
  It applies to copies of the information as distributed; for adapted data, the transformation
  notice below takes over. A pack keeps INEGI's product name and date in its credit line and
  ATTRIBUTION.md.
- **Notify transformations, and do not present them as INEGI's:** "indicate that changes were
  made", plus non-misrepresentation, as in Etalab 2.0 and the Statistics Canada licence.
- **No appearance of an official position or endorsement:** non-endorsement.

Adaptation, extraction and commercial exploitation are expressly granted.

## Share-alike?

No.

## Other conditions

- "La vigencia de estos Términos de Libre Uso es por tiempo indefinido siempre que no se
  contravengan las disposiciones anteriores." (indefinite term, ending on breach).
- "El INEGI se reserva el derecho a modificar en cualquier momento los presentes Términos de Libre
  Uso." The terms can change without notice and carry no version, so each source record must keep
  its retrieval date and the quoted text.
- Governed by the Ley del Sistema Nacional de Información Estadística y Geográfica; disputes go to
  the federal courts of Mexico City.
- INEGI disclaims responsibility for users' interpretation and for rounding differences: a
  disclaimer, not a condition.
- The website terms ("Términos de uso") add that the user "Acepta y se obliga a utilizar el sitio
  para fines lícitos". That is the ordinary lawful-use limit, as with OGL-Canada.

## Required notice

INEGI's form, with the update date, plus the transformation notice:

```
Fuente: INEGI, <nombre del producto>, <fecha de actualización>. Adapted by placewise (simplified, reprojected and merged); the transformation was not made by INEGI. Términos de Libre Uso de la Información del INEGI: https://www.inegi.org.mx/inegi/terminos.html
```

For the Marco Geoestadístico, for example:
"Fuente: INEGI, Marco Geoestadístico, <versión, e.g. diciembre 2024>. ..."

placewise's licence table line:

```
Términos de Libre Uso de la Información del INEGI (Mexico), https://www.inegi.org.mx/inegi/terminos.html
```

## Compatibility

- **Attribution-only packs:** compatible, with the notice.
- **`-sa` packs:** compatible. The terms place no licence on derivatives.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. The decisive clause is the grant of copying, adaptation
and commercial exploitation ("Puede explotar comercialmente la información, utilizándola como
insumo para generar otros productos o servicios"), conditioned only on crediting INEGI, keeping its
metadata, flagging transformations and not implying endorsement. The only risk is unversioned,
unilateral change, handled by recording the retrieval date.

## Sources using it

None yet. Candidates:

| Candidate | Note |
|---|---|
| INEGI Marco Geoestadístico (latest edition, e.g. 2024): áreas geoestadísticas estatales and municipales | would replace `ocha-cod-ab` MEX, which is INEGI's 2020 edition |
| `ocha-cod-ab` MEX (upstream INEGI) | already accepted under CC BY 3.0 IGO; INEGI's credit should still be carried |
