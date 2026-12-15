"""Build models/freecad/u_bracket.FCStd: the U-bracket as a FreeCAD PartDesign feature tree.

Run headless:  freecadcmd models/freecad/u_bracket_fcstd.py      (tested with FreeCAD 1.1.3)
or in the FreeCAD GUI: Macro > Macros... > select this file > Execute.
Every dimension lives in the spreadsheet `Params`; sketches, pad and holes read it by expression,
so editing a cell and recomputing (Ctrl+R / F5) rebuilds the part.

Tree:  Params (spreadsheet)
       Body
         ProfileSketch   U cross-section on XZ, bends drawn as concentric arcs (R, R + t)
         Pad             ProfileSketch extruded symmetric, length = Depth
         CornerSketch    the two top-corner R10 cut-outs, on YZ
         CornerRadii     Pocket through all (both legs)
         BaseHoleSketch  4 hole centres on the base top face
         BaseHoles       Hole: ISO metric M6 clearance, medium fit (6.6), through all
         LegHoleSketch   2 hole centres on the outside of the +X leg
         LegHoles        Hole: M6 clearance, through all (both legs)
"""

import os
import sys

import FreeCAD as App
import Part
import Sketcher

HERE = os.path.dirname(os.path.abspath(globals().get("__file__") or sys.argv[-1]))
OUT = os.path.join(HERE, "u_bracket.FCStd")
V = App.Vector

PARAMS = [  # alias, value, unit, note
    ("Width", 100, "mm", "outside, across the U (X)"),
    ("Depth", 100, "mm", "along the bends (Y)"),
    ("Height", 100, "mm", "outside, legs (Z)"),
    ("Thickness", 3, "mm", "sheet"),
    ("BendRadius", 3, "mm", "inside bend radius"),
    ("CornerRadius", 10, "mm", "free corners of the legs"),
    ("BasePitchX", 50, "mm", "base holes, across the U"),
    ("BasePitchY", 50, "mm", "base holes, along the bends"),
    ("LegPitch", 50, "mm", "leg holes, along the bends"),
    ("LegHoleZ", 65, "mm", "leg hole centres above the base underside"),
]
P = {a: float(v) for a, v, _, _ in PARAMS}


def named(sk, constraint, name, expr):
    i = sk.addConstraint(constraint)
    sk.renameConstraint(i, name)
    sk.setExpression(f"Constraints.{name}", expr)
    return i


def symmetric(feature):
    """Extrude/cut both ways from the sketch plane (SideType in FreeCAD 1.1+, Midplane before)."""
    if "SideType" in feature.PropertiesList:
        feature.SideType = "Symmetric"
    else:
        feature.Midplane = True


def check_sketch(sk):
    sk.recompute()
    if sk.solve() != 0 or not sk.FullyConstrained:
        for prop in ("RedundantConstraints", "ConflictingConstraints", "MalformedConstraints"):
            if hasattr(sk, prop):
                print(sk.Name, prop, getattr(sk, prop))
        raise RuntimeError(f"{sk.Name}: solve={sk.solve()} fully constrained={sk.FullyConstrained}")


if "u_bracket" in App.listDocuments():            # a rerun in the same session starts clean
    App.closeDocument("u_bracket")
doc = App.newDocument("u_bracket")

# --- Parameters -----------------------------------------------------------------------------------
sheet = doc.addObject("Spreadsheet::Sheet", "Params")
sheet.set("A1", "Parameter"); sheet.set("B1", "Value"); sheet.set("C1", "Note")
for row, (alias, value, unit, note) in enumerate(PARAMS, start=2):
    sheet.set(f"A{row}", alias)
    sheet.set(f"B{row}", f"={value} {unit}")
    sheet.setAlias(f"B{row}", alias)
    sheet.set(f"C{row}", note)
doc.recompute()

body = doc.addObject("PartDesign::Body", "Body")
origin = body.Origin
plane = {f.Role: f for f in origin.OriginFeatures}   # XY_Plane, XZ_Plane, YZ_Plane, X_Axis, ...

# --- ProfileSketch: the U with its bends ----------------------------------------------------------
W, H, t, r = P["Width"], P["Height"], P["Thickness"], P["BendRadius"]
R = r + t
sk = body.newObject("Sketcher::SketchObject", "ProfileSketch")
sk.AttachmentSupport = [(plane["XZ_Plane"], "")]
sk.MapMode = "FlatFace"
Z = V(0, 0, 1)


def line(a, b):
    return sk.addGeometry(Part.LineSegment(V(*a, 0), V(*b, 0)))


def arc(c, rad, a0, a1):
    import math
    return sk.addGeometry(Part.ArcOfCircle(Part.Circle(V(*c, 0), Z, rad), math.radians(a0), math.radians(a1)))


cr, cl = (W / 2 - R, R), (-W / 2 + R, R)
g_bot = line((-W / 2 + R, 0), (W / 2 - R, 0))
g_aor = arc(cr, R, -90, 0)                         # outer right arc: start (bottom), end (right)
g_ro = line((W / 2, R), (W / 2, H))
g_rt = line((W / 2, H), (W / 2 - t, H))
g_ri = line((W / 2 - t, H), (W / 2 - t, R))
g_air = arc(cr, r, -90, 0)                         # inner right arc: start (base top), end (leg inside)
g_btop = line((W / 2 - R, t), (-W / 2 + R, t))
g_ail = arc(cl, r, 180, 270)                       # inner left arc: start (leg inside), end (base top)
g_li = line((-W / 2 + t, R), (-W / 2 + t, H))
g_lt = line((-W / 2 + t, H), (-W / 2, H))
g_lo = line((-W / 2, H), (-W / 2, R))
g_aol = arc(cl, R, 180, 270)                       # outer left arc: start (left), end (bottom)

C = Sketcher.Constraint
S, E, M = 1, 2, 3                                  # start, end, centre
sk.addConstraint([
    C("Tangent", g_bot, E, g_aor, S), C("Tangent", g_aor, E, g_ro, S),
    C("Coincident", g_ro, E, g_rt, S), C("Coincident", g_rt, E, g_ri, S),
    C("Tangent", g_ri, E, g_air, E), C("Tangent", g_air, S, g_btop, S),
    C("Tangent", g_btop, E, g_ail, E), C("Tangent", g_ail, S, g_li, S),
    C("Coincident", g_li, E, g_lt, S), C("Coincident", g_lt, E, g_lo, S),
    C("Tangent", g_lo, E, g_aol, S), C("Tangent", g_aol, E, g_bot, S),
    C("Horizontal", g_rt), C("Horizontal", g_lt),   # bottom and base top follow from symmetry + tangency
    C("Vertical", g_ro), C("Vertical", g_ri), C("Vertical", g_li), C("Vertical", g_lo),
    C("Coincident", g_aor, M, g_air, M), C("Coincident", g_aol, M, g_ail, M),
    C("Equal", g_air, g_ail), C("Equal", g_aor, g_aol),
    C("Symmetric", g_bot, S, g_bot, E, -2),        # centred on the V axis
    C("PointOnObject", g_bot, S, -1),              # base underside on the H axis
])
named(sk, C("Radius", g_air, r), "BendRadius", "Params.BendRadius")
named(sk, C("DistanceY", g_bot, S, g_btop, S, t), "Thickness", "Params.Thickness")  # legs follow: concentric bends
named(sk, C("DistanceX", g_lo, S, g_ro, E, W), "Width", "Params.Width")
named(sk, C("DistanceY", g_bot, E, g_ro, E, H), "HeightR", "Params.Height")
named(sk, C("DistanceY", g_bot, S, g_lo, S, H), "HeightL", "Params.Height")
check_sketch(sk)

pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile = sk
symmetric(pad)
pad.Length = P["Depth"]
pad.setExpression("Length", "Params.Depth")
sk.Visibility = False
doc.recompute()

# --- CornerRadii: R10 on the free corners of both legs ---------------------------------------------
D, Rc = P["Depth"], P["CornerRadius"]
ck = body.newObject("Sketcher::SketchObject", "CornerSketch")
ck.AttachmentSupport = [(plane["YZ_Plane"], "")]
ck.MapMode = "FlatFace"
sk = ck                                             # line()/arc() add to `sk`
gs = []
for side in (1, -1):                                # sketch x = global Y on the YZ plane
    yc, zc = side * (D / 2 - Rc), H - Rc
    top = line((yc, H), (side * D / 2, H))
    edge = line((side * D / 2, H), (side * D / 2, zc))
    a = arc((yc, zc), Rc, 0, 90) if side > 0 else arc((yc, zc), Rc, 90, 180)
    # side +1: arc from (D/2, zc) [start] to (yc, H) [end]; side -1: from (yc, H) [start] to (-D/2, zc) [end]
    a_at_top, a_at_edge = (E, S) if side > 0 else (S, E)
    ck.addConstraint([
        C("Coincident", top, E, edge, S),
        C("Tangent", a, a_at_top, top, S), C("Tangent", a, a_at_edge, edge, E),
        C("Horizontal", top), C("Vertical", edge),
    ])
    gs.append((top, edge, a))
(t1, e1, a1), (t2, e2, a2) = gs
ck.addConstraint([C("Equal", a1, a2), C("Symmetric", e1, S, e2, S, -2)])
named(ck, C("Radius", a1, Rc), "CornerRadius", "Params.CornerRadius")
named(ck, C("DistanceX", e2, S, e1, S, D), "Depth", "Params.Depth")
named(ck, C("DistanceY", -1, 1, e1, S, H), "Height", "Params.Height")
check_sketch(ck)

corner = body.newObject("PartDesign::Pocket", "CornerRadii")
corner.Profile = ck
corner.Type = "ThroughAll"
symmetric(corner)
ck.Visibility = False
doc.recompute()


# --- Holes: M6 clearance, ISO medium fit ----------------------------------------------------------
def m6_clearance(name, sketch):
    h = body.newObject("PartDesign::Hole", name)
    h.Profile = sketch
    h.ThreadType = "ISOMetricProfile"
    h.ThreadSize = next(z for z in h.getEnumerationsOfProperty("ThreadSize") if z.startswith("M6x"))
    h.Threaded = False
    h.HoleCutType = "None"
    h.DrillPoint = "Flat"
    h.DepthType = "ThroughAll"
    sketch.Visibility = False
    doc.recompute()
    h.ThreadFit = "Medium"                          # ISO 273 medium: 6.6 for M6
    doc.recompute()
    return h


def centres(sketch, points, xexprs, yexprs):
    for (x, y), xe, ye in zip(points, xexprs, yexprs):
        g = sketch.addGeometry(Part.Circle(V(x, y, 0), Z, 2.0))
        sketch.addConstraint(C("Radius", g, 2.0))   # construction size only: the Hole sets the bore
        for kind, val, expr, tag in (("DistanceX", x, xe, "X"), ("DistanceY", y, ye, "Y")):
            pos = C(kind, -1, 1, g, M, val) if val >= 0 else C(kind, g, M, -1, 1, -val)
            named(sketch, pos, f"Hole{g + 1}{tag}", expr)


bx, by = P["BasePitchX"] / 2, P["BasePitchY"] / 2
bh = body.newObject("Sketcher::SketchObject", "BaseHoleSketch")
bh.AttachmentSupport = [(plane["XY_Plane"], "")]
bh.MapMode = "FlatFace"
bh.AttachmentOffset = App.Placement(V(0, 0, t), App.Rotation())
bh.setExpression(".AttachmentOffset.Base.z", "Params.Thickness")
pts = [(sx * bx, sy * by) for sx in (-1, 1) for sy in (-1, 1)]
centres(bh, pts,
        [f"Params.BasePitchX / 2" for _ in pts], [f"Params.BasePitchY / 2" for _ in pts])
check_sketch(bh)
base_holes = m6_clearance("BaseHoles", bh)

lh = body.newObject("Sketcher::SketchObject", "LegHoleSketch")
lh.AttachmentSupport = [(plane["YZ_Plane"], "")]
lh.MapMode = "FlatFace"
lh.AttachmentOffset = App.Placement(V(0, 0, W / 2), App.Rotation())
lh.setExpression(".AttachmentOffset.Base.z", "Params.Width / 2")
ly = P["LegPitch"] / 2
pts = [(-ly, P["LegHoleZ"]), (ly, P["LegHoleZ"])]
centres(lh, pts, ["Params.LegPitch / 2"] * 2, ["Params.LegHoleZ"] * 2)
check_sketch(lh)
leg_holes = m6_clearance("LegHoles", lh)

body.Tip = leg_holes
doc.recompute()

# --- Check what was built --------------------------------------------------------------------------
bad = [o.Name for o in doc.Objects if not o.isValid()]
if bad:
    sys.exit(f"invalid features: {bad}")
shape = body.Shape
bb = shape.BoundBox
holes = sorted({round(f.Surface.Radius * 2, 3) for f in shape.Faces
                if isinstance(f.Surface, Part.Cylinder) and f.Surface.Radius < 5})
print(f"solids {len(shape.Solids)}, valid {shape.isValid()}, volume {shape.Volume:.1f} mm3")
print(f"bounds {bb.XLength:.2f} x {bb.YLength:.2f} x {bb.ZLength:.2f} mm, hole diameters {holes}")
print(f"hole fit: {base_holes.ThreadFit}, diameter {base_holes.Diameter}")
doc.saveAs(OUT)
print("wrote", OUT)
