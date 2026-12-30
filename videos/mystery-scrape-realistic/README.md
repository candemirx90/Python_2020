# The Mystery Scrape: realistic version

> **Versions 6 to 14 were removed on 28 December 2026.** Their houses and shop were models by Lost Gecko, whose wall photos may come from Google Street View (the maker said so about another house). See `reports/Mystery Scrape remaining licence doubts.md`. Don't post copies of them commercially. Versions 15 to 20 have new houses built in this project; see `reports/Mystery Scrape licence check v15.md`.

The same story as `../mystery-scrape-sedan`, redrawn with realistic models. `mystery-scrape-realistic-v21.mp4` (90 seconds) is the latest finished film, and `cover.png` is its first picture. It is version 20 with new cars in the old colours: Murphy '92 is the main car and the red parked car, and the project's own unbranded car is the blue and the beige parked car. Version 20 is version 19 with eight 3D STEM objects around the gear in the closing scene. Version 19 is version 18 with the safe back-wheel path in green and the one that hits the gatepost in red. Version 18 is version 17 without the flicker on the window ledges. Version 17 adds 3D debris, dust and smoke, glossier cars, a worn dry road and leaves, on a sunny day without haze. Version 16 is version 15 with a more realistic crash sound. All six have new red brick houses and a new bakery, and every story frame was redrawn. Version 14 has the same story with the old houses. In both, the first car is beige, the cover shows sparks at the clash, a solid metal star stands behind "CRUNCH!", and the cover no longer says "Back wheels can't steer". Version 13 has the earlier dark blue car and flat star. In versions 13 to 15 the dog lies on the floor while it is dragged, and a closing scene asks viewers to follow, save and share. Version 12 (82 seconds) has the same story without the lying dog and the closing scene. The man now sees the scraped cars on a second street, the one they reach after the corner, before he walks to the gatepost. Earlier versions: v11 still shows the earlier dog and street lantern, which its maker (Shaddy) now sells; v10 shows that part on the street before the corner, v9 has the opening captions under the title, v8 keeps "Back wheels can't steer" on screen for the whole opening, v7 has a closer cover and lower last captions, and in v6 the camera flash covers the whole screen. `patchblink.py` and `redo.py` redraw chosen moments and `join.py` puts them into the film. **Do not post any version from 6 to 11 commercially:** the Shiba Inu dog in them shows strong signs of having been copied from Microsoft's 3D library. Version 12 has a different dog. See `reports/Mystery Scrape licence recheck v12.md`.

- `scene.js`, `man.js`, `shoot.py` and `render.py` draw the film. `feet.py` checks that the man stays on the pavement.
- Run `npm install` first and set `POPPINS` to the Poppins Bold font file. `m` and `anim` link to the man in `../mystery-scrape-sedan` (Microsoft Rocketbox, MIT licence). `d` holds the beagle, `Dog_Beagle_01` from the same library; its licence is `d/LICENSE-Rocketbox.md`. No credit is needed in the film, but keep that file with the models.
- The man's long trousers were made from his own shorts: `legs.py` reads the model and `trousers.py` writes `trousers.bin` and the two `trousers_*.jpg` pictures. `preview-3.jpg` shows them.

- `full.sh` renders the whole film in eight parts and adds the sound. The sound comes from `../mystery-scrape-sedan` (see its `SOUND.md`); the paths at the top of the script are from the original work folder.

- `outro` holds the closing scene: `outro3.html` draws it, `r3.py` renders it, `voice.py` makes its voice line and `sound-v13.flac` is the sound of the whole film. `join13.py` puts the parts together. The scripts use paths from the original work folder.
- The closing-scene icons are from [Phosphor Icons](https://github.com/phosphor-icons/core), MIT licence. Keep `outro/LICENSE-Phosphor.txt` with them. See `reports/Closing scene icon licence check.md`.

## Caption credit

For version 21 (pinned comment: see `TAKEOVER.md`):

> 3D models (modified), from Sketchfab, CC BY 4.0: Murphy '92 car by DanielZhabotinsky, stone pillar by jayanam, street lamp by pgonarg.
> Licence: creativecommons.org/licenses/by/4.0
> Full titles, links and changes: see the pinned comment

For versions 15 to 20. The pinned comment holds the four titles, links and changes.

> 3D models (modified), from Sketchfab, CC BY 4.0: cars by blendffnike and Barbo, stone pillar by jayanam, street lamp by pgonarg.
> Licence: creativecommons.org/licenses/by/4.0
> Full titles, links and changes: see the pinned comment

## Models

Versions 15 to 20 use only the two cars, the pillar and the street lamp. The labels such as `592cc589` in `scene.js` and `houses/hset.js` are only names for the new houses; no old house file is loaded.

Files come from the [Objaverse collection](https://huggingface.co/datasets/allenai/objaverse), which records these licences. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) allows commercial use if the makers are credited.

Version 21 uses the pillar, the street lamp, `techniques/new-cars/murphy.glb` and `techniques/new-cars/own.glb`; the two older cars are no longer in it. See `techniques/new-cars/README.md`.

| File | Model | Maker | Licence | Source |
|---|---|---|---|---|
| `techniques/new-cars/murphy.glb` | Murphy '92 - Low poly model | Daniel Zhabotinsky | CC BY 4.0 | https://sketchfab.com/3d-models/murphy-92-low-poly-model-bae7fbb58bc04de1ab2d62cd056a4652 |
| `a/4a53d586.glb` | Victorian street lamp | pgonarg | CC BY 4.0 | https://sketchfab.com/3d-models/victorian-street-lamp-4a53d586dadb499bb785daf868566667 |
| `a/4db0bcbc.glb` | SAAB 9-5 blue sedan of 1997-2001 | blendffnike | CC BY 4.0 | https://sketchfab.com/3d-models/4db0bcbc183a452eb3ef692cce2fe36f |
| `a/78f76d38.glb` | Oldsmobile Cutlass Supreme Sedan '71 | Barbo | CC BY 4.0 | https://sketchfab.com/3d-models/78f76d386a4341b0b71745bdc50fd5ab |
| `a/d82c30f8.glb` | Stone Pillar | jayanam | CC BY 4.0 | https://sketchfab.com/3d-models/d82c30f897914892a645c8bdd6e68b8e |

Changes made: car badges, number plates and tyre lettering removed; some cars repainted and scraped; sizes, colours and poses adjusted.

## Surfaces

From the [MatSynth collection](https://huggingface.co/datasets/gvecchio/MatSynth). CC0 needs no credit. They were made smaller, and the grass was edited.

| Files | Material | Licence | Source |
|---|---|---|---|
| `t/road_*` | acg_asphalt_010 | CC0 | https://www.ambientcg.com/view?id=Asphalt010 |
| `t/pave_*` | th_large_square_pattern_001 | CC0 | https://polyhaven.com/a/large_square_pattern_01 |
| `t/wall_*` | th_castle_wall_slates | CC0 | https://polyhaven.com/a/castle_wall_slates |
| `t/kerb_*` | th_asphalt_004 | CC0 | https://polyhaven.com/a/asphalt_04 |
| `t/grass_*` | ms_ground_022__grass_002 | CC0 | matsynth |

- `fx/fx.html` draws the metal star (`star(5)`) with three.js and `fx/star2x.png` is the result; it uses no outside picture. `impact.py` draws the sparks, dust and stone chips. `join14.py` puts version 14 together. Licence check: `reports/Mystery Scrape licence recheck v14.md`.

## Houses (version 15)

`houses/houses.js` builds every house from shapes, `hstyles.js` and `hset.js` hold the surfaces and the four styles, and `mk9.py` puts them into `scene.js`. Style 1, red brick, is in the film; `houses/choice.jpg` shows all four. Room interiors, curtains, loaves and the shop sign are drawn in code. `join15.py` puts the film together. The surfaces are CC0 photographs from Poly Haven and need no credit; proof for each is in `t/h/records.json`. `paint_*` and `plast_*` were made from Green Metal Rust and White Stucco 02.

| Surface | Source |
|---|---|
| Red Brick | https://polyhaven.com/a/red_brick |
| Red Brick 03 | https://polyhaven.com/a/red_brick_03 |
| Factory Brick | https://polyhaven.com/a/factory_brick |
| White Stucco 02 | https://polyhaven.com/a/white_stucco_02 |
| Old Stone Wall | https://polyhaven.com/a/old_stone_wall |
| Castle Wall Slates | https://polyhaven.com/a/castle_wall_slates |
| Medieval Blocks 03 | https://polyhaven.com/a/medieval_blocks_03 |
| Grey Roof Tiles 02 | https://polyhaven.com/a/grey_roof_tiles_02 |
| Clay Roof Tiles 03 | https://polyhaven.com/a/clay_roof_tiles_03 |
| Dark Wood | https://polyhaven.com/a/dark_wood |
| Green Metal Rust | https://polyhaven.com/a/green_metal_rust |

## Crash sound (version 16)

`crash-sound/mix16.py` makes the sound mix (run with `CR=3 CV=0.68`); `outro/sound-v16.flac` is the finished sound. All recordings are CC0, slowed down and layered. Proof is in the two `records.json` files and in `reports/Free car crunch sound alternatives.md`.

| Recording | Maker | Source |
|---|---|---|
| Steel sheet hitting | mickyman5000 | https://freesound.org/s/340494/ |
| Crushed drinks can | deleted Freesound account | https://freesound.org/s/383450/ |
| Car crash, inside the car | PauliusI | https://freesound.org/s/346300/ |
| `dull_metal_collision_02`, `metal_grit_01` | Black Lodge Games | https://opengameart.org/content/27-metal-audio-samples-sfx |

## STEM objects in the closing scene (version 20)

`outro/outro4.html` draws the closing scene (`?st=2`) and `outro/r4.py` renders it. The eight pictures in `outro/n3` are from [Noto Emoji 3D](https://github.com/googlefonts/noto-emoji/tree/3f09871afd5de7289104b2feb6192f5c196af32a/3D/png/512), downloaded on 28 December 2026 and unchanged apart from file names and re-saving. Google's files point to two licences, SIL OFL 1.1 and Apache 2.0; both allow commercial use and both texts are in that folder. Caption credit: "3D icons: Noto Emoji, © Google, github.com/googlefonts/noto-emoji (SIL OFL 1.1 / Apache 2.0)". See `reports/Noto 3D icons commercial licence.md`.

## 3D techniques (versions 17 to 20)

`techniques/mk10.py` turns the version 15 scene into `scene.js`, using `post.js` (glow, and haze and puddles that are switched off: `haze:0`, `wet:0`) and `extra.js` (debris, dust, smoke, leaves, street reflections on the cars). `chips.glb` holds the stones, paint flake and leaf, made in Blender by `techniques/chips.py`. Everything is drawn in code, so nothing here needs a credit. `join20.py` puts the film together. `techniques/choice.jpg` shows two looks that were offered; the finished film has neither puddles nor haze.

Flicker: window ledges, lintels, door surrounds, wall bands and kerbs lay exactly level with the brick or paving behind them, so the two showed in turn. `mk10.py` sets them apart by a few millimetres. `techniques/cop.js` (run by `cop.py`) lists house parts that still overlap.

To rebuild the work folder in a new session, run `build/setup.sh` and follow `TAKEOVER.md` in this folder. `build/` also holds the scripts that cut the film into pieces, redraw, join and check.

Small changes: draw again only the 41-frame pieces that hold the changed scene, then run the join script. Version 19 took about 7 minutes that way instead of an hour.
