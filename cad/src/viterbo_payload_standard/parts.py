"""Parametric build123d models of the Viterbo Payload Standard plates."""

from __future__ import annotations

import math

from build123d import (
    Align,
    Axis,
    Box,
    Circle,
    Cylinder,
    Ellipse,
    Kind,
    Polyline,
    Pos,
    Rectangle,
    RectangleRounded,
    extrude,
    fillet,
    make_face,
    offset,
)

from .dims import (
    AvionicsPlateSpec,
    BottomPlateSpec,
    StackSpec,
    DEFAULT_AVIONICS_PLATE,
    DEFAULT_BOTTOM_PLATE,
    DEFAULT_STACK,
)

_EPS = 0.5  # overshoot for through cuts


def _cyl(radius: float, z0: float, z1: float, x: float = 0.0, y: float = 0.0):
    """Vertical cylinder from z0 to z1, centred on (x, y)."""
    if z1 <= z0:
        raise ValueError("z1 must be greater than z0")
    return Pos(x, y, z0) * Cylinder(
        radius, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )


def _ellipse_prism(center, size, z0: float, z1: float):
    """Vertical elliptical prism: size = (full X width, full Y height)."""
    sketch = Pos(center[0], center[1], 0.0) * Ellipse(size[0] / 2.0, size[1] / 2.0)
    prism = extrude(sketch, z1 - z0)
    return Pos(0.0, 0.0, z0) * prism


def _rounded_slot_prism(center, size, corner_radius: float, z0: float, z1: float):
    """Vertical rounded-rectangle prism: size = (full X width, full Y height)."""
    sketch = Pos(center[0], center[1], 0.0) * RectangleRounded(size[0], size[1], corner_radius)
    prism = extrude(sketch, z1 - z0)
    return Pos(0.0, 0.0, z0) * prism


# ---------------------------------------------------------------------------
# Bottom Plate
# ---------------------------------------------------------------------------


def bottom_plate(spec: BottomPlateSpec | None = None):
    """Bottom Plate: 380 x 480 x 3 mm reference plate with the diagonal X-pattern of holes.

    Top face at ``spec.z_top`` (default z = 0), bottom face at ``z_top - thickness``.
    Returns a build123d Part.
    """
    s = spec or DEFAULT_BOTTOM_PLATE
    z_top = s.z_top
    z_bot = z_top - s.thickness

    plate = Pos(0.0, 0.0, z_bot) * Box(
        s.width_x, s.depth_y, s.thickness, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )

    tools = []

    # Diagonal grid points: centre + 4 points at each step k=1..10
    for k in range(0, s.grid_steps + 1):
        coords = [(0.0, 0.0)] if k == 0 else [
            (sx * k * s.grid_pitch, sy * k * s.grid_pitch)
            for sx in (-1, 1)
            for sy in (-1, 1)
        ]
        for x, y in coords:
            if k <= s.insert_steps:
                # M3 press-fit nut seat: Ø4.2 x 1.5 deep from top, then Ø3.0 to bottom
                tools.append(
                    _cyl(s.insert_hole_dia / 2, z_top - s.insert_cbore_depth, z_top + _EPS, x, y)
                )
                tools.append(
                    _cyl(
                        s.insert_clear_dia / 2,
                        z_bot - _EPS,
                        z_top - s.insert_cbore_depth + 0.01,
                        x,
                        y,
                    )
                )
            else:
                tools.append(_cyl(s.outer_hole_dia / 2, z_bot - _EPS, z_top + _EPS, x, y))

    # Four Ø5.4 standoff holes on the axes
    for x, y in s.standoff_points():
        tools.append(_cyl(s.standoff_hole_dia / 2, z_bot - _EPS, z_top + _EPS, x, y))

    # Four Ø6 centre pattern holes
    for x, y in s.center_pattern_points:
        tools.append(_cyl(s.center_pattern_hole_dia / 2, z_bot - _EPS, z_top + _EPS, x, y))

    # Two wire cut-outs (same shapes/positions as on the Avionics Plate)
    tools.append(
        _ellipse_prism(
            s.connector_ellipse_center, s.connector_ellipse_size, z_bot - _EPS, z_top + _EPS
        )
    )
    tools.append(
        _rounded_slot_prism(
            s.connector_slot_center,
            s.connector_slot_size,
            s.connector_slot_corner_radius,
            z_bot - _EPS,
            z_top + _EPS,
        )
    )

    for tool in tools:
        plate = plate - tool

    return plate


# ---------------------------------------------------------------------------
# Avionics Plate
# ---------------------------------------------------------------------------


def avionics_plate(spec: AvionicsPlateSpec | None = None):
    """Avionics Plate: rounded 45-degree diamond, 3 mm reference thickness, with cut-outs."""
    s = spec or DEFAULT_AVIONICS_PLATE
    r = s.corner_center_radius
    cr = s.corner_radius
    z0 = s.z_bottom
    t = s.thickness

    diamond = make_face(Polyline((r, 0.0), (0.0, r), (-r, 0.0), (0.0, -r), close=True))
    outline = offset(diamond, cr, kind=Kind.ARC)
    plate = Pos(0.0, 0.0, z0) * extrude(outline, t)

    tools = []

    # Elliptical cut-out
    tools.append(_ellipse_prism(s.ellipse_center, s.ellipse_size, z0 - _EPS, z0 + t + _EPS))

    # Rounded-rectangle slot
    tools.append(
        _rounded_slot_prism(
            s.slot_center, s.slot_size, s.slot_corner_radius, z0 - _EPS, z0 + t + _EPS
        )
    )

    # Mounting holes (Ø3) at the corner arc centres
    for x, y in s.mount_points():
        tools.append(_cyl(s.mount_hole_dia / 2, z0 - _EPS, z0 + t + _EPS, x, y))

    # Pattern of 4 x Ø6 holes
    for x, y in s.pattern6_points:
        tools.append(_cyl(s.pattern6_hole_dia / 2, z0 - _EPS, z0 + t + _EPS, x, y))

    # Pattern of 4 x Ø2 holes
    for x, y in s.pattern2_points:
        tools.append(_cyl(s.pattern2_hole_dia / 2, z0 - _EPS, z0 + t + _EPS, x, y))

    for tool in tools:
        plate = plate - tool

    return plate


# ---------------------------------------------------------------------------
# Spacer sleeve and simplified hardware envelopes
# ---------------------------------------------------------------------------


def spacer_sleeve(
    stack: StackSpec | None = None,
    z_bottom: float = 0.0,
    x: float = 0.0,
    y: float = 0.0,
):
    """Sleeve/spacer between the plates: OD 10 mm, ID 5.5 mm, 11 mm long."""
    s = stack or DEFAULT_STACK
    outer = _cyl(s.sleeve_od / 2, z_bottom, z_bottom + s.plate_gap, x, y)
    bore = _cyl(s.sleeve_id / 2, z_bottom - 1.0, z_bottom + s.plate_gap + 1.0, x, y)
    return outer - bore


def standoff_simplified(
    stack: StackSpec | None = None,
    bottom_spec: BottomPlateSpec | None = None,
    x: float = 0.0,
    y: float = 0.0,
):
    """Simplified envelope of McMaster 93090A646 press-fit threaded standoff.

    Hex flange under the Bottom Plate, 5.4 mm body passing through the plate and
    sleeve, open M3 bore simplified as a 3 mm straight hole. See dims.py for the
    purchased part number.
    """
    st = stack or DEFAULT_STACK
    bp = bottom_spec or DEFAULT_BOTTOM_PLATE
    z_plate_bottom = bp.z_top - bp.thickness
    flange_z0 = z_plate_bottom - st.standoff_flange_thickness

    # Hex flange across flats = standoff_flange_af, flats facing ±X like the export.
    circum_r = st.standoff_flange_af / math.sqrt(3.0)
    hex_pts = [
        (
            x + circum_r * math.cos(math.radians(30 + 60 * i)),
            y + circum_r * math.sin(math.radians(30 + 60 * i)),
        )
        for i in range(6)
    ]
    flange_face = make_face(Polyline(*hex_pts, close=True))
    flange = Pos(0.0, 0.0, flange_z0) * extrude(flange_face, st.standoff_flange_thickness + 0.01)

    body = _cyl(
        st.standoff_od / 2,
        z_plate_bottom - 0.01,
        max(st.standoff_top_z, z_plate_bottom + 0.1),
        x,
        y,
    )
    solid = flange + body
    bore = _cyl(
        st.standoff_bore_dia / 2,
        flange_z0 - 1.0,
        st.standoff_top_z + 1.0,
        x,
        y,
    )
    return solid - bore


def press_fit_insert_simplified(
    stack: StackSpec | None = None,
    bottom_spec: BottomPlateSpec | None = None,
    x: float = 0.0,
    y: float = 0.0,
):
    """Simplified envelope of one McMaster 95117A499 M3 press-fit nut.

    Head (Ø5.56 x 1.5) above the plate top, body (Ø4.2) in the 1.5 mm seat, and a
    simplified Ø3 bore. Buy the real part; this is only for assembly visuals.
    """
    st = stack or DEFAULT_STACK
    bp = bottom_spec or DEFAULT_BOTTOM_PLATE
    z_top = bp.z_top

    head = _cyl(st.insert_head_dia / 2, z_top, z_top + st.insert_head_height, x, y)
    body = _cyl(
        st.insert_body_dia / 2,
        z_top - st.insert_body_depth,
        z_top + 0.01,
        x,
        y,
    )
    solid = head + body
    bore = _cyl(
        st.insert_bore_dia / 2,
        z_top - st.insert_body_depth - 1.0,
        z_top + st.insert_head_height + 1.0,
        x,
        y,
    )
    return solid - bore


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------


def build_assembly(
    bottom_spec: BottomPlateSpec | None = None,
    avionics_spec: AvionicsPlateSpec | None = None,
    stack: StackSpec | None = None,
):
    """Assembly of the reference Viterbo Payload Standard (plates + hardware).

    Returns a labeled build123d Compound. Export with build123d.export_step().
    """
    from build123d import Compound

    bp = bottom_spec or DEFAULT_BOTTOM_PLATE
    ap = avionics_spec or DEFAULT_AVIONICS_PLATE
    st = stack or DEFAULT_STACK

    children = [
        Compound(label="Bottom Plate", children=[bottom_plate(bp)]),
        Compound(label="Avionics Plate", children=[avionics_plate(ap)]),
    ]

    # 21 M3 press-fit nuts in the Bottom Plate's inner diagonal seats
    for i, p in enumerate(bp.insert_points()):
        children.append(
            Compound(
                label=f"M3 Press Fit Insert {i + 1:02d}",
                children=[press_fit_insert_simplified(st, bp, p.x, p.y)],
            )
        )

    for i, (x, y) in enumerate(bp.standoff_points(), start=1):
        children.append(
            Compound(
                label=f"Standoff Sleeve {i}",
                children=[spacer_sleeve(st, z_bottom=bp.z_top, x=x, y=y)],
            )
        )
        children.append(
            Compound(
                label=f"93090A646 Press-Fit Threaded Standoff {i}",
                children=[standoff_simplified(st, bp, x, y)],
            )
        )

    return Compound(label="Viterbo Payload Standard", children=children)
