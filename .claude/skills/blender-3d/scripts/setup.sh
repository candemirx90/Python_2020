#!/bin/bash
# Installs Blender as a Python module (official PyPI package by the Blender Foundation) in its own folder.
set -e
V="${1:-$HOME/.cache/blender-env}"
[ -x "$V/bin/python" ] || uv venv -q --python 3.13 "$V"
uv pip install -q --python "$V/bin/python" bpy==5.2.6
"$V/bin/python" -c "import bpy; print('Blender', bpy.app.version_string)"
echo "$V/bin/python"
