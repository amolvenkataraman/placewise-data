---
id: LicenseRef-GoI-Website-Copyright-Policy
family: restricted
verdict: refused
---

# LicenseRef-GoI-Website-Copyright-Policy: Government of India website copyright policy (GIGW "liberal" statement)

The copyright statement that most Government of India websites carry, taken from the sample text
in the Guidelines for Indian Government Websites (GIGW). It is a website permission notice, not a
data licence: it has no version, no definitions, no grant of adaptation, no sublicensing and no
termination clause. This analysis covers the wording as lgdirectory.gov.in (Local Government
Directory, Ministry of Panchayati Raj, run by NIC) publishes it. Other sites with the same words
are covered too; sites with GIGW's "moderate" or "conservative" statements are not (those need
permission by mail, or forbid reproduction).

It is recorded as a refused licence. The data.gov.in copies of the same data are under
`LicenseRef-GODL-India`, which is accepted; see "Verdict and reasoning".

## Text

- **lgdirectory.gov.in:** https://lgdirectory.gov.in/copyRightPolicy.do (retrieved 2026-12-15,
  live, HTTP 200, with curl and WebFetch; the two copies agree). The site has no separate licence,
  data-reuse, API-terms, hyperlinking-policy or disclaimer page. Its footer and site map
  (https://lgdirectory.gov.in/siteMap.do) link only "Contact Us", "Site Map", "Privacy Policy",
  "Copyright Policy" and "Terms And Conditions". Guessed URLs `hyperlinkingPolicy.do`,
  `disclaimer.do`, `help.do`, `helpDesk.do` and `accessibility.do` return the site's 404 page.
  The terms and conditions (https://lgdirectory.gov.in/termsconditions.do) contain the disclaimer
  and the paragraph on outside links.
- **Origin:** GIGW 2.0 (February 2019), guideline 3.1.2, "Sample: Copyright Statement"
  (https://cdnbbsr.s3waas.gov.in/s3c92a10324374fac681719d63979d00fe/uploads/2023/12/2023122162.pdf,
  linked from https://guidelines.india.gov.in/, retrieved 2026-12-15). LGD's text matches it word
  for word, except "doesn't" for "does not". GIGW 3.0
  (https://cdnbbsr.s3waas.gov.in/s3c92a10324374fac681719d63979d00fe/uploads/2026/07/2026072438.pdf,
  retrieved 2026-12-15) only requires a copyright policy (guideline 5.4.3(a)) and gives no sample.
  Its GIGW Compliance & Certification Handbook
  (https://cdnbbsr.s3waas.gov.in/s3c92a10324374fac681719d63979d00fe/uploads/2023/12/2023122166.pdf,
  retrieved 2026-12-15) has three templates, "Liberal", "Moderate" and "Conservative". LGD's is
  the 2.0 sample, which is the same in substance as the 3.0 "Liberal" template.
- No SPDX identifier. Not a standard licence.

## Conditions

lgdirectory.gov.in, the whole policy:

> Material featured on this site may be reproduced free of charge in any format or media without requiring specific permission.
> This is subject to the material being reproduced accurately and not being used in a derogatory manner or in a misleading context.
> Where the material is being published or issued to others, the source must be prominently acknowledged. However, the permission to
> reproduce this material doesn't extend to any material on this site, which is explicitly identified as being the copyright of a
> third party. Authorisation to reproduce such material must be obtained from the copyright holders concerned.

https://lgdirectory.gov.in/copyRightPolicy.do (retrieved 2026-12-15)

The terms and conditions it sits beside:

> Though all efforts have been made to ensure the accuracy and currency of the content on this website, the same should not be
> constructed as a statement of law or used for any legal purposes. In case of any ambiguity or doubts, users are advised to
> verify/check with the State Departments and/or other source(s), and to obtain appropriate professional advice.
> Under no circumstances will this Department/Ministry be liable for any expense, loss or damage including, without limitation,
> indirect or consequential loss or damage, or any expense, loss or damage whatsoever arising from use, or loss of use, of data,
> arising out of or in connection with the use of this website.
> These terms and conditions shall be governed by and constructed in accordance with the Indian Laws. Any dispute arising under
> the terms and conditions shall be subject to the jurisdiction of the courts of India.

https://lgdirectory.gov.in/termsconditions.do (retrieved 2026-12-15)

The footer of every page names the owners:

> Site is designed, hosted and maintained by National Informatics Centre. Contents on this website is owned, updated and managed by the Panchayats and State Panchayati Raj Department as a part of e-Panchayat MMP of Ministry of Panchayati Raj.

(same pages, retrieved 2026-12-15)

How GIGW frames the clause. GIGW 2.0, guideline 3.1:

> It is implied that the original information put up on the website by a Government Department is by default a copyright of the owner Department and may be copied, reproduced, republished, uploaded, posted, transmitted, or distributed only if the copyright policy of the concerned Department allows so.

> 3.1.2 In cases where the document is in public domain and there is no restriction on its reproduction, the copyright statement may be worded as follows:

and the restrictive alternative, 3.1.3:

> Material on this site is subject to copyright protection unless otherwise indicated. The material may be downloaded without requiring specific prior permission. Any other proposed use of the material is subject to the approval of (name of Department).

GIGW 2.0, guideline 3.1.5:

> If any published Government Document/Report is being reproduced on any website, whether as excerpts or in full, the source of the same i.e. Full Title of the Report/Document along with the name of the concerned Department and year of publication MUST be provided.

(https://cdnbbsr.s3waas.gov.in/s3c92a10324374fac681719d63979d00fe/uploads/2023/12/2023122162.pdf,
retrieved 2026-12-15)

The Handbook's "Liberal" template has the same conditions: "the material has to be reproduced
accurately and not to be used in a derogatory manner or in a misleading context. Wherever the
material is being published or issued to others, the source must be prominently acknowledged."
(https://cdnbbsr.s3waas.gov.in/s3c92a10324374fac681719d63979d00fe/uploads/2023/12/2023122166.pdf,
retrieved 2026-12-15)

## Attribution-only?

No. The permission has one grant and three conditions. They are taken in turn below.

1. **The grant is reproduction only.** "may be reproduced free of charge in any format or media".
   "In any format or media" covers format shifts such as CSV to GeoPackage. "Published or issued
   to others" implies that redistribution of a reproduction is allowed. Nothing grants a right to
   adapt, translate, modify, combine or make derivative works. Compare GODL ("use, adapt, publish
   (either in original, or in adapted and/or derivative forms) ... create derivative works") and
   the Statistics Canada licence ("Value-added Products" means "products you have produced by
   adapting or incorporating the Information"). The `refused` HKSAR analysis gave "No adaptation
   right" as one of its two reasons (`LicenseRef-HKSAR-Open-Data-Terms.md`).

2. **"reproduced accurately".** Here this is not an integrity rule laid over a wider grant, as it
   is in the StatCan licence. It defines the only grant: what is permitted is an accurate
   reproduction. The StatCan analysis accepted "reproduce the Information accurately" and "not
   misrepresent the Information or its source" because that licence also grants adaptation
   explicitly, so the two conditions can only mean "don't pass off altered data as StatCan's", and
   the "Adapted from" notice meets that. Here there is no adaptation grant to read the condition
   against. The plain reading is that the copy must be faithful. What placewise ships is not a
   faithful copy of any LGD report:
   - LGD's district and state codes are attached to polygons that LGD never published: unions of
     India Post PIN areas, a postal approximation the crosswalk draws;
   - cities are ULB codes with names stripped of type words ("Srinagar Municipal Corporation" ->
     "Srinagar");
   - curated names and aliases are put in place of LGD's names;
   - several ULBs are merged into one city (Delhi);
   - only selected columns are kept.

   Being consistent with StatCan means treating the condition as attribution-like only where
   adaptation is expressly granted. It is not granted here.

3. **"not being used in a derogatory manner or in a misleading context".** This goes beyond
   "don't misrepresent the source". "Derogatory manner" limits the purpose or tone of use, and it
   is subjective: who decides that a use is derogatory to administrative-unit data, or to the
   Ministry? "Misleading context" is close to StatCan's non-misrepresentation. A postal
   approximation of a district presented under the district's official name and code is the kind
   of thing an owner could call misleading, unless every answer is labelled as approximate. On
   their own these might be read as non-misrepresentation conditions. Together with (1) and (2)
   they are conditions on use that the `attribution` family does not include.

4. **"the source must be prominently acknowledged"** applies when publishing or issuing to
   others. This is attribution, and would be acceptable on its own.

The third-party exclusion limits scope. Nothing on LGD's report pages is marked as third-party
copyright.

## Share-alike?

No.

## Other conditions

- **No version and no notice of change.** The policy is a web page that can change at any time.
  A pack built today relies on whatever text is live at the time. Every retrieval date matters.
- **Governing law and courts of India** (terms and conditions). Not a condition of use in itself.
- **No sublicensing, no downstream grant.** An app that redistributes a pack gets nothing from
  placewise. It would have to rely on the website policy directly, and that policy covers only
  accurate reproduction.
- **NDSAP.** The National Data Sharing and Accessibility Policy (2012), under which the Ministry
  also releases LGD on data.gov.in, names no licence. It says: "Data will remain the property of
  the agency/department/ ministry/ entity which collected them [...] Access to data under this
  policy will not be in violation of any Acts and rules of the Government of India in force"
  (para. 10, Legal framework) and "All sharable data will be made available on 'as-is where-is'
  basis" (para. 12(b)). Annexure I of the Implementation Guidelines for NDSAP, ver. 2.1, April
  2013, https://data.gov.in/sites/default/files/NDSAP_Implementation_Guidelines-2.1.pdf, read
  from
  http://web.archive.org/web/20240912174520/https://data.gov.in/sites/default/files/NDSAP_Implementation_Guidelines-2.1.pdf
  (retrieved 2026-12-15). The same guidelines urge openness ("The imposition of 'Terms of
  Service,' attribution requirements, restrictions on dissemination and so on acts as barriers to
  public use of data. Maximal openness includes clearly labeling public information as a work of
  the government and available without restrictions on use as part of the public domain.",
  Annexure III, "Ten Principles for Opening Up Government Information", 8. Licensing). This is advice to departments, not a grant to users. The
  licence that gives NDSAP data a grant is GODL (2017), and it applies to what is published on
  data.gov.in. The policy PDF at https://www.data.gov.in/sites/default/files/NDSAP.pdf answered
  HTTP 503. Its Wayback copy (2026-09-14) is a scan with no text layer, so the Annexure I text was
  used instead.

### Is the data protected at all?

Whether this permission is needed depends on whether LGD's reports are protected. Under the
Copyright Act, 1957:

- "literary work" includes "tables and compilations including computer databases" (s. 2(o));
- copyright subsists in "original literary [...] works" (s. 13(1)(a));
- a "Government work" is one "made or published by or under the direction or control of [...] the
  Government or any department of the Government" (s. 2(k)). The Government is its first owner
  (s. 17(d)), for sixty years from first publication (s. 28);
- s. 52(1)(q)(i) allows "the reproduction or publication of [...] any matter which has been
  published in any Official Gazette except an Act of a Legislature".

(https://copyright.gov.in/Documents/Copyright_Act_1957.pdf, as amended to 2012; read from
http://web.archive.org/web/20261123170257/https://copyright.gov.in/Documents/Copyright_Act_1957.pdf,
retrieved 2026-12-15, because the live site failed TLS verification.)

India has no sui generis database right. Since *Eastern Book Company v. D.B. Modak* (Supreme
Court, 2008), originality needs a "modicum of creativity", not just labour ("sweat of the brow").
The names of states, districts, sub-districts and ULBs are facts. The codes are identifiers
assigned by a rule. The village-to-PIN and ULB-to-PIN tables are exhaustive factual mappings in
a routine arrangement (by state and code). The units themselves are created and renamed by
government orders, many of them gazetted, and s. 52(1)(q)(i) frees reproduction of those orders.
LGD's "About" page says it records them: "Mandatory upload of Govt. order for each modification
in the directory" (https://lgdirectory.gov.in/aboutLGD.do, retrieved 2026-12-15). The LGD codes
and PIN mappings themselves are not gazetted.

So there is a good argument that placewise's use takes only unprotected facts, and that no licence
is needed. This analysis does not rely on it, for three reasons:

- *Modak* leaves compilation cases open on their facts. Earlier Delhi High Court decisions
  protected directories on a labour basis.
- The Government's position (GIGW 3.1, NDSAP para. 10) is that its website content is its
  copyright and its property.
- placewise's gate classifies licences. It has no category for "facts, probably". Treating LGD as
  `LicenseRef-public-domain` would need a statement from the owner, as Natural Earth's dedication
  is.

### The captcha and the mirror

LGD's Download Directory (https://lgdirectory.gov.in/downloadDirectory.do, retrieved 2026-12-15)
serves every report behind an image or audio captcha ("Enter text as shown in this image") and
states no terms of its own. The mirror placewise downloads from says of its scraper: "Uses google
tesseract to break the captchas"
(https://github.com/ramSeraph/opendata/blob/master/lgd/README.md, retrieved 2026-12-15).

- **The licence.** The copyright policy permits reproduction of "material featured on this site".
  It does not depend on how a copy was obtained, so the captcha does not change the licence
  analysis above.
- **Lawful access.** The captcha is an access control. LGD's privacy policy prohibits only
  "Unauthorised attempts to upload information or change information on this service"
  (https://lgdirectory.gov.in/privacyPolicy.do, retrieved 2026-12-15), not automated reading. A
  captcha does not protect a copyright, so it is an unlikely "effective technological measure"
  under s. 65A. Whether defeating it is access "without permission" under the Information
  Technology Act is a question about the mirror's conduct, not placewise's.
- **Supply.** placewise does not circumvent anything. But the build depends on bytes obtained that
  way, from a mirror whose operator can stop at any time, under terms that do not cover the use.
  That is a provenance and supply risk worth recording even if it is not a licence condition.

LGD's other channel is NIC's API gateway. The home page links "NAPIX API Provider"
(https://dev.napix.gov.in/nic/lgd/), under "To Consume Web Services, Report LGD Issues and get
LGD Notifications". Its consumers listed at https://lgdirectory.gov.in/napixWebservicesConsume.do
are government applications (NREGASoft, National Portal of India, Online Recruitment Portal, SQG
Portal, Chennai Metropolitan Development Authority Portal; retrieved 2026-12-15).
dev.napix.gov.in did not answer on 2026-12-15 (curl timed out after 40 s; WebFetch: "No data for
30s"), so its terms are unknown.

## Required notice

If the terms were accepted, a pack would carry the acknowledgement GIGW 3.1.5 asks for (full
title, department, year):

```
Source: Local Government Directory (LGD), <report names>, <report date>, Ministry of Panchayati Raj, Government of India, https://lgdirectory.gov.in/. Reproduced under the site's copyright policy, https://lgdirectory.gov.in/copyRightPolicy.do.
```

It cannot honestly say "reproduced accurately" of the derived layers, which is the problem.

## Compatibility

- **Attribution-only packs:** no. There is no adaptation grant, the accuracy condition rules out
  derived layers, and the "derogatory" condition limits use.
- **`-sa` packs:** no. Share-alike licences require downstream freedom to adapt, which these terms
  do not give.

## Verdict and reasoning

Family `restricted`, verdict **refused**. placewise#28 admits a licence whose only conditions
are attribution, notices or non-endorsement. This permission:

- grants reproduction only, with no adaptation;
- makes accuracy of reproduction the condition of that grant;
- adds a subjective "not derogatory / not misleading" limit on use.

Read with the StatCan analysis, accuracy and non-misrepresentation conditions are acceptable when
the licence also grants adaptation. Without that grant they confine the user to faithful copies.
placewise publishes derived data (PIN-area unions under LGD codes, renamed units, merged cities),
not copies. This is "any other condition" in the README's sense.

The verdict is about the terms, not the data. Two routes avoid it:

1. **Take the same LGD reports from data.gov.in.** The Ministry of Panchayati Raj publishes them
   there, where GODL (accepted, `LicenseRef-GODL-India.md`) grants adaptation. GODL's "User"
   covers data obtained "directly from the data provider(s) or otherwise". So identical data
   obtained elsewhere is arguably covered too, but only once it is shown to be the data published
   under GODL. See `research/sources/lgd-directory.md`, "What the ind pack takes from LGD, and
   replacements".
2. **Treat names, codes and PIN mappings as unprotected facts.** This is a legal judgement for the
   maintainer, argued above and not adopted here.

## Sources using it

| Source id | Note |
|---|---|
| `lgd-directory` | The terms of the bytes the registry downloads (lgdirectory.gov.in reports via the ramSeraph/opendata mirror). The registry still labels the source `LicenseRef-GODL-India`. That label is right only if the bytes are, or are shown to equal, the data.gov.in resources. |
