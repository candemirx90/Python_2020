# Free 3D street lamps in Objaverse to replace the Shaddy lantern

Method and limits (checked 27 Dec 2026). All 160 Objaverse metadata files were filtered for lamp words and the licences "by" and "cc0" (3,806 entries); 125 files were downloaded and rendered. sketchfab.com is blocked here, so no Sketchfab page was opened: "seen by search" means a web-search extract only. Local .glb folder: /tmp/claude-0/s/334097276221/scratchpad/lamp1/web/g/ . Contact sheet: /tmp/claude-0/s/334097276221/scratchpad/lamp1/lanterns.jpg

## Which lamps are realistic, old European and recorded as CC BY 4.0 or CC0?

### Takeaway
Six fit. For looks the best is A (Street lamp post, Faheem Yusuf); B (Victorian street lamp, pgonarg) is nearly as good and has the best current licence evidence. All six are CC BY 4.0; no suitable CC0 lamp was found.

### Cited Findings
Ranked for realism and fit:
- **A. "Street lamp post", Faheem Yusuf (@FameProductions)**, id 82818c1deeb24b2fbe84ba6cc20f79ef. Classic gas-lamp shape with ladder bar, light rust. — [Sketchfab link](https://sketchfab.com/3d-models/street-lamp-post-82818c1deeb24b2fbe84ba6cc20f79ef); licence "by" in [Objaverse metadata](https://huggingface.co/datasets/allenai/objaverse)
- **B. "Victorian street lamp", pgonarg**, id 4a53d586dadb499bb785daf868566667. Gas lamp with bulb and clear glass; plainer, very dark post. — [Sketchfab link](https://sketchfab.com/3d-models/victorian-street-lamp-4a53d586dadb499bb785daf868566667); [Objaverse](https://huggingface.co/datasets/allenai/objaverse)
- **C. "Victorian Street Lamp", Discover (@Discovered)**, id b7cebcfb4b1c4d4a97e22072800704ca. Ornate, three hanging lanterns; the most detailed and grandest. — [Sketchfab link](https://sketchfab.com/3d-models/victorian-street-lamp-b7cebcfb4b1c4d4a97e22072800704ca); [Objaverse](https://huggingface.co/datasets/allenai/objaverse)
- **D. "Street Lamp", danatomashevych**, id 99b06af01eae45c09c941255e9bfbb4e. Curved single lantern, bulb, dirty glass. — [Sketchfab link](https://sketchfab.com/3d-models/street-lamp-99b06af01eae45c09c941255e9bfbb4e); [Objaverse](https://huggingface.co/datasets/allenai/objaverse)
- **E. "Old Street Lamp", MediaVisionLabs**, id 4a362ebad74d4ef49fa5b325b3295dbd. Scrolled side arm, dome shade; looks early electric rather than gas. — [Sketchfab link](https://sketchfab.com/3d-models/old-street-lamp-4a362ebad74d4ef49fa5b325b3295dbd); [Objaverse](https://huggingface.co/datasets/allenai/objaverse)
- **F. "Victorian Street Lamp", Luca Giardina (@Blulike1969)**, id d4006d2762ab434cb262d46d69433f1f. WALL lantern on a scroll bracket. — [Sketchfab link](https://sketchfab.com/3d-models/victorian-street-lamp-d4006d2762ab434cb262d46d69433f1f); [Objaverse](https://huggingface.co/datasets/allenai/objaverse)

### Inferences
- The ranking is a visual judgement from daylight renders.

### Gaps
- Only lamps whose names contain a lamp word were considered; about 125 were viewed.

## Licence text in each file, size and standing

### Takeaway
Every finalist's own .glb names the maker, source page and "CC-BY-4.0". Largest texture in these copies is 1024 px.

### Cited Findings
Embedded text in all six: "license": "CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)", with matching author, title and source. Measured from the [Objaverse files](https://huggingface.co/datasets/allenai/objaverse):

| | Triangles | Textures | Build and standing |
|---|---|---|---|
| A | 3,062 | 4 x 1024 | One mesh, one material (blended with the glass); upright, base on ground |
| B | 2,508 | 10 x 1024 | 8 meshes, 3 materials; post is one mesh; upright, base on ground; thin foot |
| C | 166,368 | 9 x 1024 | 145 meshes; upright on ground; has a large invisible ground plane ("lambert1", opacity 0) to delete, else automatic scaling is wrong |
| D | 21,434 | 4 x 1024, 1 x 256 | 3 meshes, 2 materials; separate glass; upright, base on ground |
| E | 36,312 | 3 x 1024 | 3 meshes (body, bulb, glass); body one mesh; upright, base on ground |
| F | 39,698 | 10 x 1024 | 3 meshes; no post, wall mount; panes are opaque cream, not clear glass |

- CC BY 4.0 allows commercial use with credit, a licence link and a note of changes. — [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### Inferences
- A uses one blended material for iron and glass, so check for drawing-order faults and turn on depth writing if needed.

### Gaps
- Larger original textures may exist on Sketchfab; not checked.

## What does Sketchfab appear to show today?

### Takeaway
B, C and F: page seen by search as a free download under CC Attribution. E: page seen as free download, licence not shown. A and D: only the maker's profile was seen, listing the lamp; the lamp's own page and licence were not seen.

### Cited Findings
- A: model page not seen; profile seen, listing "Street lamp post" with a download option — [profile](https://sketchfab.com/FameProductions)
- B: seen, "Download Free 3D model", CC Attribution, about 2.5k triangles — [page](https://sketchfab.com/3d-models/victorian-street-lamp-4a53d586dadb499bb785daf868566667)
- C: seen, "Download Free 3D model", CC Attribution, about 166k triangles — [page](https://sketchfab.com/3d-models/victorian-street-lamp-b7cebcfb4b1c4d4a97e22072800704ca)
- D: model page not seen; profile seen, listing "Street Lamp" — [profile](https://sketchfab.com/danatomashevych)
- E: seen, "Download Free 3D model"; licence not in the extract — [page](https://sketchfab.com/3d-models/old-street-lamp-4a362ebad74d4ef49fa5b325b3295dbd)
- F: seen, "Download Free 3D model", CC Attribution, about 39.7k triangles — [page](https://sketchfab.com/3d-models/victorian-street-lamp-d4006d2762ab434cb262d46d69433f1f)

### Inferences
- No finalist was found for sale, but absence from a search is weak evidence.

### Gaps
- Someone should open the A, D and E pages in a normal browser before use.
- A $5 "Victorian Street Lamp (High Quality Low Poly)" is on [ArtStation](https://www.artstation.com/marketplace/p/Vgn5v/victorian-street-lamp-high-quality-low-poly); seller not shown. Its about 14,000 polygons match none of the finalists.

## Signs that the uploader did not make the model

### Takeaway
None found for the six: no logos or brand names in descriptions or in the colour textures viewed.

### Cited Findings
- B's maker says it was "Modeled in Blender, textured in Substance Painter"; D's says it is part of a bigger location they are building; F links an ArtStation portfolio. — [Objaverse metadata](https://huggingface.co/datasets/allenai/objaverse)
- Excluded: "Street Lantern" by sergeilihandristov (815fdd00): clock face carries a "Kensington" station name, and a search extract mentions a "Buy on Fab" button — [page](https://sketchfab.com/3d-models/street-lantern-815fdd007acd4989be0d8b29dddd5b41)
- Not chosen: "Street lights" by U-like (71853da4), nice shape but visibly faceted and not seen by search; "Old English Street Lamp (.obj)" by rhcreations (6341be23), seen as CC Attribution but flat, plain surface — [page](https://sketchfab.com/3d-models/old-english-street-lamp-obj-6341be23fc704d19967944359a410d68)

### Inferences
- A, C and E give no making-of statement, so authorship rests on the uploader's licence claim.

### Gaps
- No reverse-image or geometry comparison with games was possible.
