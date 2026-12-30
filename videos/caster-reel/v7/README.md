# Version 7: `../caster-reel-v7.mp4`

- The car drives forward while the voice explains the turning moment (30.6 to 33.5 s), and keeps driving in "Pull away with the wheel turned" (33.5 to 37.4 s). `drive.py` works out the path from the steering angle and wheelbase, `drive_scene.py` draws the moving road, wall and rolling wheel, `drivecomp.py` joins them with the car body from the wheel-tilt clip.
- The spring and damper lean on a line parallel to the steering axis in every car scene (before: about 6 degrees everywhere; axis: 10 degrees in the side view, 25 in the others, where the tilt is exaggerated).
- In the see-through scenes `drivecomp.py` measures the pale film of the glass body in front of the spring and in front of the wall apart, fills the old spring with wall and lays the new one over it.

Rebuild: `jobs.py` lists the pictures, `drive_scene.py R JOB...` draws them (also jobs x1007 to x1010 and y1124 to y1126, for the scene blends), `drivecomp.py PART PARTS` joins them, `film.py OUT.mp4 FROM TO` draws the film pieces. `drive_scene.py` uses `scene.py`, `motion.py`, `car.py` and the brick pictures of the wheel-tilt film. `drivecomp.py` also needs four test pictures (`D/s930, w930, s990, w990`: standing scene and wheel mask at film frames 930 and 990) to find the outline of the car. All other scripts are the same as in ../v5 and ../v6. No new outside material.

Checked: 1754 frames, 58.5 s, 1080 x 1920, 30 frames a second, h264, plays to the end. Sound identical to version 6 (-12.2 LUFS, peak -1.0 dBFS). Pictures differ from version 6 only in the car scenes. No flicker, no freeze, no dark frame; one repeated frame at 27.8 s and 39.5 s, both hidden in scene changes, as before. Not checked: nobody has listened to the sound.
