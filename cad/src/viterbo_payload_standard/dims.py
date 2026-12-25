"""Recovered dimensions, in millimetres, from the corrected Fusion 360 export
"Viterbo Payload Standard.step" (exported 2026-12-25 02:31). That export added
the two connector cut-outs to the Bottom Plate; the earlier 02:16 export did not
have them.

Coordinate system (same as the STEP export):

* Origin is the centre of the Bottom Plate and of the Avionics Plate.
* +X is across the 380 mm width of the Bottom Plate.
* +Y is across the 480 mm depth of the Bottom Plate.
* +Z points up, from the Bottom Plate toward the Avionics Plate.
* The **top** surface of the Bottom Plate is z = 0. The plate extends to z = -3.
* The Avionics Plate sits at z = 11..14 (bottom to top).

Do not edit the default values without recording why in the repository docs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Tuple


@dataclass(frozen=True)
class StandardPoint:
    """A mounting point on the Bottom Plate's diagonal grid."""

    x: float
    y: float
    kind: str  # "m3_insert" (inner 21, press-fit nut) or "m3_hole" (outer 20, plain 3.0 mm hole)
    label: str = ""


# ---------------------------------------------------------------------------
# Bottom Plate
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BottomPlateSpec:
    width_x: float = 380.0
    depth_y: float = 480.0
    thickness: float = 3.0
    z_top: float = 0.0  # top surface; bottom surface is z_top - thickness

    # Diagonal X-pattern of mounting points: all (±k*pitch, ±k*pitch)
    grid_pitch: float = 10.0
    grid_steps: int = 10  # k = 1..10 -> |x|,|y| up to 100 mm
    insert_steps: int = 5  # k = 0..5 (21 points) get M3 press-fit nut seats
    insert_hole_dia: float = 4.2  # top counterbore, depth insert_cbore_depth
    insert_cbore_depth: float = 1.5
    insert_clear_dia: float = 3.0  # lower through section
    outer_hole_dia: float = 3.0  # plain through holes, k = 6..10 (20 points)

    # Four holes on the X/Y axes for the press-fit threaded standoffs
    standoff_radius: float = 100.0
    standoff_hole_dia: float = 5.4

    # Four 6 mm through holes near the centre (pattern 24.4 x 31.4 mm)
    center_pattern_points: Tuple[Tuple[float, float], ...] = (
        (12.2, 15.7),
        (-12.2, 15.7),
        (12.2, -15.7),
        (-12.2, -15.7),
    )
    center_pattern_hole_dia: float = 6.0

    # Two connector pass-through cut-outs, matching the Avionics Plate cut-outs.
    # (Present in the corrected Fusion export of 2026-12-25 02:31.)
    connector_ellipse_center: Tuple[float, float] = (0.0, 80.0)
    connector_ellipse_size: Tuple[float, float] = (35.0, 15.0)
    connector_slot_center: Tuple[float, float] = (0.0, -55.0)
    connector_slot_size: Tuple[float, float] = (50.0, 20.0)
    connector_slot_corner_radius: float = 5.0

    def grid_points(self) -> Tuple[StandardPoint, ...]:
        """All 41 diagonal-grid mounting points (centre + 4 quadrants x 10 steps)."""
        pts = [StandardPoint(0.0, 0.0, "m3_insert", "grid-center")]
        for k in range(1, self.grid_steps + 1):
            kind = "m3_insert" if k <= self.insert_steps else "m3_hole"
            for sx in (-1.0, 1.0):
                for sy in (-1.0, 1.0):
                    pts.append(
                        StandardPoint(
                            sx * k * self.grid_pitch,
                            sy * k * self.grid_pitch,
                            kind,
                            f"grid-k{k}{'a' if sx < 0 else 'b'}{'a' if sy < 0 else 'b'}",
                        )
                    )
        return tuple(pts)

    def insert_points(self) -> Tuple[StandardPoint, ...]:
        return tuple(p for p in self.grid_points() if p.kind == "m3_insert")

    def outer_points(self) -> Tuple[StandardPoint, ...]:
        return tuple(p for p in self.grid_points() if p.kind == "m3_hole")

    def standoff_points(self) -> Tuple[Tuple[float, float], ...]:
        r = self.standoff_radius
        return ((r, 0.0), (0.0, r), (-r, 0.0), (0.0, -r))


# ---------------------------------------------------------------------------
# Avionics Plate
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AvionicsPlateSpec:
    thickness: float = 3.0
    z_bottom: float = 11.0  # bottom face; top face is z_bottom + thickness

    # Outline: a 45-degree square ("diamond") whose four tips are rounded R5.
    # Corner arc centres sit at (±100, 0) and (0, ±100); tips reach ±105 on the axes.
    corner_center_radius: float = 100.0
    corner_radius: float = 5.0

    # Four mounting holes to the standoffs at the corner arc centres
    mount_hole_dia: float = 3.0

    # Elliptical cut-out: 35 mm (X) x 15 mm (Y), centred at (0, +80)
    ellipse_center: Tuple[float, float] = (0.0, 80.0)
    ellipse_size: Tuple[float, float] = (35.0, 15.0)

    # Rounded-rectangle cut-out: 50 mm (X) x 20 mm (Y), 5 mm corner radius, centred at (0, -55)
    slot_center: Tuple[float, float] = (0.0, -55.0)
    slot_size: Tuple[float, float] = (50.0, 20.0)
    slot_corner_radius: float = 5.0

    # Four 6 mm holes at (±12.2, ±15.7) (same pattern exists in the Bottom Plate)
    pattern6_points: Tuple[Tuple[float, float], ...] = (
        (12.2, 15.7),
        (-12.2, 15.7),
        (12.2, -15.7),
        (-12.2, -15.7),
    )
    pattern6_hole_dia: float = 6.0

    # Four 2 mm holes: (x = ±21.5, y = -26 and +32) -> 43 mm x 58 mm pattern
    pattern2_points: Tuple[Tuple[float, float], ...] = (
        (21.5, -26.0),
        (-21.5, -26.0),
        (21.5, 32.0),
        (-21.5, 32.0),
    )
    pattern2_hole_dia: float = 2.0

    def corner_centers(self) -> Tuple[Tuple[float, float], ...]:
        r = self.corner_center_radius
        return ((r, 0.0), (0.0, r), (-r, 0.0), (0.0, -r))

    def mount_points(self) -> Tuple[Tuple[float, float], ...]:
        return self.corner_centers()


# ---------------------------------------------------------------------------
# Stack / hardware envelope
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class StackSpec:
    """Vertical stack and the hardware pieces that set it.

    Values follow the recovered model, with the simplified hardware geometry
    used by the Python CAD assembly (cosmetic threads are not modelled).

    Hardware from the model:
      * 4 x McMaster-Carr 93090A646: Press-Fit Threaded Standoffs (M3 x 0.5,
        18-8 stainless, 5.4 mm OD, 14 mm long, open end).
      * 21 x McMaster-Carr 95117A499: Press-Fit Nut for Soft Metal and Plastic
        (M3 x 0.5, KF2-M3-ET style, 4.2 mm drill, 5.56 mm head, 1.5 mm height).
      * 4 x custom sleeve/spacer ("Standoff" bodies in the STEP): OD 10, ID 5.5,
        length 11 mm, one at each cardinal standoff position.
    """

    plate_gap: float = 11.0  # sleeve length; avionics plate bottom z = gap

    # Sleeve / spacer
    sleeve_od: float = 10.0
    sleeve_id: float = 5.5

    # Press-fit threaded standoff envelope (simplified)
    standoff_od: float = 5.4
    standoff_flange_af: float = 6.4  # hex across flats (model: 6.4 mm)
    standoff_flange_thickness: float = 0.64
    standoff_top_z: float = 10.55  # top of the standoff body in the export
    standoff_bore_dia: float = 3.0  # M3 thread simplified as 3 mm bore

    # Press-fit insert envelope (simplified, sits in the 21 inner grid seats)
    insert_head_dia: float = 5.56
    insert_head_height: float = 1.5
    insert_body_dia: float = 4.2
    insert_body_depth: float = 1.5
    insert_bore_dia: float = 3.0


DEFAULT_BOTTOM_PLATE = BottomPlateSpec()
DEFAULT_AVIONICS_PLATE = AvionicsPlateSpec()
DEFAULT_STACK = StackSpec()
