# Phosphor Icons (user-plus, bookmark-simple, paper-plane-tilt; fill): licence and origin

Checked 28 December 2026. Not legal advice. "Search extract" means the page itself could not be opened and only a search tool's summary was seen.
Blocked by this session's network, so not opened: phosphoricons.com, opensource.org, choosealicense.com (site), changelog.com, kirupa.com, minoraxis.medium.com, helenazhang.com, news.ycombinator.com. The GitHub API for the Phosphor repositories was also refused (issue search worked; issue comments and discussions were not read). The public repositories were read with git clone and raw.githubusercontent.com.

## What is the exact licence, does it cover the artwork, and has it ever been different?

### Takeaway
MIT, and it covers the artwork: the official package that carries the SVG files is itself MIT. It has not always been so: for about two months in 2020 the project was labelled GPL-3.0. The version we use (2.1.1, 2024) comes long after the return to MIT.

### Cited Findings
- phosphor-icons/core LICENSE: "MIT License / Copyright (c) 2023 Phosphor Icons / Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software ..." — [core LICENSE](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- phosphor-icons/homepage LICENSE is the same text with "Copyright (c) 2020 Phosphor Icons" — [homepage LICENSE](https://raw.githubusercontent.com/phosphor-icons/homepage/master/LICENSE); phosphor-icons/web has "Copyright (c) 2020-2021 Phosphor Icons" — [web LICENSE](https://raw.githubusercontent.com/phosphor-icons/web/master/LICENSE)
- READMEs of core, homepage and web: "MIT © Phosphor Icons" — [core README](https://raw.githubusercontent.com/phosphor-icons/core/main/README.md)
- The website's own source code (footer): "Phosphor is free and open-source, licensed under MIT. If you enjoy these icons, please support us with a donation." Here "Phosphor" is the icon family, not just code — [Footer.tsx](https://raw.githubusercontent.com/phosphor-icons/homepage/master/src/components/Footer/Footer.tsx)
- @phosphor-icons/core contains the SVGs in /assets; its README says "This package exposes all icons as SVG assets ... These files can be used as needed for custom implementations or ports." package.json: "license": "MIT". No separate artwork licence or exception was found in the tarball or repository — [core 2.1.1 tarball](https://registry.npmjs.org/@phosphor-icons/core/-/core-2.1.1.tgz)
- All 19 published versions of @phosphor-icons/core (from 1.4.1, 8 Jan 2023; latest 2.1.1) and all 18 of @phosphor-icons/web (from 13 Feb 2023; latest 2.1.2) are labelled MIT — [registry core](https://registry.npmjs.org/@phosphor-icons/core), [registry web](https://registry.npmjs.org/@phosphor-icons/web)
- History on the homepage repository, all by Tobias Fried: MIT file on 14 Jul 2020 ([d0045c3](https://github.com/phosphor-icons/homepage/commit/d0045c323082f2a82f552d0b18e1431cbff42449)); GPL version 3 on 11 Aug 2020 ([635dd7c](https://github.com/phosphor-icons/homepage/commit/635dd7cc29c30a9a1359746d5eb822fd12a98581)); back to MIT on 4 Oct 2020 ([0c415aa](https://github.com/phosphor-icons/homepage/commit/0c415aafd88c4255a5586dd9afc3b268a28fee3c)), just before the public launch
- Same pattern in npm: phosphor-react 0.1.0 MIT (18 Jul 2020), 0.1.4 to the last 0.x GPL-3.0 (from 23 Jul 2020), 1.0.0 onwards MIT (13 Oct 2020). phosphor-icons 0.2.8 GPL-3.0 (17 Sep 2020), MIT from 0.6.1 (10 Oct 2020) — [phosphor-react](https://registry.npmjs.org/phosphor-react), [phosphor-icons](https://registry.npmjs.org/phosphor-icons)
- @iconify-json/ph 1.2.2 states MIT, author "Phosphor Icons", source version 2.1.1, and links to the core LICENSE — [Iconify package](https://registry.npmjs.org/@iconify-json/ph/-/ph-1.2.2.tgz)

### Inferences
- The GPL period does not affect us. It was the owners' own earlier choice, and the same owners released the later drawings under MIT.
- The MIT text has no end date or revocation clause. A future licence change would not normally affect a copy already received under MIT (common reading, not a court-tested certainty).

### Gaps
- phosphoricons.com could not be opened; the footer is quoted from its source code, not the live page.
- The makers' reason for GPL and back was not found.

## Do our three shapes match the official files?

### Takeaway
Yes. They are the official drawings, not byte for byte (Iconify rewrites the path text) but the same outline to within rounding.

### Cited Findings
- used_icons.json p_f, p_s and p_h contain exactly the Iconify entries user-plus-fill, bookmark-simple-fill and paper-plane-tilt-fill; our local icons.json is byte-identical to a fresh npm download — [Iconify package](https://registry.npmjs.org/@iconify-json/ph/-/ph-1.2.2.tgz)
- Own measurement against the [official 2.1.1 tarball](https://registry.npmjs.org/@phosphor-icons/core/-/core-2.1.1.tgz) assets/fill: maximum outline deviation 0.0000 of 256 units (four decimals) for all three; overlap when drawn at 2048 px 1.00000.
- The method can tell versions apart: paper-plane-tilt differs from [core 2.0.6](https://registry.npmjs.org/@phosphor-icons/core/-/core-2.0.6.tgz) by up to 0.92 units, because it was redrawn slightly for 2.1. The other two are unchanged between 2.0.6 and 2.1.1.

### Inferences
- Iconify added nothing creative; the relevant licence is Phosphor's.

### Gaps
- None.

## Who drew them, and could they license them?

### Takeaway
Helena Zhang and Tobias (Toby) Fried present Phosphor as their own work, consistently since 2020, and the files show a development history that fits this. This is good evidence, not proof.

### Cited Findings
- Website source: "Phosphor is a passion project by Helena Zhang and Tobias Fried" — [Footer.tsx](https://raw.githubusercontent.com/phosphor-icons/homepage/master/src/components/Footer/Footer.tsx); "Phosphor Icons is created by Helena Zhang and Tobias Fried" — [index.html](https://raw.githubusercontent.com/phosphor-icons/homepage/master/index.html)
- Search extract, page not opened: Zhang's launch post of 13 Oct 2020 says she and Toby Fried had been "hard at work the last 3 months drawing 588 icons in 6 weights" — [Medium](https://minoraxis.medium.com/phosphor-icons-is-live-fcf017ec2449)
- Search extract, page not opened: Zhang's site links Phosphor to a sister Android icon-pack project first released in 2019 — [helenazhang.com](https://www.helenazhang.com/)
- Transcript, opened: Fried calls Phosphor "a pandemic project of ours"; "when we made Phosphor, we said 'This one we'll give away for free.'" — [Changelog 618 transcript](https://raw.githubusercontent.com/thechangelog/transcripts/master/podcast/the-changelog-618.md)
- All three icons are already in phosphor-react 0.4.3 (Sept 2020), in earlier forms — [tarball](https://registry.npmjs.org/phosphor-react/-/phosphor-react-0.4.3.tgz). In the core repository they were added 8 Jan 2023, redrawn for 2.0 on 4 Mar 2023, and the plane again for 2.1 on 28 Mar 2024, all committed by Fried's account rektdeckard — [core repository](https://github.com/phosphor-icons/core)
- The repository also holds editable stroke versions of the regular weight (e.g. user-plus as a circle, a curve and two lines, stroke 16) — [raw/regular/user-plus.svg](https://raw.githubusercontent.com/phosphor-icons/core/main/raw/regular/user-plus.svg)
- Contributors must agree they "have authored 100% of the content" and "have the necessary rights" — [CONTRIBUTING](https://raw.githubusercontent.com/phosphor-icons/core/main/CONTRIBUTING.md)

### Inferences
- Several drawing generations, stroke sources and six weights look like a working design project, not a one-off copy. This is the main difference from the earlier 3D model.
- The licence names "Phosphor Icons", not the two people. No separate legal entity was identified. As both makers publicly stand behind the MIT release, this looks like a formality.

### Gaps
- Git history does not show who drew each icon: Zhang's design files are not in the repositories, and Fried's account committed the finished SVGs.
- No contract between the makers, or with an employer, was found or looked for.

## Any copying accusation, takedown or commercial restriction?

### Takeaway
None found, within the limits below.

### Cited Findings
- Issue and pull-request search over the whole phosphor-icons organisation for license, copyright, copied, commercial, attribution, stolen, plagiarism, DMCA: only icon requests, technical issues and automatic dependency updates; zero hits for attribution, plagiarism and DMCA — [GitHub issue search](https://github.com/search?q=org%3Aphosphor-icons+license&type=issues). The "Creative Commons" issue #463 merely requests CC logo icons — [#463](https://github.com/phosphor-icons/homepage/issues/463)
- Web searches for copying, plagiarism or infringement claims returned none about Phosphor (search extracts). An icon-plagiarism article that came up concerns a different set, according to the search summary — [Plagiarism Today](https://www.plagiarismtoday.com/2024/07/10/copyright-trademark-and-plagiarism-in-icons/)
- Own shape comparison with same-subject icons in 21 other sets (Feather, Font Awesome solid, Material, Ionicons, Remix, Carbon, Tabler, Bootstrap and others; [npm @iconify-json](https://www.npmjs.com/org/iconify-json)), normalised for size. Closest overlaps: user-plus 0.60 (Carbon); paper-plane-tilt 0.81 (Carbon send-alt-filled); bookmark-simple 0.98 (Carbon bookmark-filled), 0.955 (Fluent).

### Inferences
- user-plus and the plane are not copies of anything in that sample. The bookmark is near-identical to many others because a rectangle with a notch is a generic sign; that similarity is not evidence of copying, and such a simple shape probably has little protection.

### Gaps
- Absence of evidence only. Sets outside the 21 (e.g. Streamline, Noun Project) and stroke-drawn icons were not compared; the compared sets are current versions, not 2020 ones. GitHub discussions, issue comments and the DMCA archive were not read. Trademark (e.g. resemblance to Instagram's own interface icons) was not examined.

## What must the user do?

### Takeaway
Commercial use is free. No on-screen or caption credit appears to be needed for a rendered video; the safe, free step is to keep the licence text in the project files.

### Cited Findings
- The only condition: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software." — [core LICENSE](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- "Software" is defined there as "this software and associated documentation files". The text never mentions film, screen credits or rendered output — [core LICENSE](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- choosealicense.com's source file lists commercial-use, modifications and distribution as permitted, and describes "conditions only requiring preservation of copyright and license notices" — [mit.txt](https://raw.githubusercontent.com/github/choosealicense.com/gh-pages/_licenses/mit.txt)
- The licence is "AS IS", without warranty, expressly including "NONINFRINGEMENT": the makers do not guarantee that nobody else has a claim — [core LICENSE](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- Zhang on payment: she would like companies to donate, "not required, by any means" — [Changelog 618 transcript](https://raw.githubusercontent.com/thechangelog/transcripts/master/podcast/the-changelog-618.md)

### Inferences
- Certain (from the wording): commercial use, modification, recolouring and animation are allowed without payment; the notice must accompany copies of the files.
- Interpretation: a video shows a picture of the icons and does not hand over the files, so it is generally treated as outside the notice condition. The text does not settle this, and one could argue a rendered icon is a "substantial portion". No court ruling or maker statement on video was found.
- Recommended: keep the core LICENSE next to the project's icon files (needed anyway if the project folder is passed on or published). Optional, removes the remaining doubt: "Icons: Phosphor Icons (MIT)" in the caption.

### Gaps
- No statement from the makers specifically about attribution was found.
