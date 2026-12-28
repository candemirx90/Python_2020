# Which original surfaces the grass in "The Mystery Scrape" was made from

Checked 28 December 2026, about 05:41 to 05:46 UTC. "Opened" means fetched live in this check. General information, not legal advice.

Blocked by the network settings, not opened: docs.ambientcg.com (the separate ambientCG licence page), acg-media.struffelproductions.com (ambientCG pictures), dl.polyhaven.org (Poly Haven downloads), datasets-server.huggingface.co. The MatSynth and ambientCG pictures were read from Hugging Face, which is allowed.

## What do MatSynth's records say for the blend and the single materials?

### Takeaway
MatSynth's own record names the two ingredients: the blend's name field is "Ground 022 X Grass 002". It marks the blend CC0. It gives no link and does not say which library they came from; the picture test settles that.

### Cited Findings
- Record for ms_ground_022__grass_002, read from the data file: name "Ground 022 X Grass 002", method "blend", licence "CC0", source "matsynth", link blank, authors blank, version date 2023-10-31. — [MatSynth](https://huggingface.co/datasets/gvecchio/MatSynth)
- MatSynth has no single-material record for ground 022 or grass 002. They occur only inside blends, for example "Ground 022 X Snow 006", "Gravel 003 X Grass 002" and "Paving Stones 014 X Grass 002", all marked CC0. (Search of this project's 5,736-record index, extracted from the data files on 27 December.) — [MatSynth](https://huggingface.co/datasets/gvecchio/MatSynth)

### Inferences
- The earlier note that the ingredients "are not officially named" is corrected: names are given, the source library is not.

### Gaps
- MatSynth does not state the ingredients' library or link in the record.

## Do the pictures match?

### Takeaway
Proven, to a practical certainty. The blend is ambientCG Grass002 laid over ambientCG Ground022, pixel position for pixel position. The film's grass is a patched close-up of one corner of that blend, almost entirely Grass002.

### Cited Findings
Method: fine-detail correlation (1.00 = identical, about 0 = unrelated). Pictures at 1024 x 1024, cut into 1,024 squares, same position, no shifting or turning. ambientCG 1K colour pictures came from a [third-party Hugging Face copy](https://huggingface.co/datasets/nyuuzyou/ambientcg), labelled cc0-1.0, which says its images were taken from ambientcg.com and recompressed. MatSynth pictures came from [MatSynth](https://huggingface.co/datasets/gvecchio/MatSynth). The numbers below are this check's own measurements.

| Compared with the MatSynth blend | Whole-picture correlation | Squares above 0.8 | Median square |
|---|---|---|---|
| ambientCG Grass002 | 0.432, best at zero shift | 56.1% | 0.90 |
| ambientCG Ground022 | 0.396, best at zero shift | 3.8% (18.0% above 0.6) | 0.13 |
| Nine controls: ambientCG Grass001, 003, 004, 005, 008, Ground037, Gravel022; Poly Haven leafy_grass, grass_ground | -0.011 to 0.016; at most 0.032 at any shift | 0.0% each | about 0 |

- Together the two ingredients explain 81.8% of the squares above 0.6. The rest are mostly mixed grass-and-stone squares.
- Cross-check: a different blend, "Ground 022 X Snow 006", matches Ground022 (0.235, zero shift) and not Grass002 (0.003). "Gravel 003 X Grass 002" matches Grass002 (0.180, zero shift) and not Ground022 (0.000).
- The film file grass_b.jpg is a 752 x 752 pixel part of the 4096 blend (left edge, x=0, y=1440), enlarged to 1024. Correlation with that part is 0.446.
- Film file straight against each single surface: Grass002 0.529 at exactly that spot, which is also its best spot anywhere. Ground022 is 0.008 there. The best score for any control anywhere is 0.087.
- Seen by eye in the side-by-side picture: the same two broad leaves sit in the same places in the film, the blend and Grass002. The same stones, in the same shapes and places, sit in the blend and Ground022. The controls share nothing.
- Side-by-side: /tmp/claude-0/s/334097276221/scratchpad/lic15/grass_compare.jpg (made and viewed).

### Inferences
- The film-to-blend score is below 1 because the project edited the picture: stones were covered with small square patches of grass. A few pale specks of Ground022 stone remain, so both ingredients count.
- Unrelated pictures cannot line up at zero shift like this by chance. The names, tags and pictures all agree.

### Gaps
- The ambientCG pictures were not taken from ambientCG's own server (blocked). The copy is third-party, but MatSynth's separate copy holds the same picture under the same names, so mislabelling is very unlikely.
- Not every patched square of the film picture could be traced: in the fine test 52% of small squares scored above 0.7 in the nearby part of the blend. The patches look like grass from the same picture, as the project README says only that "the grass was edited".

## What do the ambientCG pages say today?

### Takeaway
Both item pages opened. Each states that all ambientCG assets are CC0, usable commercially without credit.

### Cited Findings
- Grass 002: tags green, ground; released 2021-03-28; technique "Prodedural" (their spelling, so computer-made); about 1.4 m x 1.4 m. — [ambientCG Grass002](https://ambientcg.com/a/Grass002)
- Ground 022: tags pebbles, river, rock, rocks, stone; released 2018-11-29; technique "Surface Photogrammetry"; "The color map of this material was re-processed for better tiling on Jan 24th 2021." — [ambientCG Ground022](https://ambientcg.com/a/Ground022)
- Both pages: "Are the assets really free for any purpose? Yes. All assets are released under the Creative Commons CC0 license, making them free to use without attribution - even in commercial circumstances. See the License page." — [Grass002](https://ambientcg.com/a/Grass002), [Ground022](https://ambientcg.com/a/Ground022)

### Inferences
- Both ingredients are CC0 at source and MatSynth marks the blend CC0, so commercial use on Instagram is allowed and no credit is needed. No replacement is required for licence reasons.

### Gaps
- The separate licence page, docs.ambientcg.com/license, is blocked here and was not read. The licence statement is on the item pages themselves.

## Can a directly CC0 grass be obtained here?

### Takeaway
Yes. The recommended replacement is ambientCG Grass002 itself: the same grass without the stones or patches. It is optional.

### Cited Findings
- Saved: /tmp/claude-0/s/334097276221/scratchpad/lic15/grass_new.jpg, Grass002 colour picture, 1024 x 1024, with its record in grass_new_record.json beside it. Licence CC0 on the [item page](https://ambientcg.com/a/Grass002). File from the [Hugging Face copy](https://huggingface.co/datasets/nyuuzyou/ambientcg), whose record gives the original download address, ambientcg.com/get?file=Grass002_1K-JPG.zip.
- Alternative with a checksum-proven file: Poly Haven Leafy Grass by Charlotte Baglioni, 1024 x 1024, saved as grass_new_alt_leafy_grass.jpg. Item page metadata: "CC0 1.0 Universal - public domain dedication, no attribution required". — [Poly Haven leafy_grass](https://polyhaven.com/a/leafy_grass)
- The Leafy Grass file came from a [Hugging Face copy](https://huggingface.co/datasets/hanshuo123i/polyhaven-textures-1k), but its MD5, 0dbc071e91d6905edfcfbe8eb785a1ab, equals the one [Poly Haven's own API](https://api.polyhaven.com/files/leafy_grass) publishes. It is the official file.
- MatSynth holds no single grass surface from ambientCG or Poly Haven, only blends and paving or cobbles with grass. — [MatSynth](https://huggingface.co/datasets/gvecchio/MatSynth)

### Inferences
- Grass002 keeps the look. Leafy Grass is lighter, with many brown leaves, so it would visibly change the scene.
- The film currently shows an enlarged part (about 18% of the tile's width). At 1K, Grass002 would be softer at that zoom; use it at a smaller scale with more repeats, or get the 4K file from ambientCG on an open network.

### Gaps
- Neither replacement was tried in the film.
