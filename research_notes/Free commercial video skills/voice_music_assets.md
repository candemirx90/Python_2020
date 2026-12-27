# Voice, music, fonts, 3D, encoder and AI clips: licences for a commercial Instagram reel

Checked 27 December 2026. Information only, not legal advice.

Evidence tags used below:
- **[READ]** = the licence/README/doc was opened at source (raw.githubusercontent.com, PyPI or npm metadata).
- **[SEARCH ONLY]** = seen only through search-result excerpts because the host is blocked here (huggingface.co, help.instagram.com, facebook.com, pixabay.com, gnu.org, creativecommons.org). Treat as unverified at source.

## What do the licences say for voice, 3D, font and encoder components?

### Takeaway
Safest set: Kokoro (Apache-2.0 weights) or a Piper voice from Piper's own "commercial use" list, three.js (MIT), Poppins (OFL), and FFmpeg/x264 used as a tool. Avoid XTTS and F5-TTS official weights: their code is open but the weights are non-commercial.

### Cited Findings

**Kokoro**
- Code: Apache-2.0 [READ] — [hexgrad/kokoro LICENSE](https://raw.githubusercontent.com/hexgrad/kokoro/main/LICENSE)
- Weights: the README says "With Apache-licensed weights, Kokoro can be deployed anywhere from production environments to personal projects" [READ] — [hexgrad/kokoro README](https://raw.githubusercontent.com/hexgrad/kokoro/main/README.md)
- kokoro-onnx states its split as: "kokoro-onnx: MIT; kokoro model and voices: Apache 2.0; espeak-ng and phonemizer (dependencies): GPL 3.0" [READ] — [kokoro-onnx README](https://raw.githubusercontent.com/thewh1teagle/kokoro-onnx/main/README.md); [LICENSE (MIT)](https://raw.githubusercontent.com/thewh1teagle/kokoro-onnx/main/LICENSE)
- The GPL parts are hard dependencies of kokoro-onnx 0.7.0 (uploaded 26 Dec 2026): `espeakng-loader>=0.2.4` and `phonemizer>=3.4.0` [READ] — [PyPI metadata](https://pypi.org/pypi/kokoro-onnx/json)
- The original `kokoro` package also pulls GPL code: it needs `misaki[en]`, whose `en` extra needs `espeakng-loader` and `phonemizer-fork` (GPLv3+) [READ] — [misaki on PyPI](https://pypi.org/pypi/misaki/json); [phonemizer-fork on PyPI](https://pypi.org/pypi/phonemizer-fork/json)

**Does the GPL dependency affect the generated audio?**
- espeak-ng ships the GPLv3 text, which says: "The output from running a covered work is covered by this License only if the output, given its content, constitutes a covered work", and it "affirms your unlimited permission to run the unmodified Program" [READ] — [espeak-ng COPYING](https://raw.githubusercontent.com/espeak-ng/espeak-ng/master/COPYING)
- phonemizer is GPLv3 [READ] — [phonemizer LICENSE](https://raw.githubusercontent.com/bootphon/phonemizer/master/LICENSE)

**Piper**
- The old MIT repo rhasspy/piper now contains only "Development has moved: https://github.com/OHF-Voice/piper1-gpl" [READ] — [old README](https://raw.githubusercontent.com/rhasspy/piper/master/README.md)
- The maintained engine is GPL-3.0-or-later; piper-tts 1.9.2 was released 15 Dec 2026 [READ] — [PyPI](https://pypi.org/pypi/piper-tts/json); [COPYING](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/COPYING). The README says the project is looking for maintainers — [README](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/README.md)
- Piper "makes no license grant of its own over voice models"; rights depend on each voice's training data. The `License` line in a `MODEL_CARD` covers only that voice's own dataset, not the voice it was fine-tuned from [READ] — [LICENSING.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/LICENSING.md)
- Trap: `en_US-lessac-medium` was trained on a corpus that, per Piper, "excludes commercial use of the resulting synthesis", and a large share of Piper voices descend from it [READ] — [LICENSING.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/LICENSING.md)
- Piper publishes a list of voices whose whole training chain permits commercial use. Examples: `en_US-joe-medium` and `en_US-mike-medium` (CC0), `en_US-ljspeech-high`, `en_US-kristin-medium`, `en_US-norman-medium`, `en_GB-cori-high` (public domain), `en_GB-alba-medium` (CC BY 4.0, credit needed) [READ] — [COMMERCIAL_USE.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md)
- Not on that list: lessac, ryan, hfc_female, hfc_male, semaine (restrictive or non-commercial), amy, danny, arctic (undocumented), alan (all rights reserved) [READ] — [COMMERCIAL_USE.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md)
- Many voices were retrained in late 2026 under the same file name. An older download "does not qualify", so check the `Training` line of your own copy [READ] — [COMMERCIAL_USE.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md)
- No Turkish voice appears in the commercial-use list read on this date [READ] — [COMMERCIAL_USE.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md)

**Chatterbox**
- MIT [READ] — [LICENSE](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/LICENSE)
- "As of August 2026, Chatterbox is retired research and is no longer maintained"; the code stays public under MIT with no support [READ] — [README](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/README.md)
- Every generated file carries an imperceptible PerTh watermark designed to survive MP3 compression and editing [READ] — [README](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/README.md)

**Coqui XTTS**
- Library code: MPL-2.0 [READ] — [LICENSE](https://raw.githubusercontent.com/coqui-ai/TTS/dev/LICENSE.txt). A community fork is still released (coqui-tts 0.29.0, 17 Dec 2026, MPL-2.0) [READ] — [PyPI](https://pypi.org/pypi/coqui-tts/json)
- XTTS weights: tagged `CPML`. The software asks the user to confirm either a purchased commercial licence or "the terms of the non-commercial CPML" [READ] — [manage.py](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/utils/manage.py); [.models.json](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/.models.json)
- The CPML text "allows only non-commercial use of a machine learning model and its outputs", so it reaches the audio itself [SEARCH ONLY] — [XTTS-v1 LICENSE](https://huggingface.co/coqui/XTTS-v1/raw/main/LICENSE)
- Users report no reply when asking to buy a commercial licence [SEARCH ONLY, community posts] — [HF discussion](https://huggingface.co/coqui/XTTS-v2/discussions/70)
- Other models in the same library carry mixed licences, including Apache 2.0, MIT, MPL, CC BY-SA and CC BY-NC-ND [READ] — [.models.json](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/.models.json)

**F5-TTS**
- "Our code is released under MIT License. The pre-trained models are licensed under the CC-BY-NC license due to the training data Emilia" [READ] — [README](https://raw.githubusercontent.com/SWivid/F5-TTS/main/README.md)

**Other voice models with non-commercial weights**
- Meta MMS (code and weights): CC-BY-NC 4.0 [READ] — [MMS README](https://raw.githubusercontent.com/facebookresearch/fairseq/main/examples/mms/README.md)

**three.js**
- MIT [READ] — [LICENSE](https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE); npm 0.188.0 says MIT — [npm](https://registry.npmjs.org/three/latest)

**Poppins**
- SIL OFL 1.1. Fonts may be used, embedded and redistributed but not sold by themselves; the OFL requirement "does not apply to any document created using the fonts" [READ] — [Poppins OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/OFL.txt)
- The OFL FAQ names "video titling" as an allowed use, says you stay the copyright holder of the artwork, and says acknowledgement is not required [READ, copy shipped in SIL's Gentium repo] — [OFL-FAQ](https://raw.githubusercontent.com/silnrsi/font-gentium/master/OFL-FAQ.txt)

**FFmpeg / x264**
- FFmpeg is LGPL v2.1+ by default; with `--enable-gpl` parts it becomes GPL v2+ [READ] — [FFmpeg LICENSE.md](https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/LICENSE.md)
- x264 is GPL v2 or later, with a separate commercial licence on offer [READ] — [x264.h](https://raw.githubusercontent.com/mirror/x264/master/x264.h)
- GPLv2 text: "the output from the Program is covered only if its contents constitute a work based on the Program" [READ] — [x264 COPYING](https://raw.githubusercontent.com/mirror/x264/master/COPYING)

**Remotion (often used by video skills)**
- Not open source in the usual sense. Free, including commercial video, for individuals, for-profits with up to 3 employees, and non-profits; larger for-profits need a paid Company License [READ] — [Remotion LICENSE](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)

### Inferences
- Speech audio or an MP4 does not normally contain the GPL program's code, so by the GPL's own output clause the GPL should not attach to the reel. Its duties apply if you distribute the software itself, for example by bundling kokoro-onnx + espeak-ng, Piper or a GPL FFmpeg into an app or a skill package.
- MIT, Apache and OFL notices matter when you ship the code, weights or font file, not when you post a rendered video.
- Voice cloning adds a separate problem that no software licence solves: you need the consent of the person whose voice is copied.

### Gaps
- The Kokoro-82M model card and VOICES.md on Hugging Face were not opened (host blocked). The weight and voice licence rests on the two GitHub READMEs.
- Chatterbox weights: the repo is MIT, but the Hugging Face model card was not opened.
- H.264/AAC patent licensing was not researched. The licences above are copyright licences.
- PyPI lists no licence for `espeakng-loader`.

## Which open video-generation models allow free commercial use, and which need a GPU?

### Takeaway
Wan 2.1 and 2.2 are the clearest choice: Apache-2.0 models and no claim on outputs. LTX-2.x is free under $10M annual revenue but has disclosure and use rules. HunyuanVideo is not licensed for the EU, UK or South Korea, including its output. All are impractical without a GPU.

### Cited Findings

**Wan 2.1 / 2.2**
- "The models in this repository are licensed under the Apache 2.0 License. We claim no rights over the your generated contents" [READ] — [Wan2.2 README](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/README.md); [Wan2.1 README](https://raw.githubusercontent.com/Wan-Video/Wan2.1/main/README.md)
- Hardware: Wan2.1 T2V-1.3B needs 8.19 GB VRAM and takes about 4 minutes for a 5-second 480P clip on an RTX 4090 — [Wan2.1 README](https://raw.githubusercontent.com/Wan-Video/Wan2.1/main/README.md). Wan2.2 TI2V-5B needs at least 24 GB with offloading; the listed 14B commands need at least 80 GB — [Wan2.2 README](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/README.md) [READ]
- Later flagships (2.5, 2.6, 2.7, 3.0) are reported as closed/API-only [SEARCH ONLY] — [HowAIWorks](https://howaiworks.ai/blog/alibaba-wan-open-weights-stopped-at-2-2), [Atlas Cloud](https://www.atlascloud.ai/blog/tips/is-wan-3.0-open-source); contradicted by [Flowith](https://flowith.io/blog/wan-2-6-3-0-faq-model-architecture-hardware-commercial-license-fine-tuning), which claims Apache open weights for 2.6 and 3.0

**LTX (Lightricks)**
- Code is Apache-2.0, but "The LTX models are not part of that". LTX-2.5 uses the LTX-2.x Community License and LTX-2.3 the LTX-2 Community License [READ] — [LTX-2 README](https://raw.githubusercontent.com/Lightricks/LTX-2/main/README.md)
- Royalty-free for any purpose, except that entities (counted with affiliates) with annual revenue of at least $10,000,000 need a paid licence for commercial use [READ] — [LICENSE-2_x, amended 11 Nov 2026](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x); same threshold in [LICENSE-2](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2)
- "Licensor claims no rights in the Output", but use rules cover outputs. You may not publish content "without expressly and intelligibly disclaiming that the information and/or content is machine generated", and you may not remove watermark or provenance features [READ] — [LICENSE-2_x, s.5, s.6 and Attachment A(5), (19)](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x)
- Older LTX-Video (0.9.x): the README records a "New license for commercial use (OpenRail-M)" from v0.9.5 [READ README only; the weight licence is on Hugging Face and was not opened] — [LTX-Video README](https://raw.githubusercontent.com/Lightricks/LTX-Video/main/README.md). The same README reports a run on an RTX 4060 with 8 GB VRAM and macOS MPS support.

**HunyuanVideo and HunyuanVideo-1.5 (Tencent)**
- The licence "does not apply in the European Union, United Kingdom and South Korea" [READ] — [HunyuanVideo LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo/main/LICENSE.txt); [HunyuanVideo-1.5 LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/LICENSE)
- Section 5(c): "You must not use, reproduce, modify, distribute, or display the Tencent Hunyuan Works, Output or results … outside the Territory" [READ] — [same LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/LICENSE)
- Within the territory it is royalty-free; over 100 million monthly active users needs a separate licence. Tencent claims no rights in outputs [READ] — [same LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo/main/LICENSE.txt)
- GPU memory: 60 GB for 720p on HunyuanVideo — [README](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo/main/README.md); 14 GB minimum with offloading on 1.5 — [README](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/README.md) [READ]

**CogVideoX**
- The 2B model is Apache-2.0 — [README](https://raw.githubusercontent.com/THUDM/CogVideo/main/README.md). Models under the CogVideoX License (5B) need registration for a free basic commercial licence, capped at 1 million visits per month [READ] — [MODEL_LICENSE](https://raw.githubusercontent.com/THUDM/CogVideo/main/MODEL_LICENSE)

### Inferences
- An Instagram reel is shown worldwide, so HunyuanVideo clips are a poor fit: display in the EU, UK or South Korea appears to fall outside the licence.
- For LTX clips, add a visible "AI-generated" statement in the reel or caption. An AI label alone may not be enough to meet the licence wording.
- No model here documents a practical CPU-only route, and all publish GPU memory figures. This session's machine has 4 CPU cores, 15 GB RAM and no NVIDIA device (checked locally), so none is realistic here. three.js + FFmpeg rendering does not need a video model.
- Hosted APIs (for example Wan 3.0) follow the provider's terms, not the open-weight licence.

### Gaps
- Mochi 1 was not verified (licence URL returned 404).
- The Wan 2.5+ status is unconfirmed at a primary source.
- LTX's Acceptable Use Policy PDF, which the licence incorporates, was not opened.

## Which music and sound sources are cleared, and what does Instagram say?

### Takeaway
Best options: ACE-Step 1.5 (MIT) for generated music, CC0 sounds such as Kenney's, sounds you synthesise in code, or Meta Sound Collection inside Meta's apps. Do not use the trending licensed library for promotional reels. A realistic AI voiceover needs Instagram's AI label.

### Cited Findings

**Generated music**
- ACE-Step 1.5: MIT, copyright 2026 [READ] — [LICENSE](https://raw.githubusercontent.com/ace-step/ACE-Step-1.5/main/LICENSE). The original ACE-Step is Apache-2.0 [READ] — [LICENSE](https://raw.githubusercontent.com/ace-step/ACE-Step/main/LICENSE)
- Its disclaimer warns of "unintentional copyright infringement due to stylistic similarity" and asks users to verify originality and "clearly disclose AI involvement" [READ] — [README](https://raw.githubusercontent.com/ace-step/ACE-Step-1.5/main/README.md)
- It runs in under 4 GB VRAM; a CUDA GPU is recommended, and CPU is listed as supported [READ] — [README](https://raw.githubusercontent.com/ace-step/ACE-Step-1.5/main/README.md)
- Trap: the separate ACE Music V1 Flash model has Apache code, but its weights use its own Community License [READ README; licence itself not opened] — [Flash README](https://raw.githubusercontent.com/ACE-Music/ACE-Music-V1-Flash/main/README.md)
- MusicGen / AudioCraft: MIT code, CC-BY-NC 4.0 weights, so not for commercial reels [READ] — [AudioCraft README](https://raw.githubusercontent.com/facebookresearch/audiocraft/main/README.md)
- YuE2: weights are CC BY-NC 4.0, with an added permission (16 Sep 2026) letting individual creators monetise outputs free; companies need a commercial licence [READ] — [MODEL_LICENSE](https://raw.githubusercontent.com/multimodal-art-projection/YuE/main/MODEL_LICENSE)

**CC0 and free libraries**
- Kenney's own starter kits state that included sound effects are CC0 [READ] — [KenneyNL README](https://raw.githubusercontent.com/KenneyNL/Starter-Kit-3D-Platformer/main/README.md). That all Kenney audio packs are CC0 is reported by a guide [SEARCH ONLY] — [Cinevva guide](https://app.cinevva.com/guides/free-sound-effects-music)
- Freesound licences are set per file (CC0, CC BY or CC BY-NC), so filter for CC0 [SEARCH ONLY] — [Cinevva guide](https://app.cinevva.com/guides/free-sound-effects-music)
- Pixabay allows music in commercial video as part of a larger work, but not standalone resale. Some tracks are registered with Content ID and can trigger claims even when used legally; Pixabay suggests keeping the download certificate [SEARCH ONLY] — [Pixabay FAQ](https://pixabay.com/service/faq/), [licence summary](https://pixabay.com/service/license-summary/)

**Instagram and music**
- "Certain business accounts and certain types of posts" have no access to the licensed library, to keep licensed music out of commercial use [SEARCH ONLY] — [Instagram Help](https://help.instagram.com/ipad-app/402084904469945)
- Meta's Music Guidelines: use of music "for commercial or non-personal purposes in particular is prohibited unless you have obtained appropriate licenses" [SEARCH ONLY] — [Music Guidelines](https://www.facebook.com/legal/music_guidelines)
- Meta Sound Collection: a non-exclusive, royalty-free licence for "commercial or non-commercial purposes", but only in content on Meta products [SEARCH ONLY] — [Sound Collection terms](https://www.facebook.com/sound/collection/terms/)

**Instagram and AI labels**
- Meta requires a label on content with photorealistic video or realistic-sounding audio that was digitally generated or altered. A reel narrated with a realistic AI voiceover is a named example; cartoon-style content is exempt [SEARCH ONLY] — [Instagram Help 761121959519495](https://help.instagram.com/761121959519495)
- From 2 December 2026 the rule was extended to photorealistic images, and unlabelled realistic AI posts become ineligible for recommendations [SEARCH ONLY] — [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), [PetaPixel](https://petapixel.com/2026/12/03/ai-generated-photos-that-look-real-now-require-a-label-on-instagram/)
- Reports say adding the label does not itself reduce reach [SEARCH ONLY] — [Digital Trends](https://www.digitaltrends.com/social-media/instagram-unlabeled-ai-posts-recommendations/)

### Inferences
- A comic-style reel with a natural-sounding AI voice still appears to need the label, because the audio is judged separately from the drawing style.
- The music rule follows the purpose of the post, so switching account type does not make a promotional reel cleared.
- Sound Collection music should not be baked into a master file that will also go to TikTok, YouTube or a website.
- Tones and effects synthesised in your own code (for example with FFmpeg or NumPy) avoid third-party recording rights.

### Gaps
- No Meta, Pixabay, Freesound or Kenney web page could be opened; current full wording needs a manual check.
- ACE-Step weight licences on Hugging Face were not opened; the repo licence says "this project".
- Whether purely AI-generated music or video is itself copyrightable was not researched.

## What are the common traps that make a "free" skill's output not commercially usable?

### Takeaway
A skill's own MIT or Apache licence covers only its instructions and scripts. Each model, voice, song, font and clip it downloads has its own terms, and those decide whether the reel can be used commercially.

### Cited Findings
- Open code, non-commercial weights: F5-TTS — [README](https://raw.githubusercontent.com/SWivid/F5-TTS/main/README.md); AudioCraft/MusicGen — [README](https://raw.githubusercontent.com/facebookresearch/audiocraft/main/README.md); XTTS — [manage.py](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/utils/manage.py) [READ]
- Silent acceptance: setting `COQUI_TOS_AGREED=1` skips the XTTS licence prompt, so a script can accept non-commercial terms without the user noticing [READ] — [manage.py](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/utils/manage.py)
- Hidden ancestry: a Piper voice with an open dataset can still descend from a restricted base voice [READ] — [LICENSING.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/LICENSING.md)
- Size limits: Remotion (more than 3 employees) — [LICENSE](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md); LTX-2.x ($10M revenue) — [LICENSE-2_x](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x); YuE2 (individuals only) — [MODEL_LICENSE](https://raw.githubusercontent.com/multimodal-art-projection/YuE/main/MODEL_LICENSE) [READ]
- Territory limits: HunyuanVideo [READ] — [LICENSE](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/LICENSE)
- Platform-only rights: Meta Sound Collection [SEARCH ONLY] — [terms](https://www.facebook.com/sound/collection/terms/)
- Licences change: Fish Speech now uses a Fish Audio Community License dated 13 Oct 2026 [READ heading and introduction only] — [LICENSE](https://raw.githubusercontent.com/fishaudio/fish-speech/main/LICENSE)

### Inferences
- Quick check per reel: list every voice, model, track, sound, font and clip; save each licence with the date and version; confirm the weight licence as well as the code licence; credit any CC BY item; add the AI label.
- "Royalty-free" or "no copyright" does not by itself mean commercial use is allowed or that automated claims will not happen.

### Gaps
- Individual skills were outside this scope, so no skill's downloads were audited here.
