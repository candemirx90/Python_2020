# Why front wheels tilt at full lock (caster angle)

`wheel-tilt-v1.mp4`: animation only, 1080 x 1920, 30 frames a second, 19.4 seconds, no sound.

1. The wheel turns to full lock and its top leans out.
2. The car turns see-through. The steering axis leans back: that lean is the caster angle.
3. The wheel turns around the leaning axis, so it tilts.
4. From the front, lock to lock: the wheel on the inside of the turn leans out, the other one leans in.

## What is real and what is not

- **The tilt is exaggerated on purpose** (`CASTER=25` in `motion.py`) and the film says so. With 10 degrees of caster the same model gives 6.4 degrees on the inner wheel and 5.0 on the outer one, instead of 15.8 and 12.3.
- Nothing is tilted by hand: the wheel is only turned around the steering axis, and the angle on screen is worked out from that.
- Only caster is modelled. On a real car the sideways lean of the steering axis also changes the tilt.
- The suspension is a simple double wishbone made for this film, not the SAAB's own.
- Meaning of caster, and "over 7 degrees is common": https://en.wikipedia.org/wiki/Caster_angle

## Build

    uv venv -p 3.13 v && uv pip install -p v/bin/python bpy pillow
    PCT=67 SPP=10 v/bin/python scene.py FRAMES $(seq 0 581)   # several can run at once; finished frames are skipped
    v/bin/python overlay.py FRAMES wheel-tilt-v1.mp4
    v/bin/python motion.py                                    # prints the tilt angles

`motion.py` holds timing, camera and geometry, `scene.py` draws the pictures, `overlay.py` adds lines and labels.
If a run is stopped, delete the `*.lock` files before starting again. Font: Inter (SIL OFL).

## Licences

| File | What | Maker | Licence | Source |
|---|---|---|---|---|
| `assets/saab.glb` | SAAB 9-5 blue sedan of 1997-2001 | blendffnike | CC BY 4.0, credit required | https://sketchfab.com/3d-models/4db0bcbc183a452eb3ef692cce2fe36f |
| `assets/brick_red_*.jpg` | Red Brick | Rob Tuytel, Poly Haven | CC0 | https://polyhaven.com/a/red_brick |

The records were made for the earlier film `mystery-scrape-realistic` and are carried over; the car's licence was read again on Sketchfab on 29 December 2026, the brick's was not.
Changes to the car: badges and number plates removed, repainted silver, new rims, tyres and front suspension.
Rims (`rims.py`, choose with `RIM=1` to `6`, pictures in `rim-choice.jpg`), tyres, suspension, paving, light and labels were made in code.

Credit for the caption:

> 3D car: "SAAB 9-5 blue sedan of 1997-2001" by blendffnike, https://sketchfab.com/3d-models/4db0bcbc183a452eb3ef692cce2fe36f, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: badges and plates removed, repainted, new rims, tyres and suspension.
