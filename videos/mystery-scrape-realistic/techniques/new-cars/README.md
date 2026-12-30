# New cars (version 21)

| File | What it is | Licence |
|---|---|---|
| `murphy.glb` | [Murphy '92 - Low poly model](https://sketchfab.com/3d-models/murphy-92-low-poly-model-bae7fbb58bc04de1ab2d62cd056a4652) by Daniel Zhabotinsky (DanielZhabotinsky). The beige main car and the red parked car. | CC BY 4.0, **credit required**. The licence, maker and link are also written inside the file by Sketchfab. |
| `own.glb` | The project's own "unbranded car1" (branch `claude/tender-thompson-6flt1j`, `models/unbranded-car1`). The blue and the beige parked cars. | Made in code for this project; no credit needed |

Changes to Murphy '92: badges, number plates, brake calipers and suspension parts removed (`clean.mjs`), tyre lettering smoothed (`tyre.py`), and in the film repainted, panel gaps darkened, scraped and slightly resized (`mk11.py`).
Changes to the unbranded car: lighter tyres (`slim.mjs`), painted mirror arms and darker tail lamps in the film (`mk11.py`).

`mk11.py` changes the version 20 scene. Run it straight after `mk10.py`, every time. `murphy-test.jpg` compares the old and the new cars; `new-car-test.jpg` is an earlier test.
