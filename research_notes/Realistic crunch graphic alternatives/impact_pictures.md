# Realistic impact pictures (stone, dust, sparks, metal)

Checked 28 December 2026. Downloads: `/tmp/claude-0/s/334097276221/scratchpad/crunch/photo` (87 MB). Contact sheet: `/tmp/claude-0/s/334097276221/scratchpad/crunch/photo/sheet.jpg`.

## Which free sources offer these as pictures or materials?

### Takeaway
No photographic cracked stone, glass, rubble or metal could be downloaded: ambientCG and Poly Haven have suitable CC0 materials, but their file hosts are blocked here. For the narrowed need, a realistic shape behind the existing lettering, Kenney's CC0 smoke sprites do work: stacked and tinted they make a convincing dust cloud.

### Cited Findings
Best option, a test made for these notes: `test_dust_frame/dust_frame_test.png` (1000 x 640, transparent), 46 stacked copies of Kenney `smoke_04`, `smoke_07` and `smoke_08`, tinted stone beige. The bottom of the contact sheet shows it behind placeholder lettering. Source: [Kenney pack](https://github.com/Calinou/kenney-particle-pack).

Downloaded and looked at (paths relative to the download folder; numbers here differ from the sheet, so match by file name):

| # | File | Maker and source | What it looks like | Verdict |
|---|---|---|---|---|
| 1 | `kenney_particle_pack/addons/kenney_particle_pack/smoke_07.png` | Kenney, [repackaged by Calinou](https://github.com/Calinou/kenney-particle-pack) | Soft grey dust puff, 512 px, transparent | Use, tinted stone beige |
| 2 | same folder, `smoke_08.png` | same | Lumpier dust cloud, 512 px, transparent | Use |
| 3 | same folder, `smoke_10.png` | same | Ring of dust, 512 px, transparent | Use as expanding ring |
| 4 | same folder, `dirt_03.png` | same | Scattered chips; rounded, outlined, slightly drawn | Only small, blurred, moving |
| 5 | same folder, `dirt_01.png` | same | Fewer, larger flat chips | Weak; same limits |
| 6 | `rpicster_vfx/textures/1024/alpha/effect_2.png` | Raffaele Picca, [source](https://github.com/RPicster/Godot-particle-and-vfx-textures) | Radial light streaks, 1024 px, transparent (black version one folder up) | Use, tinted orange, as impact flash; not photographed sparks |
| 7 | same folder, `effect_1.png` | same | Sparser, fainter streaks | Optional |
| 8 | `nolram_devtextures/Surface Imperfections/SurfaceImperfection_Splatter03-Roughness.png` | Nolram12345, [source](https://github.com/Nolram12345/DevTextures) | Black and white grime, 4069 px, opaque | Use as wear mask on letters; not a metal picture |

- Also viewed and rejected: `zuujis_effects/painted/smoke.webp` and `sparks.webp`, frames only 192 and 128 px high; credits say "Created by Codex for Zuujis" — [source](https://github.com/zuujis-cc0/free-game-assets-effects)
- Kenney's `spark_*` files were viewed and rejected: they show lightning, not metal sparks — [pack](https://github.com/Calinou/kenney-particle-pack)

Best realistic explosion source found, NOT downloaded and NOT seen: Unity Labs Paris released smoke, fire and explosion sequences, made in Houdini, under CC0, as flipbook sheets, EXR or TGA. Known only from a web search summary, because unity.com is blocked; whether the 2016 download links still work is unknown — [Unity blog](https://unity.com/blog/engine-platform/free-vfx-image-sequences-flipbooks)

Kenney's Smoke Particles pack (CC0; black smoke, explosion, flash and white puff styles) is also relevant, but no copy was reachable; from a search summary — [Kenney](https://kenney.nl/assets/smoke-particles)

Suitable but NOT downloaded and NOT seen (chosen by name and tags only):
- ambientCG AsphaltDamage001: a decal made by surface photogrammetry, tagged Broken and Cracks — [ambientCG](https://ambientcg.com/view?id=AsphaltDamage001)
- ambientCG Metal014, tagged scratch and steel (procedural, not photographed); Ground107 and Ground111, photogrammetry tagged rubble, debris and fragments; Rock063, photogrammetry tagged cracked and stone — [ambientCG API](https://ambientcg.com/api/v2/full_json?id=Metal014,Ground107,Ground111,Rock063&include=tagData)
- Poly Haven `concrete_debris` (Amal Kumar), `rubble` (Amal Kumar), `cracked_concrete` (Dimitrios Savva), `cracked_concrete_02` (Charlotte Baglioni), `rusty_painted_metal` (Amal Kumar) — [Poly Haven API](https://api.polyhaven.com/assets?t=textures)
- ambientCG searches for shatter, bent, dent, smoke, spark and splatter returned nothing — [ambientCG API](https://ambientcg.com/api/v2/full_json?q=smoke)

### Inferences
- A dust cloud also fits the event (car against stone) better than a fireball.
- A cracked-stone hole or metal surface still needs a real picture. Allowing `dl.polyhaven.org` and `acg-download.struffelproductions.com` would open the two best sources.

### Gaps
- Blocked by this session's network settings: unity.com, dl.polyhaven.org, cdn.polyhaven.com, acg-download.struffelproductions.com, acg-media.struffelproductions.com, docs.ambientcg.com, kenney.nl, opengameart.org, commons.wikimedia.org, upload.wikimedia.org.
- Third-party GitHub copies of Poly Haven files exist (zuujis-cc0) but were not used, because that would work around the block.
- No photographed glass cracks or spark bursts were found.

## What does each licence say about commercial use and credit?

### Takeaway
All three downloaded packs are stated to be CC0: commercial use is allowed and credit is optional.

### Cited Findings
- Kenney, licence file in the pack: "You may use these assets in personal and commercial projects. Credit (Kenney or www.kenney.nl) would be nice but is not mandatory." — [LICENSE.txt](https://github.com/Calinou/kenney-particle-pack/blob/master/LICENSE.txt)
- Kenney's own page lists the pack as Creative Commons CC0; seen only as a web search summary, since the page is blocked — [Kenney](https://kenney.nl/assets/particle-pack)
- Kenney's CC0 status outside the licence file (all from search summaries, pages not opened): Kenney's own upload on OpenGameArt is listed CC0 with credit optional — [OpenGameArt](https://opengameart.org/content/particle-pack-80-sprites); the Godot Asset Library lists the same Calinou repackage as CC0 — [Godot](https://godotengine.org/asset-library/asset/783); Kenney's support page says assets on its asset pages are CC0 and usable commercially — [Kenney support](https://kenney.nl/support)
- The repackage README, read directly: "Licensed under CC0 1.0 Universal" — [README](https://github.com/Calinou/kenney-particle-pack)
- Raffaele Picca: "The whole project is licensed as CC0, so use the information and textures how ever you please. No attribution is required!" — [README](https://github.com/RPicster/Godot-particle-and-vfx-textures)
- Nolram12345: "A small library of various CC0 textures and surface imperfections"; the repository also carries the CC0 1.0 legal text — [README](https://github.com/Nolram12345/DevTextures)
- Poly Haven: "You can use our assets for any purpose, including commercial work. You do not need to give credit or attribution when using them" — [Poly Haven licence](https://polyhaven.com/license)
- ambientCG: "All assets are released under the Creative Commons CC0 license, making them free to use without attribution - even in commercial circumstances." — [ambientCG](https://ambientcg.com/)

### Inferences
- No on-screen or caption credit is required for any of these.

### Gaps
- Kenney's page could not be opened directly to read the wording.

## Is there any sign that a file was copied from someone else?

### Takeaway
No sign of copying was seen, but no reverse image search was done.

### Cited Findings
- Kenney's licence file gives "Additional credit for creating filter templates" to Indigo Ray, Craig Nisbet, Zoltan Erdokovy, Heliagon, ThreeDee, Killst4r and Tim2501 — [LICENSE.txt](https://github.com/Calinou/kenney-particle-pack/blob/master/LICENSE.txt)
- The Kenney files come from a third-party repackage by Calinou, which links to the original page — [README](https://github.com/Calinou/kenney-particle-pack)
- Picca writes "a collection of textures I created" and says the Blender files used to render them are included — [README](https://github.com/RPicster/Godot-particle-and-vfx-textures)
- Poly Haven says its assets are "the original work of Poly Haven staff, or artists who willingly and directly donate/sell their work" — [licence](https://polyhaven.com/license)

### Inferences
- Picca's pack has the strongest origin evidence. DevTextures is the weakest: its README does not say how the textures were made.

### Gaps
- The Kenney files could not be compared with the original download. The search summary says version 1.0; the bundled licence says 1.1.
- Commits used: Calinou ab70866, RPicster 9bb6fe7, Nolram12345 a8eaaef.
