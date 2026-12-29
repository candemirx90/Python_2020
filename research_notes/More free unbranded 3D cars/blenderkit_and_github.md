# BlenderKit, GitHub and Hugging Face: free unbranded cars (position: 29 December 2026)

Marks: **[read]** = read at the source. **[seen]** = seen in a picture. **[claim]** = maker's own statement. **[search]** = seen only in a search result. **[measured]** = read out of the model file. "Resembles" remarks are the researcher's own impression, not a legal opinion.

## What do the BlenderKit records of the two Pierre-Louis Baril cars say?

### Takeaway
Both are free and "royalty_free" (not CC0). Both descriptions say no existing car or brand was used. No picture could be seen: the image host public.blendkit.com is blocked. The earlier "designed by an AI" conflict is solved: that text is an automatic picture caption, not the maker's words.

### Cited Findings
| | Generic Sport Sedan 2022 PL | Generic Sportscar PL |
|---|---|---|
| Free / access | isFree true, "Free" | isFree true, "Free" |
| Licence field | royalty_free | royalty_free |
| Created | 2 May 2022 | 7 April 2022 |
| Faces (file / render) | 737,525 / 4,349,342 | 523,639 / 2,203,187 |
| Original .blend | 126,792,065 bytes (120.9 MiB) | 214,838,853 bytes (204.9 MiB) |
| Automatic GLB | 24.6 MB | 10.1 MB |
| Objects | 484 | 136 |
| Size L x W x H in record | 5.30 x 2.30 x 1.65 m | 4.64 x 1.96 x 1.28 m |
| Rigged | no | no |
| Render engine | Cycles | Cycles |

All [read] — [sedan record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:d3d94329-838b-46c3-9cc1-1e07c4c7b705), [sportscar record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:e4ac3813-f337-4c62-a61f-3fb85cab9a78)
- Sedan description [claim]: "High quality car model based on no existing car or concept so it can be used in any project. Brand logo is fictional. Hide the basemesh to use and view properly." Tags: car, hyundai, ford, sedan, generic, concept, vehicle, sport, hybrid, electric, tesla, kia — [record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:d3d94329-838b-46c3-9cc1-1e07c4c7b705)
- Sportscar description [claim]: "High quality car model I designed and modeled. Based on no existing brands meaning it can be used in any project. Comes with a basic interior to make external renders more realistic". Tags include Porsche, Aston, Martin, Lamborghini, Ferrari, Jaguar, Ford, Citroen, Renault, Audi — [record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:e4ac3813-f337-4c62-a61f-3fb85cab9a78)
- The words "designed and modeled by an AI" stand in the field "imageAltTextGen3", an automatically made alt text. The record's designer field says "Pierre-Louis Baril" [read] — [record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:e4ac3813-f337-4c62-a61f-3fb85cab9a78)
- Baril's profile says "Blender specialist at Kia Europe, Industrial designer, Artist" [read] — [record](https://www.blenderkit.com/api/v1/search/?query=asset_base_id:d3d94329-838b-46c3-9cc1-1e07c4c7b705)
- The sedan's automatic caption describes a red sports car with a custom logo; the sportscar's describes a blue one [read, machine text, not a check] — same records

### Inferences
- The profile makes an own design believable and also means the maker works close to a real brand; compare the front with Kia and Hyundai models before use.
- The sedan has a fictional logo. Remove it anyway.
- 484 objects suggests separate parts, but separate steerable wheels were not confirmed.

### Gaps
- Realism, logos and resemblance of both cars: not seen. Host to allow: public.blendkit.com.

## Which other free BlenderKit cars are generic or own designs?

### Takeaway
I listed 251 free models in BlenderKit's whole car category, plus others in neighbouring categories. Most are named real cars. Only a few are described as own designs, and none could be seen.

### Cited Findings
All are isFree true and royalty_free [read], from the [free car category](https://www.blenderkit.com/api/v1/search/?query=category_subtree:car+asset_type:model+is_free:true). Links use the public asset page address.

**Realistic, own or generic design by the maker's words**
- [Jotun Midsize Pickup Truck PL](https://www.blenderkit.com/asset-gallery-detail/29d62e78-8db8-4d19-bb24-074fae2879c7/), Pierre-Louis Baril, 2 Dec 2023, 1,880,931 faces, 520 MB .blend. "Highly detailed truck model made for renders and cinematics." Tags include generic and unbranded, but also ranger, ford, chevrolet, silverado. The description does not say it is an own design.
- [Mitsubishi SUV Concept PL](https://www.blenderkit.com/asset-gallery-detail/31525740-a5ee-4a97-b536-20462e34b577/), Baril, 736,035 faces: "made using design cues of Mitsubishi ... non existing vehicle". Real brand cues: weak choice.
- [Lamborghini Car Model](https://www.blenderkit.com/asset-gallery-detail/373dddbb-0608-49db-8fdf-3e725fb32df1/), Baril, 862,922 faces: cues "from various existing Lamborghini models ... remove the logos and use it as an unbranded vehicle". Reject: styled on a real brand.
- [Bugatti Vendredi PL](https://www.blenderkit.com/asset-gallery-detail/503aabd9-a273-48a7-bcd5-8b81cf0a0088/), Baril, 1,167,844 faces: "designed to look like a Bugatti model". Reject.
- [Muscle car](https://www.blenderkit.com/asset-gallery-detail/6178cb81-126a-461f-9be8-581a6b997488/), sadawn 322, 23 Jan 2024, 464,357 faces, 24.5 MB: "Modern muscle car concept without interior". Origin of the shape not stated.
- [Car Model](https://www.blenderkit.com/asset-gallery-detail/426748e7-945a-4ac9-8302-de7c7bf89943/), Rohit Gupta, 23 May 2025, 193,486 faces, 5.7 MB, rigged. Origin not stated.

**Own designs, less realistic or special**
- [Concept styled pickup truck 2 (exterior)](https://www.blenderkit.com/asset-gallery-detail/996e0bae-9960-4e2c-ae9f-f05efc7af46c/), Sharif Miah, 26 Aug 2024, 97,140 faces, 4 MB: "self designed ... The front wheels steer 30 degrees both ways without overlapping the inner mesh". Useful detail for steering shots.
- [Concept styled sports car 1](https://www.blenderkit.com/asset-gallery-detail/83af864a-734b-433c-98c9-27c929957af2/), Sharif Miah, 158,258 faces; [Concept styled single seat commuter](https://www.blenderkit.com/asset-gallery-detail/e23cbb6a-26d3-4ef3-aab2-ff6e9b22e58d/), same maker, 244,891 faces.
- [Off-Road 4x4 vehicle mud](https://www.blenderkit.com/asset-gallery-detail/5e4301db-f419-40d5-830b-cb3f23cd8d1d/), ALEX SAMUSENKO, 24 Jan 2023, 69,939 faces: "This is not an existing car, only the author's fantasy."
- [Sci-fi SUV Power Van](https://www.blenderkit.com/asset-gallery-detail/484d16fc-c984-4486-a659-e79d1088201e/), Professor Franco Difilippo, 248,080 faces; the maker calls it ugly and better for the background.
- There are also many cartoon or low-poly toy cars; not listed because they are not realistic.

**Useful part:** [Generic Sports Car Wheels](https://www.blenderkit.com/asset-gallery-detail/01655819-9381-4718-854c-aa0bd13df13b/), MPlex, 1 Sep 2024, royalty_free, 24.9 MB, brake assembly included — [record](https://www.blenderkit.com/api/v1/search/?query=generic+sport+asset_type:model+is_free:true)

### Inferences
- The best BlenderKit leads stay the sport sedan, then the sportscar. The Jotun pickup is third, if a pickup is acceptable.

### Gaps
- No pictures (host public.blendkit.com blocked), so no visual judgement of any BlenderKit car. Free text searches were read to 300 results each, the car category in full.

## What do BlenderKit's rules allow, and is an account needed?

### Takeaway
Commercial renders are allowed and no credit is needed. Passing the file on by itself is not allowed. The maker's add-on page says free assets need no account, but the download goes through the Blender add-on.

### Cited Findings
- Royalty Free: commercial use without naming the author; reselling the asset in the same form is barred [search, page itself blocked] — [licence page](https://www.blendkit.com/docs/licenses/)
- The product may be passed on only as part of a project; distributing it outside a project is prohibited [search] — [Terms 2026](https://www.blendkit.com/terms-and-conditions-2026/)
- "Browse and download a selection of assets for free without an account" [read] — [official add-on README](https://raw.githubusercontent.com/BlenderKit/BlenderKit/main/README.md)
- A plain web request for the free sedan's GLB was refused: 403, "Parameter scene_uuid not set" [read]. This is a value the add-on supplies. No attempt was made to imitate the add-on — [download address](https://www.blenderkit.com/api/v1/downloads/c6c36005-0ab3-49c7-8538-6adf65ff46af/)
- A CG Channel article says assets cannot be downloaded directly from the site; the add-on is needed [search] — [CG Channel](https://www.cgchannel.com/?p=170308)

### Inferences
- A BlenderKit model must not be put as a raw file in a public repository. Rendered pictures and video are fine.

### Gaps
- www.blenderkit.com serves its API, but its text pages forward to www.blendkit.com, which is blocked. Licence wording could therefore not be read at the source.

## Which GitHub and Hugging Face cars have a clear commercial licence?

### Takeaway
Best new find: the **tevy.dev Family Sedan**, an ordinary four-door, CC0, no badge seen, front wheels that steer separately. I downloaded, rendered and steered it. A second CC0 library, Innerscene, offers many ordinary unbranded cars. Both are game-grade: good at medium distance, plain in extreme close-up.

### Cited Findings

**A. tevy.dev cars (CC0), best fit**
- Licence: "Free for any use, including commercial: CC0 1.0"; "Models: CC0 1.0. Website code: MIT" [read] — [project README](https://raw.githubusercontent.com/iruizsalinas/tevy/HEAD/README.md). Each file checked also carries "CC0 1.0, https://tevy.dev" inside [measured] — [sedan copy](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/family-sedan-lod0.glb)
- A user describes them as "generic, unbranded vehicles" [read] — [attribution file](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/ATTRIBUTION.md)
- A caution: another project marks its tevy car "EXPERIMENTAL: the publisher claims CC0 and authorship is unverified" [read] — [AK-Engine notices](https://raw.githubusercontent.com/AKgame47/AK-Engine/HEAD/THIRD_PARTY_NOTICES.md)
- tevy.dev itself is blocked here; files came from public GitHub copies. The SUV copy has the same SHA-256 (f18997c1...) that a second project recorded for the original [read, measured] — [second project](https://raw.githubusercontent.com/vkop007/OpenGameHub/HEAD/games/frostline-alpine-rescue/vehicle/CREDITS.md)

| Car (official page) | Triangles | File | Size L x W x H | What was seen |
|---|---|---|---|---|
| [Family Sedan](https://tevy.dev/models/family-sedan) | 149,996 | 2.5 MB | 4.91 x 2.10 x 1.45 m | Realistic plain four-door, 1990s-2000s feel, five split-spoke wheels, blank plate, interior, opening doors, bonnet and boot. No logo seen. No single real car recognised; general type of a late-1990s Japanese or US saloon |
| [Five-Door Hatchback](https://tevy.dev/models/hatchback) | 46,170 | 0.7 MB | 4.10 x 2.03 x 1.47 m | Simple modern hatchback, thin light strips. No logo, no match |
| [Family Estate Car](https://tevy.dev/models/estate-car) | 44,776 | 0.65 MB | 4.70 x 2.08 x 1.50 m | Plain estate, same face as the hatchback |
| [Mid-Size SUV](https://tevy.dev/models/suv) | 44,605 | 0.74 MB | 4.65 x 2.14 x 1.70 m | Plain SUV, **five wide-spoke wheels**, bar grille. No logo; generic large-SUV look |
| Supercar | 54,770 | 1.9 MB | 4.56 x 2.24 x 1.27 m | Wedge with rear wing; clearly simplified, rough edges |

  Numbers [measured], looks [seen] in own renders of the copies: [sedan](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/family-sedan-lod0.glb), [hatchback](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/hatchback-lod0.glb), [estate](https://raw.githubusercontent.com/mateenqazi/fahr-simulation/HEAD/public/models/cars/estate-0.glb), [SUV](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/suv-lod0.glb), [supercar](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/supercar-lod0.glb)
- Sedan steering test: nodes steer_FL and steer_FR exist, with wheel and brake caliper below them; each wheel is 8,208 triangles. Turned 35 degrees one way, no tyre-to-body contact was visible in two views [measured, seen] — [file](https://raw.githubusercontent.com/furgersonjosh-afk/buildworld/HEAD/assets/models/tevy/family-sedan-lod0.glb)
- The files use compressed geometry and KTX2 textures [measured]. For the renders I decoded the geometry and dropped the textures, so the sedan appears white and tyres look smooth; the original has a paint texture and a tyre-tread texture.

**B. Innerscene cars (CC0)**
- Text inside the sedan file: "Authored by Innerscene Corp (innerscene.com). Public domain: dedicated under CC0 1.0 Universal ... no credit required" [measured] — [file copy](https://raw.githubusercontent.com/sandeepwastaken/lowk.cooking/HEAD/gta7/assets/optimized/sedan.glb)
- A project's licence audit of 12 Oct 2026 records Innerscene's pages as "original and unbranded" and its terms as CC0 1.0, commercial use and redistribution allowed; CC0 gives no trade mark or patent rights; hosted files may be removed [read, second-hand] — [audit](https://raw.githubusercontent.com/bultodepapas/OpenRCsimulator/HEAD/docs/research/landscape-upgrade/LU-21/assets-research.md)
- Another project reports the site blocks scripted bulk downloads [read] — [inventory](https://raw.githubusercontent.com/forbesayush/odisha-simulator/HEAD/ASSET_INVENTORY.md). A person should download the one car wanted.
- [Blue five-door compact hatchback](https://www.innerscene.com/tools/library/3d-parts/blue-five-door-compact-hatchback-5b95b2a0): 130,902 triangles, 5.0 MB, five-spoke rims, wheel nuts, interior [measured]. Looks like a 1990s-2000s family hatchback; no logo; slightly clumsy roof edge and flares; loosely European, no exact match [seen] — [file copy](https://raw.githubusercontent.com/Varnahg/StrahovCrazyShow/HEAD/assets/blender/vehicles/innerscene-hatchback/original-source.glb)
- [Red four-door sedan](https://www.innerscene.com/tools/library/3d-parts/red-four-door-sedan-1d32e180): 5,058,464 bytes, about 4.84 m long, interior, "original_design: true" in the file, four separate tyre/rim/rotor sets and a user who added steering [read; not seen] — [source note](https://raw.githubusercontent.com/bueezzhou-bit/opendrive-atlas/HEAD/src/web/assets/route-car/SEDAN-SOURCE.md)
- [White four-door sedan](https://www.innerscene.com/tools/library/3d-parts/white-four-door-sedan-1f271353) 4.867 m, [Silver hatchback](https://www.innerscene.com/tools/library/3d-parts/silver-five-door-compact-hatchback-6bf4a878) and [Sage crossover SUV](https://www.innerscene.com/tools/library/3d-parts/sage-five-door-crossover-suv-1db314ad), about 5 MB each [read; not seen] — [audit](https://raw.githubusercontent.com/bultodepapas/OpenRCsimulator/HEAD/docs/research/landscape-upgrade/LU-21/assets-research.md)
- [Four-door saloon, silver, with interior](https://www.innerscene.com/tools/library/3d-parts/four-door-saloon-car-silver-with-interior-0ee4e4ad) and [Family SUV, white, with interior](https://www.innerscene.com/tools/library/3d-parts/family-suv-white-with-interior-53c8af1b), CC0 [read; not seen] — [inventory](https://raw.githubusercontent.com/forbesayush/odisha-simulator/HEAD/ASSET_INVENTORY.md)
- Generic estate, hot hatch, roadster, minivan, coupe and mid-engine supercar are listed there too, CC0 [read] — [list](https://raw.githubusercontent.com/sandeepwastaken/lowk.cooking/HEAD/gta7/ASSET-LICENSES.md)
- Avoid the simple "Sedan car 42109739" and "SUV dc972cab": boxy, about 16,000 triangles [seen, measured in reduced copies] — [sedan copy](https://raw.githubusercontent.com/sandeepwastaken/lowk.cooking/HEAD/gta7/assets/optimized/sedan.glb)

**C. Other own designs with pictures seen**
- **Tourer, Rally, Wedge, Dusk**, Vaidik Vadhavana, MIT, "the starter cars included: use them for anything" [read]. Made with an AI agent; "leave out brands and logos" [read]. Tourer: 107,600 triangles body plus 7,600 per wheel, 4.75 m, two-door fastback [claim]. Seen: the most realistic of this group, no logo; resembles a modern fastback coupe in general (slight Ford Mustang / Aston Martin feel). Rally: boxy 1980s style, slight Lancia Delta / Renault 5 Turbo feel. No finished GLB is stored: it must be built by running the project's Python code in Blender — [README](https://raw.githubusercontent.com/VaidikV/blender-car-skill/HEAD/README.md), [picture](https://raw.githubusercontent.com/VaidikV/blender-car-skill/HEAD/images/starters.jpg), [LICENSE](https://raw.githubusercontent.com/VaidikV/blender-car-skill/HEAD/LICENSE)
- **Collect Cars** (Hypercar 196,500; 80s Wedge 71,240; Rally-Raid 127,812; Endurance 247,752; Streamliner 389,520 triangles), drcollect, models CC BY 4.0, credit needed. Designed with an image AI and built in Blender with Claude [read] — [LICENSE](https://raw.githubusercontent.com/drcollect/collect-cars/HEAD/LICENSE), [README](https://raw.githubusercontent.com/drcollect/collect-cars/HEAD/README.md). Seen: clean futuristic show cars, no logos; the Wedge recalls 1970s-80s wedge supercars (Lamborghini Countach type); no ordinary car. Separate wheels [measured] — [hypercar file](https://raw.githubusercontent.com/drcollect/collect-cars/HEAD/models/full/hypercar.glb)
- **Zuujis** six cars (Bluehour, Broadside, Longnote, Quickstep, Skipjack, Windshift), CC0, separate wheels, "Created by Codex for Zuujis" [read] — [README](https://raw.githubusercontent.com/zuujis-cc0/free-game-assets-cars/HEAD/README.md), [credits](https://raw.githubusercontent.com/zuujis-cc0/free-game-assets-cars/HEAD/CREDITS.md). Quickstep 21,775 triangles [measured]. Seen: simple game look, no logos, not film quality.
- **LC-GT3**, LibreCorsa, "my own design: no real car was copied" [claim], AGPL 3.0 or later plus credit terms: share-alike for the files [read] — [README](https://raw.githubusercontent.com/librecorsa/lc-gt3/HEAD/README.md). Seen: very good race car with racing lettering; not an everyday car.
- **Rally Cars Low Poly**, Kayque Rotondo, 160 cars, CC0, fictional brands [read, seen as tiny retro models] — [README](https://raw.githubusercontent.com/kayquer/rally-cars-low-poly-3d-models/HEAD/README.md)
- **AI Rally Cars** (KAGARI 86 and two more), Sunwood AI Labs, MIT, fictional [read] — [README](https://raw.githubusercontent.com/Sunwood-ai-labs/ai-rally-cars-cadquery/HEAD/README.md)
- **Spectral GT RS**, JaronKBragg7337, CC0 [read] — [README](https://raw.githubusercontent.com/JaronKBragg7337/spectral-gt-rs/HEAD/README.md). Seen: crude, open wheels; not usable.

**D. Rejected**
- Mathur Aurelis (large luxury saloon, about 530,000 triangles, very good in the picture): no licence file or licence line found, so no permission — [repository](https://github.com/krish2105/mathur-aurelis)
- Explorer concept SUV: code MIT, but the car is CC BY-NC-SA, non-commercial [read] — [asset licence](https://raw.githubusercontent.com/synapse-dev0/explorer-concept-car/HEAD/LICENSE-ASSETS.md)
- carKit Classic Saloon: MIT, but rebuilt from a specification card of a real 1960s Italian saloon (1,197 cc) [read]; seen: near copy of a Fiat 124 / Lada — [notes](https://raw.githubusercontent.com/octopodas/carKit/HEAD/models/references/classic-saloon/README.md)
- three.js car example: a Ferrari 458 Italia [read] — [example source](https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/webgl_materials_car.html)
- "Hellcat Sandbox" car: CC BY, but inspired by the Dodge Challenger Hellcat [read] — [README](https://raw.githubusercontent.com/Cryptopiy/Claude-Opus-5.5-Muscle-Car-3D-Model-Crash-Sandbox/HEAD/README.md). Tata Altroz 3D: CC BY, a real car — [repository](https://github.com/anjalafghan/tata-altroz-3d)
- Hugging Face: no suitable car found. korean-vehicles-3d is locked behind a login and carries mixed licences — [dataset](https://huggingface.co/datasets/model-ai/korean-vehicles-3d); objaverse-car-models-240 shows no licence — [dataset](https://huggingface.co/datasets/Vaibhav-06/objaverse-car-models-240); gtav-vehicles-3d, by its name from a commercial game, shows no licence — [dataset](https://huggingface.co/datasets/Waiders/gtav-vehicles-3d)

### Inferences
- For a wheel-steering video: tevy Family Sedan body + the chosen five-wide-spoke rim + a rounder detailed tyre. CC0 also permits keeping the file in a public repository.
- Take the file from the official page, not from a game's copy, and keep a copy of the licence text.
- Several of these libraries look computer-generated. That was not confirmed for tevy or Innerscene. An invented shape is likely but cannot be proven.

### Gaps
- tevy.dev and www.innerscene.com are blocked here; their own pages were not read. Allowing them would confirm licence and show original previews.
- The detailed Innerscene sedans and saloon were not seen.
- Not checked separately: demo cars of Godot, Bevy, Babylon.js and O3DE, and Google or Meta sample sets; general searches showed no suitable one. Objaverse was checked only by dataset name.
- Kenney kits are CC0 but toy-like (covered in the earlier notes).

## Where are the pictures?

### Takeaway
The numbered contact sheet holds 12 cars. None is from BlenderKit, because its image host is blocked.

### Cited Findings
- /tmp/claude-0/s/698080932407/scratchpad/look_blenderkit/sheet.jpg (temporary folder). Nos. 1 Family Sedan, 2 Hatchback, 3 Estate, 4 SUV, 10 Supercar (own renders of [tevy.dev](https://tevy.dev) files); 5 Blue hatchback (own render, [Innerscene](https://www.innerscene.com/tools/library/3d-parts/blue-five-door-compact-hatchback-5b95b2a0)); 6 Tourer, 7 Rally ([maker's picture](https://raw.githubusercontent.com/VaidikV/blender-car-skill/HEAD/images/starters.jpg)); 8 Hypercar, 9 Rally-Raid ([maker's pictures](https://github.com/drcollect/collect-cars/tree/HEAD/images)); 11 Skipjack ([maker's picture](https://github.com/zuujis-cc0/free-game-assets-cars/tree/HEAD/previews)); 12 LC-GT3 ([maker's picture](https://github.com/librecorsa/lc-gt3))
- Same folder: tevy_sedan_rear.png, tevy_sedan_wheel_35deg_front.png, tevy_sedan_wheel_35deg_rear.png (own renders); cars.txt (all free BlenderKit vehicles read)

### Inferences
- None.

### Gaps
- Colours and textures of the tevy cars in the sheet differ from the originals (see above).
