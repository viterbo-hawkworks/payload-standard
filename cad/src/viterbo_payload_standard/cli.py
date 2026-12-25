"""Command line interface: python -m viterbo_payload_standard <command>."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from .dims import DEFAULT_AVIONICS_PLATE, DEFAULT_BOTTOM_PLATE
from .export import export_assembly_step, export_step, export_stl
from .mounts import standard_points
from .parts import (
    avionics_plate,
    bottom_plate,
    build_assembly,
    press_fit_insert_simplified,
    spacer_sleeve,
    standoff_simplified,
)


def _write_points_csv(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["label", "kind", "x_mm", "y_mm", "standard_hole_dia_mm"])
        for p in DEFAULT_BOTTOM_PLATE.grid_points():
            dia = 3.0  # both insert seats and outer holes accept an M3 screw from the gridded pattern
            w.writerow([p.label, p.kind, f"{p.x:g}", f"{p.y:g}", f"{dia:g}"])


def cmd_info(_args) -> int:
    bp = DEFAULT_BOTTOM_PLATE
    ap = DEFAULT_AVIONICS_PLATE
    print("Viterbo HawkWorks Payload & Avionics Plate Standard - geometry (mm)")
    print("Coordinate system: origin at plate centre, +Z up toward Avionics Plate")
    print()
    print("Bottom Plate:")
    print(f"  {bp.width_x:g} x {bp.depth_y:g} x {bp.thickness:g}, top at z={bp.z_top:g}")
    print(f"  diagonal grid: {len(bp.grid_points())} points at 10 mm pitch along both axes")
    print(f"    inner {len(bp.insert_points())} (k=0..{bp.insert_steps}): dia {bp.insert_hole_dia:g} x {bp.insert_cbore_depth:g} deep from top + dia {bp.insert_clear_dia:g} through; M3 press-fit nut")
    print(f"    outer {len(bp.outer_points())} (k={bp.insert_steps + 1}..{bp.grid_steps}): dia {bp.outer_hole_dia:g} through")
    print(f"  standoff holes: 4 x dia {bp.standoff_hole_dia:g} at (+/-{bp.standoff_radius:g},0),(0,+/-{bp.standoff_radius:g})")
    print(f"  centre pattern: 4 x dia {bp.center_pattern_hole_dia:g} at (+/-12.2, +/-15.7)")
    print(f"  connector cut-outs: ellipse {bp.connector_ellipse_size[0]:g} x {bp.connector_ellipse_size[1]:g} at (0, +80); rounded slot {bp.connector_slot_size[0]:g} x {bp.connector_slot_size[1]:g} R{bp.connector_slot_corner_radius:g} at (0, -55)")
    print()
    print("Avionics Plate:")
    print(f"  rounded diamond, 3 mm thick, z={ap.z_bottom:g}..{ap.z_bottom + ap.thickness:g}, tips at +/-105 on axes, R5 tips")
    print(f"  mounting holes: 4 x dia {ap.mount_hole_dia:g} at (+/-{ap.corner_center_radius:g},0),(0,+/-{ap.corner_center_radius:g})")
    print(f"  ellipse cut-out: {ap.ellipse_size[0]:g} x {ap.ellipse_size[1]:g} at (0, +80)")
    print(f"  rounded slot: {ap.slot_size[0]:g} x {ap.slot_size[1]:g} R{ap.slot_corner_radius:g} at (0, -55)")
    print(f"  holes: 4 x dia {ap.pattern6_hole_dia:g} at (+/-12.2, +/-15.7); 4 x dia {ap.pattern2_hole_dia:g} at (+/-21.5, -26) and (+/-21.5, +32)")
    return 0


def cmd_points(args) -> int:
    pts = standard_points(args.kind, include_center=not args.no_center)
    if args.out:
        path = Path(args.out)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["label", "kind", "x_mm", "y_mm"])
            for p in pts:
                w.writerow([p.label, p.kind, f"{p.x:g}", f"{p.y:g}"])
        print(f"Wrote {len(pts)} points to {path}")
    else:
        for p in pts:
            print(f"{p.label},{p.kind},{p.x:g},{p.y:g}")
    return 0


def cmd_build(args) -> int:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    bp = bottom_plate()
    ap = avionics_plate()
    sp = spacer_sleeve()

    export_step(bp, out / "bottom_plate.step")
    export_stl(bp, out / "bottom_plate.stl")
    export_step(ap, out / "avionics_plate.step")
    export_stl(ap, out / "avionics_plate.stl")
    export_step(sp, out / "spacer_sleeve.step")
    export_stl(sp, out / "spacer_sleeve.stl")

    if not args.no_hardware:
        export_step(standoff_simplified(), out / "press_fit_standoff_simplified.step")
        export_step(press_fit_insert_simplified(), out / "press_fit_insert_simplified.step")

    _write_points_csv(out / "standard_points.csv")

    if not args.no_assembly:
        assy = build_assembly()
        export_assembly_step(assy, out / "viterbo_payload_standard_assembly.step")

    print(f"Exported to {out.resolve()}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="viterbo-payload",
        description="Parametric CAD for the Viterbo HawkWorks Payload & Avionics Plate Standard.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    info = sub.add_parser("info", help="Print dimensions summary")
    info.set_defaults(func=cmd_info)

    pts = sub.add_parser("points", help="List Bottom Plate mounting points (CSV)")
    pts.add_argument("--kind", choices=["all", "insert", "hole", "outer", "exposed"], default="all")
    pts.add_argument("--no-center", action="store_true")
    pts.add_argument("--out", help="CSV output path (stdout if omitted)")
    pts.set_defaults(func=cmd_points)

    build = sub.add_parser("build", help="Export STEP/STL files and the assembly")
    build.add_argument("--out", default="out", help="output directory (default: out)")
    build.add_argument("--no-assembly", action="store_true")
    build.add_argument("--no-hardware", action="store_true")
    build.set_defaults(func=cmd_build)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
