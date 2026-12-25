# HawkWorks Payload Standard

**Status: RECOVERED from the Fusion 360 export (corrected 2026-12-25 02:31). Draft for review — not yet independently verified against physical hardware or by the original team.**

The third-year HW-6XX project introduced a new **payload standard** for **HW-610**, **HW-620**, and **HW-630**. The original Fusion 360 design was supplied by Jon Fortney on 2026-12-25 and is archived untouched in [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/). This repository now contains:

1. the **recovered dimensions and requirements** ([`standard.md`](standard.md)),
2. **schematic drawings** ([`docs/images/`](docs/images/)),
3. a **parametric Python CAD package** ([`cad/`](cad/)) that reproduces the geometry and helps students/AI generate custom payload mounts,
4. **downloadable exports** ([`exports/`](exports/)) — STEP/STL files, an assembly, and a CSV of the mounting points.

![Recovered assembly — top view](docs/images/assembly_top.png)

## What the recovered assembly contains

The Fusion assembly is named **Viterbo Payload Standard** and has four kinds of geometry:

| Part | What it is |
|---|---|
| **Bottom Plate** | 380 × 480 × 3 mm rectangular plate at z = −3..0. Carries the **41-point diagonal mounting grid** (21 inner M3 press-fit nut seats + 20 outer Ø3.0 holes), four Ø5.4 standoff holes on the ±100 axes, four Ø6 centre holes, and the two connector cut-outs (ellipse and rounded slot). |
| **Avionics Plate** | Rounded 45° diamond (210 mm tip-to-tip, R5 tips), 3 mm thick, at z = 11..14. Carries the same two connector cut-outs plus mounting holes and two hole patterns. Detailed requirements are in [`avionics-plate-standard`](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md). |
| **Spacers / sleeves** (4×) | OD 10, ID 5.5, length 11 mm, on the four cardinal standoff positions — set the 11 mm gap between the plates. |
| **Hardware** | 4× McMaster-Carr **93090A646** press-fit threaded standoffs (M3 × 0.5, 5.4 mm OD, 14 mm class) from below the Bottom Plate; 21× McMaster-Carr **95117A499** M3 press-fit nuts in the inner grid seats. |

The **corrected 02:31 export** added the two connector cut-outs to the Bottom Plate (they were already in the Avionics Plate):
- **Ellipse 35 × 15 mm** centred at **(0, +80)**
- **Rounded slot 50 × 20 mm, R5** centred at **(0, −55)**

## Quick downloads (generated from the Python CAD)

| File | Description |
|---|---|
| [`exports/bottom_plate.step`](exports/bottom_plate.step) / [`.stl`](exports/bottom_plate.stl) | Corrected Bottom Plate |
| [`exports/avionics_plate.step`](exports/avionics_plate.step) / [`.stl`](exports/avionics_plate.stl) | Avionics Plate |
| [`exports/spacer_sleeve.step`](exports/spacer_sleeve.step) | Sleeve/spacer OD 10 / ID 5.5 × 11 |
| [`exports/viterbo_payload_standard_assembly.step`](exports/viterbo_payload_standard_assembly.step) | Full named assembly |
| [`exports/standard_points.csv`](exports/standard_points.csv) | All 41 grid mounting points (label, kind, x, y) |
| [`exports/examples/example_payload_puck.step`](exports/examples/example_payload_puck.step) | Example custom payload mount |

## Adding a payload / making a mount

For computer-science students and AI agents: you do **not** need to redraw the standard. Use the Python CAD helpers:

```powershell
cd cad
python -m pip install -e .
python -m viterbo_payload_standard info          # recovered dimensions
python -m viterbo_payload_standard points --kind hole   # the 20 exposed outer M3 holes
python examples/make_example_mount.py          # example payload puck
```

```python
from viterbo_payload_standard import standard_points, mount_plate, export_step, export_stl

holes = standard_points("hole")   # 20 exposed outer points: (60..100, ±60..±100)
puck = mount_plate(
    circle_diameter=40, thickness=5, center=(80, 80),
    mount_points=[(80, 80)],
    extra_holes=[(92, 92, 3.2), (68, 92, 3.2), (92, 68, 3.2), (68, 68, 3.2)],
)
export_step(puck, "puck.step")
```

- Read [`cad/README.md`](cad/README.md) for the API and coordinate system.
- Read [`cad/AGENTS.md`](cad/AGENTS.md) (also [`cad/CLAUDE.md`](cad/CLAUDE.md)) before letting an AI agent modify the CAD.
- `python -m pytest -q` inside `cad/` checks the Python model against volumes/bboxes from the Fusion export.

## Repository contents

| Path | Contents |
|---|---|
| [`standard.md`](standard.md) | Recovered payload interface requirements (Bottom Plate, grid, stack, hardware) |
| [`docs/images/`](docs/images/) | Schematic top views and stack-up section |
| [`docs/provenance.md`](docs/provenance.md) | Sources and reliability of the recovered data |
| [`docs/recovery-plan.md`](docs/recovery-plan.md) | What was recovered and what is still open |
| [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/) | Untouched original `.step`, `.f3z`, `.zip` exports + checksums |
| [`cad/`](cad/) | CadQuery package `viterbo_payload_standard` + tests + example |
| [`exports/`](exports/) | Generated STEP/STL/CSV files ready to download |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

## Related repositories

- [`avionics-plate-standard`](https://github.com/viterbo-hawkworks/avionics-plate-standard) — recovered Avionics Plate requirements (companion standard)
- [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) — the unfinished KiCad carrier PCB (separate, still unrecovered)
- [`hw-610`](https://github.com/viterbo-hawkworks/hw-610), [`hw-620`](https://github.com/viterbo-hawkworks/hw-620), [`hw-630`](https://github.com/viterbo-hawkworks/hw-630) — aircraft built to these standards
- [HawkWorks Handbook](https://github.com/viterbo-hawkworks/hawkworks-handbook) — program context
