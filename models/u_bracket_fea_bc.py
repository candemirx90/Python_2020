"""Pictures of the U-bracket FEA set-up (models/fea/u_bracket): fixtures green, loads red.

Study: the 4 base hole bores fixed (bolted); 1000 N total on the 4 leg hole bores, shown here as two
pins through the legs with a 250 N arrow at each pin end. Case A pushes down (-Z), case B sideways (+Y).
The pins, bolts and arrows are illustration only: they are not part of the solved model.
"""

import build123d as bd
from cad import model
from u_bracket import BASE_PITCH_X, BASE_PITCH_Y, HOLE_D, LEG_HOLE_Z, LEG_PITCH, T, WIDTH, u_bracket

LOAD_N = 1000.0
ARROW_LEN = 34.0
PIN_R = 3.0
PIN_OVERHANG = 10.0      # pin length past each leg's outside face
FIXED = "#2a9d47"
LOAD = "#d62828"
PIN = "#f0a030"


def arrow(tip, direction, length=ARROW_LEN, label="arrow"):
    """An arrow whose point touches `tip`, pointing along `direction`."""
    d = bd.Vector(*direction).normalized()
    head_len, head_r, shaft_r = 9.0, 3.2, 1.3
    shaft = bd.Cylinder(shaft_r, length - head_len,
                        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    head = bd.Pos(0, 0, length - head_len) * bd.Cone(head_r, 0, head_len,
                                                     align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    body = shaft + head
    tail = bd.Vector(*tip) - d * length
    body = bd.Plane(origin=tail, z_dir=d).location * body
    body.label, body.color = label, LOAD
    return body


def scene(load_dir):
    parts = [u_bracket().shape]

    # Fixtures: a bolt (shank through the bore, head on top) in each base hole
    for i, (x, y) in enumerate([(sx * BASE_PITCH_X / 2, sy * BASE_PITCH_Y / 2)
                                for sx in (-1, 1) for sy in (-1, 1)]):
        bolt = (bd.Pos(x, y, -8) * bd.Cylinder(HOLE_D / 2 - 0.3, T + 12,
                                              align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
                + bd.Pos(x, y, T) * bd.Cylinder(5.0, 4.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)))
        bolt.label, bolt.color = f"fixed_bolt_{i + 1}", FIXED
        parts.append(bolt)

    # Loads: two pins through the leg holes, a quarter of the load at each pin end
    x_end = WIDTH / 2 + PIN_OVERHANG
    d = bd.Vector(*load_dir).normalized()
    for j, y in enumerate((-LEG_PITCH / 2, LEG_PITCH / 2)):
        pin = bd.Pos(0, y, LEG_HOLE_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(PIN_R, 2 * x_end)
        pin.label, pin.color = f"load_pin_{j + 1}", PIN
        parts.append(pin)
        for sx in (-1, 1):
            tip = bd.Vector(sx * (x_end - 3), y, LEG_HOLE_Z) - d * PIN_R
            parts.append(arrow(tip, d, label=f"load_{LOAD_N / 4:g}N_{j + 1}{'LR'[sx > 0]}"))
    return bd.Compound(children=parts, label="u_bracket_fea_bc")


@model
def u_bracket_bc_down():
    return scene((0, 0, -1))


@model
def u_bracket_bc_side():
    return scene((0, 1, 0))


if __name__ == "__main__":
    u_bracket_bc_down()
    u_bracket_bc_side()
