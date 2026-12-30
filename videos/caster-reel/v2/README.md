# Version 2

`../caster-reel-v2.mp4`: 1720 frames, 57.3 s, -12.2 LUFS, peak -1.2 dBFS, voice 9 dB above the music. Nobody has listened to the sound yet.

Changed from version 1: the cart wheel starts pointing backward at 38 degrees and straightens; turning moment arrows on the cart and on the car; the last cart picture shows the true pivot axis and a line that works like a caster angle (a real cart has none, see https://en.wikipedia.org/wiki/Caster_angle); new voice lines there.

Rebuild: run in a `reel2` folder beside the version 1 work folder `reel`. `tex`, `clip`, `outro`, `N` and `outro.mp4` link to version 1; new pictures go to `N2` (`PCT=67 SPP=6 shots.py N2 cart flip`), then `join.sh`. `narr.py` writes `ev.json` and the voice first.
