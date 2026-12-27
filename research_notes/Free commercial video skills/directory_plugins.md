# Licences and pricing of video plugins in Anthropic's plugin directory (as of 27 Dec 2026)

Reading guide: "read at source" = I opened the repository file or npm package. "Search result only" = vendor site was blocked by network policy, so the statement comes from a search summary of the vendor's page and must be checked on the live page before relying on it. A plugin's code licence does not decide rights in videos made by a hosted service; the service's terms do.

## Where is the source repo and what does its LICENSE say?

### Takeaway
Three plugins are MIT, run locally and need no account: Motion Reel, animation-studio, and Motion3d Guide (which only plans; its separate MIT renderer makes the video). video-shotcraft is Apache-2.0 but depends on Remotion, which is source-available and free only for individuals and small teams. The MegaScenes and ManyMotions repos are MIT, but only as connectors to paid services. Impractical Motion's npm package is marked UNLICENSED (proprietary).

### Cited Findings
**Summary table (details and sources below)**

| Plugin | Repo | Code licence | Cost / account |
|---|---|---|---|
| Motion Reel | Aries-Spring/motion-reel | MIT | Free, no account |
| motion-reel-voice | Aries-Spring/motion-reel-voice | MIT | ElevenLabs key; free ElevenLabs plan is non-commercial (search result only) |
| animation-studio | i-afaqrashid/claude-animation-studio | MIT; bundled fonts OFL 1.1 / Apache-2.0 | Free, no account |
| video-shotcraft | Vincentwei1021/video-shotcraft | Apache-2.0 code; audio separate; needs Remotion | Free for individuals / up to 3 people |
| Remotion | remotion-dev/remotion, remotion-dev/skills | Remotion License (not open source) | Same; else from $25/month |
| Motion3d Guide | viren-robot/motion3d-guide | MIT | Free, no account; planning only |
| Impractical Motion | npm @impractical-ai/motion; declared repo not publicly readable | "UNLICENSED"; no licence file | Account; weekly free quota; Pro $50/user/month |
| AI Video Editor & Timeline by ManyMotions | ClipWave-io/clipwave-plugins | MIT (connector) | Account; generation needs paid access |
| Video Generator (MegaScenes) | megascenes-app/claude-plugins | MIT (repo), but this plugin's folder is absent | Account; paid credits/plan |

**Motion Reel / motion-reel-voice (Aries Spring)**
- LICENSE is MIT, "Copyright (c) 2026 Aries Spring"; plugin version 1.3.0 matches the directory listing — [LICENSE](https://github.com/Aries-Spring/motion-reel/blob/main/LICENSE), [plugin.json](https://github.com/Aries-Spring/motion-reel/blob/main/.claude-plugin/plugin.json)
- "No accounts or API keys are needed: the score and every sound effect are synthesized on your machine". Outputs 16:9, 9:16 and 1:1; needs Node 18+, ffmpeg, uv, Playwright/Chromium — [README](https://github.com/Aries-Spring/motion-reel/blob/main/README.md)
- It can gather a product site's real screenshots, logo and fonts, and accepts a user-supplied song — [README](https://github.com/Aries-Spring/motion-reel/blob/main/README.md)
- The voice add-on is a separate repo, also MIT — [LICENSE](https://github.com/Aries-Spring/motion-reel-voice/blob/main/LICENSE). It needs an ElevenLabs API key and sends script text to api.elevenlabs.io; README says "A free ElevenLabs plan works with its premade voices" (a technical statement, not a commercial-rights one) — [README](https://github.com/Aries-Spring/motion-reel-voice/blob/main/README.md)

**animation-studio (Afaq Rashid)**
- LICENSE is MIT, "Copyright (c) 2026 Afaq Rashid"; it adds that bundled fonts carry their own licences (SIL OFL 1.1 / Apache 2.0) — [LICENSE](https://github.com/i-afaqrashid/claude-animation-studio/blob/main/LICENSE)
- plugin.json version 1.1.0, description and author match the directory listing — [repo](https://github.com/i-afaqrashid/claude-animation-studio)
- Needs only Node 22+, ffmpeg and Chrome, no npm install; music is synthesized in code; optional voice-over uses the computer's own text-to-speech; vertical 9:16 for Reels supported — [README](https://github.com/i-afaqrashid/claude-animation-studio/blob/main/README.md)

**video-shotcraft (Wei Yihao)**
- LICENSE is Apache-2.0, "Copyright 2026 Wei Yihao", confirming the author match for GitHub user Vincentwei1021 — [LICENSE](https://github.com/Vincentwei1021/video-shotcraft/blob/main/LICENSE)
- README: Remotion has its own licence, "free for individuals and small teams, companies may need a paid license"; Freesound audio is under each file's own licence and CC BY credits must be published; template screenshots are demo assets to be replaced before publishing — [README](https://github.com/Vincentwei1021/video-shotcraft/blob/main/README.md)
- Bundled background music is recorded as Mixkit Stock Music Free License; one track (bgm-tech-house.mp3) cannot be traced and is marked "re-check before commercial use" — [ATTRIBUTION (Chinese)](https://github.com/Vincentwei1021/video-shotcraft/blob/main/assets/audio/ATTRIBUTION.md)
- The template's sound effects are not covered by Apache-2.0; keyboard, riser-cine, sparkle, whoosh-big and pop are untraceable or of unknown origin and marked to re-check or replace before publishing — [template ATTRIBUTION (Chinese)](https://github.com/Vincentwei1021/video-shotcraft/blob/main/template/public/audio/ATTRIBUTION.md)

**Remotion (Remotion)**
- Free License eligibility: an individual; a for-profit organization with up to 3 employees; a non-profit; or someone evaluating. It permits use "non-commercially or commercially for the purpose of creating videos and images". Selling, renting or relicensing a derivative of Remotion is not allowed. Others need a Company License — [LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)
- Remotion itself says it is "source-available software, but it is not open source" — [License FAQ source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/license/faq.mdx)
- The official skills repo has no LICENSE or LICENSE.md at its root (both 404) — [remotion-dev/skills](https://github.com/remotion-dev/skills)

**Motion3d Guide (viren-robot)**
- MIT, "Copyright (c) 2026 viren-robot"; "documentation only: no programs, no scripts and no installers"; it plans but does not render — [LICENSE](https://github.com/viren-robot/motion3d-guide/blob/main/LICENSE), [README](https://github.com/viren-robot/motion3d-guide/blob/main/README.md)
- The companion renderer is a separate manual install, also MIT, runs locally and has a 9:16 preset; cloud voice engines are not included — [renderer LICENSE](https://github.com/viren-robot/Motion3d/blob/main/renderer/LICENSE), [renderer README](https://github.com/viren-robot/Motion3d/blob/main/renderer/README.md)
- Name clash: PyPI "motion3d" by Markus Horn is an unrelated pose-maths library — [PyPI](https://pypi.org/project/motion3d/)

**Impractical Motion (Impractical)**
- npm package @impractical-ai/motion 0.1.24 (same version as the directory listing) declares "license": "UNLICENSED" and contains no licence file; it names repo Openpod/impractical-motion — [npm registry](https://registry.npmjs.org/@impractical-ai/motion)
- Raw requests for LICENSE, LICENSE.md, README.md and package.json in [the declared repo](https://github.com/Openpod/impractical-motion) all returned 404, so it is private or missing.
- Name clash: Openpod/impractical-video is a different, open-source project reported as Apache-2.0 (search result only); that licence must not be attributed to Impractical Motion — [repo](https://github.com/Openpod/impractical-video)

**AI Video Editor & Timeline by ManyMotions**
- Source is ClipWave-io/clipwave-plugins, folder ai-video-editor; plugin.json has the exact display name and author ManyMotions; ManyMotions is "formerly known as ClipWave" — [plugin README](https://github.com/ClipWave-io/clipwave-plugins/blob/main/ai-video-editor/README.md)
- LICENSE is MIT, "Copyright (c) 2026 Clipwave" — [LICENSE](https://github.com/ClipWave-io/clipwave-plugins/blob/main/LICENSE)

**Video Generator (MegaScenes)**
- LICENSE is MIT, "Copyright (c) 2026 SIDEK GROUP DIGITAL LLC" — [LICENSE](https://github.com/megascenes-app/claude-plugins/blob/main/LICENSE)
- The directory listing points to folder video-generator-megascenesapp, but that folder is not on the public main branch (latest commit 14 Dec 2026; the listing is dated 19 Dec 2026) — [repo](https://github.com/megascenes-app/claude-plugins)

### Inferences
- For MegaScenes, ManyMotions and Impractical, the code licence says little about video rights, because the work happens on the vendor's servers.
- "UNLICENSED" is npm's marker for no licence granted: treat Impractical Motion as proprietary, usable only under the vendor's terms.
- MIT and Apache-2.0 allow commercial use of the software and place no claim on videos made with it; the user remains responsible for logos, songs, fonts and screenshots put into the video.
- The Remotion skills are presumably covered by Remotion's own licence, but no separate licence file was found in the skills repo.

### Gaps
- Motion Reel, motion-reel-voice, animation-studio, video-shotcraft, Motion3d and Impractical directory entries expose no upstream repo URL; matches rest on author, version and description.
- None of the target plugins appeared in the two public marketplace.json files (claude-plugins-official, claude-plugins-community); only a third-party Remotion skills repackage by pasie15 did.
- No statement by the MegaScenes repo that MIT covers the unpublished video-generator folder.

## What free tier, price, watermark or commercial-use terms does each hosted service publish?

### Takeaway
None of the hosted services is a clear "free for commercial use" option. MegaScenes and ManyMotions are effectively paid ($1 trial that converts to a subscription). Impractical has a real free weekly quota, but its commercial-use and watermark terms could not be read.

### Cited Findings
**MegaScenes**
- "Prices are shown in credits before anything is made, and new accounts can start with a low-cost trial week" (read at source) — [README](https://github.com/megascenes-app/claude-plugins/blob/main/README.md)
- Starter $34, Creator $47, Studio $117 per month; trial of 7 days with 150 credits from $1, converting to the full monthly price; 1 credit = US$0.01 (search result only) — [Pricing](https://megascenes.com/pricing), [Home](https://megascenes.com/)
- FAQ says commercial use is allowed within its Terms and each model provider's content rules (search result only) — [Home](https://megascenes.com/)

**ManyMotions**
- "Generation and the editor agent need verified paid access and available credits; reading, timeline edits and exports do not spend credits"; sign-in required (read at source) — [plugin README](https://github.com/ClipWave-io/clipwave-plugins/blob/main/ai-video-editor/README.md)
- Starter $29, Pro $42, Agency $109 per month plus tax; $1 seven-day trial; its blog says there is no plan without a monthly charge (search result only; one affiliated page says 3 days instead of 7) — [Home](https://manymotions.com/), [Blog](https://manymotions.com/blog/chat-based-ai-video-editors)
- Homepage claims "No watermarks, no restrictions" and lists TikTok, Instagram, YouTube and paid ads (search result only) — [Home](https://manymotions.com/)

**Impractical Motion**
- Package code: free weekly limit constant of 200 metered MCP calls, described as "usually 4-5 videos"; Pro costs $50 per user per month and unlocks "Unlimited videos and exports" (read in package 0.1.24) — [npm tarball](https://registry.npmjs.org/@impractical-ai/motion/-/motion-0.1.24.tgz)
- Setup needs browser sign-in, and the video source is stored in Impractical's cloud (read in package README and SKILL.md) — [npm tarball](https://registry.npmjs.org/@impractical-ai/motion/-/motion-0.1.24.tgz)
- A third-party listing instead shows Free and contact-for-price Studio tiers (search result only; conflicts with the package) — [EveryDev](https://www.everydev.ai/tools/impractical-ai)

**Remotion**
- Company License: "Remotion for Creators" $25/month per person; "Remotion for Automators" $0.01 per render, minimum $100/month; Enterprise minimum $500 (read in the docs source) — [License FAQ source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/license/faq.mdx)
- "There is no difference between the Free License and Company License when it comes to commercial usage"; automated rendering is allowed on the Free License — [License FAQ source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/license/faq.mdx)
- For an agency delivering only an MP4, only the agency's headcount counts, not the client's — [License FAQ source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/license/faq.mdx)
- From Remotion 5.0, founders, contractors and freelancers explicitly count toward the threshold of 4 — [5.0 changes source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/license/5-0-changes.mdx)

**Third-party inputs**
- ElevenLabs help centre: the free plan has no commercial licence and cannot be used for commercial purposes; attribution does not change this (search result only) — [ElevenLabs help](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform)
- Mixkit's free music licence allows social media and online ads without attribution, but not CDs, DVDs, video games, TV or radio (search result only) — [Mixkit music](https://mixkit.co/free-stock-music/)

### Inferences
- A solo Instagram creator qualifies for Remotion's Free License as an individual, including for monetised videos.
- For free commercial voice-over, avoid motion-reel-voice on the free ElevenLabs plan; use one's own recording instead.

### Gaps
- megascenes.com and manymotions.com watermark rules in formal terms: not seen. impractical.ai pricing, terms and watermark pages: blocked or not found; no watermark wording found in the package.
- Vendor prices marked "search result only" were not confirmed on the live pages.

## Do the terms say anything about who owns the output?

### Takeaway
Remotion is explicit and was read at source: users own what they generate. MegaScenes says it does not claim ownership, Impractical's privacy policy says users own generated videos, and ManyMotions' formal terms say only that you may "use" outputs (all three seen only in search results).

### Cited Findings
- Remotion: "Remotion does not pose any restrictions on media generated with the Remotion Software. Users hold the rights and ownership, but also the responsibilities to the media assets" — [Terms source](https://github.com/remotion-dev/remotion/blob/main/packages/docs/docs/terms.mdx)
- MegaScenes: you keep whatever rights the law and the model maker give you; it does not claim ownership of outputs; use must follow the model maker's policies; closing the account deletes outputs (search result only) — [Terms](https://megascenes.com/legal/terms)
- ManyMotions: you own what you upload; generated content "may be used by you subject to applicable third-party model terms and law" (search result only). The homepage's stronger "Everything you create is yours" is marketing text — [Terms](https://manymotions.com/terms), [Home](https://manymotions.com/)
- Impractical: privacy policy says users own uploaded materials and the videos generated for them (search result only) — [Privacy](https://impractical.ai/privacy)

### Inferences
- The local MIT/Apache tools have no service terms and their licences do not address output, so no plugin author claims the video. Third-party assets inside it stay under their own licences.

### Gaps
- No Impractical terms of service were found, so its commercial-use permission is unconfirmed.
- Whether purely AI-generated videos attract copyright at all depends on national law and was not researched.
