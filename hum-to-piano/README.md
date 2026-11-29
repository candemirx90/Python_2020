# Hum to Piano

A single-page web app: hum a melody into the microphone and hear it back on a
sampled grand piano.

1. **Record** your hum (up to 30 s). A live pitch readout shows the note you are on.
2. **Base**: the hum is transcribed to notes and played on a grand piano.
3. **Third**: a second piano line a third above every base note, in the melody's key.
   The key is detected from your notes, and each note gets the third that belongs to it
   (3 or 4 semitones up), so the harmony stays in tune with the melody.

Both lines sit in stacked lanes on one timeline. Play them together or one at a time,
mix in the original hum, set each lane's volume, click a lane to start from that
point, and save Base, Third or the mix as WAV.

## Run it

Everything runs in the browser and nothing is uploaded. Either:

- open `index.html` directly in Chrome, Edge or Firefox, or
- serve the folder: `python3 -m http.server 8000` and open http://localhost:8000.

The microphone needs a secure page: `file://`, `localhost` or `https://`.
GitHub Pages works too.

## How it works

- **Pitch detection**: YIN on the recording resampled to 16 kHz (32 ms window, 10 ms hop),
  plus octave-error repair and median smoothing.
- **Note segmentation**: a note ends at a silence, a sustained pitch change (over 0.8 semitone
  for 40 ms), or an energy dip and re-attack, so repeated notes are kept apart.
- **Key**: Krumhansl–Schmuckler key profiles over the note durations pick the major or
  minor key; the third line uses that scale's diatonic third for every note in it.
- **Tuning**: the hummer's overall offset from A440 is estimated (circular mean of the
  cents deviations) and removed before rounding to semitones.
- **Piano**: Salamander Grand Piano V3 samples (one every minor third, repitched by at
  most ±1.5 semitones). Loudness follows how loudly each note was hummed, with softer
  notes also darker. Damper release on note-off, and a generated room reverb. Rendered
  offline with `OfflineAudioContext`.

## Files

- `index.html`: the whole app (HTML, CSS, JS).
- `samples.js`: the piano samples as base64 MP3s, so the app also works from `file://`.
  Rebuild with `tools/build_samples.sh`.

Piano samples: Salamander Grand Piano V3 by Alexander Holm, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
