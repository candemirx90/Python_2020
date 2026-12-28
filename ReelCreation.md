---
name: reel-creation
description: Take over the Instagram reel work in this project. Use when continuing or changing "The Mystery Scrape" (the realistic 3D reel about Ackermann steering), starting the next car reel (wheel angle comparison of car brands), making a new vertical 3D story reel in the same style, or answering questions about its licences, credits or caption.
---

# Reel creation: takeover guide

State on 28 December 2026. Read "Where things stand" and "How the owner wants to work" first. Read the rest when you need it.

## Where things stand

| Reel | State |
|---|---|
| 1. The Mystery Scrape | **Finished: version 20.** `videos/mystery-scrape-realistic/mystery-scrape-realistic-v20.mp4`. It was delivered with its caption and pinned comment. Nobody has said yet whether it is posted. |
| 2. Wheel angle comparison (Mercedes, BMW, VW, Opel and others) | **Not started.** Waiting for two answers from the owner, see "Next reel". |

All work is on the branch `claude/exciting-goldberg-q6akrv`. The project is **public**: never save private details, passwords or files that may not be passed on.

## How the owner wants to work

The owner's own rules:
- "Don't invent facts or sources. Ask before using paid services."
- "Never overwrite my original files." Give every new film the next version number.
- "Don't hallucinate, find a source."
- About the reference reel they sent: "Use it for style only; do not reuse its footage, voice or branding."

What their feedback has shown:
- **Pictures before changes.** For a new look, object or sound, show numbered alternatives in one picture (or short sound samples) and let them pick. Then build only that one.
- **Free for commercial use, always.** Check the licence before showing an alternative. They often ask for a second, deeper check before the final film.
- **Notify when a film is ready**, and send the file itself.
- **Keep it quick.** They asked why revisions take so long. Redraw only the changed scene.
- **Change only what was asked.** Keep everything else the same.
- **Plain language.** Answer in Turkish when they write in Turkish.
- "Tool loaded." and notes about picture sizes are automatic messages, not requests.

Be honest about limits: Claude can measure sound but can't hear it. Say so, and ask the owner to listen once before posting.

## Reel 1: the film

- Vertical 1080 x 1920, 30 pictures a second, 90 seconds, 2700 frames. Frames 0 to 2456 are the story; 2457 to 2699 are the closing scene.
- **Message:** the back wheels can't steer. They get dragged along and cut the corner. This is Ackermann steering geometry, told for ordinary drivers.
- **Story:** a car scrapes a stone gatepost; a man on the pavement sees scraped cars and wonders why; the film shows the wheels, a dog dragged along as a comparison, the turning circle, and how to avoid the scrape; one last fast corner with skid marks; the takeaway; then "Follow for more", "Save it", "Share with friends".
- `ev.json` holds the time of every scene and caption. The narration is in `videos/mystery-scrape-sedan/narr.py`, the closing lines in `outro/voice.py`.

### Decisions already made: don't undo them

| Topic | Decision |
|---|---|
| Place | A plain street with no names. No real street, district or city, in the film or the text. |
| Weather | Sunny and dry. **No puddles, no rain, no haze at the end of the street.** |
| Street | Two separate streets, gaps between the buildings, a road running to the horizon under a blue sky. The man walks only on the right pavement. |
| Obstacle | Two stone gateposts joined to a wall. No bollards, no van. |
| Cars | The first car is beige (not yellow). |
| Man and dog | The man has a face with feelings, visible arms and long trousers. The dog is a beagle, lying down while it is dragged. |
| Cover | A wide view with the whole car, "ACKERMANN STEERING EXPLAINED" at the top, sparks and a metal star behind "CRUNCH!". The line "back wheels can't steer" was removed. |
| Captions | Low, away from the man's face and the dog. |
| Camera flash | It lights only the photo in its frame, never the whole screen. |
| Paths on the road | The safe path is **green**, the path that hits the post is **red**. |
| Houses | Red brick (style 1) and a bakery. |
| Sound | Tech house music, a real skid recording, crash sound number 3 with the volume a little down. |
| Closing scene | The gear with eight 3D STEM objects around it (style 2). Keep the owner's own spoken lines. |

## Change the film

`videos/mystery-scrape-realistic/README.md` lists every file and source. **The finished film was built in a temporary folder, so set up a new one first.** This needs Python, Node, FFmpeg and a Chromium that Playwright can start.

```bash
cd videos/mystery-scrape-realistic
bash build/setup.sh /path/to/work                 # about 10 seconds
cd /path/to/work/film10
../venv/bin/python pieces.py <full path to v20.mp4>   # cuts v20 into 60 story pieces and 3 closing pieces
```

**To change a story scene**
1. Edit `mk10.py` (or `extra.js`, `post.js`), then run `../venv/bin/python mk10.py`. **Never edit `scene.js` by hand**: `mk10.py` writes it from `../film9/scene.js`. Text, labels and captions on top of the picture are in `render.py`.
2. Draw one test frame and look at it:
   `python3 -m http.server 8123 --bind 127.0.0.1 &` then `../venv/bin/python render.py 1130 1131 test 1`. This writes `q1130.jpg`. Stop the server afterwards.
3. Find the pieces that hold the scene. Piece i starts at frame `2457*i/60`, rounded down. **Move** those `b_<start>.mp4` files to `old/`; don't delete them.
4. Run `bash redraw.sh` in the background. It draws only the missing pieces, four at a time.
5. `../venv/bin/python join.py final/mystery-scrape-realistic-v21.mp4`
6. `../venv/bin/python check.py final/<new>.mp4 <old>.mp4`, then look at stills from the changed scene.

**To change the closing scene**, edit `../stem/outro4.html`. In `../stem`, run `r4.py PORT o4_N.mp4 START END` for frames 0-81, 81-162 and 162-243, each on its own port, and wait for all three. For a quick look, `r4.py PORT test 0.5 1.0` writes `t4.jpg` (give an even number of times, in seconds). Then join. The story pieces stay as they are.

**Expect:** a few scenes take about 7 minutes, the closing scene under 2 minutes, the whole story 51 to 55 minutes on 4 cores.

**A good result:** 2700 frames, 90 seconds, -12.2 LUFS, peak -1.1 dBFS, and changed frames only where you made changes. "New jumps" are fine only where you added movement on purpose.

### Traps

- **Flicker** comes from two surfaces lying at exactly the same level. Set them a few millimetres apart. `cop.py` with `cop.js` lists such places (it expects the server on port 8124).
- "404" lines for `.tga` files and the PCFSoftShadowMap message are harmless.
- Pieces cut from a finished film are compressed once more. The loss is small, but always cut from the newest version and keep the pieces while you work.
- Don't join before every piece is finished.
- `join.py` always adds `../crunchsnd/mix/g0.68.wav`, the sound of the finished film. To change the sound, start from `crash-sound/mix16.py`. The voice (Kokoro, voice `am_fenrir`) needs its model files again (set `KOKORO_DIR` to their folder; `outro/voice.py` still has two old folder paths at the top), and the Mixkit music has to be downloaded again from the link in `videos/mystery-scrape-sedan/SOUND.md`.

## Licences and credits

This is a plain reading of the licences, not legal advice. The full reports are in `reports/`, their notes in `research_notes/`.

| Used in version 20 | Licence | Credit |
|---|---|---|
| Two cars, stone pillar, street lamp (Sketchfab) | CC BY 4.0 | **Required**: caption and pinned comment |
| Eight 3D STEM objects (Google Noto Emoji 3D) | SIL OFL 1.1 or Apache 2.0. Google hasn't said which one covers these pictures; both allow commercial use. | In the caption, as a precaution |
| Man and beagle (Microsoft Rocketbox) | MIT | Not in the film; keep the licence files |
| Phosphor icons | MIT | Not in the film; keep the licence file |
| House and road surfaces | CC0 | None |
| Skid, passing cars and crash recordings | CC0 | None |
| Music "Tech House vibes" (Mixkit) | Mixkit Stock Music Free License | None. **Never put the music file in the public project.** |

Before using anything new: read its licence at the source, save the link, maker, licence and date, and write down what you couldn't open. Files marked NC (non-commercial) or "editorial only" are out.

### Caption for version 20

```
Why do so many cars have a scrape right by the back wheel? 🚗💥

Not bad luck. It's geometry.

On most cars, only the front wheels steer. The back wheels can't, so they just get dragged along and cut the corner. Your front wheel clears the gatepost… and the side of your car doesn't.

How to miss it:
✅ Drive in a little deeper
✅ Turn a little later
✅ Watch the inside mirror

The geometry behind it has a name: Ackermann steering. And it catches people out on every tight corner.

Be honest: has your car got the scrape? 👇
Send this to the friend who does. 😅

#CarTips #DrivingTips #LearnToDrive #AckermannSteering #CarsOfInstagram

3D models (modified), from Sketchfab, CC BY 4.0: cars by blendffnike and Barbo, stone pillar by jayanam, street lamp by pgonarg.
Licence: creativecommons.org/licenses/by/4.0
Full titles, links and changes: pinned comment
3D icons: Noto Emoji, © Google, github.com/googlefonts/noto-emoji (SIL OFL 1.1 / Apache 2.0)
```

### Pinned comment

```
3D model credits. All from Sketchfab, CC BY 4.0 (creativecommons.org/licenses/by/4.0). Links start with sketchfab.com/3d-models/

blendffnike
SAAB 9-5 blue sedan of 1997-2001: 4db0bcbc183a452eb3ef692cce2fe36f

Barbo
Oldsmobile Cutlass Supreme Sedan '71: 78f76d386a4341b0b71745bdc50fd5ab

jayanam
Stone Pillar: d82c30f897914892a645c8bdd6e68b8e

pgonarg
Victorian street lamp: 4a53d586dadb499bb785daf868566667

Changes: badges, number plates and tyre lettering removed; some cars repainted and scraped; sizes, colours and poses adjusted. The makers do not endorse this film.
```

When posting: use the first frame as the cover, pin the comment straight away and leave it up, and turn on Instagram's AI label because the voice is computer-made.

## Next reel: wheel angle comparison

The owner asked for an educational "chamfer angle" comparison of Mercedes, BMW, VW, Opel and others, and whether brand names and car pictures may be used.

**Ask first, because the answers change the whole film:**
1. Which angle? Probably **camber** (the wheel leaning in or out, seen from the front; Turkish: *kamber*). It could be **caster** (the tilt of the steering axis, seen from the side; *kaster*). A chamfer (*pah*) is a cut edge on a part, not a wheel angle.
2. Which exact models and years? Angles differ by model, year and suspension, so whole brands can't be compared.

**Answer given so far on brands** (from search summaries and general knowledge; the law texts and carmakers' photo rules could not be opened, so check them if network access allows):
- Brand names as plain text: very probably fine when used honestly to refer to that brand's cars.
- Logos: better not; the names are enough.
- Photos from Google, dealers or other channels: not without permission.
- Carmakers' press photos: not until each site's rules have been read.
- Own photos, or files with a free licence: usually fine. The licence covers the maker's work, not the carmaker's brand or design rights.
- Suggested look: one neutral, unbranded 3D car for every brand, with only the angle changing, and the line "Independent educational comparison. Not affiliated with or endorsed by any carmaker."
- A paid or sponsored post needs a fresh check.

**Numbers:** no reliable set for all four brands has been found yet. Use workshop or manufacturer data for each exact model and show the source of every number. If a number has no source, leave it out. Avoid claims such as "brand X is worse".

**Then work in this order:** sourced numbers, short script, picture alternatives, the owner's choice, one test scene, full film, checks, licence record, caption.

## Making any new reel in this style

1. Hook in the first two seconds, with the subject and the problem visible on the cover.
2. One idea, told as a story, with one everyday comparison.
3. Short captions of one to three words, in time with the voice.
4. A takeaway in up to three lines, then the closing scene.
5. Write every file's source and licence into the README as you add it, not at the end.

## Before you say it's finished

- [ ] The checks were run on the final file, and you looked at stills from every changed scene.
- [ ] Nothing changed outside the request.
- [ ] Every new file has a recorded source and licence, and the caption credits match the film.
- [ ] The film has a new version number and the old one is untouched.
- [ ] The film was sent, the owner notified, the README updated and everything pushed.
