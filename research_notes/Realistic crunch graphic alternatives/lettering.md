# Lettering for a realistic CRUNCH! (checked 28 December 2026)

## Which fonts on Google Fonts fit best?

### Takeaway
Anton is the best base for solid 3D stone or metal letters. Rubik Distressed is the only font tested whose shapes already look like broken stone. No font is realistic on its own: the realism must come from depth, texture, light and shadow added in the render.

### Cited Findings
41 fonts were downloaded with OFL.txt and "CRUNCH!" was drawn in each; six were kept. All are real TrueType files. Base folder: `/tmp/claude-0/s/334097276221/scratchpad/crunch/type/`

| Font | Designer (METADATA.pb) | Use | Local file | Source |
|---|---|---|---|---|
| Anton | Vernon Adams | a, c | `anton/Anton-Regular.ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/anton) |
| Alfa Slab One | JM Solé | a | `alfaslabone/AlfaSlabOne-Regular.ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/alfaslabone) |
| Teko (variable, drawn at heaviest weight) | Indian Type Foundry | a (metal) | `teko/Teko[wght].ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/teko) |
| League Gothic (variable width, drawn at default) | Tyler Finck, Caroline Hadilaksono, Micah Rich | c | `leaguegothic/LeagueGothic[wdth].ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/leaguegothic) |
| Rubik Distressed | NaN, Luke Prowse | b | `rubikdistressed/RubikDistressed-Regular.ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/rubikdistressed) |
| Rubik Dirt | NaN, Luke Prowse | b | `rubikdirt/RubikDirt-Regular.ttf` | [folder](https://github.com/google/fonts/tree/main/ofl/rubikdirt) |

### Inferences
These are judgements from the drawn sheets (`sheet.jpg` for the six, `all_candidates.jpg` for the 41).
- Anton: tall, very heavy, small gaps. Large flat faces leave room for cracks, dents and scrapes, and it fills a vertical frame well.
- Alfa Slab One: widest, blockiest strokes, closest to carved masonry. The letters touch, so add spacing before extruding. Slight Western-poster feel.
- Teko: squared corners suit pressed or dented metal.
- League Gothic: film-poster look, but thinner strokes show less texture.
- Rubik Distressed: angular chips and cracks. The damage is flat and fine, so it may turn to noise at phone size; it could also serve as a crack mask.
- Rubik Dirt: speckled, more like worn print or grit than breakage. Weakest of the six.
- Rejected on looks: Rubik Broken Fax (digital maze pattern), Rubik Wet Paint and Nosifer (drips, horror), Bungee and Rubik Mono One (friendly, wide), Black Ops One (military stencil), Bebas Neue (clean but lighter than Anton), Metal Mania and Eater (horror or band logo).

### Gaps
- Rock Salt was downloaded but not drawn. It is a handwriting font under Apache 2.0, not OFL ([metadata](https://github.com/google/fonts/tree/main/apache/rocksalt)), so it was dropped.
- No font was tested in 3D or at final video size.

## What does each OFL.txt say on commercial use, credit and reserved names?

### Takeaway
All six may be used in a commercial video at no cost. The licence sets no credit condition for works made with the font. Only Alfa Slab One has a reserved name, and that matters only if someone changes the font file and distributes it.

### Cited Findings
The licence body (from PREAMBLE on) is identical in all six, compared by checksum after ignoring spacing and web links. Quotes from [Anton's OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/anton/OFL.txt):
- Use: "Permission is hereby granted, free of charge, to any person obtaining a copy of the Font Software, to use, study, copy, merge, embed, modify, redistribute, and sell modified and unmodified copies of the Font Software, subject to the following conditions".
- Limit: "Neither the Font Software nor any of its individual components, in Original or Modified Versions, may be sold by itself."
- Works made with it: "The requirement for fonts to remain under this license does not apply to any document created using the Font Software."
- Notices: condition 2 asks for the copyright notice and licence with each copy of the *font*.
- Names: "No Modified Version of the Font Software may use the Reserved Font Name(s) unless explicit written permission is granted".

Copyright lines:
- "Copyright 2020 The Anton Project Authors (https://github.com/googlefonts/AntonFont.git)" — [OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/anton/OFL.txt)
- "Copyright 2016 The Alfa Slab One Project Authors (...), with Reserved Font Name "Alfa Slab"." — [OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/alfaslabone/OFL.txt)
- "Copyright 2023 The Teko Project Authors (https://www.github.com/googlefonts/teko)" — [OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/teko/OFL.txt)
- "Copyright 2010 The League Gothic Project Authors (https://github.com/theleagueof/league-gothic)" — [OFL.txt](https://raw.githubusercontent.com/google/fonts/main/ofl/leaguegothic/OFL.txt)
- "Copyright 2020 The Rubik Filtered Project Authors (...)" — [Rubik Distressed](https://raw.githubusercontent.com/google/fonts/main/ofl/rubikdistressed/OFL.txt), [Rubik Dirt](https://raw.githubusercontent.com/google/fonts/main/ofl/rubikdirt/OFL.txt)

On video credit, a search excerpt of the official FAQ reads: "Yes, you can use them for books, graphics, videos, websites, signage, objects, etc. - and you do not need to include the license, copyright, or any other acknowledgement." — [OFL FAQ](https://openfontlicense.org/ofl-faq/) (seen in search results only; page not opened)

### Inferences
- The licence never uses the word "commercial". Permission follows from the unrestricted grant to "use"; the only sales limit is on the font itself.
- Turning letters into 3D shapes for a rendered video does not distribute the font, so the notice and name conditions do not come into play.

### Gaps
- openfontlicense.org, scripts.sil.org, fonts.google.com and developers.google.com were blocked by this session's network, so the FAQ wording could not be checked on the page itself.

## Are there ready-made realistic impact graphics with a confirmed free commercial licence?

### Takeaway
None found that qualifies. This rests on two web searches, with several main stock sites blocked, so it is not proof that none exists.

### Cited Findings
- Results were stock or template listings with no free commercial licence confirmed, for example [Crashed Text Effect, Creative Market](https://creativemarket.com/DesignSquad/5683806-Crashed-Text-Effect), [Cracked stone text effect, Envato Elements](https://elements.envato.com/cracked-stone-text-effect-D3PPNV7) and [Crush 3D text effect, Vecteezy](https://www.vecteezy.com/psd/49366467-crush-3d-text-effect). The Vecteezy result was titled "Create Account".
- [VideoBolt impact titles](https://videobolt.net/author/teammotion/impact-title-3) also appeared, with no licence shown in the results.

### Inferences
- Building the word from a free font plus a real stone or metal texture is the safer route on licensing.

### Gaps
- None of these product pages was opened; prices and terms are unverified.
- Pixabay, Pexels, Wikimedia Commons and textures.com were blocked and not searched.
- ambientcg.com and polyhaven.com were reachable, but their textures and licences were not reviewed here.
