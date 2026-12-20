---
id: ODbL-1.0
family: share-alike
verdict: accepted
---

# ODbL-1.0: Open Data Commons Open Database License v1.0

Accepted for `-sa` packs only (placewise#28; `placewise.constants.licences.SHARE_ALIKE` and
`NEEDS_DERIVED_DATABASE`).

## Text

- Canonical URL: https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15).
- Publisher: Open Data Commons (Open Knowledge Foundation). SPDX id `ODbL-1.0`.
- Covers copyright in the database and the sui generis database right, and is a contract. It does
  not cover individual contents; OpenStreetMap pairs it with the Database Contents License (DbCL)
  for those.

## Conditions

Notices when conveying the database, section 4.2:

> 4.2 Notices. If You Publicly Convey this Database, any Derivative Database, or the Database as
> part of a Collective Database, then You must:
> a. Do so only under the terms of this License or another license permitted under Section 4.4;
> b. Include a copy of this License (or, as applicable, a license permitted under Section 4.4) or
> its Uniform Resource Identifier (URI) with the Database or Derivative Database, including both
> in the Database or Derivative Database and in any relevant documentation; and
> c. Keep intact any copyright or Database Right notices and notices that refer to this License.
> d. If it is not possible to put the required notices in a particular file due to its structure,
> then You must include the notices in a location (such as a relevant directory) where users would
> be likely to look for it.

Produced-work notice, section 4.3:

> 4.3 Notice for using output (Contents). Creating and Using a Produced Work does not require the
> notice in Section 4.2. However, if you Publicly Use a Produced Work, You must include a notice
> associated with the Produced Work reasonably calculated to make any Person that uses, views,
> accesses, interacts with, or is otherwise exposed to the Produced Work aware that Content was
> obtained from the Database, Derivative Database, or the Database as part of a Collective
> Database, and that it is available under this License.
>
> a. Example notice. The following text will satisfy notice under Section 4.3:
>
>     Contains information from DATABASE NAME, which is made available
>     here under the Open Database License (ODbL).
>
> DATABASE NAME should be replaced with the name of the Database and a hyperlink to the URI of the
> Database. "Open Database License" should contain a hyperlink to the URI of the text of this
> License. If hyperlinks are not possible, You should include the plain text of the required URI's
> with the above notice.

Share-alike, section 4.4:

> 4.4 Share alike.
> a. Any Derivative Database that You Publicly Use must be only under the terms of:
> i. This License;
> ii. A later version of this License similar in spirit to this License; or
> iii. A compatible license.
> [...]
> b. For the avoidance of doubt, Extraction or Re-utilisation of the whole or a Substantial part
> of the Contents into a new database is a Derivative Database and must comply with Section 4.4.
> c. Derivative Databases and Produced Works. A Derivative Database is Publicly Used and so must
> comply with Section 4.4. if a Produced Work created from the Derivative Database is Publicly
> Used.
> d. Share Alike and additional Contents. For the avoidance of doubt, You must not add Contents to
> Derivative Databases under Section 4.4 a that are incompatible with the rights granted under this
> License.

Derived-database offer, section 4.6:

> 4.6 Access to Derivative Databases. If You Publicly Use a Derivative Database or a Produced Work
> from a Derivative Database, You must also offer to recipients of the Derivative Database or
> Produced Work a copy in a machine readable form of:
> a. The entire Derivative Database; or
> b. A file containing all of the alterations made to the Database or the method of making the
> alterations to the Database (such as an algorithm), including any additional Contents, that make
> up all the differences between the Database and the Derivative Database.
>
> The Derivative Database (under a.) or alteration file (under b.) must be available at no more
> than a reasonable production cost for physical distributions and free of charge if distributed
> over the internet.

Technological measures, section 4.7(a):

> This License does not allow You to impose (except subject to Section 4.7 b.) any terms or any
> technological measures on the Database, a Derivative Database, or the whole or a Substantial part
> of the Contents that alter or restrict the terms of this License, or any rights granted under it,
> or have the effect or intent of restricting the ability of any person to exercise those rights.

https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15)

Definitions relevant to placewise:

> "Derivative Database" – Means a database based upon the Database, and includes any translation,
> adaptation, arrangement, modification, or any other alteration of the Database or of a
> Substantial part of the Contents. This includes, but is not limited to, Extracting or
> Re-utilising the whole or a Substantial part of the Contents in a new Database.
>
> "Produced Work" – a work (such as an image, audiovisual material, text, or sounds) resulting from
> using the whole or a Substantial part of the Contents (via a search or other query) from this
> Database, a Derivative Database, or this Database as part of a Collective Database.

https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15)

## Attribution-only?

No. Beyond notices (4.2, 4.3) it requires share-alike (4.4) and an offer of the derived database or
its recipe (4.6).

## Share-alike?

Yes. A placewise pack built from ODbL data is a Derivative Database (it extracts and alters a
substantial part of the contents), so the pack itself must be licensed under ODbL (or a later or
compatible licence), and no incompatible contents may be added to it (4.4(d)). Section 4.5(a)
lets a Collective Database hold the ODbL database unmodified next to independent databases under
other terms, but placewise packs merge and transform sources, so that exemption should not be
relied on. Hence the rule: ODbL data ships only in `-sa` packs.

## Other conditions

- Derived-database offer (4.6). Whoever publicly uses a Derivative Database (including by shipping
  a pack, or by running a service whose answers are Produced Works from the pack) must offer
  recipients the whole derived database or a machine-readable file or method describing all
  changes, free of charge over the internet. For placewise the cleanest compliance is that the
  `-sa` pack itself is the entire Derivative Database and is freely downloadable, plus the
  packbuild recipe (source code and the source lock) published alongside. Third parties who
  modify a `-sa` pack and redistribute it inherit the same duty; ATTRIBUTION.md should say so.
- No DRM or extra terms (4.7), except parallel distribution of an unrestricted copy (4.7(b)).
- No sub-licensing (4.8); each recipient gets the licence from the Licensor.

## Required notice

Every `-sa` pack's ATTRIBUTION.md must carry the licence of the pack itself and the produced-work
notice. For OpenStreetMap:

```
This pack is a Derivative Database of <DATABASE NAME> and is made available under the Open
Database License (ODbL) v1.0: https://opendatacommons.org/licenses/odbl/1-0/
Contains information from <DATABASE NAME> (<URL of the database>), which is made available here
under the Open Database License (ODbL).
<copyright or database-right notice of the database, verbatim>
The entire Derivative Database is this pack; the method used to make it is published at
<URL of the packbuild recipe and source lock>.
```

For OpenStreetMap specifically: DATABASE NAME is "OpenStreetMap", its URI is
https://www.openstreetmap.org/ and its notice is "© OpenStreetMap contributors"
(https://www.openstreetmap.org/copyright). Apps and services that publicly answer from a `-sa`
pack must credit OpenStreetMap as section 4.3 describes, e.g. "Contains information from
OpenStreetMap, which is made available here under the Open Database License (ODbL)". The OSMF
treats geocoding answers as insubstantial extracts rather than Produced Works, but asks for the
same 4.3 credit (see "How ODbL applies to placewise" below).

## Compatibility

- Attribution-only packs: no. ODbL data cannot go into a pack offered under attribution-only terms.
- `-sa` packs: yes; the pack must be released under ODbL 1.0. Other sources merged into it must be
  under licences that allow relicensing as part of an ODbL database (public domain and
  attribution-family data generally do, with their notices retained). CC BY-SA 4.0 data and ODbL
  data cannot simply be merged into one database: each insists on its own licence for derivatives,
  and neither lists the other as compatible. A `-sa` pack should therefore draw on one share-alike
  licence, or keep ODbL and CC BY-SA layers as separate databases in a collection (4.5(a)).

## Verdict and reasoning

Accepted, family `share-alike`, for `-sa` packs only. The licence allows commercial use and
redistribution, but every derived database must stay under ODbL and be offered (or its recipe
offered) to recipients, so it cannot enter attribution-only packs.

## Sources using it

- `openstreetmap` (`../sources/openstreetmap.md`): country extracts, measured only, in no pack, for
  the OpenStreetMap study (data#10, `../osm-sa-study.md`), which sets out how a `-sa` pack meets
  each clause above.

Other candidates: geoBoundaries layers released under ODbL (India ADM2, per
packbuild/docs/packs.md), and Overture themes that include OSM-derived data.

## How ODbL applies to placewise

**In plain English** (15 lines; the quotes, reasoning and uncertainties follow):

- A pack built from OSM is a Derivative Database. Publishing it puts that pack, and only that
  pack, under the ODbL: ship the licence and "© OpenStreetMap contributors", and offer it free
  (the download itself is the offer).
- Share-alike stops at the database holding OSM data: not placewise's code (2.3(a)), not separate
  attribution-only packs (Collective Database, 4.5(a)), not maps or answers (4.5(b)), not the
  user's own geocoded data (OSMF Geocoding Guideline).
- Merge OSM into one file with CC BY data that refers to it or fills gaps in the same kind of
  feature, and the whole file becomes ODbL; keep them apart and only the OSM part is.
- Answers are geocoding results: private use owes nothing; a public app, server or the Sandbox
  must credit OpenStreetMap; a CSV of names is not share-alike; sweeping a grid to rebuild the
  boundaries would be.
- Opt-in is not legally required (duties follow acts, not installs); it is a policy choice that
  keeps users from taking on credit, redistribution and app-store duties without knowing.

### Sources

| Document | URL | Status | Retrieved |
|---|---|---|---|
| ODbL 1.0, full text | https://opendatacommons.org/licenses/odbl/1-0/ | the licence | 2026-12-15 |
| OSMF Community Guidelines (index) | https://osmfoundation.org/wiki/Licence/Community_Guidelines (permanent link oldid=9904, last edited 2022-11-21) | lists the guidelines "that have gone through the full process and have been endorsed by the OSMF board" | 2026-12-15 |
| Substantial | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Substantial_-_Guideline | "Endorsed by the OSMF board 2014-06-06" | 2026-12-15 |
| Produced Work | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline | "Endorsed by the OSMF board 2014-06-06" | 2026-12-15 |
| Horizontal Map Layers | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Horizontal_Map_Layers_-_Guideline | "Endorsed by the OSMF board 2014-06-06" | 2026-12-15 |
| Regional Cuts | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Regional_Cuts_-_Guideline | "Endorsed by the OSMF board 2014-06-06" | 2026-12-15 |
| Trivial Transformations | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Trivial_Transformations_-_Guideline | listed as endorsed (2014-06-06, per the OpenStreetMap wiki's list), but its own text still says "This is at the proposal stage in our process" (**uncertain status**) | 2026-12-15 |
| Collective Database | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Collective_Database_Guideline_Guideline | "Endorsed by the OSMF board 2016-06-17" | 2026-12-15 |
| Geocoding | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Geocoding_-_Guideline | "Endorsed by the OSMF board 2017-08-24" | 2026-12-15 |
| Attribution Guideline | https://osmfoundation.org/wiki/Licence/Attribution_Guidelines | "Adopted by the OpenStreetMap Foundation board on 2021-06-25" | 2026-12-15 |
| List of endorsed and less mature guidelines | https://wiki.openstreetmap.org/wiki/Open_Data_License/Community_Guidelines | community wiki | 2026-12-15 |

All were fetched with curl from this machine (HTTP 200, the guidelines as raw wikitext through
`index.php?title=...&action=raw`). Neither site blocked it. Quotes below are verbatim, typos
included.

What the guidelines are, in the OSMF's words (index page): "On legal advice, what a Licensor says
carries weight with users of our data and, potentially, to a judge. A court would make a final
decision on the issue, however we hope these guidelines are helpful to avoid disputes arising in
the first place and can be considered by the courts in coming to their verdict." They bind no
court and apply only to OpenStreetMap ("these guidelines apply only to OpenStreetMap data, other
publishers using ODbL for other data may have their own ideas!", OpenStreetMap wiki list).

**There is no "Vertical Layers" guideline.** Neither the OSMF index nor the OpenStreetMap wiki's
list has one. The only layer guideline is Horizontal Map Layers, and the proposed "Metadata Layers"
guideline was folded into Collective Database. **There is no guideline on bundling data in apps
either.** The nearest texts are the Attribution Guideline's sections on interactive maps,
geocoding and games (quoted below). The less mature, unendorsed proposals ("Indexing", "Fall
Back", "Dynamic Data", "Offering alteration files") are not relied on here.

### Definitions (ODbL 1.0, section 1.0)

> "Database" – A collection of material (the Contents) arranged in a systematic or methodical way
> and individually accessible by electronic or other means offered under the terms of this
> License.

> "Derivative Database" – Means a database based upon the Database, and includes any translation,
> adaptation, arrangement, modification, or any other alteration of the Database or of a
> Substantial part of the Contents. This includes, but is not limited to, Extracting or
> Re-utilising the whole or a Substantial part of the Contents in a new Database.

> "Collective Database" – Means this Database in unmodified form as part of a collection of
> independent databases in themselves that together are assembled into a collective whole. A work
> that constitutes a Collective Database will not be considered a Derivative Database.

> "Produced Work" – a work (such as an image, audiovisual material, text, or sounds) resulting
> from using the whole or a Substantial part of the Contents (via a search or other query) from
> this Database, a Derivative Database, or this Database as part of a Collective Database.

"Publicly Use" is not one defined term: it combines "Publicly" and "Use".

> "Publicly" – means to Persons other than You or under Your control by either more than 50%
> ownership or by the power to direct their activities (such as contracting with an independent
> consultant).

> "Use" – As a verb, means doing any act that is restricted by copyright or Database Rights whether
> in the original medium or any other; and includes without limitation distributing, copying,
> publicly performing, publicly displaying, and preparing derivative works of the Database, as well
> as modifying the Database as may be technically necessary to use it in a different mode or
> format.

> "Extraction" – Means the permanent or temporary transfer of all or a Substantial part of the
> Contents to another medium by any means or in any form.

> "Re-utilisation" – means any form of making available to the public all or a Substantial part of
> the Contents by the distribution of copies, by renting, by online or other forms of transmission.

> "Substantial" – Means substantial in terms of quantity or quality or a combination of both. The
> repeated and systematic Extraction or Re-utilisation of insubstantial parts of the Contents may
> amount to the Extraction or Re-utilisation of a Substantial part of the Contents.

> "Convey" – As a verb, means Using the Database, a Derivative Database, or the Database as part of
> a Collective Database in any way that enables a Person to make or receive copies of the Database
> or a Derivative Database. Conveying does not include interaction with a user through a computer
> network, or creating and Using a Produced Work, where no transfer of a copy of the Database or a
> Derivative Database occurs.

Other clauses relied on below (4.2, 4.3, 4.4, 4.6 and 4.7(a) are quoted under "Conditions" above):

> 2.3 Rights not covered.
> a. This License does not apply to computer programs used in the making or operation of the
> Database;

> 4.5 Limits of Share Alike. The requirements of Section 4.4 do not apply in the following:
> a. For the avoidance of doubt, You are not required to license Collective Databases under this
> License if You incorporate this Database or a Derivative Database in the collection, but this
> License still applies to this Database or a Derivative Database as a part of the Collective
> Database;
> b. Using this Database, a Derivative Database, or this Database as part of a Collective Database
> to create a Produced Work does not create a Derivative Database for purposes of Section 4.4; and
> c. Use of a Derivative Database internally within an organisation is not to the public and
> therefore does not fall under the requirements of Section 4.4.

> 4.7 [...] b. Parallel distribution. You may impose terms or technological measures on the
> Database, a Derivative Database, or the whole or a Substantial part of the Contents (a
> "Restricted Database") in contravention of Section 4.7 a. only if You also make a copy of the
> Database or a Derivative Database available to the recipient of the Restricted Database:
> i. That is available without additional fee;
> ii. That is available in a medium that does not alter or restrict the terms of this License, or
> any rights granted under it, or have the effect or intent of restricting the ability of any
> person to exercise those rights (an "Unrestricted Database"); and
> iii. The Unrestricted Database is at least as accessible to the recipient as a practical matter
> as the Restricted Database.

https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15)

### The OSMF guidelines

**Substantial** (endorsed 2014-06-06). It defines what is *not* substantial:

> The OpenStreetMap community regards the following as being not Substantial within the meaning of
> our license provided that the extraction is one-off and not repeated over time for the same or a
> similar project.
>
> * Less than 100 Features.
> * More that 100 Features only if the extraction is non-systematic and clearly based on your own
>   qualitative criteria [...] The systematic extraction of all eating places within an area or at
>   all castles within an area would be considered to be systematic.
> * The features relating to an area of up to 1,000 inhabitants [...]
>
> Note also that we regard repeated small extractions as one big extraction!

Every placewise use of OSM (a country's whole admin level) is far above this line, so a pack is
always a Substantial extract.

**Produced Work** (endorsed 2014-06-06):

> The published result of your project is either a Produced Worked or a Derivative Database within
> the meaning of the ODbL. If the published result of your project is intended for the extraction
> of the original data, then it is a database and not a Produced Work. Otherwise it is a Produced
> Work. However, if you publish a produced work, the underlying database has to be published as
> well (or alternations to the original database as is the case of derived databases), according
> to section 4.6 of ODbL.
>
> We can clearly define things that are USUALLY Produced Works: .PNG, JPG, .PDF, SVG images and any
> raster image; a map in a physically printed work.
>
> Database dumps are usually not Produced Works, e.g a Planet dump.

**Collective Database** (endorsed 2016-06-17):

> An OSM dataset and a non-OSM dataset combined in a single database will be considered
> independent (and thus form a Collective Database rather than a Derivative Database) so long as
> the data used for a particular data type is either all OSM or all non-OSM within the same
> regional cut.
>
> Thus, an OSM dataset used in combination with a non-OSM dataset will be considered a Collective
> Database, and will not trigger share-alike when:
>
> * the non-OSM and OSM datasets do not reference each other; or
> * non-OSM data completely replaces a particular type of geometry or data for a primary feature
>   within a regional cut [...]; or
> * the non-OSM data adds a particular type of geometry or data for a primary feature that was not
>   already present within a regional cut, and the added feature data includes no OSM data; or
> * [...]
>
> * Technically a reference between non-OSM and OSM data can be by a database key or any other
>   method of identifying a specific OSM or non-OSM element that may be used with a database join.
> [...]
> * Two data sets need not be physically separated to qualify as "independent" for purposes of the
>   definition of a Collective Database.

Its counter-example: "You have a proprietary list of restaurants for a country. You would like to
complement your list with the corresponding data from OpenStreetMap removing any duplicate objects
in the process. The resulting, combined database would not be covered by this guideline and you
would, if the dataset is publicly used, have to consider that your proprietary data may be subject
to the ODbL share-alike terms."

**Regional Cuts** (endorsed 2014-06-06). Share-alike applies "solely to and within the horizontal
boundaries of the Regional Cut" if: "There is a clear boundary around the Regional Cut"; "There are
no holes, (unless the hole is another country! [...]) OpenStreetMap data should be used completely
through out the Regional Cut. No cuts from other data within the Regional Cut."; and "The Regional
Cut is at least a country. [Allowing smaller areas is an ongoing matter of discussion.] We would
like you to avoid cherry-picking, i.e only picking small areas where OpenStreetMap is particularly
good."

**Horizontal Map Layers** (endorsed 2014-06-06). It is written for maps (Produced Works):

> For all features of a given type ("Feature Types") (e.g. streets, restaurants, parks,
> cemeteries), if all data for that Feature Type is from non-OpenStreetMap sources, then the ODbl
> share-alike conditions do not apply to that Feature Type, even if OpenStreetMap data is used for
> other Feature Types. This applies to Feature Types within a single layer or split between
> multiple layers.
>
> If you use OpenStreetMap data along with non-OpenStreetMap data for a given Feature Type, then
> the share-alike condition would apply regardless of whether some data for that Feature Type is
> in a different layer than the other data for that Feature Type.
>
> For example, if there are restaurants in the OpenStreetMap layer and you add additional
> restaurants in another layer, but you include only those restaurants not present in the
> OpenStreetMap layer so that the restaurant layers will complement each other, then the layers for
> this feature are interacting and the restaurants added in your non-OpenStreetMap layer must be
> shared.

**Trivial Transformations** (status uncertain, see Sources):

> Purely algorithmic augmentation of data and re-casting of data to use, store or transmit it in
> different manners is a "trivial transformation" and not, in OpenStreetMap's view, a useful part
> of the data IP provided that the original data is publicly available in an open readable format
> and change is not done deliberately with the prime motive of preventing access. Loading
> OpenStreetMap data into a database or transforming into other formats does not add any
> information that needs to be shared **provided that no other source of data is involved**.

Its examples include "In a compact or easier to use form for mobile or low capacity devices", "You
took a partial extract from OpenStreetMap data based on a filter, such as latitude/longitude
bounding box", and "Various forms of algorithm-driven generalizations: simplifications of roads and
polygons [...]". The guideline only relieves the 4.6 duty to share *what changed*. It does not take
the result out of the ODbL.

**Geocoding** (endorsed 2017-08-24). This guideline exists and is the one closest to placewise. It
defines Geocoding as "querying a geo-database by entering a latitude/longitude pair to search for a
corresponding place (city, state, etc.) or address; or entering an address, POI, or other place to
search for a corresponding lat/long", and the answer as a "Geocoding Result". placewise's `lookup`
is reverse geocoding and its `search` is forward geocoding.

> If a Geocoder uses the OSM database to produce Geocoding Results and the Geocoder is Publicly
> Used, then the OSM database is being Publicly Used under the ODbL. Individual Geocoding Results
> are insubstantial database extracts [...]
>
> Consequently, if:
>
> 1. no modifications (or only trivial transformations) have been made to the OSM database used by
>    a Geocoder; and
> 2. the Geocoding Results are not used to create a new database that contains the whole or a
>    substantial part of the original OSM database, then
>
> the share-alike obligations of the ODbL are not triggered (per Section 4.4.b of the ODbL). If the
> Geocoder is Publicly Used, then the provider of the Geocoder (or the application incorporating
> the Geocoder, if it is part of a larger application) must provide attribution to OpenStreetMap as
> described in Section 4.3 of the ODbL.
>
> Since individual Geocoding Results are insubstantial extracts, they may be stored and used
> together with other proprietary or third party data without having a share-alike impact on such
> other data, provided the Geocoding Results have not been aggregated to create a new database that
> contains the whole or a substantial part of the OSM database.
>
> If Geocoding Results are used to create a new database that contains the whole or a substantial
> part of the contents of the OSM database, this new database would be considered a Derivative
> Database [...]. For example, systematically reverse engineering the whole or a substantial part
> of the OSM database through Geocoding would result in creation of a Derivative Database [...].
> This limitation applies regardless of whether the systematic reverse engineering uses Direct or
> Indirect hits.
>
> If Geocoding is performed using a Derivative Database (i.e., a modified version of the OSM
> database, rather than the unmodified OSM database), then Publicly Using the Geocoder will trigger
> share-alike obligations on the Derivative Database that was used to obtain the Geocoding Results.
> For the same reasons described above, share-alike obligations would not apply to the individual
> Geocoding Results themselves.
>
> A collection of Geocoding Results is not a substantial extract of the OSM database provided:
>
> 1. only names, addresses, and/or latitude/longitude information are included in the Geocoding
>    Results, and
> 2. the collection is not a systematic attempt to aggregate all or substantially all Primary
>    Features of a given type (as defined in the Collective Database Guideline) within a geographic
>    area city-sized or larger.
>
> Furthermore, if only names are provided in Geocoding Results from OSM -- in particular,
> latitude/longitude information from OSM is not included in the Geocoding Results -- a
> collection of such results is not a substantial extract. A collection of Geocoding Results will
> be considered a systematic attempt to aggregate data if it is used as a general purpose
> geodatabase, regardless of how the original aggregation was accomplished.
>
> "Names" in this context includes alternative names, identifiers, or translations regardless of
> the exact tag used.

Its FAQ explains why it rejected calling geocoding results Produced Works: doing so "sits uneasily
with the text of the ODbL", and it sums up its approach as "Geocoders that use OpenStreetMap data
must credit OpenStreetMap", "Applications that incorporate a geocoder must credit OpenStreetMap",
and "A geocoded database need not maintain attribution attached to the database, provided it is not
a Derivative Database".

**Attribution Guideline** (adopted 2021-06-25; a "safe harbour", not the minimum). The parts that
bear on placewise:

> Note that attribution is only necessary when a Produced Work is used Publicly (as defined by the
> ODbL). This guideline does not concern internal uses.

> Attribution must be to "OpenStreetMap".
>
> Attribution must also make it clear that the data is available under the Open Database License.
> This may be done by making the text "OpenStreetMap" a link to openstreetmap.org/copyright [...]
>
> The historical forms of attribution "© OpenStreetMap contributors" or "© OpenStreetMap" are
> acceptable.

> === Databases ===
> You must include attribution to OpenStreetMap and either the text of the ODbL or a link to it as
> part of the database, derivative database, or database as part of a collective database.
>
> You must include the notices in a location (such as a relevant directory) where users would be
> likely to look for it, such as a readme file, or within the data or metadata.

> === Interactive maps ===
> For a browsable map (e.g., embedded in a web page or application), the credit should typically
> appear in a corner of the map. [...] Alternatively, the attribution may be placed adjacent to the
> map or on a splash screen or pop-up shown when a user starts the app, device, website, etc.
> [...]
> If attribution is presented to the user upon application startup, it does not need to be
> presented to the user every time the user looks at or interacts with the application.

> === Geocoding (search) ===
> * Geocoders that use OpenStreetMap data must credit OpenStreetMap
> * Applications that incorporate such a geocoder must credit OpenStreetMap
> * A group of geocoding results need not maintain attribution attached to the results, as long as
>   it does not form a Derivative Database

> If OpenStreetMap data is being used in some areas or for some features but not others, we prefer
> to only be attributed for those areas or features that actually contain OpenStreetMap data.

### Each placewise situation, step by step

#### 1. placewise-data builds a `-sa` pack from OSM boundaries and publishes it on GitHub releases

1. *Is the pack a Database?* Yes. A `.pw` pack is a systematic, individually accessible
   collection of units (rows, polygons, names).
2. *Is it a Derivative Database of OSM?* Yes. It extracts a country's whole admin level, which is
   Substantial (thousands of features, far beyond the Substantial Guideline's 100 features and
   1,000 inhabitants, and systematic), into a new database. ODbL 4.4(b) says that is "a
   Derivative Database". It also alters the data (level mapping, simplification, placewise ids).
   The Trivial Transformations guideline does not change this. At most it says that format
   conversion and simplification need no published diff, and the build is not purely OSM anyway:
   countries are assigned by placewise's world pack.
3. *Is publishing it "Publicly Conveying"?* Yes. A public download "enables a Person to make or
   receive copies".
4. **Duties that attach to that pack:**
   - 4.4(a): the pack must be under the ODbL 1.0 (or a later or compatible version). 4.4(d): it
     must not contain Contents "incompatible with the rights granted". Placewise's own ids and codes
     are fine; see situation 2 for third-party data.
   - 4.2(b)-(d): the licence (or its URI) goes *in* the pack and in its documentation, and
     "© OpenStreetMap contributors" stays intact. The Attribution Guideline's "Databases" section
     says the same: in a README "or within the data or metadata". In practice that means
     `about.licence: ODbL-1.0`, `LICENSE-ODbL.txt`, the pack's `ATTRIBUTION.md`, the release notes
     and the index entry.
   - 4.6: offer "The entire Derivative Database" **or** the alterations or the method. The `-sa`
     pack is itself the entire Derivative Database, free over the internet, so 4.6(a) is met by
     the download itself. Publishing the recipe (`packbuild/osm`, `sources.lock.json`) is good
     practice, not a further duty. The raw OSM extract need not be re-hosted.
   - 4.7(a): no DRM or extra terms on the pack. Checksums and attestations restrict nothing.
     placewise-data's CC BY 4.0 (curated datasets) must not be stated as the pack's licence.
   - 4.8: no sublicensing. Recipients take the licence from the Licensor, and anyone who
     modifies the pack and publishes the result inherits 4.4 and 4.6.
5. *What it does not reach:* placewise's code (Apache-2.0/MIT), by 2.3(a): "This License does not
   apply to computer programs used in the making or operation of the Database". It also does not
   reach the attribution-only packs, which contain no OSM data (situation 2).

#### 2. One mixed pack versus separate OSM-only packs installed side by side

The question is whether the combination is a **Collective Database** (OSM is ODbL, the rest keeps
its own licence: 4.5(a)) or a **Derivative Database** (everything in it must be ODbL: 4.4(a),
(d)).

- **Mixed in one file, layers independent.** Example: a pack holding a CC BY admin 1 layer and an
  OSM admin 2 layer for one country. Neither layer stores an id, code or geometry of the other.
  Each data type (admin 1, admin 2) is all OSM or all non-OSM within the country (the regional
  cut). Per the Collective Database Guideline this is a Collective Database: "Two data sets need
  not be physically separated". **Only the OSM layer is ODbL**, but the file as conveyed must still
  carry the 4.2 notices for it, and every recipient must be able to tell which layer is which.
  *Uncertain:* the ODbL defines a Collective Database as holding "this Database in unmodified
  form", while 4.5(a) speaks of incorporating "this Database or a Derivative Database in the
  collection". The guideline reads the two together generously, but a court might not.
- **Mixed in one file, layers dependent.** This is what placewise's builds naturally do: OSM
  admin 2 rows carrying a parent id from a non-OSM admin 1 layer, OSM units filling gaps in a
  non-OSM level of the same country, OSM names joined onto non-OSM units, or borders snapped to
  each other. Here the data reference each other, or one data type mixes OSM and non-OSM within a
  country. The guideline's restaurant counter-example applies. **The whole file is a Derivative
  Database and must be ODbL, including the CC BY and public-domain data in it.** Public-domain data
  can be relicensed this way. CC BY 4.0 data probably can too, provided its attribution is kept
  (the ODbL forbids only "incompatible" Contents; *uncertain*: neither Creative Commons nor the
  OSMF has declared the two compatible). CC BY-SA data cannot be included. Downstream, anyone
  using that file has to treat its attribution-only parts as ODbL, which is the harm.
- **Separate packs (`ind` and `ind-sa`).** Each pack is its own database. The attribution-only
  pack is not "based upon" OSM, so it is not a Derivative Database, whatever is installed next to
  it. Publishing both in one release, or installing both on one disk, is at most a Collective
  Database: only the `-sa` pack is ODbL. The engine joins them only at query time. The answer is
  then a geocoding result (situation 3), and for a map a Produced Work under 4.5(b), which "does
  not create a Derivative Database".
  - One caution: the guideline makes independence depend on there being no references "by a
    database key or any other method [...] that may be used with a database join". A `-sa` pack
    that stores the world pack's admin 1 ids is a reference *from* the OSM database. Most likely
    that makes only the `-sa` pack (already ODbL) hold some non-OSM ids. The world pack does not
    refer to OSM and is not based on it. This is *uncertain*: the cleanest design takes each
    `-sa` unit's parents from OSM itself, or computes them at query time.
  - A second caution: a `-sa` layer that carries **only the units an attribution-only layer
    lacks** (gap-filling, e.g. only India's 56 newer districts) is the Horizontal Layers
    guideline's "complement" case, in reverse. The two layers of one feature type (districts) in
    one regional cut (India) would be "interacting", and share-alike would arguably reach the
    attribution-only districts. Keep to whole levels per country.

| Case | What is ODbL |
|---|---|
| Separate `-sa` pack, whole level per country, no references into it | the `-sa` pack only |
| One file, independent layers (no references, one source per data type per country) | the OSM layers only (*uncertain*: relies on the Collective Database Guideline) |
| One file, layers referencing each other or one data type mixing OSM and non-OSM in a country | the whole file |
| A `-sa` layer filling only the gaps of an attribution-only layer of the same type and country | the `-sa` layer, and arguably the attribution-only layer it complements: avoid |

#### 3. A user calls `lookup` or `search`; bulk geocoding a CSV (UC1)

1. *What is an answer?* Under the Geocoding Guideline, `lookup` (point to country, admin 2 name)
   is reverse geocoding and `search` is forward geocoding. Each `Result` is a Geocoding Result:
   an insubstantial extract, not (per the OSMF) a Produced Work. A `Result` that is shown or
   printed as text could also be called a Produced Work under the licence's own wording. The duty
   is the same either way: 4.3-style attribution when *publicly* used, and no share-alike.
2. *Private use.* A person or company running placewise for themselves is not using anything
   "Publicly" (the definition covers persons "under Your control"), and 4.5(c) exempts internal
   use from 4.4. **No notice, no share-alike, no offer.** The Attribution Guideline: "This
   guideline does not concern internal uses."
3. *Public use* (a public `placewise serve` (UC3), an app, a website). The OSM database (here a
   Derivative Database, the `-sa` pack) "is being Publicly Used". The provider must credit
   OpenStreetMap. Because the geocoder runs on a Derivative Database, "Publicly Using the Geocoder
   will trigger share-alike obligations on the Derivative Database". That pack must be ODbL and
   offered (4.6). For an unmodified placewise pack this is already true, and pointing to its
   release URL is the offer (*uncertain* whether a link suffices; the Trivial Transformations
   guideline accepts pointing users to where the data can be obtained). A provider who modified
   the pack must offer the modified pack.
4. *Bulk geocoding a CSV (UC1).* The output, the user's own points with country, admin 2 names
   and ids added, is a collection of Geocoding Results. It **is not a Derivative Database**
   provided it holds "only names, addresses, and/or latitude/longitude information" and is not "a
   systematic attempt to aggregate all or substantially all Primary Features of a given type
   [...] within a geographic area city-sized or larger". Names-only results are explicitly safe
   ("names" includes identifiers). The user's own columns are never affected. Two caveats:
   - A `Result`'s `Place` can carry a `point` and a `bbox`. For an OSM unit those are derived from
     OSM geometry, so the stricter names-only safe harbour no longer applies. The general test
     (not systematic, not a general-purpose geodatabase) still does. Bulk outputs that keep only
     names and ids for `-sa` fields stay in the clearest safe harbour.
   - Sweeping a grid, or every district's name, to tabulate the units with their points or
     bboxes is "systematically reverse engineering" the pack. The result would be a Derivative
     Database and ODbL. That is the user's act, but placewise's docs should say so.
   - Attribution on the output dataset is not required ("A geocoded database need not maintain
     attribution attached to the database, provided it is not a Derivative Database"). Whoever
     *publishes* something made from it (a map, a chart) owes the usual Produced Work notice (4.3).

#### 4. A mobile app bundles a `-sa` pack (UC2); the Sandbox shows it (UC4)

- **App bundling.** Shipping the pack inside an app lets users "receive copies" of it. That is
  Publicly Conveying a Derivative Database, a step beyond running a geocoder:
  - 4.2/4.4: the pack stays ODbL. The app's licences screen (its "relevant documentation") names
    the ODbL with its URI and keeps "© OpenStreetMap contributors". The app's own code and data
    are not affected unless merged into the pack.
  - 4.6: offer the pack, which is a link to the free release asset if unmodified (*uncertain*, as
    above). If the developer altered or merged it, the altered pack or its diff must be offered.
  - 4.7: app stores may wrap the bundle in DRM (e.g. app encryption). 4.7(b) allows this "only if
    You also make a copy [...] available" without fee, unrestricted and "at least as accessible".
    A public download of the same pack, linked from the app, is the usual answer. *Uncertain*:
    there is no OSMF guideline or case law on app stores.
  - Answers shown in the app: "Applications that incorporate such a geocoder must credit
    OpenStreetMap". Where is not prescribed for geocoders. By analogy with interactive maps, a
    credit next to the answer, or on a splash or about screen with the link to
    openstreetmap.org/copyright, is within the safe harbour.
  - Downloading a `-sa` pack at runtime instead of bundling it (UC2's fetcher) is not conveying by
    the app developer (placewise-data conveys it). The developer still owes the geocoder credit.
- **The Sandbox (UC4).** A web page that range-reads a `-sa` pack transfers copies of it into the
  browser. placewise is conveying it, so 4.2 notices apply on the page (licence link, "©
  OpenStreetMap contributors"). Drawing its boundaries on a map is a Produced Work (4.3): credit
  "OpenStreetMap" in a corner of the map, linked to the copyright page. A non-OSM base map under
  OSM boundaries is fine (Horizontal Layers), as long as no feature type mixes OSM and non-OSM
  units in one country.

#### 5. Where the attribution text goes

| Place | Legally needed? | What |
|---|---|---|
| Inside each `-sa` pack and its release (`about.licence`, `LICENSE-ODbL.txt`, `ATTRIBUTION.md`, release notes, index) | yes (4.2) | the ODbL name and URI; "© OpenStreetMap contributors, https://www.openstreetmap.org/copyright"; the 4.3 example notice; where the pack and recipe are offered (4.6) |
| `placewise attribution` and the generated `ATTRIBUTION.md` | yes, as the "relevant documentation" (4.2(b)) when a `-sa` pack is installed | the same notice (it already marks share-alike sources) |
| CLI output of `lookup` and `search` | no, for private use | recommended: a one-line notice on stderr or in the table footer, once per run, when an answer came from a `-sa` layer; never inside JSON or CSV rows |
| `Result.sources` | no (a geocoded dataset need not carry attribution) | already names the source id (`openstreetmap`) per field; recommended: a helper that maps a `Result`'s sources to the credit lines and licences, so apps can show the right notice ("we prefer to only be attributed for those areas or features that actually contain OpenStreetMap data") |
| `placewise serve` when exposed publicly (UC3) | yes, for its operator | an `attribution` field in responses that used a `-sa` layer, and the notice on the server's index page |
| An app embedding placewise with `-sa` data (UC2) | yes, for the app's publisher | "OpenStreetMap" (or "© OpenStreetMap contributors") linked to https://www.openstreetmap.org/copyright, next to answers or on start-up or about, plus the ODbL in the licences screen if bundled |
| The Sandbox (UC4) | yes, for placewise | map-corner credit linked to the copyright page whenever a `-sa` layer is drawn or answered from |

### Is opt-in legally required?

**No.** Nothing in the ODbL turns on consent or installation. Duties arise only from acts:
Publicly Using (4.3, 4.4, 4.6) or Publicly Conveying (4.2). A user who installs a `-sa` pack by
default and uses it privately owes nothing. So making `-sa` packs opt-in is a **policy choice**.

What a user incurs if `-sa` packs were installed by default (for example in `auto` mode), and when:

| User | Incurs | When |
|---|---|---|
| Private or internal use (scripts, research, internal services) | nothing | never (definition of "Publicly"; 4.5(c)) |
| Publishes a dataset geocoded with placewise | nothing, if names and ids only and not systematic. A Derivative Database (ODbL, 4.6 offer) if it amounts to a systematic extraction | on publication |
| Publishes maps or charts made from answers | 4.3 credit (Produced Work) | on publication |
| Runs a public server or app that answers from a `-sa` pack | credit OpenStreetMap (Geocoding Guideline); the pack used must be ODbL and offered | while it is public |
| Bundles a `-sa` pack in an app or redistributes it | 4.2 notices, ODbL for the pack, 4.6 offer, 4.7 no DRM without a parallel unrestricted copy | on distribution |
| Modifies a `-sa` pack or merges data into it, then uses it publicly | share-alike on the result, including merged data; 4.6 offer of the modified pack | on public use |

Trade-offs of default-on:

- *For:* the countries with no attribution-only admin 2 (Russia, Iran, Algeria and others, and
  China's county level) would answer by default (`../osm-sa-study.md`). Most users' duties are
  nil (private use) or a credit line (public geocoders), which placewise can supply.
- *Against:* a developer who ships an app or a public service built on placewise's defaults would
  take on duties they did not choose: the credit, plus the 4.2, 4.6 and 4.7 duties if they bundle
  packs. The 4.7 app-store question is unsettled. placewise also promises today that its packs are
  attribution-only, and downstream reviews (legal, procurement) rely on that. Default-on would
  also change answers across releases depending on whether a `-sa` pack happened to be installed,
  which conflicts with "data never changes answers behind the user's back".
- *Middle ground:* keep `-sa` packs out of the defaults, but make opting in one explicit setting
  (`data.share_alike = true`, or `--kinds ... --share-alike`), offered with a one-line explanation
  in `placewise data` (it already lists opt-in packs). Opting in then records that the user knows.

### Recommendation

1. **Pack model.** Keep OSM in separate `-sa` packs, one whole level per country (the regional
   cut), with no gap-filling across sources inside a country and no attribution-only pack storing
   anything derived from a `-sa` pack. This is the cleanest use of the Collective Database and
   Regional Cuts guidelines and keeps every attribution-only pack's licence intact. Do not ship a
   `-sa` layer holding only the units an attribution-only layer lacks.
2. **Keep them opt-in**, as a policy and not a legal requirement: one explicit setting, never pulled
   in as a fallback of a core pack, never in the bundled `world-admin`. Revisit default-on only if
   app developers (UC2) are given an attribution-free default build.
3. **Notices in the pack** (required): `about.licence: ODbL-1.0`, `LICENSE-ODbL.txt`,
   `ATTRIBUTION.md` with "© OpenStreetMap contributors", the ODbL URI, the 4.3 example notice, and
   the offer (the pack's own download URL and the recipe); the same in the release notes and
   index entry.
4. **Attribution in `Result`** (recommended, not required): keep `sources` naming `openstreetmap`
   per field, and add an API that turns a `Result` (or a batch) into the credit lines it needs,
   so apps attribute only when OSM data was used. `placewise serve` adds an `attribution` field to
   responses that used `-sa` data.
5. **Docs** (recommended): a "Using `-sa` packs" page with the table above. Private use: no duties.
   Public geocoder or app: credit OpenStreetMap, with the exact text and link. Bundling: ODbL for
   the pack, licence in the app's licences screen, link to the free pack (4.6, 4.7(b)). Bulk
   outputs: keep names and ids, and do not sweep grids to rebuild the boundaries. Modifying a pack:
   share-alike and the offer apply to your version.
6. **The Sandbox** (required when it shows `-sa` data): map-corner credit "© OpenStreetMap"
   linked to https://www.openstreetmap.org/copyright, and the ODbL link on the page.

These conclusions follow the licence text and the OSMF's endorsed guidelines. They are not legal
advice, and the points marked *uncertain* are where a lawyer's view, or a question to the OSMF
Licensing Working Group (legal@osmfoundation.org), would settle the matter.
