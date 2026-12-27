# Choose free video skills for commercial reels

**Your current reel's main components are all free for commercial use: Three.js, the Kokoro voice, Poppins, FFmpeg and music made in your own code.** If you want a ready-made skill, start with **HyperFrames** or **Motion Reel**: both are free, run on your computer, make vertical video and set no company-size limit. Skills built on Remotion are also free if you work alone or in a business of up to 3 people. The biggest risk is usually not the skill but what it downloads: a voice, song or video model can ban commercial use even when the skill itself is free. For this reel, the main open item is Instagram's AI label, which the natural-sounding voice probably triggers. For Turkish you will need a different voice, because Kokoro does not list Turkish.

*Checked 27 December 2026. This is a plain reading of the licences, not legal advice. No skill was installed or tested.*

**How to read the evidence**
- **No mark:** read at source, meaning the licence file or the project's own documentation.
- **[Search only]:** the page was blocked here, so I saw only a search summary. Open the link before relying on it.
- **[Inference]:** my conclusion, not a statement in the licence.

## Final ranking: earlier list plus the 15 article repositories

Added 27 December 2026 from "15 Best GitHub Repositories to Turn Claude Code Into an AI Video Production Studio" (Vivek Naskar, 7 December 2026). The article itself says to check each licence before commercial use, so each repository's licence and README were read at source. Three of the 15 were already in this report: HyperFrames, claude-shorts and motion-skills.

**Best free picks for commercial reels** (no company-size limit, no paid service required)

| Rank | Pick | Use it for | Licence |
|---|---|---|---|
| 1 | [HyperFrames](https://github.com/heygen-com/hyperframes) | Making a whole reel | Apache-2.0 |
| 2 | [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) (kajisho5) | Cutting, captions, vertical crop, sound level, final checks | [MIT](https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/HEAD/LICENSE) |
| 3 | [Motion Reel](https://github.com/Aries-Spring/motion-reel) | 3D reels with music made in code | MIT |
| 4 | [motion-graphics](https://github.com/Barty-Bart/motion-graphics) (Barty-Bart) | Animated graphics, product explainers, sound effects | [MIT](https://raw.githubusercontent.com/Barty-Bart/motion-graphics/HEAD/LICENSE) |
| 5 | [threejs-skills](https://github.com/CloudAI-X/threejs-skills) (CloudAI-X) | Better Three.js code; a guide, not a video maker | [MIT](https://raw.githubusercontent.com/CloudAI-X/threejs-skills/HEAD/LICENSE) |
| Helper | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Captions from speech | [MIT](https://raw.githubusercontent.com/SYSTRAN/faster-whisper/HEAD/LICENSE) |

The order is a judgement from licences and documentation [Inference]. None was installed or tested.

**All 15 article repositories**

| # | Repository | Licence | Free for commercial reels? |
|---|---|---|---|
| 1 | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | [Unlicense](https://raw.githubusercontent.com/yt-dlp/yt-dlp/HEAD/LICENSE) | Tool: yes. Downloaded videos: only if you own them or have permission |
| 2 | [OpenAI Whisper](https://github.com/openai/whisper) | [MIT, code and models](https://raw.githubusercontent.com/openai/whisper/HEAD/README.md) | Yes. faster-whisper does the same job and says it is faster |
| 3 | [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | [MIT](https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/HEAD/LICENSE) | **Yes, top pick for editing.** No account or API key |
| 4 | [claude-ffmpeg-skill](https://github.com/ychoi-kr/claude-ffmpeg-skill) | [MIT](https://raw.githubusercontent.com/ychoi-kr/claude-ffmpeg-skill/HEAD/LICENSE) | Yes, but simpler than number 3 |
| 5 | [ghost-editor](https://github.com/kurbaitaev/ghost-editor) | [MIT](https://raw.githubusercontent.com/kurbaitaev/ghost-editor/HEAD/LICENSE) | Yes, with care: Apple silicon Macs, talking-head video. Its [Mixkit music](https://raw.githubusercontent.com/kurbaitaev/ghost-editor/HEAD/docs/THIRD_PARTY/audio.md) is fine for web and social video, not TV or radio. An optional check sends frames to Google |
| 6 | [claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | [MIT](https://raw.githubusercontent.com/AgriciDaniel/claude-shorts/HEAD/LICENSE) | Conditional: Remotion's company-size limit applies |
| 7 | [threejs-skills](https://github.com/CloudAI-X/threejs-skills) | [MIT](https://raw.githubusercontent.com/CloudAI-X/threejs-skills/HEAD/LICENSE) | **Yes.** Now targets Three.js 0.188, the version your reel uses |
| 8 | [Three.js Skill Package](https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package) (Impertio) | [MIT](https://raw.githubusercontent.com/Impertio-Studio/Three.js-Claude-Skill-Package/HEAD/LICENSE) | Yes, but written for older Three.js versions; choose number 7 |
| 9 | [motion-skills](https://github.com/iart-ai/motion-skills) | [MIT](https://raw.githubusercontent.com/iart-ai/motion-skills/HEAD/LICENSE) | Mixed: explainer-video, chart-animation and remotion-video use Remotion, so its limit applies. [javascript-animation](https://raw.githubusercontent.com/iart-ai/motion-skills/HEAD/skills/javascript-animation/SKILL.md) lists only Node, FFmpeg and a browser |
| 10 | [motion-graphics](https://github.com/Barty-Bart/motion-graphics) | [MIT](https://raw.githubusercontent.com/Barty-Bart/motion-graphics/HEAD/LICENSE) | **Yes.** Its [bundled sounds are CC0](https://raw.githubusercontent.com/Barty-Bart/motion-graphics/HEAD/skills/sound-effects/LICENSES.md); the default typing sound comes from Mixkit. The background-removal model's licence was not checked |
| 11 | [Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) | None found | **No.** README says ["All rights reserved"](https://raw.githubusercontent.com/mattypark/Motion-graphics-skill/HEAD/README.md) |
| 12 | [MotionClone](https://github.com/LPengYang/MotionClone) | None found | **No.** Research code, no permission granted, and it relies on other models with their own terms |
| 13 | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | [MIT](https://raw.githubusercontent.com/SYSTRAN/faster-whisper/HEAD/LICENSE) | **Yes, top pick for captions** |
| 14 | [hyperframes](https://github.com/heygen-com/hyperframes) | [Apache-2.0](https://raw.githubusercontent.com/heygen-com/hyperframes/HEAD/LICENSE) | **Yes, top pick overall** |
| 15 | [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | [CC0, the list only](https://raw.githubusercontent.com/zhuyansen/awesome-claude-video-skills/HEAD/LICENSE) | A directory, not a tool. Each listed project has its own licence |

## Safe to use: five skills with no company-size limit

| Skill | Good for | Licence | Watch for |
|---|---|---|---|
| **HyperFrames** | Best all-round choice: [vertical video laid out for Reels](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/hyperframes/references/types/vertical.md), voice, captions, [Three.js support](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md) | [Apache-2.0](https://raw.githubusercontent.com/heygen-com/hyperframes/main/LICENSE) | Say "local tools only", because it [checks for a HeyGen sign-in first](https://raw.githubusercontent.com/heygen-com/hyperframes/main/skills/media-use/audio/references/tts.md) |
| **Motion Reel** | Vertical reels with music and effects made on your computer; [optional 3D through Three.js](https://github.com/Aries-Spring/motion-reel/blob/main/README.md) | [MIT](https://github.com/Aries-Spring/motion-reel/blob/main/LICENSE) | Its separate voice add-on uses ElevenLabs (see "Avoid") |
| **animation-studio** | [Paper-cutout cartoons](https://github.com/i-afaqrashid/claude-animation-studio/blob/main/README.md), vertical, with music made in code | [MIT](https://github.com/i-afaqrashid/claude-animation-studio/blob/main/LICENSE) | Uses your computer's built-in voice; those voice terms were not checked |
| **manim-skill** (yusuke710) | Diagrams and maths, with a [local Kokoro voice](https://raw.githubusercontent.com/yusuke710/manim-skill/main/README.md) | [MIT](https://raw.githubusercontent.com/yusuke710/manim-skill/main/LICENSE) | On-screen captions need an extra step |
| **code-video** (Win-Hao) | [Vertical web-style animation](https://raw.githubusercontent.com/Win-Hao/code-video/main/README.md) | [MIT](https://raw.githubusercontent.com/Win-Hao/code-video/main/LICENSE) | You supply the audio; no caption feature found |

MIT and Apache-2.0 both allow commercial use. HyperFrames says it has ["no per-render fees or commercial-use thresholds"](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md). It often uses an animation tool called GSAP, which has its own licence. GSAP's summary says it is [free "even for commercial use"](https://raw.githubusercontent.com/greensock/GSAP/master/README.md), but I could not open the full licence.

### Your current project

| Part | Result |
|---|---|
| Three.js | [MIT](https://raw.githubusercontent.com/mrdoob/three.js/dev/LICENSE): safe |
| Kokoro voice | [Voice model and voices are Apache-2.0](https://raw.githubusercontent.com/thewh1teagle/kokoro-onnx/main/README.md): safe. This rests on the project's own pages; the separate model page was blocked |
| Poppins | [Open Font License](https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/OFL.txt): safe. The licence's FAQ names ["video titling"](https://raw.githubusercontent.com/silnrsi/font-gentium/master/OFL-FAQ.txt) as an allowed use, with no credit needed |
| FFmpeg | [Free software](https://raw.githubusercontent.com/FFmpeg/FFmpeg/master/LICENSE.md): safe as a tool. Video-format patents were not researched |
| Music and effects made in code | No third-party recording to license, provided the tune is original [Inference] |

Kokoro and FFmpeg rely on some parts under a stricter "share your code" licence (GPL). That licence covers a program's output [only if the output itself contains the covered work](https://raw.githubusercontent.com/espeak-ng/espeak-ng/master/COPYING). A normal reel should therefore be unaffected; the duties would matter if you gave the software itself to others [Inference].

## Free with conditions: check these before use

**Skills**
- **Remotion and skills built on it:** free, including commercial videos, for [individuals, businesses with up to 3 employees and non-profits](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md). Larger companies must pay. This also applies to [claude-shorts](https://raw.githubusercontent.com/AgriciDaniel/claude-shorts/main/README.md), the Remotion-based parts of [motion-skills](https://raw.githubusercontent.com/iart-ai/motion-skills/master/packages/iart-local/README.md) and [digitalsamba's toolkit](https://raw.githubusercontent.com/digitalsamba/claude-code-video-toolkit/main/.claude/skills/remotion/SKILL.md). Remotion's [official skills](https://github.com/remotion-dev/skills) have no licence file of their own, so do not redistribute them.
- **video-shotcraft:** the Remotion limit applies. Replace its bundled sounds, because [some have unknown origins](https://github.com/Vincentwei1021/video-shotcraft/blob/main/template/public/audio/ATTRIBUTION.md).
- **OpenMontage:** its [AGPL licence](https://raw.githubusercontent.com/calesthio/OpenMontage/main/LICENSE) should not reach ordinary videos you make privately [Inference]. The Remotion limit applies when it uses Remotion.

**Voices**
- **Piper:** use only voices on its [commercial-use list](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md), such as `en_US-joe-medium`. Download a fresh copy, because older files with the same name may not qualify.
- **Chatterbox:** [MIT](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/LICENSE), but [no longer maintained](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/README.md), and it puts an inaudible watermark in the audio. Get permission before copying anyone's voice.

**Turkish**
- Kokoro's [language list](https://raw.githubusercontent.com/hexgrad/kokoro/main/README.md) and Piper's [commercial-use list](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md) contain no Turkish.
- Chatterbox [does support Turkish](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/README.md). It is the only free Turkish AI voice found here with a commercial-friendly licence. I did not test its quality or open its separate model page.
- Recording the narration yourself is the simplest option for rights.

**Music and sound**
- **ACE-Step 1.5** (AI music): [MIT](https://raw.githubusercontent.com/ace-step/ACE-Step-1.5/main/LICENSE), but its makers [ask you to check originality and disclose AI use](https://raw.githubusercontent.com/ace-step/ACE-Step-1.5/main/README.md).
- **Meta Sound Collection:** commercial use is allowed, but [only on Meta's apps](https://www.facebook.com/sound/collection/terms/) [Search only]. Do not use it in a version you will also post to TikTok or YouTube.
- **Pixabay:** allowed inside a video, but [some tracks can trigger copyright claims](https://pixabay.com/service/faq/) [Search only]. Keep the download certificate.
- **Freesound:** terms [differ for each file](https://app.cinevva.com/guides/free-sound-effects-music) [Search only]. Choose files marked CC0.

**AI video clips**
- **Wan 2.1 and 2.2:** [Apache-2.0, with no claim on your videos](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/README.md), but they need a strong graphics card. Your Three.js method does not need them.
- **LTX-2:** free below [$10 million annual revenue](https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x), and you must clearly say the content is machine-made.

## Avoid these for a free commercial reel

| Item | Why |
|---|---|
| video-talkcraft | [Non-commercial licence](https://raw.githubusercontent.com/Vincentwei1021/video-talkcraft/HEAD/README.md) |
| oh-my-agent (`oma-video`) | Its ["No Claude" licence](https://raw.githubusercontent.com/first-fluke/oh-my-agent/main/LICENSE) makes it a poor fit for Claude Code |
| motion-graphics-skill (mattypark), Claude-Code-Video-Toolkit (wilwaldon) | No licence file found; the second [says MIT but links to a missing file](https://raw.githubusercontent.com/wilwaldon/Claude-Code-Video-Toolkit/main/README.md) |
| ElevenLabs free plan, including through motion-reel-voice | [No commercial rights, even with credit](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) [Search only] |
| XTTS voice | The free option is [non-commercial](https://raw.githubusercontent.com/coqui-ai/TTS/dev/TTS/utils/manage.py) |
| F5-TTS and Meta MMS voices | Voice models are non-commercial ([F5-TTS](https://raw.githubusercontent.com/SWivid/F5-TTS/main/README.md), [MMS](https://raw.githubusercontent.com/facebookresearch/fairseq/main/examples/mms/README.md)) |
| Piper `lessac` and `ryan` voices | [Not cleared for commercial use](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/COMMERCIAL_USE.md) |
| MusicGen | [Music model is non-commercial](https://raw.githubusercontent.com/facebookresearch/audiocraft/main/README.md) |
| HunyuanVideo | [Its licence excludes the EU, UK and South Korea](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/LICENSE), including showing its videos there |
| Instagram's popular-song library | [Commercial use is prohibited without a licence](https://www.facebook.com/legal/music_guidelines) [Search only] |

Three services in Claude's plugin directory are also poor choices if you want free tools. **ManyMotions** [needs paid access to generate video](https://github.com/ClipWave-io/clipwave-plugins/blob/main/ai-video-editor/README.md). **MegaScenes** [charges credits](https://github.com/megascenes-app/claude-plugins/blob/main/README.md). **Impractical Motion** has a [free weekly allowance](https://registry.npmjs.org/@impractical-ai/motion/-/motion-0.1.24.tgz), but I could not find its commercial-use terms.

## Checklist before you post

1. **List every ingredient:** skill, voice, music, sounds, font, images and clips.
2. **Check the voice or model licence,** not only the skill's licence.
3. **Save a copy of each licence** with the date and version. Terms change.
4. **Give credit** for anything marked "CC BY". Skip anything marked "NC" (non-commercial).
5. **Turn on Instagram's AI label.** Meta reportedly requires it for [realistic-sounding AI audio](https://help.instagram.com/761121959519495) [Search only]. Cartoon visuals are exempt, but your voice probably still counts [Inference]. Unlabelled realistic AI posts reportedly [lose recommendations](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) [Search only].
6. **Do not reuse other people's logos, footage, characters or voices.** A free software licence does not cover them.

## Conclusion

You do not need to change tools for the English reel: keep the current setup, turn on the AI label and save the licences. Try HyperFrames or Motion Reel only if you want a faster repeatable process. Decide on the Turkish voice before writing that version, because it is the one part of your setup that cannot simply carry over.
