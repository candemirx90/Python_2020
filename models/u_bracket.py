"""U-bracket, laser cut and bent from 3 mm mild steel sheet.

Outside dimensions 100 x 100 x 100 mm: a 100 x 100 base and two 100 mm legs, both bends 90 deg.
M6 clearance holes (ISO 273 medium, 6.6 mm): four in the base, two in each leg.
The free corners of the legs are rounded R10 in the cut profile.

Check: cad model dfm "$ID" --process sheet --material mild_steel --thickness 3 --bend-radius 3
"""

import build123d as bd
from cad import model
from cad.build123d import unfold

WIDTH = model.param("width", 100.0, min=40, max=300, unit="mm")      # outside, across the U (X)
DEPTH = model.param("depth", 100.0, min=40, max=300, unit="mm")      # along the bends (Y)
HEIGHT = model.param("height", 100.0, min=30, max=300, unit="mm")    # outside, legs (Z)
T = model.param("thickness", 3.0, min=1, max=6, unit="mm")
BEND_R = model.param("bend_radius", 3.0, min=1, max=10, unit="mm")   # inside radius, 1 x t
CORNER_R = model.param("corner_radius", 10.0, min=0, max=20, unit="mm")
HOLE_D = model.param("hole_diameter", 6.6, min=6.4, max=7.0, unit="mm")  # M6 clearance
BASE_PITCH_X = model.param("base_hole_pitch_x", 50.0, min=10, max=250, unit="mm")
BASE_PITCH_Y = model.param("base_hole_pitch_y", 50.0, min=10, max=250, unit="mm")
LEG_PITCH = model.param("leg_hole_pitch", 50.0, min=10, max=250, unit="mm")
LEG_HOLE_Z = model.param("leg_hole_height", 65.0, min=15, max=290, unit="mm")  # from the base's underside
K_FACTOR = 0.38    # Hubs air-bending chart, medium-hard metal, r <= t; use the shop's bend table


def u_bracket_body(width, depth, height, t, r, corner_r, hole_d,
                   base_pitch_x, base_pitch_y, leg_pitch, leg_hole_z):
    base = bd.Box(width, depth, t, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    legs = [bd.Pos(sx * (width - t) / 2, 0, 0)
            * bd.Box(t, depth, height, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
            for sx in (-1, 1)]
    body = base + legs[0] + legs[1]

    # Bends: concentric inside (r) and outside (r + t) fillets on both corners
    along = body.edges().filter_by(bd.Axis.Y)
    inside = [e for e in along
              if abs(abs(e.center().X) - (width / 2 - t)) < 1e-6 and abs(e.center().Z - t) < 1e-6]
    outside = [e for e in along
               if abs(abs(e.center().X) - width / 2) < 1e-6 and abs(e.center().Z) < 1e-6]
    body = body.fillet(r, inside).fillet(r + t, outside)

    # R10 on the four free corners of the legs (laser-cut profile)
    if corner_r > 0:
        tops = [e for e in body.edges().filter_by(bd.Axis.X)
                if abs(e.center().Z - height) < 1e-6 and abs(abs(e.center().Y) - depth / 2) < 1e-6]
        body = body.fillet(corner_r, tops)

    cutter = bd.Cylinder(hole_d / 2, 3 * t)
    for x in (-base_pitch_x / 2, base_pitch_x / 2):
        for y in (-base_pitch_y / 2, base_pitch_y / 2):
            body -= bd.Pos(x, y, t / 2) * cutter
    for sx in (-1, 1):
        for y in (-leg_pitch / 2, leg_pitch / 2):
            body -= bd.Pos(sx * (width - t) / 2, y, leg_hole_z) * bd.Rot(0, 90, 0) * cutter

    from bd_materials import metals
    body.label = "u_bracket"
    body.material = metals.mild_steel()
    body.color = "#8a9199"
    return body


@model
def u_bracket():
    body = u_bracket_body(WIDTH, DEPTH, HEIGHT, T, BEND_R, CORNER_R, HOLE_D,
                          BASE_PITCH_X, BASE_PITCH_Y, LEG_PITCH, LEG_HOLE_Z)

    bb = body.bounding_box()
    assert abs(bb.size.X - WIDTH) < 1e-6, bb.size
    assert abs(bb.size.Y - DEPTH) < 1e-6, bb.size
    assert abs(bb.size.Z - HEIGHT) < 1e-6, bb.size
    assert len(body.solids()) == 1
    holes = [f for f in body.faces() if f.geom_type == bd.GeomType.CYLINDER
             and abs(f.radius - HOLE_D / 2) < 1e-6]
    assert len(holes) == 8, len(holes)
    corners = [f for f in body.faces() if f.geom_type == bd.GeomType.CYLINDER
               and abs(f.radius - CORNER_R) < 1e-6]
    assert len(corners) == (4 if CORNER_R > 0 else 0), len(corners)
    return body


@model
def u_bracket_flat():
    """Flat pattern for the laser: CUT outline at finished size (no kerf offset), BEND centre lines."""
    return unfold(u_bracket().shape, k_factor=K_FACTOR, bend_lines=True)


if __name__ == "__main__":
    u_bracket()
    u_bracket_flat()
