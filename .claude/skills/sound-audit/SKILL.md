---
name: sound-audit
description: Check a generated voice line by line before it goes into a video - wrong or swallowed words, a stop in the middle of a word, a question that does not rise, a stressed word that is not stressed, clicks. Use after every new or edited voice line, together with voiceover-quality-gate.
---

# Sound audit

Run it on each line of the voice, without music, after every change to the voice. Fix and run again until it passes. Only then draw pictures or send anything.

`python scripts/audit.py lines.json` (needs faster-whisper, librosa, pyworld)

```json
[{"file": "line2.wav", "text": "you make it thicker, right?", "question": true},
 {"file": "line3.wav", "text": "Gustaf de Laval made his thinner.", "stress": ["his", "thinner"], "aliases": {"gustav": "gustaf"}}]
```

- **WORDS:** the line is transcribed without hints and compared with the text.
- **STOPS:** the line is split at each silence of 0.15 s or more. Each part is transcribed alone and must hold whole words.
- **TONE:** a question must rise; a stressed word must be higher in pitch than the rest of the line.
- **CLICKS:** jumps in the wave, starts or ends cut at full level.

Rules:
- Read what each part was heard as, even when the whole line looks right. A listener that hears the whole sentence guesses the missing sounds.
- A FAIL is looked into, never explained away. Use `aliases` only for another spelling of a word that is spoken correctly.
- NOT MEASURED is not a pass.
- It does not hear. It cannot judge whether a voice sounds natural or a name is said correctly. Say so, and ask a person to listen.

Tried on 31 Dec 2026: it fails a line cut inside "thicker" (heard "you make it think | go right") and passes the corrected line. The limits (silence, rise 1.25, stress 1.2, clicks) were set on this one voice. The click check has not been tried on a sound with a known click.
