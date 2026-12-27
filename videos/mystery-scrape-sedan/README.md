# The Mystery Scrape: sedan and gatepost version

An 82-second vertical reel (1080x1920, 30 fps) about why cars get scraped by the back wheel. It opens and closes on Ackermann
steering geometry. No real place is named.

- `mystery-scrape-gatepost-v3.mp4` is the finished film, with the handbrake turn near the end. The code matches this version.
- `mystery-scrape-gatepost-v2.mp4` is the earlier version without the handbrake turn.
- `mystery-scrape-gatepost.mp4` is the earlier version without the full wall.
- `narr.py` makes the narration and timings. It needs the Kokoro model files; set `KOKORO_DIR` to their folder.
- `mix.py` makes the music and sound effects. `scene.js`, `shoot.py` and `render.py` draw the film.
- Run `npm install` first and set `POPPINS` to the Poppins Bold font file.
- `scraped-sedan.jpg` and `painted-gatepost.jpg` are illustrations made from the film's 3D scene, not photographs.
