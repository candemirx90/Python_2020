# The Mystery Scrape: realistic version

> **Post only version 15 or 16 commercially.** The houses and the shop in versions 6 to 14 are models by Lost Gecko, whose wall photos may come from Google Street View (the maker said so about another house). See `reports/Mystery Scrape remaining licence doubts.md`. Version 15 has new houses built in this project; see `reports/Mystery Scrape licence check v15.md`.

The same story as `../mystery-scrape-sedan`, redrawn with realistic models. `mystery-scrape-realistic-v16.mp4` (90 seconds) is the latest finished film, and `cover.png` is its first picture. It is version 15 with a more realistic crash sound. Both have new red brick houses and a new bakery, and every story frame was redrawn. Version 14 has the same story with the old houses. In both, the first car is beige, the cover shows sparks at the clash, a solid metal star stands behind "CRUNCH!", and the cover no longer says "Back wheels can't steer". Version 13 has the earlier dark blue car and flat star. In versions 13 to 15 the dog lies on the floor while it is dragged, and a closing scene asks viewers to follow, save and share. Version 12 (82 seconds) has the same story without the lying dog and the closing scene. The man now sees the scraped cars on a second street, the one they reach after the corner, before he walks to the gatepost. Earlier versions: v11 still shows the earlier dog and street lantern, which its maker (Shaddy) now sells; v10 shows that part on the street before the corner, v9 has the opening captions under the title, v8 keeps "Back wheels can't steer" on screen for the whole opening, v7 has a closer cover and lower last captions, and in v6 the camera flash covers the whole screen. `patchblink.py` and `redo.py` redraw chosen moments and `join.py` puts them into the film. The `preview-*.jpg` files show stills made before the final render. **Do not post any version from 6 to 11 commercially:** the Shiba Inu dog in them shows strong signs of having been copied from Microsoft's 3D library. Version 12 has a different dog. See `reports/Mystery Scrape licence recheck v12.md`.

- `scene.js`, `man.js`, `shoot.py` and `render.py` draw the film. `feet.py` checks that the man stays on the pavement.
- Run `npm install` first and set `POPPINS` to the Poppins Bold font file. `m` and `anim` link to the man in `../mystery-scrape-sedan` (Microsoft Rocketbox, MIT licence). `d` holds the beagle, `Dog_Beagle_01` from the same library; its licence is `d/LICENSE-Rocketbox.md`. No credit is needed in the film, but keep that file with the models.
- The man's long trousers were made from his own shorts: `legs.py` reads the model and `trousers.py` writes `trousers.bin` and the two `trousers_*.jpg` pictures. `preview-3.jpg` shows them.

- `full.sh` renders the whole film in eight parts and adds the sound. The sound comes from `../mystery-scrape-sedan` (see its `SOUND.md`); the paths at the top of the script are from the original work folder.

- `outro` holds the closing scene: `outro3.html` draws it, `r3.py` renders it, `voice.py` makes its voice line and `sound-v13.flac` is the sound of the whole film. `join13.py` puts the parts together. The scripts use paths from the original work folder.
- The closing-scene icons are from [Phosphor Icons](https://github.com/phosphor-icons/core), MIT licence. Keep `outro/LICENSE-Phosphor.txt` with them. See `reports/Closing scene icon licence check.md`.

## Caption credit

For versions 15 and 16. The pinned comment holds the four titles, links and changes.

> 3D models (modified), from Sketchfab, CC BY 4.0: cars by blendffnike and Barbo, stone pillar by jayanam, street lamp by pgonarg.
> Licence: creativecommons.org/licenses/by/4.0
> Full titles, links and changes: see the pinned comment

## Models

Versions 15 and 16 use only the two cars, the pillar and the street lamp. The Lost Gecko files were used in versions 6 to 14.

Files come from the [Objaverse collection](https://huggingface.co/datasets/allenai/objaverse), which records these licences. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) allows commercial use if the makers are credited.

| File | Model | Maker | Licence | Source |
|---|---|---|---|---|
| `a/4a53d586.glb` | Victorian street lamp | pgonarg | CC BY 4.0 | https://sketchfab.com/3d-models/victorian-street-lamp-4a53d586dadb499bb785daf868566667 |
| `a/4db0bcbc.glb` | SAAB 9-5 blue sedan of 1997-2001 | blendffnike | CC BY 4.0 | https://sketchfab.com/3d-models/4db0bcbc183a452eb3ef692cce2fe36f |
| `a/592cc589.glb` | Nivelles House 1 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/592cc5891ef34ab98abdeaa8b9b1fba8 |
| `a/65523e6f.glb` | Nivelles House 2 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/65523e6f1e3c46d9930aa727a457cf0f |
| `a/6b4c99fc.glb` | Nivelles House 4 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/6b4c99fce4c94fc99ba6cfb3b4502e1b |
| `a/78f76d38.glb` | Oldsmobile Cutlass Supreme Sedan '71 | Barbo | CC BY 4.0 | https://sketchfab.com/3d-models/78f76d386a4341b0b71745bdc50fd5ab |
| `a/813d5deb.glb` | Cork Shop 1 [Ireland] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/813d5debc1fd4e37a0fb77b1bfe81cf8 |
| `a/8d8c5341.glb` | Nivelles House 5 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/8d8c5341da4f4487a71897a3762c0aa8 |
| `a/9304c869.glb` | Feluy Village House 1 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/9304c869ff07425399a054d548bdf4fb |
| `a/9a6bbcb6.glb` | Nivelles House 9 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/9a6bbcb6da704592b368e29b87cac11d |
| `a/b75d4fbb.glb` | Fumay House 1 [France] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/b75d4fbbee614c4898ee5214b9fd04aa |
| `a/bfc66126.glb` | Nivelles House 10 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/bfc66126b51a448faa3db605d9b6b4a9 |
| `a/c833292d.glb` | Nivelles House 8 [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/c833292dba6e4d41a750d03471ac52c3 |
| `a/d82c30f8.glb` | Stone Pillar | jayanam | CC BY 4.0 | https://sketchfab.com/3d-models/d82c30f897914892a645c8bdd6e68b8e |
| `a/e837c48d.glb` | Nivelles House 10b [Belgium] | Lost Gecko | CC BY 4.0 | https://sketchfab.com/3d-models/e837c48da1a24890a2b43123857e1fe6 |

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

- `fx/fx.html` draws the metal star (`star(5)`) with three.js and `fx/star2x.png` is the result; it uses no outside picture. `impact.py` draws the sparks, dust and stone chips. `join14.py` puts version 14 together. The `fx/choice-*.jpg` pictures show the effects that were offered. Licence check: `reports/Mystery Scrape licence recheck v14.md`.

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
