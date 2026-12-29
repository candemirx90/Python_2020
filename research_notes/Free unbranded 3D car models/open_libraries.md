# Unbranded car models in open libraries and code repositories (state: 29 December 2026)

Marks used: **[read]** = opened at the source. **[search]** = seen only in a search result; the page itself could not be opened from this container and must be checked before use.
Resemblance remarks are the researcher's own visual impression, not a legal opinion.

## 1. Which models are worth using? (ranked shortlist)

### Takeaway
Khronos "Car Concept" is the only model fully checked: invented design, clear CC BY 4.0 licence, separate steerable wheels, interior, works at full lock. It looks like a two-door sports car. If an ordinary four-door is wanted, BlenderKit's free "Generic Sport Sedan 2022 PL" is the best lead, but its page and picture could not be opened.

| Rank | Model | Licence | Design | Suitability | Checked |
|---|---|---|---|---|---|
| 1 | Khronos "Car Concept" (GitHub) | CC BY 4.0, credit needed | Invented concept coupe | Realistic, 213,347 triangles, 11.8 MB GLB, separate wheels, interior | [read], rendered |
| 2 | BlenderKit "Generic Sport Sedan 2022 PL" | "Royalty free", listed as free | Listing says based on no existing car or concept | 737,525 polygons, 120.9 MiB | [search] |
| 3 | UnityFan "FREE Concept Car" series (Sketchfab), source of no. 1 | Author states CC0; Sketchfab label says "Free Standard" | Author says own design | 108,152 to 1,037,518 faces | licence data [read]; only no. 004 seen, in its Khronos form |
| 4 | Blend Swap "Generic SUV ZYX0", "V8 Executive", "Auvren Veil V10", Jorgeferrer "TYPE 4" / "ASTREO TYPE3" | CC0 or CC-BY by listing | Names suggest generic or invented; ASTREO author says own design | Unknown | [search] |
| 5 | DrivAer body (TU Munich and derivatives) | Varies by copy | Mix of Audi A4 and BMW 3 Series | Aerodynamic shell, no interior seen; much work | partly [read] |

### Cited Findings
**1. Khronos "Car Concept"**
- Licence is CC BY 4.0; artist Eric Chadwick, owner Darmstadt Graphics Group GmbH, 2024. Khronos and 3D Commerce logos are excluded and stay trademarks [read] — [LICENSE.md](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/LICENSE.md)
- The logo note says the model licence gives no right to use the Khronos mark in another context [read] — [logo terms](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/LICENSES/LicenseRef-LegalMark-Khronos.txt)
- It was started from UnityFan's public-domain "Free Concept Car 004", then optimised [read] — [README](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/README.md)
- The README says parts were linked in hierarchies with adjusted pivots, parts smaller than 3 cm (bolts) were removed, and each tyre was cut from 10,260 to 324 vertices with the tread as a normal map [read] — [README](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/README.md)
- Measured in the [GLB file](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/glTF-Binary/CarConcept.glb) (11,778,688 bytes): 213,347 triangles; nodes WheelFrontL/R and WheelRearL/R, each with rim (12,176), brake pad (3,150), disc (480) and tyre (504); steering wheel, seats, pedals, dashboard, doors, hood; one simple "Axles" part of 180 triangles.
- Seen in own Blender renders of that file: low wedge-shaped two-door sports car, thin light strips, no grille or badge. The wheels are saved already steered about 30 degrees. Steered to 35 degrees both ways, no visible collision with the arch. Overall type recalls a mid-engine supercar (dark side panel slightly like a BMW i8), but no single real car was recognised. Khronos/3D Commerce logos are on the tyres and rear plate.

**2. BlenderKit "Generic Sport Sedan 2022 PL"**
- Free, royalty-free licence, 120.9 MiB, 737,525 polygons, described as based on no existing car or concept so usable in any project [search] — [BlenderKit](https://www.blenderkit.com/asset-gallery-detail/d3d94329-838b-46c3-9cc1-1e07c4c7b705/)
- BlenderKit's Royalty Free licence allows commercial use without credit; it forbids selling the asset on as an asset [search] — [licence page](https://devel.blenderkit.com/docs/licenses/)

**3. UnityFan series**
- No. 004: 406,469 faces, 6 animations, downloadable. Author text: "This is public domain (CC0)... This model and design can be used by anybody for anything. No attribution required." The site's licence field says "Free Standard", which allows commercial use "under basic restrictions" [read] — [Sketchfab API](https://api.sketchfab.com/v3/models/4cba124633eb494eadc3bb0c4660ad7e)
- Same mismatch of title and label on all concept cars in the list (001 to 007, 011, 025, 033, 037 to 040, 049 to 051 where returned). Examples: 001 142,720 faces; 002 108,152; 007 1,037,518; 011 319,871; 025 483,726; 051 331,116. Nos. 049 and 050 are titled "Ai based" [read] — [Sketchfab API list](https://api.sketchfab.com/v3/search?type=models&user=unityfan777&count=24)
- The same author offers a "modular suspension" model, 82,924 faces, same terms; possibly useful in wheel close-ups [read] — [Sketchfab API](https://api.sketchfab.com/v3/models/cad145dce7444fcab5083a8e405df6cb)

**4. Blend Swap (all [search])**
- "Generic SUV ZYX0 snow covered and wrecked" shown as CC0; "V8 Executive" and "Auvren Veil V10" free sedan previews shown as CC-BY — [Blend Swap car list](https://blendswap.com/3d/car)
- "Car Design / ASTREO TYPE3" by Jorgeferrer, CC-BY, described as a car the author designed — [Blend Swap](https://blendswap.com/blend/26079). "TYPE 4 - Concept Car" by the same author shown as CC0 — [Blend Swap](https://blendswap.com/3d/vehicles-car)

**5. DrivAer**
- Geometry is based on the Audi A4 and BMW 3 Series, made with Audi and BMW [search] — [CFD Online](https://www.cfd-online.com/Wiki/DrivAer_Model). TUM gives the CAD on request as IGES or STEP [search] — [TUM](https://www.epc.ed.tum.de/en/aer/research-groups/automotive/drivaer/)
- DrivAerNet: CC BY-NC 4.0, README says commercial use prohibited [read] — [README](https://raw.githubusercontent.com/Mohamedelrefaie/DrivAerNet/main/README.md)
- DrivAerML: CC BY-SA 4.0 (share-alike); 500 variants; run 1 has a 276.6 MB STEP and 142.4 MB STL [read] — [Hugging Face](https://huggingface.co/datasets/neashton/drivaerml)
- DrivAerCH3: MIT, 1,275 STL samples [read] — [Hugging Face](https://huggingface.co/datasets/mulligatawnysoup/DrivAerCH3). Its picture 0000 shows a plain four-door saloon silhouette, close to a mid-size Audi or BMW type, with disc-like wheels.

### Inferences
- For no. 1: credit "Eric Chadwick / Darmstadt Graphics Group GmbH, CC BY 4.0, modified", and replace the tyre and plate textures to remove the Khronos marks.
- In the close-up the tyre outline is slightly angular and the wheel well and suspension are plain. The project's chosen five-wide-spoke rim, a rounder tyre and a real suspension would have to be fitted. UnityFan 004 keeps the bolts and tread as geometry and is the better base for extreme close-ups.
- For no. 3 keep a copy of the author's CC0 statement, because the site label differs.
- DrivAer is not an invented car: it is a mix of two real ones, and rights in the base CAD behind the MIT and CC BY-SA copies were not confirmed.

### Gaps
- No picture was seen of the BlenderKit sedan, the Blend Swap cars or UnityFan cars other than 004: image hosts are blocked here. Downloading from Sketchfab normally needs an account.
- An author's statement that a design is original cannot be proven from these sources.

## 2. Which libraries were checked and rejected?

### Takeaway
Most open libraries hold only low-poly cars, or real branded cars. An open licence on a model does not remove the car maker's rights in the shape.

### Cited Findings
- **Khronos "Toy Car"**: CC0, initial model by Guido Odendahl, scene by Eric Chadwick [read] — [LICENSE.md](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/ToyCar/LICENSE.md). Picture seen: green 1950s-style American toy car with flames. The car body, chrome and wheels are one 88,837-triangle mesh, so wheels are not separate; 5.4 MB [measured in file](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/ToyCar/glTF-Binary/ToyCar.glb). Not a modern road car.
- **Poly Haven**: 522 models; the only car is "Covered Car" (12,592 polygons, tags junkyard/garage). Useful extras: Old Tyre, Rusted Wheel Rim 01 and 02 [read] — [API](https://api.polyhaven.com/assets?t=models)
- **CARLA**: assets CC-BY [read] — [README](https://raw.githubusercontent.com/carla-simulator/carla/ue5-dev/README.md). All cars in the catalogue are named after real makes (Audi, BMW, Tesla, Toyota and others); only some trucks are "CARLA Motors" [read] — [catalogue](https://raw.githubusercontent.com/carla-simulator/carla/ue4-dev/Docs/catalogue_vehicles.md)
- **LGSVL simulator**: licence forbids passing material to third parties for commercial purposes [read] — [LICENSE](https://raw.githubusercontent.com/lgsvl/simulator/master/LICENSE)
- **AirSim**: repository is MIT [read] — [LICENSE](https://raw.githubusercontent.com/microsoft/AirSim/main/LICENSE). Licence of its car mesh not established.
- **Gazebo**: the known demo car is a Toyota Prius, a real car [search] — [Gazebo blog](https://classic.gazebosim.org/blog/car_sim)
- **Kenney Car Kit**: CC0, OBJ/FBX/glTF, stylised game kit [search] — [Kenney](https://www.kenney.nl/assets/car-kit). **Quaternius** low-poly car pack: CC0 [search] — [OpenGameArt](https://opengameart.org/content/lowpoly-cars)
- **OpenGameArt**: "car 0" by Creomoto, CC0, .blend, 2.3 MB, "generic car" [search] — [page](https://opengameart.org/content/car-0). "3D Car", CC0, about 4,391 triangles [search] — [page](https://opengameart.org/content/3d-car-0). "Ultimate 3D Car Assets Pack", CC0, 20 cars with interiors, detail not stated [search] — [page](https://opengameart.org/content/ultimate-3d-car-assets-pack-w-interiors-and-animations)
- **BlenderKit others** [search]: "City Sedan", generic, 20,936 faces, meant for backgrounds, apparently paid plan — [page](https://www.blenderkit.com/asset-gallery-detail/ef10ac97-a01d-4bca-b2e7-f21eb32dc416/). "Concept styled hatchback" listed as free, no details — [list](https://www.blenderkit.com/?query=+category_subtree:concept)
- **Blend Swap "Vintage Car Model"**: CC0 but loosely based on a 1962 Shelby Cobra [search] — [page](https://www.blendswap.com/blend/29565)
- **Hugging Face**: dataset name searches (car 3d, vehicle 3d, concept car, car mesh, drivaer) gave no ready film-quality generic car; "vehicle-3dgs" is CC BY-NC [read] — [API search](https://huggingface.co/api/datasets?search=vehicle%203d)

### Inferences
- CARLA models are poor choices here: they repeat the problem of the current SAAB-based car.
- "car 0" may serve as a background car, not for wheel close-ups.

### Gaps
- NVIDIA Omniverse: one search gave no named generic car or its asset licence.
- Blender Studio, Wikimedia Commons and NASA: one combined search gave no car model; this is not proof that none exists.
- Ahmed body: not researched further; from general knowledge it is a simple test block, not a car design (no source opened).

## 3. Pictures saved

### Takeaway
Pictures are in /tmp/claude-0/s/698080932407/scratchpad/thumbs_open (temporary folder).

### Cited Findings
- carconcept.jpg, carconcept_parts.jpg, carconcept_wheel.jpg — [Khronos screenshots](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept/screenshot)
- cc_fulllock_sheet.png (front wheel at 35 degrees both ways), cc_side.png, cc_rear34.png — own renders of the [GLB](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/glTF-Binary/CarConcept.glb), also saved there as CarConcept.glb
- toycar.jpg — [Khronos](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/ToyCar); drivaer_x_left.png — [DrivAerCH3](https://huggingface.co/datasets/mulligatawnysoup/DrivAerCH3)

### Inferences
- None.

### Gaps
- In cc_side.png and cc_rear34.png the car floats because the ground plane was set too low; this is not a model fault.
