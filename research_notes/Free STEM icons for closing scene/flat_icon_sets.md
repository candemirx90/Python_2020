# Flat / solid open-source STEM icon sets

Checked 2026-12-28 by cloning the repositories. Commits: phosphor-icons/core `2b75f3ad12b420c9504ef05df8d2564a28f8500e` (package.json version 2.1.1), tabler/tabler-icons `5efeb4ef919a7c0b3a1cf99dd90cbbd7f46627e0` (v3.63.0), google/material-design-icons `10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7`.

## Which STEM icons exist in Phosphor Icons (fill)?

### Takeaway
All 17 icons asked about exist in `assets/fill/`, named `<name>-fill.svg`. They match the existing gear, so no second set is needed.

### Cited Findings
- All asked-for names exist: `atom-fill.svg`, `flask-fill.svg`, `dna-fill.svg`, `microscope-fill.svg`, `cpu-fill.svg`, `circuitry-fill.svg`, `robot-fill.svg`, `rocket-fill.svg`, `pi-fill.svg`, `function-fill.svg`, `math-operations-fill.svg`, `compass-tool-fill.svg`, `ruler-fill.svg`, `wrench-fill.svg`, `planet-fill.svg`, `magnet-fill.svg`, `lightbulb-fill.svg` — [assets/fill at checked commit](https://github.com/phosphor-icons/core/tree/2b75f3ad12b420c9504ef05df8d2564a28f8500e/assets/fill)
- Also present: `rocket-launch-fill.svg`, `test-tube-fill.svg`, `calculator-fill.svg`, `pencil-ruler-fill.svg`, `head-circuit-fill.svg`, `brain-fill.svg`, `radical-fill.svg`, `sigma-fill.svg`, `infinity-fill.svg`, `wave-sine-fill.svg`, `engine-fill.svg`, `drone-fill.svg`, `nut-fill.svg`, `screwdriver-fill.svg`, `pipe-wrench-fill.svg`, `solar-panel-fill.svg`, `cube-fill.svg`, `lightning-fill.svg`, `magnet-straight-fill.svg`, `lightbulb-filament-fill.svg`, `gear-fill.svg`, `gear-six-fill.svg`, `gear-fine-fill.svg` — [same folder](https://github.com/phosphor-icons/core/tree/2b75f3ad12b420c9504ef05df8d2564a28f8500e/assets/fill)
- The 17 SVGs are all viewBox `0 0 256 256`, `fill="currentColor"`, so recolouring to white is one change. File pattern: [atom-fill.svg](https://raw.githubusercontent.com/phosphor-icons/core/2b75f3ad12b420c9504ef05df8d2564a28f8500e/assets/fill/atom-fill.svg)
- In a test render (white on blue), `pi`, `function`, `math-operations`, `radical`, `sigma`, `infinity` and `wave-sine` in fill weight are solid squares/rectangles with the symbol cut out, not bare symbols. Bare-symbol candidates in bold weight exist: `assets/bold/pi-bold.svg`, `function-bold.svg`, `sigma-bold.svg`, `radical-bold.svg`, `infinity-bold.svg`, `wave-sine-bold.svg`, `math-operations-bold.svg` (existence checked, not rendered) — [assets/bold](https://github.com/phosphor-icons/core/tree/2b75f3ad12b420c9504ef05df8d2564a28f8500e/assets/bold)

### Inferences
- Suggested eight, two per letter, all strong silhouettes: atom + flask (S), cpu + robot (T), compass-tool + wrench (E), pi + math-operations (M). Swaps: dna, microscope, rocket, planet, magnet, lightbulb, ruler. DNA, microscope and compass-tool have thin parts and may blur at small size.

### Gaps
- None on existence.

## What does the Phosphor licence say?

### Takeaway
Plain MIT. Commercial use is allowed; the text contains no on-screen or caption credit requirement. Its one condition is keeping the notice with copies of the "Software".

### Cited Findings
- "MIT License / Copyright (c) 2023 Phosphor Icons / Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software" — [LICENSE at checked commit](https://github.com/phosphor-icons/core/blob/2b75f3ad12b420c9504ef05df8d2564a28f8500e/LICENSE)
- Condition: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software." — [same LICENSE](https://github.com/phosphor-icons/core/blob/2b75f3ad12b420c9504ef05df8d2564a28f8500e/LICENSE)
- It is provided "AS IS", with no warranty of "NONINFRINGEMENT" — [same LICENSE](https://github.com/phosphor-icons/core/blob/2b75f3ad12b420c9504ef05df8d2564a28f8500e/LICENSE)
- README: "MIT © Phosphor Icons" — [README](https://raw.githubusercontent.com/phosphor-icons/core/main/README.md)

### Inferences
- A rendered video is not normally a copy of the SVG files, so no credit in the video or caption should be needed. MIT does not mention video explicitly; this is a reading of the text, not legal advice. Safe practice: keep the LICENSE file beside the SVGs in the project.

### Gaps
- phosphoricons.com was not opened; a web search gave no wording from the site itself.

## Two alternatives

### Takeaway
Material Symbols (Apache 2.0) is the better fallback for solid STEM icons. Tabler (MIT) is strong in outline but weak in filled STEM icons.

### Cited Findings
**Google Material Symbols**
- README: "We have made these icons available for you to incorporate into your products under the Apache License Version 2.0. Feel free to remix and re-share these icons and documentation in your products. We'd love attribution in your app's *about* screen, but it's not required." — [README](https://github.com/google/material-design-icons/blob/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/README.md)
- LICENSE grants a "perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work"; section 4 sets notice duties on redistribution — [LICENSE](https://github.com/google/material-design-icons/blob/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/LICENSE)
- Solid rounded files exist at `symbols/web/<name>/materialsymbolsrounded/<name>_fill1_48px.svg` for: science, biotech, genetics, experiment, labs, memory, smart_toy, robot, robot_2, rocket, rocket_launch, function, functions, calculate, square_foot, architecture, build, engineering, precision_manufacturing, lightbulb, planet, orbit, network_node, settings. `magnet_on` does not exist at that path — [symbols/web](https://github.com/google/material-design-icons/tree/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/symbols/web)

**Tabler Icons**
- LICENSE: "MIT License / Copyright (c) 2020-2026 Paweł Kuna", then the same standard MIT grant and notice condition — [LICENSE](https://github.com/tabler/tabler-icons/blob/5efeb4ef919a7c0b3a1cf99dd90cbbd7f46627e0/LICENSE)
- Filled STEM files in `icons/filled/`: `atom-2.svg`, `flask.svg`, `flask-2.svg`, `test-pipe-2.svg`, `microscope.svg`, `magnet.svg`, `bulb.svg`, `calculator.svg`, `function.svg`, `ruler.svg`, `ruler-2.svg`, `ruler-3.svg`, `compass.svg`, `engine.svg`, `satellite.svg`, `tool.svg`, `settings.svg`. No filled dna, cpu, robot, rocket, planet or pi — [icons/filled](https://github.com/tabler/tabler-icons/tree/5efeb4ef919a7c0b3a1cf99dd90cbbd7f46627e0/icons/filled)
- Those missing ones exist in `icons/outline/`: `dna.svg`, `dna-2.svg`, `cpu.svg`, `robot.svg`, `rocket.svg`, `planet.svg`, `math-pi.svg`, plus `telescope.svg`, `brain.svg` — [icons/outline](https://github.com/tabler/tabler-icons/tree/5efeb4ef919a7c0b3a1cf99dd90cbbd7f46627e0/icons/outline)

### Inferences
- Use these only if Phosphor is rejected; mixing sets would mix corner radii and visual weight.

### Gaps
- Lucide and Font Awesome Free were not checked (limit of two alternatives). Alternatives' icons were not rendered.

## Reported ownership disputes, copied icons or licence changes?

### Takeaway
No ownership dispute or copying claim was found for any of the three sets, within the limits of the searches below.

### Cited Findings
- Phosphor: a GitHub API issue search across the phosphor-icons organisation for license/licence/copyright/attribution returned 8 issues. By titles and opening text they are icon requests or import bugs, e.g. [#849 "License Plate"](https://github.com/phosphor-icons/homepage/issues/849), [#534 "Science-related icons"](https://github.com/phosphor-icons/homepage/issues/534)
- Phosphor core's LICENSE is byte-identical at [v2.0.0](https://raw.githubusercontent.com/phosphor-icons/core/v2.0.0/LICENSE), [v2.0.8](https://raw.githubusercontent.com/phosphor-icons/core/v2.0.8/LICENSE) and [main](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- Tabler: LICENSE is headed MIT at [v1.0.0](https://raw.githubusercontent.com/tabler/tabler-icons/v1.0.0/LICENSE), v2.0.0, v3.0.0 and main. No dispute among 12 titles from an issue search for "license" — [issue search](https://github.com/tabler/tabler-icons/issues?q=is%3Aissue%20license)
- Material: README changelog records "License change to Apache 2.0!" on 2016 Aug 25; earlier issues refer to CC-BY 4.0 — [README](https://github.com/google/material-design-icons/blob/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/README.md), [#208](https://github.com/google/material-design-icons/issues/208)
- Material: users have reported the unfilled "Copyright [yyyy] [name of copyright owner]" line in LICENSE ([#1741](https://github.com/google/material-design-icons/issues/1741), [#1952](https://github.com/google/material-design-icons/issues/1952), [#2053](https://github.com/google/material-design-icons/issues/2053)). A repository collaborator, who says they are neither a lawyer nor Google staff, answered in #2053 that the line is part of the Apache appendix and unrelated to attribution.

### Inferences
- The Material reports concern paperwork, not ownership.

### Gaps
- Mostly issue titles and opening text were read, not every thread; GitHub Discussions and pull requests were not searched. Absence of reports is not proof of no claim.
