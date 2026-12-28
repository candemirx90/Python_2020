# Noto 3D PNG icons: licence and origin

Checked 2026-12-28 at repository HEAD 3f09871afd5de7289104b2feb6192f5c196af32a. [READ] = read directly (git clone or raw file). [PAGE] = GitHub page read through a summarising fetch tool (short quotes only). [EXTRACT] = seen only in a search extract; exact wording not verified. Not legal advice.

## Are the local copies the official files?

### Takeaway
Yes. All eight are byte-identical (SHA-256) to the current files in 3D/png/512/.

### Cited Findings
- [READ] Eight of eight SHA-256 hashes match between local files, eight.sha and the git blobs at HEAD: emoji_u1f52c, 1f6f0, 1f9ec, 1f916, 1f6e0, 1f4d0, 1f529, 1f9ee (.png) — [3D/png/512](https://github.com/googlefonts/noto-emoji/tree/3f09871afd5de7289104b2feb6192f5c196af32a/3D/png/512)
- [READ] The PNGs are 512x512 and hold only IHDR, IDAT and IEND chunks: no embedded copyright, licence or author text — [same folder](https://github.com/googlefonts/noto-emoji/tree/main/3D/png/512)

### Inferences
- None.

### Gaps
- None.

## Who released them, and did they state a licence?

### Takeaway
An account using a google.com commit address added and merged them on 17 Sep 2026 into the googlefonts repository. Neither the commit, the PR nor the folder states a licence for the PNGs.

### Cited Findings
- [READ] Commit d6a792cb12e3eb7224f4fbf13173a0dded455651, author and committer "nyshadhr9 <nyshadhr@google.com>", 2026-09-17 22:20:48 UTC. Entire message: "Add 3D PNGs". It is the only commit touching 3D/png — [commit](https://github.com/googlefonts/noto-emoji/commit/d6a792cb12e3eb7224f4fbf13173a0dded455651)
- [READ] Merge commit e98b7a4, same author, 2026-09-17 22:26 UTC: "Merge pull request #560 from googlefonts/3dpng" — [commit](https://github.com/googlefonts/noto-emoji/commit/e98b7a48075fa04a120bb93f8b7e753099f8ce23)
- [PAGE] PR #560 "Add 3D PNGs": "No description provided."; no comments, no reviews, no licence mention — [PR 560](https://github.com/googlefonts/noto-emoji/pull/560)
- [READ] 3D fonts: commit 1ffdd21391dd1f25c081fa93a9dea0c7c029442b, same author, 2026-09-17 17:50:48 UTC, "Add Emoji 18 fonts"; it also added 3D/fonts/LICENSE (OFL 1.1) — [commit](https://github.com/googlefonts/noto-emoji/commit/1ffdd21391dd1f25c081fa93a9dea0c7c029442b)
- [READ] More 3D fonts: commit e6ce9636, Kohsuke Yatoh <kyatoh@google.com>, 2026-12-14, "Add archived v17.1 3D emoji fonts and v17.1-to-v18.0 delta font", merged as PR #601. The message has no licence statement — [commit](https://github.com/googlefonts/noto-emoji/commit/e6ce9636ff20a6b0e605080263af26b3d55b247c)
- [READ] The only non-image, non-font file under 3D/ is 3D/fonts/LICENSE. There is no README in 3D/ and no licence file in 3D/ or 3D/png — [3D](https://github.com/googlefonts/noto-emoji/tree/main/3D)
- [READ] 3D/fonts/LICENSE begins "This Font Software is licensed under the SIL Open Font License, Version 1.1." — [file](https://github.com/googlefonts/noto-emoji/blob/main/3D/fonts/LICENSE)
- [READ] Name table of one 3D font (Noto-3D-128-flagsonly.ttf): copyright "Copyright 2022 Google Inc."; version "Version 3.054;GOOG;noto-emoji:20260908:..."; no licence entry (nameIDs 13/14 absent). Other 3D fonts not checked — [font](https://github.com/googlefonts/noto-emoji/blob/main/3D/fonts/Noto-3D-128-flagsonly.ttf)
- [READ] AUTHORS ("the official list of Noto authors for copyright purposes") lists "Google Inc." and "Arjen Nienhuis ... # SVG cleanup" — [AUTHORS](https://github.com/googlefonts/noto-emoji/blob/main/AUTHORS)
- [READ] CONTRIBUTING: "The Google Emoji team leads this project internally, and this repo exists to ease integration of the Emoji font binaries (and SVG 'binaries', which are not true sources)." — [CONTRIBUTING](https://github.com/googlefonts/noto-emoji/blob/main/CONTRIBUTING.md)

### Inferences
- The release looks like Google's own. Git addresses are self-declared, but the branch lived in the googlefonts organisation and the same account merged it, so it had write access.

### Gaps
- The person's role at Google is not stated in what was read.

## Which licence does the repository point to?

### Takeaway
Two candidates, both permitting commercial use: OFL 1.1 (root LICENSE and README opening) or Apache 2.0 (README's sentence on images). The repository contradicts itself, and users' questions about exactly this were unanswered on the pages read.

### Cited Findings
- [READ] README, opening: "Noto Emoji (Stands for No Tofu) is an open source (Open Font License 1.1) emoji library that provides standard Unicode emoji support and tools for working with them including:" followed by, among others, "A full library of Noto color emoji font files including vector svgs and pngs" — [README](https://github.com/googlefonts/noto-emoji/blob/main/README.md)
- [READ] README, License section, word for word: "Emoji fonts (under the fonts subdirectory) are under the [SIL Open Font License, version 1.1](fonts/LICENSE). Tools and most image resources are under the [Apache license, version 2.0](./LICENSE). Flag images under third_party/region-flags are in the public domain or otherwise exempt from copyright ([more info](third_party/region-flags/LICENSE))." — [README](https://github.com/googlefonts/noto-emoji/blob/main/README.md)
- [READ] The "most image resources" sentence dates from commit 51a7d28, Doug Felt <dougfelt@google.com>, 2016-10-20, "Clarify copyright status of image data in the main README." The old line was "Tools are under the Apache license" — [commit](https://github.com/googlefonts/noto-emoji/commit/51a7d28c6b65ad79f067dc9dfe1e78bdf9cad0ef)
- [READ] Root LICENSE was Apache 2.0 from commit f7abf96 (Behdad Esfahbod, 2015-06-05) until commit 254596e5f8a7991229f4b8292eb3b7fa41662446 (Dave Crossland <dave@lab6.com>, 2024-07-29). Entire message: "Update LICENSE to OFL". No reason or issue number; only LICENSE changed — [commit](https://github.com/googlefonts/noto-emoji/commit/254596e5f8a7991229f4b8292eb3b7fa41662446)
- [READ] Root LICENSE now begins: "Copyright 2013 Google LLC / This Font Software is licensed under the SIL Open Font License, Version 1.1." — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- [READ] So the README sentence is about 8 years older than the licence change and 10 years older than the 3D PNGs. It links to ./LICENSE, which is now the OFL. The README was edited nine minutes after the PNG commit ("Fix links", 07f4da8, 2026-09-17 22:29 UTC), but only font links changed — [commit](https://github.com/googlefonts/noto-emoji/commit/07f4da8b2217c125fc7aff00a92dac2ffaf60caf)
- [PAGE] Issue #592, "Clarification on licensing for Noto 3D static PNG assets", opened 2 Nov 2026 by ayumu-hori, OPEN. It asks which licence applies (Apache 2.0, OFL 1.1, CC BY 4.0?), whether commercial website use is allowed and what notice is needed. Only reply, 12 Dec 2026, ParasailNumerous (no role badge): "They are embedded in AOSP, so they are at the minimum under an Apache-2.0 compatible license." No maintainer answer — [issue 592](https://github.com/googlefonts/noto-emoji/issues/592)
- [PAGE] Issue #583, "Incorrect license for images in the README", opened 15 Oct 2026, OPEN, no replies. It reports the same README/LICENSE contradiction — [issue 583](https://github.com/googlefonts/noto-emoji/issues/583)
- [PAGE] Issue #403 (16 Sep 2022, closed), on using Noto Color Emoji images in documents, photos and videos without licence text. A maintainer was tagged; no maintainer answer is visible — [issue 403](https://github.com/googlefonts/noto-emoji/issues/403)
- [PAGE] The promised .OBJ models were still being asked for on 7 Dec 2026, no maintainer reply visible — [issue 563](https://github.com/googlefonts/noto-emoji/issues/563)

### Inferences
- OFL 1.1 is slightly better supported: root LICENSE is the newest, repository-wide file; it was already in place when the PNGs arrived; the README opening counts PNGs in an OFL library. The Apache sentence looks stale. This is a reading, not a Google statement.
- Counter-argument for Apache 2.0: the README still says so expressly for images, and the OFL text speaks of "Font Software ... clearly marked as such".
- "Most" image resources names no exceptions apart from flags. None of the eight is a flag.

### Gaps
- No Google statement found naming the licence of 3D/png. The reason for the 2024 change was not found.
- GitHub API was unavailable, so issue role badges and hidden comments could not be independently checked; not every issue was searched.

## What do other official Google pages say?

### Takeaway
Google Fonts lists the 2D Noto emoji fonts as OFL. Google's blog calls the whole Noto portfolio open source, but that was seen only in extracts, with no licence name for the PNGs.

### Cited Findings
- [READ] google/fonts METADATA for Noto Color Emoji: license: "OFL"; "Copyright 2021 Google Inc. All Rights Reserved."; source file is the 2D Noto-COLRv1.ttf — [METADATA](https://github.com/google/fonts/blob/main/ofl/notocoloremoji/METADATA.pb)
- [READ] Noto Emoji (monochrome): license: "OFL"; "Copyright 2013, 2022 Google Inc. All Rights Reserved." — [METADATA](https://github.com/google/fonts/blob/main/ofl/notoemoji/METADATA.pb)
- [READ] ofl/ holds only notocoloremoji, notocoloremojicompattest and notoemoji: no separate 3D family — [ofl folder](https://github.com/google/fonts/tree/main/ofl)
- [EXTRACT] Google blog, World Emoji Day, July 2026: "our entire Noto portfolio is completely open source"; raw .OBJ files go to the community; people can "download our open-source 3D models to build your own projects, memes, or virtual worlds" — [blog.google](https://blog.google/products-and-platforms/platforms/android/world-emoji-day-noto-3d/)
- [EXTRACT] Google Fonts FAQ: fonts can be used commercially and included in products that are sold; can be used in any logo; the licence governs the conditions. No video statement appeared — [FAQ](https://developers.google.com/fonts/faq)
- [EXTRACT] drweb.de (secondary) repeats the README split: Apache 2.0 for most images, OFL for fonts — [drweb.de](https://www.drweb.de/noto-3d-emoji-google-open-source/)

### Inferences
- The blog supports Google's intent to allow reuse, but its reuse sentence is about the 3D models, not expressly the PNGs.

### Gaps
- blog.google and developers.google.com were blocked, so wording there is unverified.

## May they be shown in a monetised Instagram video?

### Takeaway
Very probably yes. Under either candidate licence commercial use is granted. OFL asks for no credit in artwork; Apache 2.0 has notice conditions on distribution, so a short credit is a cheap precaution.

### Cited Findings
- [READ] OFL grant: "Permission is hereby granted, free of charge, to any person obtaining a copy of the Font Software, to use, study, copy, merge, embed, modify, redistribute, and sell modified and unmodified copies of the Font Software, subject to the following conditions" — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- [READ] OFL condition 1: "Neither the Font Software nor any of its individual components, in Original or Modified Versions, may be sold by itself." — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- [READ] OFL condition 4: names of the copyright holder(s) "shall not be used to promote, endorse or advertise any Modified Version, except to acknowledge the contribution(s)" or with permission — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- [READ] OFL condition 5: "The requirement for fonts to remain under this license does not apply to any document created using the Font Software." — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- [READ] OFL FAQ 1.1-update7 (Nov 2023), 1.1: "Authors of fonts released under the OFL allow you to use their font software as such for any kind of design work. No additional license or permission is required ... Some examples of these uses are: logos, posters, business cards, stationery, video titling, signage ..." — [SIL's FAQ copy](https://github.com/silnrsi/font-andika/blob/master/OFL-FAQ.txt)
- [READ] FAQ 1.1.1: "You remain the author and copyright holder of that newly derived graphic or object." FAQ 1.1.2, is acknowledgement required: "No. Font authors may appreciate being mentioned ... but that is not required." — [same](https://github.com/silnrsi/font-andika/blob/master/OFL-FAQ.txt)
- [READ] FAQ 1.13: "creating any kind of graphic using a font under the OFL does not make the resulting artwork subject to the OFL." — [same](https://github.com/silnrsi/font-andika/blob/master/OFL-FAQ.txt)
- [READ] Apache 2.0 s.2: "a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." — [LICENSE before July 2024](https://github.com/googlefonts/noto-emoji/blob/f7abf9645ce10d923fb5e8bccf62e0ffae47b999/LICENSE)
- [READ] Apache s.4, on distributing the Work or Derivative Works "in any medium": "(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and (b) You must cause any modified files to carry prominent notices stating that You changed the files"; (c) retain notices in Source form; (d) reproduce a NOTICE file if there is one. The root file list has no NOTICE file — [same](https://github.com/googlefonts/noto-emoji/blob/f7abf9645ce10d923fb5e8bccf62e0ffae47b999/LICENSE)
- [READ] Apache s.6: "This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work" — [same](https://github.com/googlefonts/noto-emoji/blob/f7abf9645ce10d923fb5e8bccf62e0ffae47b999/LICENSE)

### Inferences
- Neither licence has a non-commercial limit.
- The FAQ answers are about using fonts. Applying them to ready-made PNGs from the same repository is reasonable but is an extension.
- Whether a video showing an icon triggers Apache s.4(a) is not addressed in the text. A caption credit with a licence link is a practical precaution, not proven strict compliance.
- Suggested credit: "3D icons: Noto Emoji, © Google, github.com/googlefonts/noto-emoji (SIL OFL 1.1 / Apache 2.0)".
- Avoid: selling the icons on their own (e.g. a sticker or icon pack), or implying Google endorses the video.

### Gaps
- No Google answer on video use. Both licences disclaim warranties, including non-infringement. Instagram's or Meta's own rules were not checked.
