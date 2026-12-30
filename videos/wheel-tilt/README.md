# Why front wheels tilt at full lock (caster angle)

`wheel-tilt-v1.mp4` (own car) and `wheel-tilt-v2.mp4` (blue Murphy '92, no lines or numbers in the front view): animation only, 1080 x 1920, 30 frames a second, 19.4 seconds, no sound.

1. The wheel turns to full lock and its top leans out.
2. The car turns see-through. The steering axis leans back: that lean is the caster angle.
3. The wheel turns around the leaning axis, so it tilts.
4. From the front, lock to lock: the wheel on the inside of the turn leans out, the other one leans in.

Version 3 (`wheel-tilt-v3.mp4`): caster 10 degrees, shown from 0 to 10 in the side view only; no lines or numbers in the opening and front views. The wheels tilt 6.4 degrees (inner) and 5.0 (outer) at full lock. No "exaggerated" note, because caster over 7 degrees is common (Wikipedia, link below).

Version 4 (`wheel-tilt-v4.mp4`): the side view still shows a true 10 degrees. In all other scenes the steering axis leans 25 degrees (`EXAG` in `motion.py`; `EXAG=10` gives version 3), so the wheels tilt 15.8 and 12.3 degrees; those scenes carry the "Tilt exaggerated" note. The axis changes its lean while the camera moves between scenes.

Version 5 (`wheel-tilt-v5.mp4`, 20.3 seconds, what the code draws now): as version 4, but the wheel steers back to straight in the opening view before the camera moves to the side. The "Tilt exaggerated" note is off (`NOTE=1` brings it back), so say in the post that the tilt is exaggerated.

## What is real and what is not

- **In versions 1 and 2 the tilt is exaggerated on purpose** (`CASTER=25`) and the film says so. With 10 degrees of caster the same model gives 6.4 degrees on the inner wheel and 5.0 on the outer one, instead of 15.8 and 12.3.
- Nothing is tilted by hand: the wheel is only turned around the steering axis, and the angle on screen is worked out from that.
- Only caster is modelled. On a real car the sideways lean of the steering axis also changes the tilt.
- The suspension is a simple double wishbone made for this film, not a copy of a real car's.
- Meaning of caster, and "over 7 degrees is common": https://en.wikipedia.org/wiki/Caster_angle

## Build

    uv venv -p 3.13 v && uv pip install -p v/bin/python bpy pillow
    ./draw.sh /full/path/FRAMES /full/path/v/bin/python       # about an hour on 4 cores; run again to continue
    v/bin/python overlay.py FRAMES wheel-tilt-v1.mp4
    v/bin/python motion.py                                    # prints the tilt angles

`motion.py` holds timing, camera and geometry, `scene.py` draws the pictures, `overlay.py` adds lines and labels.
Font: Inter (SIL OFL).

## Licences

The car (`car.py`), rims (`rims.py`, `RIM=4` is used, `rim-choice.jpg` shows all six), tyres, suspension, paving, light and labels were made in code for this film. The car is an invented shape, not traced from a real one, and carries no names or logos. No caption credit is needed. No design register was searched, so this is not a guarantee that no registered design looks similar. See `reports/Real car shapes in paid videos.md`.

| File | What | Maker | Licence | Source |
|---|---|---|---|---|
| `assets/brick_red_*.jpg` | Red Brick | Rob Tuytel, Poly Haven | CC0, no credit needed | https://polyhaven.com/a/red_brick |

## Version 2 needs a credit

Body of the car: "Murphy '92 - Low poly model" by Daniel Zhabotinsky (https://sketchfab.com/DanielZhabotinsky), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), read on Sketchfab and in the file itself in December 2026. Commercial use is allowed, the maker must be credited. No "noai" tag.
Changed: badges, number plates, wheels, tyres, brakes and suspension taken off and replaced by our own; new paint, darker door gaps, smooth wheel arch edges, slightly rescaled (`murphy.py`).
The model file is not in this repository. Download it from Sketchfab as GLB and set `MURPHY=/path/to/file.glb`.

Line for the caption:

> Car model: "Murphy '92 - Low poly model" by Daniel Zhabotinsky (Sketchfab), CC BY 4.0, modified.

To draw version 1 again, set `CAR=own CASTER=25`; version 2 is `CASTER=25` (both `EXAG=25`). Its overlay had lines and degree numbers in the front view (see git history).

An earlier test used a CC BY 4.0 model of a SAAB 9-5. It is not in the film or in this folder any more.
