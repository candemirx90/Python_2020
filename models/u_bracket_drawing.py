"""Engineering drawing of the U-bracket (models/u_bracket.py), written to exports/u_bracket_drawing.pdf."""

import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
from u_bracket import (BASE_PITCH_X, BASE_PITCH_Y, BEND_R, CORNER_R, DEPTH, HEIGHT, HOLE_D,
                       K_FACTOR, LEG_HOLE_Z, LEG_PITCH, T, WIDTH, u_bracket, u_bracket_flat)

BENT_TOL = 0.5   # +/- on dimensions across a bend (press-brake capability)


@eng_drawing(out="exports/u_bracket_drawing.pdf")
def u_bracket_drawing():
    part = u_bracket().shape
    sheet = Sheet(
        "A2", scale=1.0, title="U-BRACKET", part_number="UB-100", revision="A",
        general_tolerance="ISO 2768-m",
        material=f"MILD STEEL SHEET {T:g} mm",
        notes=[
            f"SHEET THICKNESS {T:g} mm. LASER CUT, BRAKE BENT.",
            f"BOTH BENDS 90 DEG, INSIDE RADIUS R{BEND_R:g}.",
            "DIMENSIONS ARE TO OUTSIDE OF SHEET UNLESS NOTED.",
            f"HOLES {HOLE_D:g} THRU: M6 CLEARANCE (ISO 273 MEDIUM).",
            "FLAT PATTERN: SHEET 2.",
        ],
    )
    top, front, right, iso = sheet.three_views(part, iso=True)

    # Dimensions that cross a bend are set by the brake, not the laser: they get BENT_TOL.
    W, D, H = WIDTH, DEPTH, HEIGHT

    # Top: base and its hole pattern (base top face at z = T)
    bx, by = BASE_PITCH_X / 2, BASE_PITCH_Y / 2
    top.dim((-bx, -by, T), (bx, -by, T))
    top.dim((-bx, -by, T), (-bx, by, T))
    top.dim((-W / 2, D / 2, H), (W / 2, D / 2, H), tol=BENT_TOL)                 # across both bends
    top.dim((-W / 2, -D / 2, H), (-W / 2, D / 2, H))                              # cut, along the bends
    top.hole((bx, by, T), HOLE_D, thru=True, count=4)

    # Front: the U profile
    front.dim((-W / 2 + T, 0, H), (W / 2 - T, 0, H), tol=BENT_TOL)               # inside width
    front.dim((-W / 2, 0, H), (W / 2, 0, H), tol=BENT_TOL)                       # outside width
    front.dim((W / 2, 0, H), (W / 2 - T - BEND_R, 0, 0), orientation="v", tol=BENT_TOL)          # outside height
    front.radius((-W / 2 + T + BEND_R, 0, T + BEND_R), BEND_R, angle=225, text=f"R{BEND_R:g} INSIDE 2×")

    # Right: a leg, its holes and the R10 corners (leg outer face at x = W / 2)
    x, ly = W / 2, LEG_PITCH / 2
    right.dim((x, -ly, LEG_HOLE_Z), (x, ly, LEG_HOLE_Z))
    right.dim((x, ly, 0), (x, ly, LEG_HOLE_Z), tol=BENT_TOL)                     # from base underside
    right.dim((x, -D / 2, H - CORNER_R), (x, D / 2, H - CORNER_R))               # cut, along the bends
    right.dim((x, D / 2, 0), (x, D / 2 - CORNER_R, H), orientation="v", tol=BENT_TOL)          # leg height
    right.hole((x, -ly, LEG_HOLE_Z), HOLE_D, thru=True, count=2, angle=135, label="EACH LEG")
    right.radius((x, D / 2 - CORNER_R, H - CORNER_R), CORNER_R, angle=45, text=f"R{CORNER_R:g} 4×")


    return [sheet, flat_pattern_sheet()]


def flat_pattern_sheet():
    """Sheet 2: the blank the laser cuts, from the model's own unfold, turned to lie along X."""
    flat_shape = u_bracket_flat().shape
    turn = bd.Rot(0, 0, 90)
    cut = turn * next(c for c in flat_shape.children if c.label == "CUT")
    bend = turn * next(c for c in flat_shape.children if c.label == "BEND")
    shape = bd.Compound(children=[cut, bend])
    bend_xs = sorted({round(e.center().X, 6) for e in bend.edges()})
    holes = sorted({(round(e.arc_center.X, 6), round(e.arc_center.Y, 6)) for e in cut.edges()
                    if e.geom_type == bd.GeomType.CIRCLE and abs(e.radius - HOLE_D / 2) < 1e-6})
    hole_xs = sorted({hx for hx, _ in holes})
    hole_ys = sorted({hy for _, hy in holes})
    bb = cut.bounding_box()
    x0, x1, y0, y1 = bb.min.X, bb.max.X, bb.min.Y, bb.max.Y
    r = CORNER_R

    sheet = Sheet(
        "A3", scale=1.0, title="U-BRACKET FLAT PATTERN", part_number="UB-100", revision="A",
        general_tolerance="ISO 2768-m", material=f"MILD STEEL SHEET {T:g} mm",
        notes=[
            f"DIMENSIONS IN ( ) ARE REFERENCE: THEY DEPEND ON THE BEND ALLOWANCE (K = {K_FACTOR:g}, "
            f"INSIDE R{BEND_R:g}). CONFIRM WITH SHOP BEND TABLE.",
            "BEND LINES AT BEND CENTRE. BOTH BENDS UP 90 DEG.",
            "CUT FROM u_bracket_flat.dxf (FINISHED SIZE, NO KERF OFFSET).",
        ],
    )
    flat = sheet.view(shape, "top", at=(200, 180), hidden=False, label="FLAT PATTERN")

    # Along the blank: bend lines on the top row, holes on the bottom row, overall outermost
    top = [(x0, y1 - r)] + [(xb, y1) for xb in bend_xs] + [(x1, y1 - r)]
    for a, b in zip(top, top[1:]):
        flat.dim(a, b, orientation="h", offset=10, text="(<>)")
    flat.dim((x0, y1 - r), (x1, y1 - r), orientation="h", offset=22 + r, text="(<>)")
    bottom = [(x0, y0 + r)] + [(hx, y0) for hx in hole_xs] + [(x1, y0 + r)]
    for i, (a, b) in enumerate(zip(bottom, bottom[1:])):
        end = i in (0, len(bottom) - 2)          # leg end to leg hole: cut, no bend between
        flat.dim(a, b, orientation="h", offset=-10, text=None if end else "(<>)")

    # Across the blank: width and hole rows (cut, so not reference)
    flat.dim((x0 + r, y0), (x0 + r, y1), orientation="v", offset=-12 - r)
    flat.dim((hole_xs[-1], y0), (hole_xs[-1], hole_ys[0]), orientation="v", offset=10 + (x1 - hole_xs[-1]))
    flat.dim((hole_xs[-1], hole_ys[0]), (hole_xs[-1], hole_ys[1]), orientation="v",
             offset=10 + (x1 - hole_xs[-1]))
    hx, hy = hole_xs[2], hole_ys[0]
    flat.note(f"{len(holes)}× Ø{HOLE_D:g} THRU", (hx + HOLE_D / 2 * 0.7071, hy - HOLE_D / 2 * 0.7071),
              offset=(30, -55))
    flat.radius((x1 - r, y1 - r), r, angle=45, text=f"R{r:g} 4×")
    flat.note(f"BEND LINE 2×, UP 90° R{BEND_R:g}", (bend_xs[0], y0), offset=(-25, -40))
    return sheet


if __name__ == "__main__":
    u_bracket_drawing()
