---
name: blender-3d
description: Makes 3D models, stills and short renders with Blender from Python, with procedural textures, normal maps, PBR and emissive materials, reflections, particle systems, volumetric fog and instancing. Use when a video or picture needs a 3D object, a debris or prop model for a three.js scene (GLB), or a photoreal still. Not for engineering CAD parts, which the cad and render skills cover.
---

# Blender 3D

Blender 5.2.6 LTS as a Python module (`bpy`), published on PyPI by the Blender Foundation. No window, no sign-in.

## Install

```bash
bash scripts/setup.sh            # about 390 MB, own folder ~/.cache/blender-env
PY=~/.cache/blender-env/bin/python
```

The cloud container is temporary: run it again in a new session. Needs Python 3.13 (uv fetches it) on 64-bit Linux, Windows or Apple silicon.

## Test

```bash
$PY scripts/demo.py demo.png 24 demo.glb   # about one minute on 4 cores
```

## Where each technique is in `scripts/demo.py`

| Technique | Look for |
|---|---|
| 3D model | the street lamp, joined from simple shapes; `scripts/make_debris.py` makes stones, a paint flake and a leaf |
| Procedural texture | `brick()`, a wall with no picture file |
| Normal map | `cobble_normal()`, computed in code and packed into the file |
| PBR | `mat()`: colour, roughness, metalness |
| Emissive | windows, bulbs |
| Reflection | the chrome ball and the wet ground (low roughness, Cycles) |
| Particle system | the rain: 5,000 drops with one shared mesh |
| Volumetric fog | the `fog` box with Principled Volume |
| Instancing | windows and lamps share one mesh (`link`) |

## Choosing

- A long film: model in Blender, export GLB with `bpy.ops.export_scene.gltf`, draw it with three.js. Cycles without a graphics card needs up to a minute for one frame.
- A still or a few seconds: render in Blender.
- Procedural materials do not survive GLB export. Bake them to pictures first, or rebuild them in the three.js shader.

## Licence

Blender is GPL-3.0. That covers the program, not what you make: [Blender's licence page](https://www.blender.org/about/license/) says "What you create with Blender is your sole property", and its [FAQ](https://www.blender.org/support/faq/) says commercial use is allowed. Selling or sharing a changed Blender, or add-ons that use its Python interface, falls under the GPL. Downloaded models, textures and add-ons have their own licences: check each one.
