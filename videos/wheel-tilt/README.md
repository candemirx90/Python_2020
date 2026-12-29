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

An earlier test used a CC BY 4.0 model of a SAAB 9-5. It is not in the film or in this folder any more.
