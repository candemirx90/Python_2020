"""Engineering drawing of the U-bracket (models/u_bracket.py), written to exports/u_bracket_drawing.pdf."""

from cad.eng_drawing import Sheet, eng_drawing
from u_bracket import (BASE_PITCH_X, BASE_PITCH_Y, BEND_R, CORNER_R, DEPTH, HEIGHT, HOLE_D,
                       K_FACTOR, LEG_HOLE_Z, LEG_PITCH, T, WIDTH, u_bracket)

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
            f"FLAT BLANK APPROX. 289 x {DEPTH:g} (K = {K_FACTOR:g}); CONFIRM WITH SHOP BEND TABLE.",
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
    return sheet


if __name__ == "__main__":
    u_bracket_drawing()
