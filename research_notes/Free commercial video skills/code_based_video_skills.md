# Code-based (locally rendered) video skills: licences and commercial use

Checked 27 December 2026. Licences below were read in the repository's own LICENSE file or the package registry unless marked otherwise. Nothing was installed or run, so capability claims come from READMEs and SKILL.md files. This is a reading of licence texts, not legal advice.

## Q1. What do the LICENSE files say, and does anything restrict commercial use of the software or the videos?

### Takeaway
HyperFrames (Apache-2.0) is the cleanest official option: no company-size threshold and no per-render fee. Remotion is free commercially only for individuals, for-profits with up to 3 employees, and most non-profits, and every skill built on Remotion inherits that. The remotion-dev/skills repo has no licence file.

### Verified table

| Skill repo | What it does | Skill licence | Engine and its licence | Commercial restriction |
|---|---|---|---|---|
| heygen-com/hyperframes | HTML/CSS/JS to MP4; 10 official skills | Apache-2.0 | Same repo, Apache-2.0. Often uses GSAP (own "no charge" licence, not OSI) | None on size or renders. HeyGen cloud features are separate and paid beyond a free allowance |
| heygen-com/hyperframes-community-skills | 8 one-off skills (vox-explainer, camera-3d-captions, etc.) | Apache-2.0 | HyperFrames, Apache-2.0 | None in licence. Repo warns skills are not curated and may spend money |
| remotion-dev/skills | 14+ official Remotion skills | **No licence found** | Remotion License (source-available) | Free only for individuals, for-profits up to 3 employees, non-profits, or evaluation |
| calesthio/OpenMontage | Full production pipelines, 100+ tools | AGPL-3.0 | Remotion (default for many explainers), HyperFrames, FFmpeg | AGPL does not cover ordinary video output. Source duties if you distribute it or run a modified version as a network service. Remotion limit also applies when Remotion renders |
| digitalsamba/claude-code-video-toolkit (README now calls it agent-video-toolkit) | Templates, skills, voice/music/image tools | MIT | Remotion License | Remotion company limit applies |
| CloudAI-X/threejs-skills | three.js coding reference | MIT | three.js, MIT | None, but it is **not a video skill** |
| ManimCommunity/manim | Maths/diagram animation library (engine, not a skill) | n/a | MIT (two notices: 3Blue1Brown LLC, Manim Community Developers) | None |
| yusuke710/manim-skill | Narrated Manim videos, local Kokoro voice | MIT | Manim, MIT | None (keep notices) |
| NousResearch/hermes-agent, `manim-video` skill | Manim production pipeline | MIT (repo licence and SKILL.md front matter) | Manim, MIT | None |
| awesome-skills/manim-skill | Manim playbook with visual review tools | MIT | Manim, MIT | None |
| adithya-s-k/manim_skill | Manim best practices | MIT | Manim, MIT | None |
| vumichien/manim-skill | Topic/paper to narrated Manim video | Apache-2.0 | Manim, MIT | None in licence; default voice is an online service |
| affaan-m/everything-claude-code, `manim-video` skill | Short Manim explainers | MIT | Manim, MIT | None, but suggests a Remotion companion skill for captions |
| Win-Hao/code-video | HTML/canvas/SVG to MP4 with Playwright + FFmpeg | MIT | Playwright + FFmpeg (their licences not checked) | None found |
| VideoZero/skills | Motion Canvas reference and editor control | Apache-2.0 | Motion Canvas, MIT | None |
| iart-ai/motion-skills | Explainers, charts, Reels | MIT | Remotion + GSAP in its local studio | Remotion company limit applies |
| AgriciDaniel/claude-shorts | Long video to captioned vertical clips | MIT | Remotion | Remotion company limit applies |
| AgriciDaniel/claude-video | Editing, captions, promos | MIT | FFmpeg; Remotion for create/promo | Remotion limit applies to the Remotion parts |
| Vincentwei1021/video-shotcraft | Product films | Apache-2.0 | Remotion | Remotion limit; bundled audio has its own terms, some needing CC BY credit |
| browser-use/video-use | Edits existing footage | MIT | FFmpeg plus HyperFrames, Remotion or Manim | None in skill, but needs an ElevenLabs key |

### Rejected or unsafe to rely on

| Repo | Why |
|---|---|
| Vincentwei1021/video-talkcraft | PolyForm Noncommercial, so not for commercial use |
| mattypark/motion-graphics-skill | No licence found |
| wilwaldon/Claude-Code-Video-Toolkit | README says MIT and links to LICENSE, but no licence file was found |
| first-fluke/oh-my-agent (`oma-video`) | "MIT + NO CLAUDE" licence: excludes Anthropic and its products as defined, though it says independent users may use their chosen tools. Avoid it for a Claude Code workflow |

### Cited Findings
**HyperFrames**
- LICENSE is Apache License 2.0, "Copyright 2026 HeyGen, Inc." — [LICENSE](https://raw.githubusercontent.com/heygen-com/hyperframes/main/LICENSE)
- README: "Apache 2.0 license, with no per-render fees or commercial-use thresholds." — [README](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md)
- npm `hyperframes` 0.10.78 lists Apache-2.0 — [npm](https://registry.npmjs.org/hyperframes/latest)
- CREDITS.md lists third-party pieces with other terms: GSAP under the GSAP Standard License ("not an OSI open-source licence"), mediabunny MPL-2.0, and the Parakeet speech model CC-BY-4.0 — [CREDITS](https://raw.githubusercontent.com/heygen-com/hyperframes/main/CREDITS.md)
- GSAP's README says the whole toolset is free "even for commercial use" and points to its own standard licence — [GSAP README](https://raw.githubusercontent.com/greensock/GSAP/master/README.md)
- The community repo's LICENSE is Apache-2.0 — [LICENSE](https://raw.githubusercontent.com/heygen-com/hyperframes-community-skills/master/LICENSE). Its README cautions that a skill can "call network services, or spend money" — [README](https://raw.githubusercontent.com/heygen-com/hyperframes-community-skills/master/README.md)

**Remotion**
- Free licence covers an individual, a for-profit with up to 3 employees, a non-profit, or evaluation not yet used commercially. Eligible users may use it "non-commercially or commercially for the purpose of creating videos and images". Others must buy a Company License. Selling or relicensing a derivative of Remotion is not allowed — [LICENSE.md](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)
- remotion-dev/skills: LICENSE, LICENSE.md, LICENSE.txt, LICENCE and COPYING all return 404. package.json has no licence field and is marked `"private": true`. The README does not state a licence — [README](https://raw.githubusercontent.com/remotion-dev/skills/main/README.md), [package.json](https://raw.githubusercontent.com/remotion-dev/skills/HEAD/package.json)
- The skills repo is generated from `packages/skills` in the Remotion monorepo — [README](https://raw.githubusercontent.com/remotion-dev/skills/main/README.md). That folder also has no LICENSE or LICENSE.md of its own.
- Ownership: "Users hold the rights and ownership, but also the responsibilities to the media assets generated with the Remotion Software." — [Terms source](https://raw.githubusercontent.com/remotion-dev/remotion/main/packages/docs/docs/terms.mdx)
- An agency with 3 or fewer people that delivers only a finished MP4 is covered by the free licence; the client's headcount does not count. The client's headcount does count if it owns or operates the Remotion project — [FAQ source](https://raw.githubusercontent.com/remotion-dev/remotion/main/packages/docs/docs/license/faq.mdx)
- Remotion 5.0 will count contractors and founders explicitly. Users may stay on 4.0 — [5.0 changes source](https://raw.githubusercontent.com/remotion-dev/remotion/main/packages/docs/docs/license/5-0-changes.mdx). npm's latest is still 4.0.551 — [npm](https://registry.npmjs.org/remotion/latest)

**OpenMontage and AGPL**
- LICENSE is GNU AGPL version 3 — [LICENSE](https://raw.githubusercontent.com/calesthio/OpenMontage/main/LICENSE)
- Section 2: "The output from running a covered work is covered by this License only if the output, given its content, constitutes a covered work." It also lets you run works you do not convey "without conditions" while the licence is in force — [LICENSE](https://raw.githubusercontent.com/calesthio/OpenMontage/main/LICENSE)
- Section 13: if you modify the program and users interact with it remotely over a network, you must offer them the source — [LICENSE](https://raw.githubusercontent.com/calesthio/OpenMontage/main/LICENSE)
- Remotion is its default for data-driven explainers; HyperFrames is the default for motion-graphics briefs — [README](https://raw.githubusercontent.com/calesthio/OpenMontage/main/README.md)

**Others**
- digitalsamba LICENSE is MIT — [LICENSE](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/LICENSE). Its own Remotion skill warns: "Companies may need to obtain a license for commercial use." — [SKILL.md](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/.claude/skills/remotion/SKILL.md)
- threejs-skills is MIT — [LICENSE](https://raw.githubusercontent.com/CloudAI-X/threejs-skills/main/LICENSE). Its README does not mention video or MP4 output — [README](https://raw.githubusercontent.com/CloudAI-X/threejs-skills/main/README.md). three.js is MIT — [npm](https://registry.npmjs.org/three/latest)
- Manim has two MIT notices — [LICENSE](https://raw.githubusercontent.com/ManimCommunity/manim/main/LICENSE), [LICENSE.community](https://raw.githubusercontent.com/ManimCommunity/manim/main/LICENSE.community)

### Inferences
- An ordinary video made with OpenMontage is not under the AGPL, because it does not contain the program's code. A solo user who runs it privately has no source-sharing duty. This follows from section 2; it is not a court ruling.
- With no licence file, remotion-dev/skills gives no explicit permission to copy, modify or redistribute the skill text. The monorepo's Remotion License may be intended to cover it, but the skills repo does not say so. The publisher clearly invites installation, so the practical risk of using it is low; redistribution is the unclear part.
- MIT or Apache on a skill does not override Remotion's terms. An individual creator qualifies for free; a business with 4 or more people does not.
- Software licences do not clear music, fonts, stock footage, voices or logos placed in a video.

### Gaps
- The GNU GPL FAQ (gnu.org) is blocked here and could not be cited. The AGPL text itself was used.
- GSAP's standard licence page was not read; only its README and npm field were. Read https://gsap.com/standard-license before building a product on GSAP.
- FFmpeg and Playwright licences were not checked.
- Individual community skills were not each checked for separate asset licences.

## Q2. Which other well-maintained video skills exist, and what are their licences?

### Takeaway
The best extra finds with no company-size limit are yusuke710/manim-skill (MIT), the Hermes manim-video skill (MIT), Win-Hao/code-video (MIT) and VideoZero/skills for Motion Canvas (Apache-2.0). No Revideo agent skill was found.

### Cited Findings
- yusuke710/manim-skill, MIT — [LICENSE](https://raw.githubusercontent.com/yusuke710/manim-skill/main/LICENSE)
- NousResearch/hermes-agent, MIT — [LICENSE](https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE); the skill's front matter also says MIT — [SKILL.md](https://raw.githubusercontent.com/NousResearch/hermes-agent/main/skills/creative/manim-video/SKILL.md)
- awesome-skills/manim-skill, MIT — [LICENSE](https://raw.githubusercontent.com/awesome-skills/manim-skill/main/LICENSE)
- adithya-s-k/manim_skill, MIT — [LICENSE](https://raw.githubusercontent.com/adithya-s-k/manim_skill/main/LICENSE)
- vumichien/manim-skill, Apache-2.0 — [LICENSE](https://raw.githubusercontent.com/vumichien/manim-skill/main/LICENSE)
- affaan-m/everything-claude-code, MIT — [LICENSE](https://raw.githubusercontent.com/affaan-m/everything-claude-code/main/LICENSE)
- Win-Hao/code-video, MIT — [LICENSE](https://raw.githubusercontent.com/Win-Hao/code-video/main/LICENSE)
- VideoZero/skills, Apache-2.0 — [LICENSE](https://raw.githubusercontent.com/VideoZero/skills/main/LICENSE). Motion Canvas is MIT — [LICENSE](https://raw.githubusercontent.com/motion-canvas/motion-canvas/main/LICENSE)
- iart-ai/motion-skills, MIT — [LICENSE](https://raw.githubusercontent.com/iart-ai/motion-skills/master/LICENSE). Its local studio uses Remotion and GSAP and notes that larger companies need a Remotion licence — [iart-local README](https://raw.githubusercontent.com/iart-ai/motion-skills/master/packages/iart-local/README.md)
- AgriciDaniel/claude-shorts, MIT — [LICENSE](https://raw.githubusercontent.com/AgriciDaniel/claude-shorts/main/LICENSE); AgriciDaniel/claude-video, MIT — [LICENSE](https://raw.githubusercontent.com/AgriciDaniel/claude-video/main/LICENSE)
- Vincentwei1021/video-shotcraft, Apache-2.0, with separate audio and Remotion terms — [README](https://raw.githubusercontent.com/Vincentwei1021/video-shotcraft/main/README.md)
- browser-use/video-use, MIT — [LICENSE](https://raw.githubusercontent.com/browser-use/video-use/main/LICENSE)
- video-talkcraft is badged PolyForm Noncommercial — [README](https://raw.githubusercontent.com/Vincentwei1021/video-talkcraft/HEAD/README.md)
- oh-my-agent uses "MIT + NO CLAUDE License (MITNC-1.0)" — [LICENSE](https://raw.githubusercontent.com/first-fluke/oh-my-agent/main/LICENSE)
- wilwaldon README links an MIT LICENSE that returns 404 — [README](https://raw.githubusercontent.com/wilwaldon/Claude-Code-Video-Toolkit/main/README.md)
- Engine release dates: HyperFrames 0.10.78 on 27 Dec 2026 ([npm](https://registry.npmjs.org/hyperframes)); Remotion 4.0.551 on 21 Dec 2026 ([npm](https://registry.npmjs.org/remotion)); Manim 0.22.1 on 27 Oct 2026 ([PyPI](https://pypi.org/pypi/manim/json)); Motion Canvas 3.17.2 on 14 Dec 2024 ([npm](https://registry.npmjs.org/@motion-canvas/core)); Revideo 0.11.0 on 10 Jul 2026, MIT ([npm](https://registry.npmjs.org/@revideo/core))

### Inferences
- Motion Canvas's latest stable npm release is two years old, so it is a weaker base than HyperFrames, Remotion or Manim.

### Gaps
- Star counts and last-commit dates could not be read: github.com repository pages returned 403. "Well maintained" is therefore verified for the engines by release date, but not for most small skill repos.
- skills.sh is blocked, so install counts were not checked. Discovery used web search and may have missed skills.

## Q3. Which work fully locally with no paid API?

### Takeaway
HyperFrames, yusuke710/manim-skill and OpenMontage each document a local path that includes voice. HyperFrames' skill steers the agent to sign in to HeyGen first, so ask explicitly for local tools only.

| Skill | Fully local without a paid API? | What costs money or needs an account |
|---|---|---|
| HyperFrames | Yes: local render, Kokoro voice, whisper.cpp/Parakeet captions | HeyGen voices, avatars, cloud render. Free plan includes 3 min of Voice Turbo a month |
| yusuke710/manim-skill | Yes: Kokoro voice, no key | Nothing required |
| Hermes manim-video | Yes without voice | Its listed voices are ElevenLabs or Qwen3-TTS, optional |
| Other Manim skills | Rendering yes | vumichien defaults to gTTS (online); OpenAI/ElevenLabs optional |
| OpenMontage | Yes: Piper voice, subtitles, Remotion/HyperFrames/FFmpeg | AI images/video, premium voices, all optional |
| Remotion skills | Rendering and Whisper captions yes (GPU required for its documented transcriber) | No local voice checked |
| digitalsamba | Rendering yes; local voice only on Apple silicon | ElevenLabs is the default voice; open models run on a cloud GPU account (Modal gives $30/month free compute) |
| code-video | Yes | No voice or caption feature found |
| motion-skills | Code-only films yes | ElevenLabs for narration, Gemini for pictures |
| claude-shorts | Yes: faster-whisper, Remotion | NVIDIA GPU recommended |
| video-use | No | ElevenLabs key for transcription |

### Cited Findings
- `npx hyperframes tts` synthesises locally with Kokoro; the same file tells the agent to run a HeyGen sign-in check first — [tts.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/media-use/audio/references/tts.md)
- `--local-only` skips every network provider, and local Kokoro is "free, private, offline once cached" — [setup-providers.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/media-use/references/setup-providers.md)
- HeyGen free plan voice allowance and "Local tools only when asked" — [media-use SKILL.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/media-use/SKILL.md)
- HyperFrames needs Node.js 22.19+ and FFmpeg — [README](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md)
- Kokoro model and voices are Apache-2.0 and kokoro-onnx is MIT; the espeak-ng and phonemizer dependencies are GPL-3.0 — [kokoro-onnx on PyPI](https://pypi.org/pypi/kokoro-onnx/json)
- yusuke710 uses local Kokoro, "no API key needed" — [README](https://raw.githubusercontent.com/yusuke710/manim-skill/main/README.md)
- OpenMontage's zero-key set is Piper, open archives, Remotion, HyperFrames, FFmpeg and built-in subtitles — [README](https://raw.githubusercontent.com/calesthio/OpenMontage/main/README.md). `piper-tts` is GPL-3.0-or-later — [PyPI](https://pypi.org/pypi/piper-tts/json)
- digitalsamba voice providers, with ElevenLabs as default — [voiceover.md](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/docs/voiceover.md); cloud GPU costs — [README](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/README.md)
- Remotion's local Whisper transcription requires a compatible GPU — [transcribe-captions.md](https://raw.githubusercontent.com/remotion-dev/skills/main/skills/remotion-captions/transcribe-captions.md)
- vumichien voice options and gTTS default — [README](https://raw.githubusercontent.com/vumichien/manim-skill/main/README.md)
- video-use requires `ELEVENLABS_API_KEY` — [SKILL.md](https://raw.githubusercontent.com/browser-use/video-use/main/SKILL.md)

### Inferences
- GPL-licensed voice tools matter if you redistribute the software. They should not affect ordinary audio output, by the same output rule as above.

### Gaps
- Piper voice models have separate licences that were not checked. Check the chosen voice before commercial use.
- gTTS code is MIT, but Google's terms for commercial use of the generated speech were not checked.

## Q4. Can each produce a vertical 1080x1920 MP4 with narration and captions?

### Takeaway
HyperFrames is the only no-threshold option whose docs cover all three directly, including safe areas for Instagram Reels. Manim skills can do it with extra steps for burned-in captions.

| Skill | 1080x1920 | Narration | Captions |
|---|---|---|---|
| HyperFrames | Yes, documented | Yes, local or HeyGen | Yes, documented |
| OpenMontage | Yes, "Instagram Reels 1080x1920" profile | Yes, Piper or cloud | Yes, burned in |
| yusuke710/manim-skill | Size is set in script.py; 1080x1920 not explicitly named | Yes, Kokoro, on by default | Subtitle cues, not burned in |
| Hermes manim-video | Yes, `--resolution 1080,1920` | Optional, via ffmpeg | Subcaptions |
| Remotion skills | Engine accepts any width/height (inference from the motion-skills example); not separately documented in the files read | Needs a voice source | Yes, dedicated skill |
| digitalsamba | Yes, 9:16 cut-downs and vertical explainer template | Yes | Yes, local Whisper option |
| claude-shorts | Yes, 1080x1920 | Uses speech in the source video | Yes, 3 animated styles |
| code-video | Yes, portrait 1080x1920 | Only by supplying an audio file (`--audio`) | No caption feature found |
| motion-skills | 9:16 prompts shown | ElevenLabs key or your own audio | Yes, in explainer-video |
| video-shotcraft | Default output is 1920x1080 | Not its focus | Caption components |
| VideoZero | Not verified | Not verified | Not verified |

### Cited Findings
- HyperFrames vertical guide: "Made at 1080x1920 when the request or the platform says vertical", with a safe area clear on TikTok, Reels and Shorts (288 to 1248 px down, 120 to 888 px across, narrower lower down) and a `check` warning — [vertical.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/hyperframes/references/types/vertical.md)
- HyperFrames captions: portrait captions end no lower than y=1248. The default `small.en` model translates non-English speech into English, so pass `--model small --language <code>` — [captions.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/hyperframes/references/captions.md)
- HyperFrames defaults to 1920x1080 and adds no voiceover or captions unless asked — [SKILL.md](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/hyperframes/SKILL.md)
- OpenMontage platform profiles and subtitles — [README](https://raw.githubusercontent.com/calesthio/OpenMontage/main/README.md)
- yusuke710 workflow, configurable pixel size, and "Never burn subtitles in as text mobjects" — [SKILL.md](https://raw.githubusercontent.com/yusuke710/manim-skill/main/skills/manim-skill/SKILL.md)
- Hermes 9:16 command — [rendering.md](https://raw.githubusercontent.com/NousResearch/hermes-agent/main/skills/creative/manim-video/references/rendering.md)
- Changing pixels alone does not adapt a Manim scene to portrait; the layout must be recomposed — [awesome-skills README](https://raw.githubusercontent.com/awesome-skills/manim-skill/main/README.md)
- Remotion captions skill — [SKILL.md](https://raw.githubusercontent.com/remotion-dev/skills/main/skills/remotion-captions/SKILL.md)
- digitalsamba 9:16 cut-downs — [repurposing.md](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/docs/repurposing.md); local Whisper captions — [captions.md](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/docs/captions.md)
- claude-shorts renders 1080x1920 with animated captions — [README](https://raw.githubusercontent.com/AgriciDaniel/claude-shorts/main/README.md)
- code-video portrait 1080x1920 and `--audio` — [README](https://raw.githubusercontent.com/Win-Hao/code-video/main/README.md)

### Inferences
- Best fit for a free commercial Instagram Reel: HyperFrames official skills with local-only tools requested. Second choice for diagrams or maths: yusuke710/manim-skill. Remotion-based skills are fine for an individual or a business of up to 3 people.
- Manim subtitle cues are separate from the picture, so on-screen captions in a Reel would need an extra burn-in step.

### Gaps
- No skill was run, so output quality and setup on the user's machine are untested.
