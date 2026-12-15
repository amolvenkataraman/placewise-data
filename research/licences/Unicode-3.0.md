---
id: Unicode-3.0
family: attribution
verdict: accepted
---

# Unicode-3.0

Unicode License v3, an MIT-style permissive licence that Unicode, Inc. applies to its data files
and software, including the Unicode Common Locale Data Repository (CLDR).

## Text

- Canonical text: https://www.unicode.org/license.txt (retrieved 2026-12-15). Its copyright line
  reads "Copyright © 1991-2026 Unicode, Inc."
- SPDX entry: https://spdx.org/licenses/Unicode-3.0.html (retrieved 2026-12-15). Full name
  "Unicode License v3", short identifier `Unicode-3.0`. It notes that the URL "has been used for
  prior versions of this license as well". The SPDX text has "Copyright © 1991-2023" and marks the
  year as replaceable.
- The copy placewise's input comes with: the cldr-json package at the pinned release,
  https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/LICENSE (retrieved 2026-12-15).
  It is the same text with the copyright line "Copyright © 2015-2024 Unicode, Inc."
- The main CLDR repository's copy,
  https://raw.githubusercontent.com/unicode-org/cldr/main/LICENSE (retrieved 2026-12-15), has
  "Copyright © 2001–2026 Unicode, Inc.", the same text, `SPDX-License-Identifier: Unicode-3.0`,
  and an "Additional Licenses" section (see Other conditions).
- Unicode Terms of Use, https://www.unicode.org/copyright.html (retrieved 2026-12-15), section
  3.3:

> All Unicode Data Files and Unicode Software are subject to the terms and conditions of the free
> and open-source Unicode License v3, unless otherwise indicated by specific restriction,
> permission, or license identified at the point of release

## Conditions

The grant and its single condition:

> Permission is hereby granted, free of charge, to any person obtaining a copy of data files and
> any associated documentation (the "Data Files") or software and any associated documentation
> (the "Software") to deal in the Data Files or Software without restriction, including without
> limitation the rights to use, copy, modify, merge, publish, distribute, and/or sell copies of
> the Data Files or Software, and to permit persons to whom the Data Files or Software are
> furnished to do so, provided that either (a) this copyright and permission notice appear with
> all copies of the Data Files or Software, or (b) this copyright and permission notice appear in
> associated Documentation.

https://www.unicode.org/license.txt (retrieved 2026-12-15)

## Attribution-only?

Yes. The one condition is to keep "this copyright and permission notice", meaning the whole
notice (title, copyright line, grant, disclaimer and the name clause) and not just a credit line.
It may go with the files or in "associated Documentation". For a pack, the documentation is
ATTRIBUTION.md.

## Share-alike?

No.

## Other conditions

> Except as contained in this notice, the name of a copyright holder shall not be used in
> advertising or otherwise to promote the sale, use or other dealings in these Data Files or
> Software without prior written authorization of the copyright holder.

https://www.unicode.org/license.txt (retrieved 2026-12-15)

This is a non-endorsement clause, which the `attribution` family allows. Naming Unicode CLDR in
the credit is "contained in this notice" and is factual.

The opening "NOTICE TO USER" says that use means accepting the terms. It adds no condition beyond
the notice.

**Not covered by this licence.** CLDR's repository LICENSE has an "Additional Licenses" section
for "Unicode Technical Standard #35, Unicode Common Locale Data & Rules (CLDR)", the
specification document. It allows copies "solely for personal or internal business purposes and
not for public distribution". The Terms of Use (section 2.2) also exclude "materials ... that are
not computer data files, such as PDF code charts and Technical Reports" from the Data Files.
placewise uses cldr-json data files (currency, measurement system, first day of the week and
short date patterns per territory), not the specification text, so this restriction does not reach the packs. It would apply if anyone copied
UTS #35 prose into placewise's documentation.

## Required notice

A pack's ATTRIBUTION.md must carry the registry credit line followed by the full Unicode License
v3 notice. The copyright line must be the one in the LICENSE of the cldr-json release that
packbuild pins (49.0.0 today):

```
Unicode Common Locale Data Repository (CLDR), https://cldr.unicode.org/
Licence: Unicode License v3 (Unicode-3.0), https://www.unicode.org/license.txt

UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 2015-2024 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.
```

(The notice is verbatim from https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/LICENSE,
retrieved 2026-12-15. Apart from the year range, it matches https://www.unicode.org/license.txt.)

**Registry check.** The `cldr` credit reads "Copyright © 2015-2024 Unicode, Inc., Unicode
License v3". The year range is right for cldr-json 49.0.0 and must be updated whenever the pinned
release changes. However, a credit line alone does not meet the licence: the whole "copyright and
permission notice" must appear. `attribution.render_markdown` prints only the credit line and
`Licence: Unicode-3.0`, so ATTRIBUTION.md does not carry the notice today. Fix: have the renderer
append the full notice for `Unicode-3.0` sources, or ship cldr-json's LICENSE file in each pack that
uses CLDR and link it from ATTRIBUTION.md.

## Compatibility

- **Attribution-only packs:** compatible. The notice travels with the pack.
- **`-sa` packs:** compatible. The licence allows sublicensing and imposes no terms of its own on
  derivatives, apart from keeping the notice.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. The only conditions are keeping the copyright and
permission notice and not using Unicode's name for promotion. Both are notice or non-endorsement
conditions. The restrictive terms for UTS #35 apply to the specification text, not the data files
placewise uses.

## Sources using it

| Source id | Note |
|---|---|
| `cldr` | cldr-json 49.0.0 supplemental and locale data; the full notice must be carried |
