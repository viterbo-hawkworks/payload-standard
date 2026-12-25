# Parametric CAD — Viterbo HawkWorks Payload Standard

Python (CadQuery) models for the **recovered Viterbo Payload Standard**: the Bottom Plate, the Avionics Plate, the sleeve spacers, and simplified envelopes of the purchased standoffs and M3 press-fit nuts. It also includes helpers for making **custom payload mounts** that bolt to the standard's mounting grid.

This package is the executable companion to [`../standard.md`](../standard.md) and [`https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md`](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md). The geometry was reconstructed from the corrected Fusion 360 export of 2026-12-25 (the export that includes the two connector holes in the Bottom Plate).

## Install

Requires Python 3.10+ and [CadQuery](https://cadquery.readthedocs.io/) 2.4+.

```powershell
cd cad
python -m pip install -e .
python -m pip install pytest   # only needed to run tests
```

Without installing, you can run from `cad/` with `$env:PYTHONPATH="src"` (PowerShell) or `PYTHONPATH=src` (bash).

## Quick start

```powershell
viterbo-payload info                    # print recovered dimensions
viterbo-payload build --out exports     # STEP/STL files + assembly + points CSV
viterbo-payload points --kind hole --out hole_points.csv
python examples/make_example_mount.py   # example custom payload puck
python -m pytest -q                     # geometry regression tests
```

If you did not install the package, replace `viterbo-payload` with `python -m viterbo_payload_standard`.

Generated files ready to download are committed under [`../exports/`](../exports/).

## Using it from Python

```python
from viterbo_payload_standard import (
    bottom_plate, avionics_plate, build_assembly,
    standard_points, mount_plate, export_step, export_stl,
)

# The standard parts
plate = bottom_plate()                      # 380 x 480 x 3 mm Bottom Plate
avionics = avionics_plate()                 # rounded-diamond Avionics Plate
assy = build_assembly()                     # full assembly

# All exposed outer mounting holes (20 plain dia 3.0 through holes)
holes = standard_points("hole")

# A custom mount: 40 mm dia x 5 mm puck on the (80, 80) standard hole,
# with four M3 clearance holes on a 24 x 24 mm pattern for a payload.
puck = mount_plate(
    circle_diameter=40, thickness=5, center=(80, 80),
    mount_points=[(80, 80)],
    extra_holes=[(92, 92, 3.2), (68, 92, 3.2), (92, 68, 3.2), (68, 68, 3.2)],
)
export_step(puck, "puck.step")
export_stl(puck, "puck.stl")
```

For a rectangle or polygon mount, see `mount_plate(...)` in [`src/viterbo_payload_standard/mounts.py`](src/viterbo_payload_standard/mounts.py) and the example in `examples/`.

## What is modelled

| Function | What it returns |
|---|---|
| `bottom_plate()` | Bottom Plate: 380 × 480 × 3 mm, top at z = 0, bottom at z = -3. Includes the diagonal mounting grid, the 21 M3 press-fit nut seats, the 20 outer 3 mm holes, four 5.4 mm standoff holes, four 6 mm centre holes, and **both connector cut-outs** (ellipse + rounded slot). |
| `avionics_plate()` | Avionics Plate: rounded 45° diamond, 210 mm tip-to-tip (±105 on axes), R5 tips, 3 mm thick at z = 11..14, with its cut-outs and hole patterns. |
| `spacer_sleeve()` | Sleeve/spacer between plates: OD 10, ID 5.5, length 11 mm. |
| `standoff_simplified()` | Simplified envelope of 4 × McMaster-Carr **93090A646** press-fit threaded standoffs (M3 × 0.5, 5.4 mm OD, 14 mm class). Threads not modelled. |
| `press_fit_insert_simplified()` | Simplified envelope of 21 × McMaster-Carr **95117A499** M3 press-fit nuts. Threads not modelled. |
| `build_assembly()` | Full `cadquery.Assembly` with plates, 4 sleeves, 4 standoffs, 21 inserts. |

Exact recovered coordinates and defaults live in [`src/viterbo_payload_standard/dims.py`](src/viterbo_payload_standard/dims.py).

### Coordinate system

- Origin at the centre of both plates.
- +X across the 380 mm Bottom Plate width, +Y across its 480 mm depth, +Z upward toward the Avionics Plate.
- Bottom Plate top surface is **z = 0** and extends down to **z = -3**.
- Avionics Plate bottom is **z = 11** and top is **z = 14**.
- Units are millimetres throughout.

### Connector cut-outs

The corrected Fusion export added the two connector pass-through cut-outs to the **Bottom Plate** (they were already in the Avionics Plate):

- Ellipse **35 × 15 mm** centred at **(0, +80)**.
- Rounded rectangle **50 × 20 mm**, corner radius **5 mm**, centred at **(0, -55)**.

Both plates have them, aligned in plan, so connectors can pass through both.

## Mount helpers

`standard_points(kind="all"|"insert"|"hole", ...)` returns `StandardPoint(x, y, kind, label)` on the Bottom Plate's diagonal X grid:

- **21 inner points** (`kind="insert"`, k = 0..5, i.e. max(|x|, |y|) = 0..50 mm): each has an M3 press-fit nut seat (Ø4.2 × 1.5 top counterbore + Ø3.0 lower clearance). These are in the central area underneath/around the Avionics Plate.
- **20 outer points** (`kind="hole"`, k = 6..10, max(|x|, |y|) = 60..100 mm): plain Ø3.0 through holes for M3 screws, exposed around the Avionics Plate diamond.

`mount_plate(...)` builds a rectangle, circle, or custom polygon with M3 clearance holes at any chosen points and optional extra payload holes. Change the `*Spec` dataclasses in `dims.py` (or pass custom specs) if you are intentionally making a variant — don't edit defaults silently.

## Testing

```powershell
python -m pytest -q
```

The tests check the CadQuery plates against the volumes and bounding boxes extracted from the original STEP export (corrected Bottom Plate = 541,330.3 mm³; Avionics Plate = 64,086.7 mm³) and exercise the point and mount helpers.

## Limitations / honest notes

- Purchased hardware (standoffs, inserts) is represented by simplified envelopes without threads; buy the real McMaster parts for builds.
- Screws/fasteners are not modelled. The four top M3 screws through the Avionics Plate into the press-fit standoffs are implied by the design but were not in the Fusion export.
- No materials, tolerances, or manufacturing process were specified in the export; see [`../../standard.md`](../../standard.md) open questions.
- The earlier 02:16 export is superseded; its Bottom Plate lacked the two connector cut-outs.
