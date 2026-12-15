---
id: LicenseRef-CC-BY-2.5-IN
family: attribution
verdict: accepted
---

# LicenseRef-CC-BY-2.5-IN: Creative Commons Attribution 2.5 India

## Text

- Canonical URL: https://creativecommons.org/licenses/by/2.5/in/legalcode (retrieved 2026-12-15).
- Publisher: Creative Commons (India port of CC BY 2.5).
- Identifier: `LicenseRef-CC-BY-2.5-IN`. `CC-BY-2.5-IN` is **not** an SPDX identifier (the SPDX
  license list, checked 2026-12-15, has `CC-BY-2.5` and `CC-BY-2.5-AU` only), so under the rule
  "SPDX, or `LicenseRef-...`" the id is a `LicenseRef-` one. placewise's gate lists it under this
  id (placewise#28).

## Conditions

Grant, section 3:

> Subject to the terms and conditions of this License, Licensor hereby grants You, in
> consideration of You exercising the rights, a worldwide, royalty-free, non-exclusive, perpetual
> (for the duration of the applicable copyright) license to exercise the rights in the Work as
> stated below:
> a. to reproduce the Work, to incorporate the Work into one or more Collective Works, and to
> reproduce the Work as incorporated in the Collective Works;
> b. to create and reproduce Adaptations of the Work;
> c. to distribute copies or, display or perform publicly including by means of a digital audio
> transmission , the Work, including as incorporated in Collective Works;
> d. to distribute copies of, display, communicate to the public or perform publicly, including
> by means of a digital audio transmission the Adaptations of the Work;

https://creativecommons.org/licenses/by/2.5/in/legalcode (retrieved 2026-12-15)

Section 4(a), licence notice and no further restrictions:

> You may reproduce, distribute, publicly display, publicly perform, communicate the Work,
> publicly digitally perform the Work or create an adaptation of the Work only under the terms of
> this License and You must include a copy of this License, or the Uniform Resource Identifier for
> this License with every copy or phonorecord of the Work You distribute, publicly display,
> publicly perform, or publicly digitally perform. You may not offer or impose any terms on the
> Work that alter or restrict the terms of this License or the recipients' exercise of the rights
> granted hereunder. You may not sublicense the Work. You must keep intact all notices that refer
> to this License and to the disclaimer of warranties. You may not distribute, publicly display,
> publicly perform, or publicly digitally perform the Work with any technological measures that
> control access or use of the Work in a manner inconsistent with the terms of this License
> Agreement. The above applies to the Work as incorporated in a Collective Work, but this does not
> require the Collective Work apart from the Work itself to be made subject to the terms of this
> License.

https://creativecommons.org/licenses/by/2.5/in/legalcode (retrieved 2026-12-15)

Section 4(b), attribution:

> If you distribute, publicly display, publicly perform, or publicly digitally perform the Work or
> any Adaptation or Collective Works, You must keep intact all copyright notices for the Work and
> provide, reasonable to the medium or means You are utilizing, the following:
> 1. the name of the Author (or pseudonym, if applicable) if supplied, and/or;
> 2. if the Author and/or Licensor designates another party or parties (e.g. a sponsor institute,
> publishing entity or journal) for attribution in the Licensor's copyright notice, terms of
> service or by other reasonable means, the name of such party or parties;
> 3. the title of the Work if supplied;
> 4. to the extent reasonably practicable, the Uniform Resource Identifier, if any, that Licensor
> specifies to be associated with the Work, unless such Uniform Resource Identifier does not refer
> to the copyright notice or licensing information for the Work;and
> 5. in the case of an Adaptation, a credit identifying the use of the Work in the Adaptation
> (e.g., "Hindi translation of the Work by Author," or "Screenplay based on original Work by
> Author"). Such credit may be implemented in any reasonable manner. [...]

https://creativecommons.org/licenses/by/2.5/in/legalcode (retrieved 2026-12-15)

## Attribution-only?

Yes. The duties are the same as the generic CC BY 2.5 and 3.0 licences: include the licence or its
URI, keep copyright and disclaimer notices, credit the author or designated party, title and URI,
credit the use of the Work in an adaptation, do not add restricting terms or access-control DRM.
The anti-DRM and no-extra-terms rules exist to protect recipients' rights under the licence; they
are in every CC BY licence placewise already accepts (CC BY 4.0 section 2(a)(5)(B)).

## Share-alike?

No.

## Other conditions

Clauses that differ from the generic CC BY 2.5, read on their merits:

- Governing law and forum, 8(h):

  > This agreement shall be deemed to be a contract made in India and shall be construed and
  > applied in all respects in accordance with Indian law and the parties hereto submit and agree
  > to the jurisdiction of the Indian courts.

  This is a choice of law and forum. It sets where disputes are heard; it restricts no use and
  asks the user to do nothing.
- Definitions follow the Indian Copyright Act, 1957 ("Work" means any work as defined under the
  Copyright Act, 1957, 1(g)). India has no sui generis database right, so the licence covers
  copyright only.
- Section 5(b) contains an evident drafting stray:

  > YOU WARRANT THAT YOU ARE THE COPYRIGHT HOLDER OF THE CONTRIBUTIONS WHEN YOU SUBMIT THEM TO
  > CREATIVE COMMONS.

  It concerns submissions to Creative Commons, which placewise does not make. It is not a
  condition on reuse of the licensed Work.
- 8(d) and 8(e) are duplicated (waiver wording); harmless.

None of these is a condition beyond attribution. placewise's earlier refusal (packbuild/README.md:
"geoBoundaries' India ADM1 is CC BY 2.5 India (not an accepted licence)") was a fixed-list refusal,
not a finding about the terms.

## Required notice

```
<author or party the Licensor designates>, "<title of the Work>", <URI the Licensor specifies>.
Licensed under Creative Commons Attribution 2.5 India (CC BY 2.5 IN):
https://creativecommons.org/licenses/by/2.5/in/legalcode
Changes: simplified, reprojected and re-encoded by placewise.
```

For geoBoundaries data the designated attribution is the upstream source named in the
geoBoundaries metadata for that boundary (plus geoBoundaries itself); copy both from the
release's metadata into the source record.

## Compatibility

- Attribution-only packs: yes, with the licence URI and credit kept for the source.
- `-sa` packs: yes; an adaptation can sit in an ODbL or CC BY-SA 4.0 pack provided this source's
  attribution and licence URI remain.

## Verdict and reasoning

Accepted, family `attribution`. On its merits it is a CC BY 2.5 port whose only extra clauses are
Indian governing law and forum and a stray warranty about submissions to Creative Commons; neither
adds a condition on use. placewise lists it as `LicenseRef-CC-BY-2.5-IN` (placewise#28); before
placewise#28 it was refused only because it was not on a fixed list.

## Sources using it

None yet. Candidate: geoBoundaries India ADM1 (state boundaries), whose metadata gives
"Creative Commons Attribution 2.5 India"; geoBoundaries India ADM2 is ODbL and belongs to the `-sa`
pack only.
