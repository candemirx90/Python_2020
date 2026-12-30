# Version 7, film not made yet: waiting for approval of the frames (`v7_frames.png`)

- The car drives forward while the voice explains the turning moment. `drive.py` works out the path from the steering angle and wheelbase, `drive_scene.py` draws the moving road, wall and rolling wheel, `drivecomp.py` joins them with the car body from the wheel-tilt clip.
- The spring and damper lean on a line parallel to the steering axis (before: about 6 degrees in every scene; axis: 10 degrees in the side view, 25 in the others, where the tilt is exaggerated).

`drive_scene.py` uses `scene.py`, `motion.py`, `car.py` and the brick pictures of the wheel-tilt film. All other scripts are the same as in ../v5 and ../v6.
