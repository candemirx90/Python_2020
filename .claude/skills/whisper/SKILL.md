---
name: whisper
description: Turns speech in an audio or video file into text, SRT subtitles and word-by-word timings with OpenAI's Whisper models, offline and free. Use when the user asks to transcribe, make subtitles or captions, find when a word is said, or translate speech to English ("yazıya dök", "altyazı çıkar", "deşifre et").
---

# Whisper

`<skill>` is the folder this SKILL.md is in. Needs [uv](https://docs.astral.sh/uv/), which installs the rest on the first run.

```
uv run <skill>/scripts/transcribe.py FILE --language tr --model small --out DIR
```

| Output | Use |
|---|---|
| `NAME.txt` | plain text |
| `NAME.srt` | subtitles |
| `NAME.words.json` | start and end second of each word, for captions in step with the voice |

- **Model:** `tiny`, `base`, `small` (default), `medium`, `large-v3`. Larger is slower and usually more accurate. Prefer `small` or larger for Turkish.
- **Language:** leave `--language` out to detect it. `--translate` translates to English only.
- **Network:** the model downloads from `huggingface.co` on the first run. In a cloud session the environment must allow that host and `us.aws.cdn.hf.co`; set `HF_HUB_DISABLE_XET=1` if the download stalls.
- **Check the result:** Whisper can mishear names, numbers and technical terms, and can invent text in silence or music. Read the text, point out doubtful words, and don't present it as verified.

Runs through [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (MIT) with models converted from [openai/whisper](https://github.com/openai/whisper) (MIT).
