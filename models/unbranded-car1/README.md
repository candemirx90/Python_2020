# unbranded car1

An invented four-door saloon with no names or logos, made in code for this project. It is not traced from a real car. No credit is needed.
No design register was searched, so this is not a guarantee that no registered design looks similar.

![preview](preview.jpg)

| File | Use |
|---|---|
| `unbranded-car1.blend` | Blender. Best quality: paint borders and shut lines are calculated in the material |
| `unbranded-car1.glb` | Three.js and other 3D programs. Borders are real edges; plain materials, grilles without bars |
| `make.py` | Builds both files (needs Python 3.13 and `bpy`); `preview.py OUT_FOLDER` draws the pictures from the GLB |
| `car.py`, `rims.py`, `tyre.py` | The shapes. `rims.build(1..6)` gives the six rim designs; this car has number 4 |

- Size is in metres. In Blender the front points to -Y; in the GLB it points to +Z.
- Turn `steer_FL` and `steer_FR` around the upright axis to steer. Turn `wheel_FL`, `wheel_FR`, `wheel_RL`, `wheel_RR` around the axle to roll.
- There is no interior: the glass is dark. The suspension of the tilt film is in `videos/wheel-tilt/scene.py`, not here.
