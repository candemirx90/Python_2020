# Caster angle reel ("This wheel isn't broken")

Finished film: `caster-reel-v1.mp4`. Caption and credits: `POST.md`. 1080 x 1920, 30 frames a second, about 53 seconds, English voice.

- `narr.py` holds the script and makes the voice and scene times (`ev.json`). `plan.py` holds the geometry, `shots.py` draws the new 3D shots, `film.py` adds the clip, table, labels and captions, `mix.py` makes the sound.
- `check.py FILM` looks for jumps, frozen frames, flicker and stutter.
- `build.sh WORKDIR` rebuilds everything; `join.sh` only joins. `join.sh` made v1. `build.sh` as a whole has not been run from start to finish.
- The car scenes come from `wheel-tilt-v5.mp4` on branch `claude/tender-thompson-6flt1j` (`videos/wheel-tilt`). The wheel tilt in it is exaggerated, except in the side view with the 10 degree label. Say so in the post.

## Sources
- Caster, self-centring, heavier steering, camber in corners, shopping cart: https://en.wikipedia.org/wiki/Caster_angle
- Table values: `reports/Standard model caster comparison.md` and `reports/Turkey caster by price with Kia.md` on branch `claude/zealous-newton-5dp76n`. The E-Class W211 value has only low to medium confidence there.

## Licences
| What | Maker | Licence |
|---|---|---|
| Car body, "Murphy '92 - Low poly model", modified (https://sketchfab.com/3d-models/murphy-92-low-poly-model-bae7fbb58bc04de1ab2d62cd056a4652) | Daniel Zhabotinsky | CC BY 4.0, credit required |
| Brick wall (Poly Haven red_brick), road surface (ambientCG Asphalt010) | | CC0 |
| Closing scene objects, Noto Emoji 3D | Google | SIL OFL 1.1 / Apache 2.0, texts in `outro/n3` |
| Closing scene icons, Phosphor | | MIT, `outro/LICENSE-Phosphor.txt` |
| Music "Tech House vibes", Mixkit 130 | Alejandro Magaña | Mixkit Stock Music Free License; the file is not stored here |
| Effects: `sound-effects` library, Freesound 241722 | | CC0 |
| Voice | Kokoro, am_fenrir | model from kokoro-onnx |

Cart, swivel wheels, steering wheel, dashboard and road were made in code.

Checked for v1: 1585 frames, 52.8 s, -12.2 LUFS, peak -1.0 dBFS, voice 9 dB above the music. Not checked: nobody has listened to the sound yet.

## Licence check, 30 December 2026
- Back wall: Poly Haven "Red Brick" by Rob Tuytel, https://polyhaven.com/a/red_brick. CC0; https://polyhaven.com/license allows any purpose, "including commercial work". File checksums compared with https://api.polyhaven.com/files/red_brick.
- Block paving: made in code in `scene.py` (own shape, colours and grain), no outside file.
- Shopping cart: made in code in `shots.py`, no outside model or picture, no logo.
- Motorway surface: ambientCG "Asphalt010"; https://ambientcg.com says all assets are CC0, "even in commercial circumstances".
