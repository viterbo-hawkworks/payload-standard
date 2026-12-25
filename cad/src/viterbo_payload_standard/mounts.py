"""Helpers for designing payload mounts that bolt to the recovered standard."""

from __future__ import annotations

from typing import Iterable, Sequence

import cadquery as cq

from .dims import BottomPlateSpec, StandardPoint, DEFAULT_BOTTOM_PLATE


def standard_points(
    kind: str = "all",
    *,
    spec: BottomPlateSpec | None = None,
    include_center: bool = True,
    min_abs: float | None = None,
    max_abs: float | None = None,
) -> list[StandardPoint]:
    """Return mounting points on the Bottom Plate's diagonal X-pattern.

    kind:
      * "all"    - all 41 grid points
      * "insert" - 21 inner points (k=0..5, fitted with M3 press-fit nuts)
      * "hole"   - 20 outer points (k=6..10, plain Ø3.0 through holes, exposed
                   around the Avionics Plate)
    min_abs / max_abs filter on max(|x|, |y|), i.e. the grid step k * 10 mm.
    """
    s = spec or DEFAULT_BOTTOM_PLATE
    pts = list(s.grid_points())

    if kind == "insert":
        pts = [p for p in pts if p.kind == "m3_insert"]
    elif kind in ("hole", "outer", "exposed"):
        pts = [p for p in pts if p.kind == "m3_hole"]
    elif kind != "all":
        raise ValueError("kind must be 'all', 'insert', 'hole'/'outer'/'exposed'")

    if not include_center:
        pts = [p for p in pts if not (p.x == 0 and p.y == 0)]
    if min_abs is not None:
        pts = [p for p in pts if max(abs(p.x), abs(p.y)) >= min_abs]
    if max_abs is not None:
        pts = [p for p in pts if max(abs(p.x), abs(p.y)) <= max_abs]
    return pts


def mount_plate(
    *,
    width: float | None = None,
    depth: float | None = None,
    thickness: float = 5.0,
    z_bottom: float = 0.0,
    center: tuple[float, float] = (0.0, 0.0),
    corner_radius: float = 0.0,
    circle_diameter: float | None = None,
    outline_polygon: Sequence[tuple[float, float]] | None = None,
    mount_points: Iterable[tuple[float, float]] = (),
    mount_hole_dia: float = 3.2,
    extra_holes: Iterable[tuple[float, float, float]] = (),
) -> cq.Workplane:
    """Create a simple custom plate/payload mount with bolt holes.

    The outline can be a rectangle (width + depth), a circle (circle_diameter),
    or a custom polygon (outline_polygon: list of (x, y) vertices in standard
    coordinates). `center` applies only to rectangle/circle outlines.

    * mount_points: absolute (x, y) positions of bolt holes, normally chosen
      from standard_points(...). Cut with diameter mount_hole_dia (default 3.2
      mm, M3 clearance).
    * extra_holes: any other through holes as (x, y, diameter).

    The plate is created at z = z_bottom .. z_bottom + thickness. Keep the
    default z_bottom=0 to sit a mount on top of the Bottom Plate.
    """
    if outline_polygon is not None:
        if len(outline_polygon) < 3:
            raise ValueError("outline_polygon needs at least 3 vertices")
        base = (
            cq.Workplane("XY")
            .workplane(offset=z_bottom)
            .polyline([tuple(p) for p in outline_polygon])
            .close()
            .extrude(thickness)
        )
    elif circle_diameter is not None:
        base = (
            cq.Workplane("XY")
            .workplane(offset=z_bottom)
            .center(center[0], center[1])
            .circle(circle_diameter / 2.0)
            .extrude(thickness)
        )
    else:
        if width is None or depth is None:
            raise ValueError("provide width and depth, circle_diameter, or outline_polygon")
        base = (
            cq.Workplane("XY")
            .workplane(offset=z_bottom)
            .center(center[0], center[1])
            .rect(width, depth)
            .extrude(thickness)
        )
        if corner_radius > 0:
            base = base.edges("|Z").fillet(corner_radius)

    solid = base.val()
    z0 = z_bottom - 0.5
    height = thickness + 1.0

    for x, y in mount_points:
        tool = cq.Solid.makeCylinder(
            mount_hole_dia / 2.0, height, cq.Vector(x, y, z0), cq.Vector(0, 0, 1)
        )
        solid = solid.cut(tool)

    for x, y, dia in extra_holes:
        if dia <= 0:
            raise ValueError("extra hole diameter must be positive")
        tool = cq.Solid.makeCylinder(
            dia / 2.0, height, cq.Vector(x, y, z0), cq.Vector(0, 0, 1)
        )
        solid = solid.cut(tool)

    return cq.Workplane(obj=solid)
