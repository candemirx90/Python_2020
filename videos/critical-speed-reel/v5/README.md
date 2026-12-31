# Version 5: made with the video-studio skills

Same script, voice and facts as v4 (see `../README.md`). Used: reel-creation v3, threejs lighting, materials and post-processing, motion-reel (review list, cuts on the beat), sound-effects, whisper, hyperframes (safe area).

What is different from v4:
- Light from a real studio photo; soft contact shadows; depth of field and motion blur from 12 to 28 samples per picture; machined metal and lacquer surfaces.
- A new camera for each scene, with a side view of the bending shaft and a close view of the center of mass.
- Text inside the area Instagram keeps clear (y 288 to 1248 of 1920), captions highlight the word being spoken (times measured with Whisper).
- Scene cuts on the beat of the music (122 beats a minute).
- Machine sounds are real recordings, none made in code.

`narr5.py` makes voice, times and captions, `film5.py i0 i1 step folder` draws frames from `web/film.html` (folder `b5`), `mix5.py` makes the sound. They expect the work folder described in `../build.sh`, with `sounds/` as `../sfxr`. three.js 0.170 is needed next to `film.html`. Not run from the project alone.

## Licences (each page opened on 31 Dec 2026)
| What | Maker | Licence |
|---|---|---|
| Studio light `studio_small_09` | Poly Haven, https://polyhaven.com/a/studio_small_09 | CC0 |
| engine.wav (rotor) | wmquincy101, https://freesound.org/s/333104/ | CC0 |
| WashingMachineSpinning | hansfbaier, https://freesound.org/s/351506/ | CC0 |
| G08-25 Jet Constant Noise | craigsmith, https://freesound.org/s/437888/ | CC0 |
| Renault 19 underhood acceleration | lovretta, https://freesound.org/s/141240/ | CC0 |

Music, other effects, icons and letters: as in `../README.md`.
