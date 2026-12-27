# Street lantern models outside Sketchfab/Objaverse (checked 27 December 2026)

Evidence labels: **[opened]** = page or file read directly; **[search]** = seen only in search results; **[index]** = read in a third-party asset index; **[not seen]**.
Picture of the candidates: /tmp/claude-0/s/334097276221/scratchpad/lamp2/lanterns.jpg

## Does Poly Haven have suitable lamps, and can they be reached?

### Takeaway
Yes. Street Lamp 02 (wall bracket) and Street Lamp 01 (post) are the best matches found: realistic, Victorian style, CC0. polyhaven.com is blocked here. The meshes were obtained from a Hugging Face research copy whose own label is "internal-research", so the film should use the official download.

### Cited Findings
- `street_lamp_02`, Josh Dean, CC0, wall-mounted Victorian lamp, about 1.7 m, about 20K triangles [search] — [Poly Haven](https://polyhaven.com/a/street_lamp_02)
- `street_lamp_01`, Josh Dean, CC0, cast-iron post, about 3.9 m, about 31K triangles, 8K [search] — [Poly Haven](https://polyhaven.com/a/street_lamp_01). An index gives CC0-1.0, 30,610 triangles, 0.70 x 0.39 x 3.87 m, max texture 8192 px [index] — [codepawl/asset-index](https://huggingface.co/datasets/codepawl/asset-index)
- Other lanterns, not street lamps: `Lantern_01` (hurricane lantern, 0.3 m, 4K) — [page](https://polyhaven.com/a/Lantern_01); `wooden_lantern_01` (0.5 m, 8K) — [page](https://polyhaven.com/a/wooden_lantern_01); `lantern_chandelier_01` (ceiling, 0.9 m, 8K) — [page](https://polyhaven.com/a/lantern_chandelier_01) [all search]
- `street_lamp` (no number) is an HDRI, not a model [search] — [page](https://polyhaven.com/a/street_lamp)
- Licence: any purpose, including commercial; no credit required [search] — [Poly Haven licence](https://polyhaven.com/license)
- A Hugging Face dataset holds a GLB of both lamps. Its card says "Source models are CC0 Poly Haven assets" but labels the package `license_name: internal-research` [opened] — [StabilityLabs dataset](https://huggingface.co/datasets/StabilityLabs/polyhaven-pbr-cycles-576-azim21-dynorbit-multi-light)
- Both GLBs were extracted and rendered: 30,610 and 20,338 triangles, images named 4K, separate glass and bulb materials, height normalised to 1 unit [opened] — [same dataset](https://huggingface.co/datasets/StabilityLabs/polyhaven-pbr-cycles-576-azim21-dynorbit-multi-light)
- A GitHub mirror lists both lamps, by Josh Dean, with links to the originals; its repository listing is tagged CC0-1.0 [README opened, model files not fetched] — [zuujis-cc0/polyhaven-models-lighting](https://github.com/zuujis-cc0/polyhaven-models-lighting)

### Inferences
- The "internal-research" label probably cannot remove CC0 from the unmodified meshes, but it leaves an unclear paper trail. Use the copy for preview only and take the film file from polyhaven.com.
- Both lamps contain an electric bulb. For a gas-era street, hide the bulb material or replace it with a flame.

### Gaps
- polyhaven.com, api.polyhaven.com and dl.polyhaven.org are blocked; no Poly Haven page was opened.
- Attaching the GitHub mirror to the session was denied by the permission system, so its files were not fetched.
- The 8K figure for street_lamp_02 was not seen explicitly.

## What do other sources offer, under what licence and in what style?

### Takeaway
Several CC0 files downloaded, but only the Khronos "Lantern" is close to realistic, and it is a rustic wooden post. The others are game-like. BlenderKit has promising Victorian lamps that could not be opened.

### Cited Findings
- Khronos sample "Lantern", Microsoft (sbtron), 2017, CC0; "Old wooden street light"; downloaded GLB has 5,394 triangles [opened] — [README](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/Lantern/README.md)
- "Gas Wall Lantern 3D Model", codeinfernogames, CC0; licence.txt in the zip says "Free to use in your projects, commercial or not"; 144 triangles, one texture [original page: search; file and licence: opened through a mirror] — [OpenGameArt](https://opengameart.org/content/gas-wall-lantern-3d-model), [mirror](https://huggingface.co/datasets/nyuuzyou/OpenGameArt-CC0)
- "medieval street lamp", PolygonDan, CC0; four low-poly post lamps, only number 3 has UVs, no textures [file and licence opened through mirror] — [OpenGameArt](https://opengameart.org/content/medieval-street-lamp)
- "Statue holding Lightpost", Colorado Stark, CC0; textured, 6,294 triangles; downloaded, not rendered [mirror metadata opened] — [OpenGameArt](https://opengameart.org/content/statue-holding-lightpost)
- OpenGameArt "Old Street Lamp" is CC-BY 3.0, so credit is required [search] — [page](https://opengameart.org/content/old-street-lamp)
- Kenney Graveyard Kit `lightpost-single`, CC0, low-poly; downloaded and rendered [index and file] — [Kenney](https://kenney.nl/assets/graveyard-kit), [mirror](https://huggingface.co/datasets/codepawl/kenney-glb)
- Quaternius Modular Streets has single, double and triple street lights, CC0 [index]; not rendered — [Quaternius](https://quaternius.com/packs/modularstreets.html), [mirror](https://huggingface.co/datasets/codepawl/quaternius-glb)
- BlenderKit "Victorian Gas Street Light": free, marked Creative Commons Zero [search] — [page](https://www.blenderkit.com/asset-gallery-detail/316cc7bd-5fcc-46fb-8b1f-fb0a8fd770e4/)
- BlenderKit "Antique Wall Light", Joyble: free, Royalty Free, 24,467 polygons, lantern-shaped wall lamp [search] — [page](https://www.blenderkit.com/asset-gallery-detail/e379e922-7869-4dc0-b61f-ddbc9e0a1f50/)
- BlenderKit "Vintage Victorian Street Lamp 003", Davide Tirindelli: free, Royalty Free, 37,217 polygons [search] — [page](https://www.blenderkit.com/asset-gallery-detail/4d5b0364-2f15-4c93-b3c4-010b28f2b8be/)
- BlenderKit has two licences, Royalty Free and CC0; both allow commercial use, and Royalty Free forbids reselling the model [search] — [licences](https://www.blenderkit.com/docs/licenses/), [FAQ](https://www.blenderkit.com/docs/licenses/licensing-faq/)
- A Google Poly archive on Hugging Face is tagged CC-BY 3.0, so it would need credit [listing opened, contents not searched] — [codepawl/google-poly-glb](https://huggingface.co/datasets/codepawl/google-poly-glb)

### Inferences
- Style judgements for rendered models come from viewing lanterns.jpg.
- A rendered video under BlenderKit Royalty Free should be allowed, but no source seen mentions video explicitly.

### Gaps
- A title search of the Smithsonian entries in codepawl/asset-index found no lamp. The Smithsonian site itself was not searched.
- Blend Swap: no result found, site not opened. ambientCG: no lamp model found in the asset index; site not opened.
- opengameart.org, kenney.nl, quaternius.com, blenderkit.com and blendswap.com are blocked here.

## Would building our own lantern avoid licence questions?

### Takeaway
Largely yes: own code and geometry leave no third-party model licence. A generic 19th-century form is very unlikely to carry protection. This is general information, not legal advice.

### Cited Findings
- EU registered design protection lasts at most 25 years from filing [search] — [Directive (EU) 2024/2823](https://eur-lex.europa.eu/eli/dir/2024/2823/oj/eng)
- Works from 1930 entered the US public domain on 1 January 2026; 1931 works follow in 2027 [search] — [Duke Law](https://web.law.duke.edu/cspd/publicdomainday/2026/)
- "Eclairage.jpg", about 1900, Nouveau Larousse Illustré: plate of street lamp types including gas; marked public domain [search] — [Commons](https://commons.wikimedia.org/wiki/File:Eclairage.jpg)
- Rowlandson, gas lights in Pall Mall, 1809, public domain [search] — [Commons](https://commons.wikimedia.org/wiki/File:A_Peep_at_the_Gas_Lights_in_Pall_Mall_Rowlandson_1809.jpg)
- US patent 107,884, "Improvement in street-lamps", 4 October 1870 [search] — [Google Patents](https://patents.google.com/patent/US107884A/en)
- English catalogue plates, about 1820-1830, reproduced by the US National Park Service from Library of Congress images [search; lamp content not confirmed] — [NPS](https://www.nps.gov/parkhistory/online_books/hcrs/myers/plate1.htm)

### Inferences
- An 1870 patent and any 19th-century registered design expired long ago. Copyright in 19th-century drawings has normally expired too.
- Remaining risks: tracing a modern photo or a modern maker's own design, copying another 3D model, or showing a maker's name, logo or city crest. Museum photos can carry their own licence, for example non-commercial.

### Gaps
- No reference image was opened (Commons, Google Patents and NPS not opened), and no legal source specific to lamps was found.
