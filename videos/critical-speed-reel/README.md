# Critical speed reel ("Why is it shaking?")

Newest film: `critical-speed-reel-v11.mp4` (55.2 seconds; how it was made: `v5/README.md`, jet sound: `v7/README.md`, first scene: `v8/README.md`, lower captions: `v9/README.md`, photo: `v10/README.md`, graph axis: `v11/README.md`). `v9` has no photo. `v8` has the captions higher. `v7` has the faster first line. `v6` has another jet sound (`v6/README.md`). `v1` to `v4` are earlier versions, kept as they were. The v5 video was deleted because of its jet sound (see `v6/README.md`); its sources in `v5/` are still needed for v6 to v11. `drafts/` holds earlier tries of the engine scenes.

Changed in v4: a jet engine and a car engine scene before the last line, with "Today, many industries deal with it. From jet engines, to the engine in your car."

Changed in v3: only the sound of "Gustaf de Laval made his thinner." It now contradicts the question before it, with a strong falling stress on "thinner" (`contrast.py`). Pictures are the same as v2. Caption and credits: `POST.md`. 1080 x 1920, 30 frames a second, English voice.

Changed in v2: "right?" now rises like a question; the name is Gustaf de Laval in full on the labels and in the voice; the washing machine has a car style rpm dial and settles after its shaking range, with a new line, "Get past it, and it settles down."

- `narr.py` holds the script and makes the voice and scene times (`ev.json`). `rise.py` redraws the pitch of "right?" so that it rises. `web/film.html` draws every picture from its time (`draw(seconds)`), `film.py` saves the frames, `mix.py` makes the sound, `join.sh` adds the closing scene and joins.
- `build.sh WORKDIR` rebuilds everything. It has not been run from start to finish as a whole.

## Facts
See `reports/De Laval critical speed story.md`. Most history sources were read only as search extracts, not as full pages. The 1889 date is the best supported one; one source says 1895. The washing machine dial rests on Nguyen, Nguyen and Choi (2014), https://link.springer.com/article/10.1186/2196-1166-1-3, page read directly: first resonance "around 100 to 200 rpm" during spin, and low transmissibility at higher frequencies. It also says that above 1,000 rpm the panels may resonate, so the dial ends at 1000. The exact rpm path (peak drawn at 150, "steady" from 400) is an example, not a measured machine.
Jet engines: Zeidan, San Andres and Vance (1996), Texas A&M, https://rotorlab.tamu.edu/TRIBGROUP/TPS%20papers/1996%20TPS%20v25%20SFD%20vance%20zeidan%20LSA.pdf, read directly: dampers against this shaking "have been used in most turbojet and turboshaft aircraft engines designed since that time". Car engines: Wikipedia "Harmonic damper", read directly: the crankshaft can hit resonance at certain speeds (there it is a twisting vibration, not a bending one). Both engine models are simplified and made in code.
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

Checked for v2: 1450 frames, 48.3 s, h264, -12.1 LUFS, peak -1.2 dBFS, voice 9 dB above the music, no flicker or frozen pictures, captions match the voice. Speech recognition hears "right?" as a question. Not checked: nobody has listened to the sound yet.

Checked for v4: 1614 frames, 53.8 s, h264, -12.1 LUFS, peak -1.2 dBFS, voice 9 dB above the music, plays to the end, no flicker or frozen pictures, scenes outside the new part unchanged from v3, speech recognition understands every line. Not checked: nobody has listened to the sound yet.

Checked for v5: 1656 frames, 55.2 s, h264, -12.1 LUFS, peak -1.2 dBFS, voice about 9.6 dB above the music, plays to the end, no flicker or frozen pictures, speech recognition finds every line in the finished film. Not checked: nobody has listened to the sound yet.

Checked for v6: picture identical to v5, sound differs only in the jet scene, 1656 frames, 55.2 s, -12.1 LUFS, peak -1.2 dBFS, plays to the end, speech recognition finds every line. Not checked: nobody has listened to the sound yet.

Checked for v7: picture identical to v6, sound differs only from 38.9 to 42.3 s, 1656 frames, 55.2 s, -12.1 LUFS, peak -1.2 dBFS, plays to the end, speech recognition finds every line. Not checked: nobody has listened to the sound yet.

Checked for v8: picture and sound unchanged from v7 after the first scene, 1656 frames, 55.2 s, -12.1 LUFS, peak -1.1 dBFS, plays to the end, no flicker, speech recognition finds every line (it writes "wide" for "why" in "settle why"), first line also passes `sound-audit`.

Checked for v9: sound identical to v8, 1656 frames, 55.2 s, plays to the end, no flicker, captions looked at in every scene.

Checked for v10: sound identical to v9, picture differs only at 21.3 to 24.2 s, 1656 frames, 55.2 s, plays to the end, no flicker.

Checked for v11: sound identical to v10, 1656 frames, 55.2 s, plays to the end, no flicker, axis name looked at in every graph scene.
