# Noto Emoji 3D: disputes and risks (sceptic's view)

Checked 2026-12-28. Not legal advice. Labels: **[read]** = opened directly; **[extract]** = seen only in a search tool's extract, page not opened (host blocked in this session), so wording must be re-checked before quoting publicly.

## Repository issues: licence confusion, commercial use, the 3D set

### Takeaway
The real weakness is paperwork, not a dispute. Which open licence covers the 3D PNGs is not clearly stated, and somebody asked Google exactly that on 2026-11-02; the issue is still open. Its one comment could not be read. Both candidate licences permit commercial use.

### Cited Findings
- **[read]** README: "Tools and most image resources are under the [Apache license, version 2.0](./LICENSE)", and "Emoji fonts (under the fonts subdirectory) are under the SIL Open Font License, version 1.1" — [README](https://github.com/googlefonts/noto-emoji/blob/main/README.md)
- **[read]** The file that Apache link opens is the OFL 1.1 ("Copyright 2013 Google LLC. This Font Software is licensed under the SIL Open Font License") — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE). Changed 2024-07-29 by Dave Crossland, "Update LICENSE to OFL", with no explanation in the message — [commit 254596e](https://github.com/googlefonts/noto-emoji/commit/254596e5f8a7991229f4b8292eb3b7fa41662446)
- **[read]** `3D/fonts/LICENSE` is OFL; `2D/svg/LICENSE` is Apache 2.0; `3D/` and `3D/png/` have no licence file — [repo tree](https://github.com/googlefonts/noto-emoji/tree/main/3D)
- **[read]** 3D PNGs were added 2026-09-17 by nyshadhr9, message "Add 3D PNGs", no licence statement — [PR #560](https://github.com/googlefonts/noto-emoji/pull/560)
- **[read, opening post only]** #592, 2026-11-02, open, 1 comment: "Which license applies specifically to the Noto 3D static PNG images? Is it Apache 2.0, SIL OFL 1.1, CC BY 4.0, or another license?" and whether commercial website use is permitted — [#592](https://github.com/googlefonts/noto-emoji/issues/592)
- **[read, opening posts only]** The mismatch is reported in [#583](https://github.com/googlefonts/noto-emoji/issues/583) (2026-10-15, open, 0 comments) and [#595](https://github.com/googlefonts/noto-emoji/issues/595) (2026-11-19, open, 0 comments)
- **[read, opening post only]** #403, 2022-09-16, closed, 1 comment, asks about commercial documents, photos, videos and posters without the Apache text — [#403](https://github.com/googlefonts/noto-emoji/issues/403). Similar: [#382 memes/video](https://github.com/googlefonts/noto-emoji/issues/382), [#357 print](https://github.com/googlefonts/noto-emoji/issues/357), [#45 PNG/SVG licence](https://github.com/googlefonts/noto-emoji/issues/45), [#151 company logo](https://github.com/googlefonts/noto-emoji/issues/151)
- **[read]** Print-on-demand attribution question #489 (2024-10-29) is open with 0 comments — [#489](https://github.com/googlefonts/noto-emoji/issues/489)
- **[read]** OFL text: permission "to use, study, copy, merge, embed, modify, redistribute, and sell"; neither the software "nor any of its individual components ... may be sold by itself"; "The requirement for fonts to remain under this license does not apply to any document created using the Font Software" — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- **[read]** OFL is "AS IS", without warranty of "NONINFRINGEMENT OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT" — [LICENSE](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE)
- **[read]** CONTRIBUTING: "We don't accept pull requests, or design requests in general. The Google Emoji team leads this project internally" — [CONTRIBUTING](https://github.com/googlefonts/noto-emoji/blob/main/CONTRIBUTING.md)
- **[read via #563]** Google's blog is quoted there as: "our entire Noto portfolio is completely open source. We're handing over raw .OBJ files to the community so they can use them to build immersive VR worlds, indie apps or weird memes." — [#563](https://github.com/googlefonts/noto-emoji/issues/563), quoting [Google blog](https://blog.google/products-and-platforms/platforms/android/world-emoji-day-noto-3d/)
- **[read, opening posts only]** In google/fonts, questions about CC BY 4.0 attribution in videos concern the separate *animated* set — [#9021](https://github.com/google/fonts/issues/9021), [#7921](https://github.com/google/fonts/issues/7921)

### Inferences
- Apache (README words) or OFL (root file) both allow commercial use. The unresolved part is which notice to give.
- A credit such as "Icons: Noto Emoji by Google" plus a licence link in the caption is cheap cover. It should not suggest Google's endorsement.
- Do not sell or give away the PNGs as an icon pack without checking the licence conditions.
- Do not swap in the animated Noto emoji: they carry a separate, attribution licence (CC BY 4.0).

### Gaps
- No maintainer reply can be quoted. Issue comments were refused by this session's GitHub access. **Open #592 and #403 in a browser and read the single comment on each.**

## Ownership claims, copying complaints, AI material

### Takeaway
None found in what I searched. That is limited evidence, not clearance.

### Cited Findings
- **[read]** Searches of noto-emoji issues for "license", "commercial", "3D", "copyright", "trademark", and of PRs for "3D" and "license", returned no title alleging copied artwork or a takedown — [issues](https://github.com/googlefonts/noto-emoji/issues). #602 (2026-12-14) is titled a petition to reconsider the 3D redesign of two faces — [#602](https://github.com/googlefonts/noto-emoji/issues/602)
- **[extract]** Closest case found is against Apple, not Google: Cub Club v. Apple, dismissed; the emoji had only thin protection — [Eric Goldman](https://blog.ericgoldman.org/archives/2022/02/apply-defeats-copyright-lawsuit-over-emoji-depictions-cub-club-v-apple.htm)
- **[extract]** AI found only as a contrast checker, with designers deciding the fixes; models began as 2D illustrations — [9to5Google](https://9to5google.com/2026/07/17/google-3d-emoji-design/), [TechNews](https://technews.tw/2026/07/21/google-noto-emoji-3d-open-source/) (the search summary did not tie each point to one page)
- **[extract]** Emojipedia notes some new designs align more closely with Apple's — [Emojipedia](https://blog.emojipedia.org/googles-3d-emoji-overhaul-what-when-how-does-it-compare/)
- **[extract]** Emojipedia's shop lists Google Noto Color Emoji designs as Apache 2.0 — [shop licences](https://shop.emojipedia.org/pages/licenses). It sends commercial licensing questions to the font vendors — [licensing](https://emojipedia.org/de/lizenzierung)
- **[extract]** A mirror of Wikimedia Commons' Noto Emoji template shows Apache 2.0, dated 2015–2021, so before the 3D set — [mirror](https://download.osmand.net/wiki/Template:Noto_Emoji)

### Inferences
- Third parties treat the older 2D set as Apache 2.0. That does not prove the 3D PNGs' licence.

### Gaps
- No court docket, DMCA-notice database or live Commons page was searched. No source rules out outside contractors or AI in the 3D artwork.

## Trademark rules and the eight pictures

### Takeaway
No brand marks are visible on any of the eight. The robot is the only one with any character-likeness question, and it does not resemble the Android robot.

### Cited Findings
- **[read]** All eight local files are byte-identical (git blob hash) to the repo's 512 px files, e.g. robot = `b4d4f276c1b0d8952099578d152ce3eb41302a02` — [3D/png/512](https://github.com/googlefonts/noto-emoji/tree/main/3D/png/512)
- **[read]** Android's rules: "The green Android robot can be reproduced and/or modified" with a CC BY 3.0 attribution line; "Google retains all trademark rights to the Android robot" — [Android brand guidelines](https://developer.android.com/distribute/marketing-tools/brand-guidelines)
- **[extract]** Google bars displays implying "a relationship or affiliation with, sponsorship, or endorsement by Google" — [Google rules](https://about.google/brand-resource-center/rules). No rule about emoji pictures was found.

### Inferences (my visual inspection)
- Robot: blue-grey square head, one antenna with a red ball, red side panels, round white eyes, red triangular nose, barred teeth. The Android robot is green with a domed head, two antennae and no nose or mouth. It reads as a generic tin-toy robot; I recognise no specific character. No reverse-image search was done.
- Microscope, satellite, dna, hammer and wrench, triangular ruler, nut and bolt, abacus: no logo, text, maker's name, flag or agency mark seen. All are generic objects.

### Gaps
- Google's brand pages could not be opened directly.

## Instagram / Meta rules

### Takeaway
Nothing found bars licensed open-source pictures. The poster carries the responsibility for having the rights.

### Cited Findings
- **[extract]** "You represent you own or have obtained all necessary rights to the content you post or share." — [Instagram Help](https://help.instagram.com/581066165581870) (link inferred from result order)
- **[extract]** Ads may not contain content that "infringes upon or violates the intellectual property rights of any third party, including copyright, trademark or other legal rights"; ads can also be rejected on "signs" of infringement without a report — [Meta ad standards](https://transparency.meta.com/policies/ad-standards/intellectual-property-infringement/third-party-infringement/)
- **[extract]** Intellectual property violations can cost eligibility for partnership ads — [Instagram Help](https://help.instagram.com/ipad-app/1372533836927082)

### Inferences
- Boosting adds ad review on top of the ordinary terms. Keep the repo link, commit d6a792c and licence texts as proof for an appeal.

### Gaps
- Meta pages were blocked; current full wording not verified.

## Bottom line: riskiest picture

### Takeaway
The robot is the riskiest, but the risk is low. No swap is required.

### Cited Findings
- The licence question affects all eight equally, since they sit in one folder with no separate notice — [3D/png](https://github.com/googlefonts/noto-emoji/tree/main/3D/png)

### Inferences
- For the most cautious result, replace the robot with a plain object such as the gear, already downloaded from the same set. This removes the character question, not the licence-paperwork question.
- Clearing the paperwork question needs Google's answer in #592, or a set with a clear statement covering its images.

### Gaps
- Visual judgement by one reviewer, not a legal clearance.
