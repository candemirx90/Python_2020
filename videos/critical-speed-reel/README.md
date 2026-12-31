# Critical speed reel ("Why is it shaking?")

Finished film: `critical-speed-reel-v1.mp4`. Caption and credits: `POST.md`. 1080 x 1920, 30 frames a second, 45.8 seconds, English voice.

- `narr.py` holds the script and makes the voice and scene times (`ev.json`). `web/film.html` draws every picture from its time (`draw(seconds)`), `film.py` saves the frames, `mix.py` makes the sound, `join.sh` adds the closing scene and joins.
- `build.sh WORKDIR` rebuilds everything. It has not been run from start to finish as a whole.

## Facts
See `reports/De Laval critical speed story.md`. Most history sources were read only as search extracts, not as full pages. The 1889 date is the best supported one; one source says 1895. The washing machine line rests on a search summary of US patent 7,762,108 (resonance range during spin).
The curve is the textbook response of a simple rotor with unbalance. Shaking and bending are exaggerated.

## Licences
| What | Maker | Licence |
|---|---|---|
| Rotor, stand, washing machine | made in code | none needed |
| three.js 0.170 | three.js authors | MIT, `web/LICENSE-three.txt` |
| Poppins | | SIL OFL 1.1, `web/LICENSE-Poppins-OFL.txt` |
| Closing scene: Noto Emoji 3D, Phosphor icons | Google; Phosphor | SIL OFL / Apache 2.0; MIT (texts in the reel-creation skill) |
| Music "Tech House vibes", Mixkit 130 | Alejandro Magaña | Mixkit Stock Music Free License, as recorded for the caster angle reel; file not stored here |
| Effects: `sound-effects` library (kit/whoosh, kit/pop, Kenney) | | CC0 |
| Machine shake and hum | made in code | none needed |
| Voice | Kokoro, am_fenrir | model from kokoro-onnx |

Checked for v1: 1375 frames, 45.8 s, h264, -12.1 LUFS, peak -1.3 dBFS, voice 9 dB above the music, no flicker or frozen pictures. Not checked: nobody has listened to the sound yet.
