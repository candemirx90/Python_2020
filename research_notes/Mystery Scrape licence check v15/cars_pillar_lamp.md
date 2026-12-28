# Origin check of the two cars, stone pillar and street lamp (v15)

Checked 28 December 2026. General information, not legal advice. "Opened" = Sketchfab API record read directly. "Files" = the glb files in film8/a, whose embedded pictures were all extracted and looked at. "Search extract" = page not opened.

## Are the four models safe, by origin as well as by label?

### Takeaway
No problem found: three are clear and the Oldsmobile has one small, low doubt (the maker does not say whose photos were behind the photogrammetry guide). None of the four needs replacing. No embedded picture looks like a photograph of a place or car, and no maker names Street View, a game, or another person's model as a source.

### Cited Findings

| Model | Maker | Licence today | What the maker says | What the files show | Sign of a copy | Rating |
|---|---|---|---|---|---|---|
| [Saab 9-5](https://api.sketchfab.com/v3/models/4db0bcbc183a452eb3ef692cce2fe36f) | blendffnike | CC BY 4.0, commercial use allowed | Made in Blender; lists each hand-coloured part; "I renamed the logo to 'svab'"; "I still drive this car". Names no reference pictures | 18 pictures: drawn lights, glass, underside, tyre and paint maps. No photo. Tyre and underside carry the maker's own name. Parts are linked from the maker's own "saab_wheel.blend" | None found. 10 comments, none claims a copy | **Clear** |
| [Oldsmobile Cutlass Supreme '71](https://api.sketchfab.com/v3/models/78f76d386a4341b0b71745bdc50fd5ab) | Barbo | CC BY 4.0, commercial use allowed | "Photogrammetry was used to construct an accurate blueprint/cage from which the model was created"; side chrome changed to the 1972 type. Tags: Blender, Photoshop, Substance Painter. Does not say whose photos | 17 pictures: flat painted maps, drawn badges, tyre and plate reading "8B B4RBO". No photo or scan texture | None against Barbo. 31 comments returned, none claims a copy | **Small doubt (low)**: photo source not stated |
| [Stone Pillar](https://api.sketchfab.com/v3/models/d82c30f897914892a645c8bdd6e68b8e) | jayanam | CC BY 4.0, commercial use allowed | "Sculpted and retopoed with Blender, textured with Substance Painter", with own making-of video | 3 pictures: grey stone colour, roughness, normal, all baked to this shape. No photo, text or logo | None found. 5 comments, none claims a copy | **Clear** |
| [Victorian street lamp](https://api.sketchfab.com/v3/models/4a53d586dadb499bb785daf868566667) | pgonarg | CC BY 4.0, commercial use allowed | "Modeled in Blender, textured in Substance Painter" | 10 pictures: dark iron, frosted glass and bulb with generated-looking dirt. No photo, text or logo | None found. No comments | **Clear** |

- Oldsmobile comments include Sketchfab staff picking and featuring it in January 2020 — [comments](https://api.sketchfab.com/v3/comments?model=78f76d386a4341b0b71745bdc50fd5ab&count=100) (both pages read).
- Saab maker told a commenter "I'm just a beginner" and said yes to use in a game — [comments](https://api.sketchfab.com/v3/comments?model=4db0bcbc183a452eb3ef692cce2fe36f&count=100).
- blendffnike's 10 models include a separate Saab wheel and an unfinished "Fourd conFusion" hatchback, also with a changed logo — [models](https://api.sketchfab.com/v3/models?user=blendffnike).
- Barbo's 21 models include cars marked © Pixel Perfect Dude & Lionsharp Studios for the game #DRIVE; the Oldsmobile has no such note — [models](https://api.sketchfab.com/v3/search?type=models&user=barbo-autos&count=24).
- pgonarg does disclose outside material: the horse says "I do not own the original texture" and credits a Britannica photo, and a sword credits a concept artist. The lamp has no such note — [models](https://api.sketchfab.com/v3/models?user=pgonarg).
- Another user's pillar says it was "made after the tutorial series provided by Jayanam", which supports jayanam as the origin of a pillar tutorial — [Pillar, Fenes.Octavian](https://api.sketchfab.com/v3/models/50cb792b80fa45f0b263919d79da24c7).

### Inferences
- The Street View problem does not repeat: there, photos were on the walls. Here no photo is visible in the files, and the Oldsmobile's photos served only as a modelling guide.
- The wheel part names, own lettering and beginner's comment fit self-made work on the Saab. This is supporting evidence, not proof.
- pgonarg's openness on other models makes the lamp's silence mildly reassuring.
- Substance Painter normally comes with its own materials; which ones were used on the lamp and pillar is not stated.

### Gaps
- Whose photos fed the Oldsmobile photogrammetry: not stated, and a web search found no making-of.
- The jayanam video (youtu.be/e0CwLvcmXQQ) could not be opened: YouTube is blocked here. Title and contents unverified; only the maker's description links it.
- "None found" is not proof of originality. Meshes were not compared with game files.

## Which embedded pictures does the film show?

### Takeaway
Brand badges, plates and tyre lettering are kept out of view. One tiny brand mark is still in the material used: "Sealed Beam / Guide / T-3" on the Oldsmobile headlight glass.

### Cited Findings
Source for this section: scene file /tmp/claude-0/s/334097276221/scratchpad/film9/scene.js and the glb files. Read from code and texture coordinates; no finished film frames were checked.

- **Saab:** parts named Logo, Number_Plane and Wheel_Brakes are left out, so the "SVAB" badge and "SHW 239" plate are not shown. Both Saabs are repainted, but the paint picture still supplies light and shade. Lights, glass, trim, underside and tyre pictures are shown. The faint "by BLENDFFNIKE" tyre text remains.
- **Oldsmobile:** badge, Circle, ground and plate parts are left out, so the "Cutlass Supreme" script, rocket emblem, "Oldsmobile" ground text and Idaho plate are not shown. The remaining trim uses the plain chrome strips of the badge picture, apart from a sliver of plain metal on the emblem with no readable mark.
- **Oldsmobile tyres:** the picture says "Cooper Cobra Radial G/T", but the film's shader paints the tyre plain black and removes its relief.
- **Oldsmobile paint:** car V1 keeps the maker's blue paint picture; V3 is repainted.
- **Pillar and lamp:** all their pictures are shown.

### Inferences
- The headlight text should be unreadable at normal reel size. To be tidy, blank it or use plain glass.

### Gaps
- Real car shapes and names (Saab, Oldsmobile) are not covered by the modeller's CC BY licence. Keep the badges off and do not use the names in advertising text beyond the credit.

## Any earlier identical models?

### Takeaway
No earlier identical model was found, but this rests on search extracts and earlier Sketchfab comparisons, not on mesh comparison with games.

### Cited Findings
- Search extracts list BeamNG mods of a [1999 Saab 9-5 sedan](https://www.beamng.com/resources/1999-saab-9-5-3-0t-v6-se-sportsedan.14429/) and [2002 9-5 Aero](https://beamng.com/resources/saab-9-5-aero-2002-m-t.10607/), and a [GTA 5 2004 9-5](https://ca.gta5-mods.com/vehicles/saab-9-5-2004-add-on). No result links them to this model.
- A search extract lists an [Assetto Corsa "Cutlass Supreme Holiday Sedan 1971" mod](https://www.modland.net/assetto-corsa-mods/cars/oldsmobile-cutlass-supreme-holiday-sedan-1971.html), described as added recently. Its source could not be checked.
- For Forza, searches returned only forum threads asking for these cars: [Saab](https://forums.forza.net/t/saab-9-5-1997-2010/561070), [Cutlass](https://forums.forza.net/t/oldsmobile-cutlass-1968-1972/560604) (search extracts).
- The v12 check compared model sizes on Sketchfab: no twin for the Saab, pillar or lamp; two for the Oldsmobile, both later (2022 and 2025) — research_notes/Mystery Scrape licence recheck v12/models.md.

### Inferences
- The later Oldsmobile twins are probably re-uploads of Barbo's 2020 model.

### Gaps
- The BeamNG and modland pages are blocked here, so their dates and credits were not read.

## Replacement or fix

### Takeaway
No replacement is needed.

### Cited Findings
- The Saab is already in the film and rates clear — [record](https://api.sketchfab.com/v3/models/4db0bcbc183a452eb3ef692cce2fe36f).

### Inferences
- If even the low Oldsmobile doubt is unwanted, use the Saab for all cars in different colours. Repainting the Oldsmobile would not remove the doubt, because it concerns the shape guide, not the surfaces.
- Keep all four credits and state that the models were modified.

### Gaps
- No new replacement car was searched for.

Blocked hosts: www.youtube.com, www.artstation.com, www.blendernation.com, polycount.com, www.modland.net, www.beamng.com. Not worked around.
