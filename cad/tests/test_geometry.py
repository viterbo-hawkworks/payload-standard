import math

import pytest

from viterbo_payload_standard import (
    AvionicsPlateSpec,
    BottomPlateSpec,
    DEFAULT_AVIONICS_PLATE,
    DEFAULT_BOTTOM_PLATE,
    DEFAULT_STACK,
    avionics_plate,
    bottom_plate,
    mount_plate,
    press_fit_insert_simplified,
    spacer_sleeve,
    standoff_simplified,
    standard_points,
)


def test_grid_points_count_and_zones():
    bp = DEFAULT_BOTTOM_PLATE
    pts = bp.grid_points()
    assert len(pts) == 41
    assert len(bp.insert_points()) == 21
    assert len(bp.outer_points()) == 20
    assert (0.0, 0.0) in [(p.x, p.y) for p in bp.insert_points()]
    assert {max(abs(p.x), abs(p.y)) for p in bp.insert_points()} <= {0, 10, 20, 30, 40, 50}
    assert {max(abs(p.x), abs(p.y)) for p in bp.outer_points()} <= {60, 70, 80, 90, 100}
    assert all(p.kind == "m3_insert" for p in bp.insert_points())
    assert all(p.kind == "m3_hole" for p in bp.outer_points())


def test_standard_points_filters():
    assert len(standard_points("all")) == 41
    assert len(standard_points("insert")) == 21
    assert len(standard_points("hole")) == 20
    assert len(standard_points("hole", max_abs=60)) == 4
    assert len(standard_points("insert", include_center=False, min_abs=40, max_abs=50)) == 8
    with pytest.raises(ValueError):
        standard_points("nonsense")


def test_bottom_plate_matches_recovered_export():
    # Reference volume from the corrected STEP export (solid "Bottom Plate", 02:31)
    plate = bottom_plate()
    v = plate.val()
    bb = v.BoundingBox()
    assert bb.xmin == pytest.approx(-190.0, abs=1e-3)
    assert bb.xmax == pytest.approx(190.0, abs=1e-3)
    assert bb.ymin == pytest.approx(-240.0, abs=1e-3)
    assert bb.ymax == pytest.approx(240.0, abs=1e-3)
    assert bb.zmin == pytest.approx(-3.0, abs=1e-3)
    assert bb.zmax == pytest.approx(0.0, abs=1e-3)
    assert v.Volume() == pytest.approx(541330.29, rel=2e-5)


def test_avionics_plate_matches_recovered_export():
    # Reference volume from the STEP export (solid "Avionics Plate")
    plate = avionics_plate()
    v = plate.val()
    bb = v.BoundingBox()
    assert bb.xmin == pytest.approx(-105.0, abs=1e-3)
    assert bb.xmax == pytest.approx(105.0, abs=1e-3)
    assert bb.ymin == pytest.approx(-105.0, abs=1e-3)
    assert bb.ymax == pytest.approx(105.0, abs=1e-3)
    assert bb.zmin == pytest.approx(11.0, abs=1e-3)
    assert bb.zmax == pytest.approx(14.0, abs=1e-3)
    assert v.Volume() == pytest.approx(64086.68, rel=2e-5)


def test_sleeve_and_hardware_envelopes():
    sp = spacer_sleeve().val()
    assert sp.Volume() == pytest.approx(math.pi * (5.0**2 - 2.75**2) * 11.0, rel=1e-6)
    assert sp.BoundingBox().zmin == pytest.approx(0.0, abs=1e-4)
    assert sp.BoundingBox().zmax == pytest.approx(11.0, abs=1e-4)

    so = standoff_simplified().val()
    assert so.BoundingBox().zmin == pytest.approx(-3.64, abs=1e-3)
    assert so.BoundingBox().zmax == pytest.approx(10.55, abs=1e-3)

    ins = press_fit_insert_simplified().val()
    assert ins.BoundingBox().zmin == pytest.approx(-1.5, abs=1e-3)
    assert ins.BoundingBox().zmax == pytest.approx(1.5, abs=1e-3)


def test_mount_plate_holes_are_cut():
    plate = mount_plate(
        circle_diameter=40.0,
        thickness=5.0,
        center=(80.0, 80.0),
        mount_points=[(80.0, 80.0)],
        extra_holes=[(92.0, 92.0, 3.2)],
    ).val()
    expected = math.pi * 20.0**2 * 5.0 - 2 * math.pi * 1.6**2 * 5.0
    assert plate.Volume() == pytest.approx(expected, rel=1e-3)

    # Custom outline polygon
    tri = mount_plate(
        outline_polygon=[(0, 0), (30, 0), (0, 20)],
        thickness=2.0,
        extra_holes=[(5, 5, 2.0)],
    ).val()
    assert tri.BoundingBox().xmax == pytest.approx(30.0, abs=1e-4)
    assert tri.BoundingBox().ymax == pytest.approx(20.0, abs=1e-4)
    assert tri.Volume() == pytest.approx(0.5 * 30 * 20 * 2.0 - math.pi * 1.0**2 * 2.0, rel=1e-3)


def test_custom_specs_are_parametric():
    # Smaller custom bottom plate spec still builds; confirms no hard-coded 380/480 outside spec.
    spec = BottomPlateSpec(width_x=120, depth_y=160, grid_steps=3, insert_steps=1)
    plate = bottom_plate(spec).val()
    bb = plate.BoundingBox()
    assert (bb.xmin, bb.xmax, bb.ymin, bb.ymax) == pytest.approx((-60, 60, -80, 80), abs=1e-3)
    assert not plate.isNull()

    ap = avionics_plate(AvionicsPlateSpec(corner_center_radius=80, thickness=2, z_bottom=5)).val()
    bba = ap.BoundingBox()
    assert bba.xmax == pytest.approx(85.0, abs=1e-3)
    assert bba.zmin == pytest.approx(5.0, abs=1e-3)
