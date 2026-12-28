# Mystery Scrape version 15: the new houses and every other outside file

Checked 28 December 2026, about 06:05 to 06:15 UTC. General information, not legal advice. "Local" = read in /tmp/claude-0/s/334097276221/scratchpad/film9/. "Earlier check" = not repeated today.

Blocked by the network settings, not opened and not worked around: dl.polyhaven.org (Poly Haven downloads), f003.backblazeb2.com and acg-download.struffelproductions.com (ambientCG pictures).

**Verdict on the new houses: clear for commercial use.** They are the project's own shapes, with 11 CC0 surfaces of their own plus the kerb surface. No Lost Gecko file is loaded. No credit is required.

**Condition:** this covers the film9 code. No finished version 15 file existed when checked. Version 14 was joined from old frames plus redrawn ones, so every old frame showing a house must be redrawn (see the last section).

## What does version 15 load, and is any Lost Gecko file left?

### Takeaway
A live network log shows no Lost Gecko file. The page loads four 3D models (two cars, lamp, pillar), the Microsoft man and Beagle, and the surfaces below. Nothing comes from an outside web address.

### Cited Findings
Source for this section: a network log of the real page, opened in headless Chromium on port 8290 (local `lic15/net.json`). Frames at 2, 31.5 and 76 seconds were drawn. No new file loaded after the page was ready (139 responses before and after). No web source applies.

- **Loader calls in scene.js:** `fetch` (ev.json, path.json), TextureLoader (`t/…`, `d/Beagle…`), GLTFLoader (`a/…glb`), FBXLoader (`d/Beagle.fbx`). **In man.js:** FBXLoader (`m/01/a.fbx`, five `anim/…fbx`), TextureLoader (skin, head, opacity, trousers), `fetch` (trousers.bin).
- **Models loaded:** 4a53d586 (street lamp), 4db0bcbc (Saab), 78f76d38 (Oldsmobile), d82c30f8 (pillar). None of the 11 Lost Gecko files was requested. Their short codes survive in hset.js only as names for house slots; the old files are still in the `a/` folder.
- **House surfaces loaded (t/h):** brick_red, brick_dark, brick_brown, stone_old, stone_rubble, stone_blocks, plast, paint, roof_slate, roof_clay, wood_shop, three pictures each. The houses also reuse `t/kerb` for sills, trim and steps.
- **Street surfaces loaded (t):** road, pave and wall (three each), kerb (two), grass (one).
- **Not loaded:** city.exr, park.exr (unknown source), and the other surfaces in t/h (curtain, metal_blue, metal_green, plaster_white, plaster_rose, plaster_yellow, roof_clay_old, roof_slate_fine, stone_cut, wood_black, wood_blue, wood_white). metal_green and plaster_white are used only through the two pictures made from them.
- 48 `blob:` addresses are the pictures packed inside the four model files. Ten 404 answers are .tga names written inside Microsoft's files; those pictures were not found and not used.
- render.py adds the font Poppins-Bold.ttf and `fx/star2x.png` (the project's own star). impact.py opens no file. The two "photo" cards are pictures of the film's own scene.
- scene.js contains houses.js, hstyles.js and hset.js word for word.

### Inferences
- The Google Street View doubt does not apply to anything the version 15 scene loads as a house.
- Delete the old house files so they can't return by accident.

### Gaps
- Only three moments were drawn in the log. All loading happens before the page reports ready, so later files are very unlikely.

## Are the new house surfaces really CC0, with a named maker?

### Takeaway
Yes. All 33 underlying pictures (11 surfaces, three each) match Poly Haven's official checksums today. All 11 item pages show "CC0 License" and a named maker.

### Cited Findings
Each checksum was computed today and compared with api.polyhaven.com/files/{id}. Each item page was opened today.

| Film name | Poly Haven item | Maker credited | Checksum |
|---|---|---|---|
| brick_red | [Red Brick](https://polyhaven.com/a/red_brick) | [Rob Tuytel: All](https://api.polyhaven.com/info/red_brick) | [3 of 3 match](https://api.polyhaven.com/files/red_brick) |
| brick_dark | [Red Brick 03](https://polyhaven.com/a/red_brick_03) | [Rob Tuytel: All](https://api.polyhaven.com/info/red_brick_03) | [3 of 3](https://api.polyhaven.com/files/red_brick_03) |
| brick_brown | [Factory Brick](https://polyhaven.com/a/factory_brick) | [Rob Tuytel: All](https://api.polyhaven.com/info/factory_brick) | [3 of 3](https://api.polyhaven.com/files/factory_brick) |
| stone_old | [Old Stone Wall](https://polyhaven.com/a/old_stone_wall) | [Charlotte Baglioni: All](https://api.polyhaven.com/info/old_stone_wall) | [3 of 3](https://api.polyhaven.com/files/old_stone_wall) |
| stone_rubble | [Castle Wall Slates](https://polyhaven.com/a/castle_wall_slates) | [Rob Tuytel: All](https://api.polyhaven.com/info/castle_wall_slates) | [3 of 3](https://api.polyhaven.com/files/castle_wall_slates) |
| stone_blocks | [Medieval Blocks 03](https://polyhaven.com/a/medieval_blocks_03) | [Rob Tuytel: All](https://api.polyhaven.com/info/medieval_blocks_03) | [3 of 3](https://api.polyhaven.com/files/medieval_blocks_03) |
| roof_slate | [Grey Roof Tiles 02](https://polyhaven.com/a/grey_roof_tiles_02) | [Rob Tuytel: All](https://api.polyhaven.com/info/grey_roof_tiles_02) | [3 of 3](https://api.polyhaven.com/files/grey_roof_tiles_02) |
| roof_clay | [Clay Roof Tiles 03](https://polyhaven.com/a/clay_roof_tiles_03) | [Amal Kumar: All](https://api.polyhaven.com/info/clay_roof_tiles_03) | [3 of 3](https://api.polyhaven.com/files/clay_roof_tiles_03) |
| wood_shop | [Dark Wood](https://polyhaven.com/a/dark_wood) | [Dimitrios Savva: Photography; Dario Barresi: Baking; Rico Cilliers: Tiling](https://api.polyhaven.com/info/dark_wood) | [3 of 3](https://api.polyhaven.com/files/dark_wood) |
| plast (made here) | from plaster_white: [White Stucco 02](https://polyhaven.com/a/white_stucco_02) | [Dimitrios Savva: All](https://api.polyhaven.com/info/white_stucco_02) | [source 3 of 3](https://api.polyhaven.com/files/white_stucco_02) |
| paint (made here) | from metal_green: [Green Metal Rust](https://polyhaven.com/a/green_metal_rust) | [Rob Tuytel: All](https://api.polyhaven.com/info/green_metal_rust) | [source 3 of 3](https://api.polyhaven.com/files/green_metal_rust) |

- **The two made here do come from those sources.** Compared with their originals, plast scores 0.995, 0.999 and 0.982, and paint 0.922, 0.976 and 0.995 (1 = identical). By eye, the same rust spots and scratches sit in the same places. (Own measurement, local files.)
- Site licence: "Our assets are all licensed as CC0, which is effectively Public Domain" — [Poly Haven licence](https://polyhaven.com/license)
- **Nothing recognisable was seen.** The 11 colour pictures were viewed. They are flat close-ups of brick, stone, tiles, plaster, paint and wood, with no sign, logo, person or whole building.
- One picture has a stated real place: Charlotte Baglioni writes that Old Stone Wall "is from the house I grew up in" — [Poly Haven record](https://api.polyhaven.com/info/old_stone_wall)

### Inferences
- That note is good evidence of the maker's own photography. Two metres of rubble wall does not identify the house.
- CC0 allows recolouring, cropping and commercial use without credit.

### Gaps
- The maker credit is Poly Haven's statement. No library can prove who pressed the shutter, but no sign of another origin was found.

## Do the windows, bread or shop sign use an outside picture?

### Takeaway
No. All of them are drawn by the project's code.

### Cited Findings
Source: local houses.js and scene.js, read in full for these parts. No web source applies.

- `WIN_T` makes a blank 2048 x 1024 canvas and draws eight squares with gradients, rectangles, curves and ellipses: dark rooms, curtains, blinds, a lamp, a plant, and shelves of loaves. It opens no file.
- `sign()` makes a blank canvas, fills a colour, draws lines and writes the text. The shop calls it with 'BAKERY'.
- Flowers, leaves, glass, iron, brass, zinc and pots are plain colours on simple shapes.

### Inferences
- "BAKERY" is a plain word for the trade, not a shop name, so it raises no brand issue.
- The sign and captions use Poppins (Open Font License, cleared earlier).

### Gaps
- None material.

## Do the houses copy a real building or a protected design?

### Takeaway
No sign of it. They are generic town houses made from number settings.

### Cited Findings
Source: local houses.js, hstyles.js and hset.js. No web source applies.

- One function, `house()`, builds every house from boxes, cylinders and outlines. The settings are width, number of windows, storey heights, door position, roof rise, chimneys and roof windows.
- Every house but the shop picks from three invented mixes: brick with stone trim, coloured plaster with shutters, and stone with corner blocks. A random-number rule places curtains and flower boxes.
- No address, building name, architect, map or reference picture appears in the code.
- The features are ordinary old-street parts: sash windows, louvred shutters, panelled doors, cornices and pitched roofs. This matches the preview frames viewed (local film9/hs/4_*.jpg).

### Inferences
- The earlier worry about the real French house (Fumay) falls away, for paid adverts too.
- hset.js keeps the old models' codes as slot names and lays out houses of set widths. Reusing rough sizes and positions copies no wall photo or 3D shape.

### Gaps
- This rests on the code and a few preview frames. No image search against real buildings was made.

## Everything else: is each picture's origin proven, not only its label?

### Takeaway
Pavement, kerb and wall are now matched to Poly Haven's originals. Grass was proven earlier. The road's label and maker are clear, but its picture could not be compared with ambientCG's own file, so that match stays unproven (very low risk).

### Cited Findings

| Item | Maker and licence | Origin of the picture | Status |
|---|---|---|---|
| Pavement | [Rob Tuytel: All](https://api.polyhaven.com/info/large_square_pattern_01), ["CC0 License"](https://polyhaven.com/a/large_square_pattern_01) | Compared today with a [copy](https://huggingface.co/datasets/hanshuo123i/polyhaven-textures-1k) whose checksum is [official](https://api.polyhaven.com/files/large_square_pattern_01): 0.996 of 1 | **Proven** |
| Kerb, coping, house trim | [Sergej Majboroda: Photography; Jenelle van Heerden: Processing](https://api.polyhaven.com/info/asphalt_04), ["CC0 License"](https://polyhaven.com/a/asphalt_04) | Same method, [official checksum](https://api.polyhaven.com/files/asphalt_04): 0.987 | **Proven** |
| Garden wall | [Rob Tuytel: All](https://api.polyhaven.com/info/castle_wall_slates), ["CC0 License"](https://polyhaven.com/a/castle_wall_slates) | Same stones in the same places, seen side by side with the official file. Score 0.65 at zero shift, because the film's copy has its shadows evened out | **Proven by eye and position** |
| Road | ambientCG [Asphalt 010](https://ambientcg.com/a/Asphalt010): "All assets are released under the Creative Commons CC0 license, making them free to use without attribution - even in commercial circumstances" | Page lists the technique as "Prodedural" (their spelling: computer-made). [MatSynth](https://huggingface.co/datasets/gvecchio/MatSynth), where the film's copy came from, records it as CC0, ambientCG, Asphalt010 | **Label confirmed; picture match not tested** |
| Grass | ambientCG [Grass 002](https://ambientcg.com/a/Grass002) and [Ground 022](https://ambientcg.com/a/Ground022), CC0 | Pixel positions matched (earlier check today) | **Proven** |
| Man, five movements | Microsoft Rocketbox, [MIT](https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/LICENSE.md) | Microsoft's own repository names its [original avatar team](https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/README.md) (Markus Wojcik, Rocketbox). Trousers made here from his own shorts | Published by the owner; how each skin picture was made is not stated |
| Beagle | Same [MIT licence](https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/LICENSE.md) | Same repository | Same |
| Cars, lamp, pillar | CC BY 4.0, credit required | Covered separately in cars_pillar_lamp.md | See that file |
| Metal star, sparks, dust | Project's own work | Drawn in code (earlier check) | **Proven** |

No picture is involved in the next items, and nothing in the film9 code changes them:

- **Sounds:** Freesound items and Kenney sounds, all CC0; the heavy punch was settled today. Example: [skid](https://freesound.org/people/martian/sounds/178889/) (earlier check).
- **Music:** "Tech House vibes", [Mixkit licence](https://mixkit.co/license/modal/musicFree/); social posts and online adverts allowed, not TV or radio (earlier check).
- **Voice:** Kokoro am_fenrir, [Apache 2.0](https://huggingface.co/hexgrad/Kokoro-82M/raw/main/README.md); turn on Instagram's AI label (earlier check).
- **Font:** Poppins Bold, [Open Font License](https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/OFL.txt) (earlier check).
- **Closing icons and gear:** Phosphor, [MIT](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE) (earlier check). Drawn shapes, not photographs.

### Inferences
- The road is plain dark asphalt with no recognisable feature. A wrong label is very unlikely, since MatSynth's name, link and tags agree with ambientCG's page.
- The earlier note that these surfaces carried only a label is now improved for pavement, kerb and wall.

### Gaps
- **Road:** ambientCG's picture hosts were blocked. A 90-second search of a [third-party copy](https://huggingface.co/datasets/nyuuzyou/ambientcg) did not reach Asphalt010. To settle it, download the 1K file from the item page and compare it.
- ambientCG's [data record](https://ambientcg.com/api/v2/full_json?id=Asphalt010&include=allData) is inconsistent: "PBRProcedural", but also "Height field photogrammetry". Either way it is published as ambientCG's own CC0 work.
- Microsoft does not say how each skin picture was made.

## What must be checked in the finished version 15?

### Takeaway
The code is clean, but the finished film must contain no old frames showing the old houses.

### Cited Findings
Source: local join14.py and film9/final. No web source applies.

- Version 14 was built from `final/master-v12.mp4`, with 894 of 2,457 frames redrawn, plus the lying-dog shots and the closing scene. The other frames came from version 12, which used the Lost Gecko houses.
- No version 15 film and no version 15 join script existed in film9 when checked.
- The closing scene page loads only the font and i3.json (icons). It shows no street.

### Inferences
- Redraw every frame before the closing scene with the film9 code, including the lying-dog shots. Don't reuse master-v12.mp4, sdog.mp4 or the old b_*.mp4 pieces. Make a new cover too, since cover-v14.png dates from the old houses.
- Take Lost Gecko out of the credits, and keep the credits for the two cars, the lamp and the pillar.

### Gaps
- The finished version 15 was not seen, because it did not exist yet.
