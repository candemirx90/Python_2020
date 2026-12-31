# /// script
# requires-python = ">=3.10"
# dependencies = ["faster-whisper", "av<19"]
# ///
"""Transcribe audio or video with Whisper. Writes NAME.txt, NAME.srt and NAME.words.json.

uv run transcribe.py FILE [--model small] [--language tr] [--translate] [--out DIR]
"""
import argparse
import json
from pathlib import Path

from faster_whisper import WhisperModel


def stamp(seconds: float) -> str:
    ms = round(seconds * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


a = argparse.ArgumentParser(description=__doc__)
a.add_argument("file", type=Path)
a.add_argument("--model", default="small")
a.add_argument("--language", help="e.g. tr or en; detected when left out")
a.add_argument("--translate", action="store_true", help="translate to English")
a.add_argument("--out", type=Path, default=Path("."))
a = a.parse_args()
if not a.file.is_file():
    raise SystemExit(f"error: {a.file} not found")

if a.translate and "turbo" in a.model:
    raise SystemExit("error: turbo cannot translate; use --model medium or large-v3")

model = WhisperModel(a.model, device="cpu", compute_type="int8")
segments, info = model.transcribe(str(a.file), language=a.language, word_timestamps=True,
                                  task="translate" if a.translate else "transcribe")
segments = list(segments)
a.out.mkdir(parents=True, exist_ok=True)
base = a.out / a.file.stem
Path(f"{base}.txt").write_text("\n".join(s.text.strip() for s in segments) + "\n", encoding="utf-8")
Path(f"{base}.srt").write_text("\n".join(
    f"{i}\n{stamp(s.start)} --> {stamp(s.end)}\n{s.text.strip()}\n" for i, s in enumerate(segments, 1)), encoding="utf-8")
Path(f"{base}.words.json").write_text(json.dumps(
    [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for s in segments for w in s.words or []],
    ensure_ascii=False, indent=1), encoding="utf-8")
print(f"language {info.language} ({info.language_probability:.0%}), {info.duration:.1f} s, {len(segments)} segments -> {base}.txt/.srt/.words.json")
