---
name: music-check
description: Rates music and sound with a listening model and measures loudness, tempo and tone, so options can be compared with evidence when Claude can't hear. Use when choosing or making background music, comparing soundtracks, checking a mix, or when the user says music sounds bad.
---

# Music check

Claude can't hear. This skill gives scores and measurements, not a verdict. The user's ear decides.

## Set up
```
python3 -m venv .music-check
.music-check/bin/pip install -r .claude/skills/music-check/requirements.txt
```
Needs ffmpeg and access to huggingface.co. The model downloads on the first run.

## Run
```
.music-check/bin/python .claude/skills/music-check/scripts/check.py a.wav b.mp3 film.mp4
```
Pass the music without the voice when comparing tracks. Four 10-second parts of each file are scored.

| Column | Meaning |
|---|---|
| CE | how enjoyable it is predicted to be |
| CU | how usable it is predicted to be |
| PC | how rich the arrangement is (not a quality score) |
| PQ | how clean the recording is |
| LUFS, peak | loudness and highest level |
| BPM | estimated tempo, which can be half or double the real one |

## Rules
- Compare tracks with each other. Don't treat a score as proof that music is good: in the first test, music the user disliked still scored 8.4 for PQ.
- Small gaps (under about 0.3) mean nothing. This is a rule of thumb, not a measured limit.
- For films, prefer real recorded music over music made in code. Follow the `sound-effects` skill for sources and licence checks.
- Always give the user clips to listen to, and never say that something sounds good.

## Licences
The rating model is Meta's Audiobox Aesthetics (CC BY 4.0, https://github.com/facebookresearch/audiobox-aesthetics). librosa is ISC.
