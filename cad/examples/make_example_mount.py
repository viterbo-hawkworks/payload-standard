"""Example: a round payload puck that bolts to ONE outer standard hole.

Run from the cad/ directory:

    python examples/make_example_mount.py

Outputs example_payload_puck.step and .stl into cad/out/examples/.

This is only an example of how to use the helper API; it is not a real payload.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from viterbo_payload_standard import (  # noqa: E402
    export_step,
    export_stl,
    mount_plate,
    standard_points,
)

# Pick an exposed standard mounting hole (outer 20 points, plain 3.0 mm through holes)
[anchor] = [p for p in standard_points("hole") if p.x == 80 and p.y == 80]

# A 40 mm diameter, 5 mm thick puck centred on that hole, with four M3 holes in a
# 24 x 24 mm square for the (example) payload.
CX, CY = anchor.x, anchor.y
PUCK_D = 40.0
THICKNESS = 5.0
payload_holes = [
    (CX + 12.0, CY + 12.0, 3.2),
    (CX - 12.0, CY + 12.0, 3.2),
    (CX + 12.0, CY - 12.0, 3.2),
    (CX - 12.0, CY - 12.0, 3.2),
]

puck = mount_plate(
    circle_diameter=PUCK_D,
    thickness=THICKNESS,
    center=(CX, CY),
    mount_points=[(anchor.x, anchor.y)],  # bolts to the standard hole
    mount_hole_dia=3.2,  # M3 clearance
    extra_holes=payload_holes,
)

out = ROOT / "out" / "examples"
export_step(puck, out / "example_payload_puck.step")
export_stl(puck, out / "example_payload_puck.stl")
print(f"Wrote {out / 'example_payload_puck.step'}")
print(f"Wrote {out / 'example_payload_puck.stl'}")
print(f"Bolts to standard point ({anchor.x:g}, {anchor.y:g}) [{anchor.label}, {anchor.kind}]")
