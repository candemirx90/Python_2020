# The Mystery Scrape

Code for a 52-second vertical reel (1080x1920, 30 fps) about why vans get scraped above the back wheel. No real place is named.

- `narr.py` makes the narration and timings (`v.pkl`, `ev.json`). It needs the Kokoro model files; set `KOKORO_DIR` to their folder.
- `mix.py` makes the music and sound effects (`a.wav`).
- `scene.js`, `shoot.py` and `render.py` draw the film. Run `npm install` first and set `POPPINS` to the Poppins Bold font file.
- `scraped-van.jpg` and `bollard-corner.jpg` are illustrations made from the film's 3D scene, not photographs.
