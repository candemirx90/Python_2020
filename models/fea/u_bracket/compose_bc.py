import sys
from PIL import Image, ImageDraw, ImageFont
S, out = sys.argv[1], sys.argv[2]
panels = [("A: 1000 N DOWN (−Z)", f"{S}/bc_down.png"), ("B: 1000 N SIDEWAYS (+Y)", f"{S}/bc_side.png")]
imgs = [Image.open(p).convert("RGB") for _, p in panels]
w, h = imgs[0].size
top, bottom = 150, 230
canvas = Image.new("RGB", (2 * w, h + top + bottom), "white")
def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default(size)
d = ImageDraw.Draw(canvas)
d.text((40, 30), "U-BRACKET FEA: LOADS AND BOUNDARY CONDITIONS", fill="black", font=font(56))
for i, ((title, _), im) in enumerate(zip(panels, imgs)):
    canvas.paste(im, (i * w, top))
    d.text((i * w + 40, top + 20), title, fill="black", font=font(48))
y = h + top + 30
items = [("#2a9d47", "FIXED: the 4 base hole bores held rigid (M6 bolts, all 6 DOF)"),
         ("#d62828", "LOAD: 1000 N total, spread over the 4 leg hole bores (arrows: 4 × 250 N)"),
         ("#f0a030", "Pins: illustration of the load path only, not in the solved model")]
for c, t in items:
    d.rectangle((40, y + 8, 90, y + 48), fill=c)
    d.text((110, y), t, fill="black", font=font(40)); y += 62
canvas.save(out)
print(out, canvas.size)
