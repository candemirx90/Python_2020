# The Mystery Scrape: sedan and gatepost version

An 82-second vertical reel (1080x1920, 30 fps) about why cars get scraped by the back wheel. It opens and closes on Ackermann
steering geometry. No real place is named.

- `mystery-scrape-gatepost-v5.mp4` is the finished film. A realistic man with a moving face walks on the pavement. The code matches this version.
- `mystery-scrape-gatepost-v4.mp4` is the earlier version with the simple cartoon figure.
- `mystery-scrape-gatepost-v3.mp4` is the earlier version with the old opening and music.
- `mystery-scrape-gatepost-v2.mp4` is the earlier version without the handbrake turn.
- `mystery-scrape-gatepost.mp4` is the earlier version without the full wall.
- `narr.py` makes the narration and timings. It needs the Kokoro model files; set `KOKORO_DIR` to their folder.
- `fit.py` fits the music to the film: `python fit.py 130.mp3 music.npy`. `mix.py` adds the voice and effects: `python mix.py music.npy mix.wav`. Sources and licences are in `SOUND.md`.
- `scene.js`, `shoot.py` and `render.py` draw the film. `man.js` loads the man and moves his face and body.
- The man (`m/01`, avatar Male_Adult_01) and his movements (`anim`) come from [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), MIT licence. Keep `ROCKETBOX-LICENSE.md` with them. His textures were made smaller.
- Run `npm install` first and set `POPPINS` to the Poppins Bold font file.
- `scraped-sedan.jpg` and `painted-gatepost.jpg` are illustrations made from the film's 3D scene, not photographs.
