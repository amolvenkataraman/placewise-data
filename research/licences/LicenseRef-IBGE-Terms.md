---
id: LicenseRef-IBGE-Terms
family: none
verdict: refused
---

# LicenseRef-IBGE-Terms

The terms under which the Instituto Brasileiro de Geografia e Estatística (IBGE) publishes its
geodata, in particular the Malha Municipal Digital (municipalities, states and regions). SPDX has
no identifier for them. **No licence text for the malhas could be found on 2026-12-15**, so this
analysis records family `none` and verdict `refused` until one is read. What was found is below.

## Text

What was read (all retrieved 2026-12-15):

1. **The download area** for the malhas,
   https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/
   (HTTP 200). Its header says only: "Todos os arquivos aqui disponíveis são públicos." The
   `municipio_2024/Brasil/` and `municipio_2025/` folders hold the zips and no terms file.
2. **The Malha Municipal "Leia_me"** (2022 edition),
   https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2022/Leia_me.pdf
   Its section "CONSIDERAÇÕES SOBRE AS LIMITAÇÕES DE USO E ISENÇÃO DE RESPONSABILIDADE" is about the
   legal status of boundaries ("o IBGE não se responsabiliza por definir a posse ou a subordinação
   político-administrativa ..."), not about copyright or reuse.
3. **IBGE's Plano de Dados Abertos 2024-2025**,
   https://www.ibge.gov.br/np_download/novoportal/documentos_institucionais/Plano_de_Dados_Abertos_IBGE_2024_2025.pdf
   (HTTP 200). It schedules "Malha Municipal, versão 2022: Publicar dados no portal
   (http://dados.gov.br) no formato aberto SHP" (DGC, annual), and defines:

   > licença aberta Acordo de fornecimento de dados que conceda amplo acesso para que qualquer
   > pessoa os utilize, os reutilize, e os redistribua, estando sujeito a, no máximo, a exigência
   > de creditar a sua autoria e compartilhar pela mesma licença.

   The plan commits IBGE to open data but does not name the licence of any dataset.
4. **Decreto nº 8.777/2016** (Política de Dados Abertos do Poder Executivo federal), current
   consolidated text, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8777.htm
   (HTTP 200; includes amendments up to Decreto nº 13.201 of 9 December 2026). Quoted below.
5. **IBGE portal "Termo de Uso e Política de Privacidade"**, "Versão 1 - Publicada em 11 de março
   de 2024", via Wayback:
   https://web.archive.org/web/20261208123746/https://www.ibge.gov.br/acesso-informacao/acoes-e-programas/politica-de-privacidade.html
   It covers the portal's services and personal data (LGPD) and says nothing about reuse of IBGE
   data or content.
6. **A different IBGE product's terms**, for contrast: the "Termo de Compromisso de Uso" of the
   BC250 cartographic base,
   https://geoftp.ibge.gov.br/cartas_e_mapas/bases_cartograficas_continuas/bc250/versao2019/informacoes_tecnicas/BC250_termo_uso_2019.pdf
   (quoted under Other conditions).

Failed fetches (2026-12-15):

- `https://www.ibge.gov.br/` and every page under it tried
  (`/acesso-informacao/institucional/termos-de-uso.html`, `/politica-de-privacidade.html`,
  `/geociencias/organizacao-do-territorio/malhas-territoriais/15774-malhas.html`), plus
  `biblioteca.ibge.gov.br`, `agenciadenoticias.ibge.gov.br` and `servicodados.ibge.gov.br/api/docs/malhas`:
  HTTP 403 with a Cloudflare "Just a moment... Enable JavaScript and cookies to continue"
  challenge (curl with browser headers). WebFetch on the termos-de-uso page: HTTP 403.
- `metadadosgeo.ibge.gov.br` (the GeoNetwork record of the malhas, where a `useLimitation` would
  be): HTTP 403, same Cloudflare challenge.
- Wayback: `https://www.ibge.gov.br/` (2026-12-12 snapshot) returned HTTP 520;
  `/acesso-informacao/institucional/termos-de-uso.html` resolves to an archived 404 page (the URL
  no longer exists). The 2026-01-01 home page snapshot's footer links only "Termo de Uso e
  Política de Privacidade" (item 5 above).
- `dados.gov.br`: the catalogue API (`/dados/api/publico/conjuntos-dados`) returned HTTP 401 (it
  requires an API token), and the dataset pages are rendered in JavaScript, so the licence field
  of IBGE's malha datasets could not be read.

## Conditions

None found for the malhas. The nearest operative text is the decree. Decreto 8.777/2016, art. 2,
III:

> dados abertos - dados acessíveis ao público, representados em meio digital, estruturados em
> formato aberto, processáveis por máquina, referenciados na internet e disponibilizados sob
> licença aberta que permita sua livre utilização, consumo ou cruzamento, limitando-se a creditar a
> autoria ou a fonte;

Art. 4 (as amended by Decreto 9.903/2019):

> Art. 4º Os dados disponibilizados pelo Poder Executivo federal e as informações de transparência
> ativa são de livre utilização pelos Poderes Públicos e pela sociedade.
> § 1º Fica autorizada a utilização gratuita das bases de dados e das informações disponibilizadas
> nos termos do disposto no inciso XIII do caput do art. 7º da Lei nº 9.610, de 19 de fevereiro de
> 1998, e cujo detentor de direitos autorais patrimoniais seja a União, nos termos do disposto no
> art. 29 da referida Lei.

https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8777.htm (retrieved 2026-12-15)

## Attribution-only?

Unknown. The decree points to attribution-only ("limitando-se a creditar a autoria ou a fonte"),
but it is a policy addressed to the administration, not a licence published on the dataset. Two
gaps keep it from settling the question:

- Art. 4 § 1 authorises free use of databases whose copyright holder "seja a União". IBGE is a
  federal public foundation with its own legal personality. The decree's scope covers
  "administração pública federal direta, autárquica e fundacional" (art. 1), but whether § 1's
  "União" reaches a foundation's own databases is a legal question this analysis cannot settle.
- The open-licence definition in IBGE's own plan allows share-alike ("compartilhar pela mesma
  licença"), so "open" in IBGE's usage does not guarantee attribution-only.

## Share-alike?

Unknown.

## Other conditions

The one IBGE geodata licence text that could be read is not open. The BC250 "Termo de Compromisso
de Uso" (2019):

> Este termo concede a V.Sa. o direito de uso dos dados do IBGE contidos no produto identificado
> ao final deste termo. Para tal, V. Sa. se compromete a usar os dados somente no apoio a projetos
> de trabalho. [...]
> É vedada a locação ou comercialização parcial ou integral do produto. Caso decida-se por
> comercializar, sob qualquer forma, os dados contidos no produto, V.Sa. se compromete somente a
> fazê-lo mediante autorização expressa por escrito do IBGE.

BC250_termo_uso_2019.pdf (retrieved 2026-12-15). It applies to BC250, not to the malhas, and no
such term ships with the malha zips. It shows that IBGE products cannot be assumed open by default.

Secondary statements, not relied on: a web search (2026-12-15) surfaced IBGE magazine mastheads
("Permitida a reprodução das matérias e das ilustrações desta edição, desde que citada a fonte"),
which cover publications, not datasets; an OpenStreetMap wiki page (Pt-br:Tag:source=IBGE) saying
IBGE portal data is treated as public domain with the source credited as "IBGE"; and Google Earth
Engine's catalogue entry for IBGE municipalities, which calls them open public data under Lei
12.527/2011 (the access-to-information law, which grants access, not a reuse licence).

## Required notice

Not settled. If the licence turns out to be attribution-only, IBGE's customary credit is
"Fonte: IBGE, <produto>, <ano>", for example "Fonte: IBGE, Malha Municipal Digital 2024".

## Compatibility

Cannot be assessed without the licence.

## Verdict and reasoning

Family `none`, verdict **refused**, provisionally. No licence text governing the Malha Municipal
could be read: the download area says only that the files are "públicos", and the pages that might
carry terms (ibge.gov.br, metadadosgeo, dados.gov.br) were blocked or need a token. Decreto
8.777/2016 makes federal executive data "de livre utilização" and defines open data as limited to
crediting the source, which suggests the answer will be attribution-only, but it is not a licence on
the dataset. To reopen:

1. With a browser, read the licence field of IBGE's Malha Municipal dataset on dados.gov.br and the
   `useLimitation`/`useConstraints` of its record on metadadosgeo.ibge.gov.br, and any "Termos de
   uso" page on ibge.gov.br; or
2. Ask IBGE (Ouvidoria or the DGC) in writing which licence applies to the malhas.

If either gives CC BY 4.0 or attribution-only terms, register the source under that id (CC-BY-4.0
if so) rather than this LicenseRef.

IBGE's own files are not used (maintainer, 2026-12-20): an optional upgrade over COD-AB for later.

## Sources using it

None. Candidates:

| Candidate | Note |
|---|---|
| IBGE Malha Municipal Digital 2024/2025 (geoftp `BR_Municipios_2024.zip`, `BR_UF_2024.zip`) | not registered until the licence is read |
| `ocha-cod-ab` BRA (upstream IBGE, 2020 edition) | in use under CC BY 3.0 IGO; same open question about the upstream terms |
