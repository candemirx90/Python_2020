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
- **Piano**: Salamander Grand Piano V3, four velocity layers (soft to loud) sampled every
  minor third and repitched by at most ±1.5 semitones. How loudly you hummed each note
  picks and blends the layers, so soft notes are darker as on a real piano. Dampers fall
  with a pitch-dependent release (none above F6, like a grand) and play the recorded
  key-release noise. The optional legato sustain pedal lets each note ring into the next.
  The third line is played slightly softer and a few milliseconds behind the melody.
- **Reverb**: generated impulse responses (Studio 0.6 s, Room 1.2 s, Hall 2.4 s,
  Cathedral 5 s) with early reflections and a diffuse tail whose highs decay faster than
  its lows, applied live with a `ConvolverNode`, so changing it needs no re-render. Saved
  WAV files include the reverb.

## Files

- `index.html`: the whole app (HTML, CSS, JS).
- `samples/`: piano samples as tiny scripts (base64 MP3), loaded only when a melody needs
  them, so the app also works from `file://`. Rebuild with `tools/build_samples.sh`.

Piano samples: Salamander Grand Piano V3 by Alexander Holm, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
