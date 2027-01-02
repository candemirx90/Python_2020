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

- **Model:** `tiny`, `base`, `small` (this script's default), `medium`, `large-v3`, `turbo`. `turbo` is an optimized `large-v3`: faster, with minimal loss of accuracy. [1]
- **Language:** leave `--language` out to detect it. Accuracy varies widely by language [1], so compare two models on a short part when the result matters.
- **Translation:** `--translate` gives English. Not with `turbo`, which isn't trained for it; OpenAI advises `medium` or `large` for the best translation. [1]
- **Check the result:** Whisper can write words that were never said, repeat itself, and do worse in some languages and accents. [2] Read the text, point out doubtful words, and don't present it as verified.
- **Consent:** OpenAI cautions against transcribing recordings of people made without their consent. [2]
- **Network:** the model downloads from Hugging Face on the first run. [3] In a cloud session the environment must allow `huggingface.co` and the download host it redirects to (`us.aws.cdn.hf.co` in this project's environment).

## Sources

This skill was written for this project; it is not an official OpenAI skill. The script uses faster-whisper, a reimplementation of Whisper (MIT) [3]; Whisper's code is MIT too [1].

1. OpenAI Whisper README: https://github.com/openai/whisper
2. OpenAI model card: https://github.com/openai/whisper/blob/main/model-card.md
3. faster-whisper README: https://github.com/SYSTRAN/faster-whisper

From this project, not from those sources: `small` as the default, and the `av<19` limit in the script (faster-whisper 1.2.1 failed with av 19).
