# HawkWorks Payload Standard

**Status:** Published from the designer's original Fusion 360 files (corrected export, 2026-12-25 02:31). The `.step`, `.f3z`, and `.zip` in `source/` are the untouched design files.

The third-year HW-6XX project (which produced **HW-610**, **HW-620**, and **HW-630**) introduced the new **payload standard**. It covers the payload interface (**Bottom Plate**) and the **Avionics Plate** that mounts above it as one integrated assembly — the Fusion 360 model is named *"Viterbo Payload Standard"* and contains both plates and their shared hardware. The Avionics Plate is part of the payload standard, not a separate standard.

The standard is **flight-controller agnostic** (it does not require a Pixhawk 6X), although the reference design was built around the well-documented Holybro Pixhawk 6X. The Fusion assembly is the **reference design**: the actual required rules are the locked M3 X-pattern on a 10 mm grid with required hole positions, while plate sizes, cut-out shapes, and mounting hardware are mostly reference choices. The **Bottom Plate is the airframe's bottom plate** — payloads mount directly into its M3 holes with no specified standoffs. See [What is actually required vs reference](standard.md#2-what-is-actually-required-normative-vs-reference).

This repository is the home for the payload standard. It contains:

1. the **specification** — [`standard.md`](standard.md): Part A (Bottom Plate / payload interface), Part B (Avionics Plate), and the shared stack/hardware;
2. **schematic drawings** in [`docs/images/`](docs/images/);
3. the **parametric Python CAD package** in [`cad/`](cad/) that reproduces both plates and helps students/AI generate custom payload mounts;
4. **downloadable exports** in [`exports/`](exports/) — STEP/STL files, a named assembly, and a CSV of all 41 mounting points;
5. the **original Fusion 360 export** (`.step`, `.f3z`, `.zip`) in [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/).

![Standard assembly — top view](docs/images/assembly_top.png)

## What the standard covers

| Part | What it is |
|---|---|
| **Part A — Bottom Plate** (payload interface) | 380 × 480 × 3 mm plate at z = −3..0 carrying the **41-point diagonal mounting grid** (21 inner M3 press-fit nut seats + 20 outer Ø3.0 holes), four Ø5.4 standoff holes on the ±100 axes, four Ø6 centre holes, and the two connector cut-outs. |
| **Part B — Avionics Plate** | Rounded 45° diamond (210 mm tip-to-tip, R5 tips), 3 mm thick, at z = 11..14. Carries the same two connector cut-outs aligned in plan, four Ø3 mounting holes, a 4 × Ø6 hole pattern and a 4 × Ø2 hole pattern. |
| **Shared stack** | 4 × sleeves (OD 10 / ID 5.5 × 11 mm) at (±100, 0), (0, ±100) set the 11 mm gap; 4 × McMaster-Carr **93090A646** press-fit threaded standoffs (M3 × 0.5, 5.4 mm OD, 14 mm class) from below; 21 × McMaster-Carr **95117A499** M3 press-fit nuts in the inner grid seats. |

The **corrected 02:31 export** includes the two connector cut-outs in the **Bottom Plate** (matching the ones in the Avionics Plate, aligned in plan):
- **Ellipse 35 × 15 mm** centred at **(0, +80)**
- **Rounded slot 50 × 20 mm, R5 corners** centred at **(0, −55)**

### Where to read the requirements

- **[What is actually required vs reference](standard.md#2-what-is-actually-required-normative-vs-reference)**
- **[Part A — Bottom Plate / payload interface](standard.md#part-a-bottom-plate-and-payload-interface)** (`PAY-M-001..009`)
- **[Part B — Avionics Plate](standard.md#part-b-avionics-plate)** (`AVP-M-001..008`)
- **[Reference assembly stack and hardware](standard.md#6-reference-assembly-stack-and-hardware)** (`PAY-S-001..004`)
- **[Top plate reference](standard.md#7-top-plate-reference-drawing-not-yet-supplied)** — reference-only drawing described by the creator; not in the supplied Fusion export yet

## Quick downloads (generated from the Python CAD)

| File | Description |
|---|---|
| [`exports/bottom_plate.step`](exports/bottom_plate.step) / [`.stl`](exports/bottom_plate.stl) | Corrected Bottom Plate |
| [`exports/avionics_plate.step`](exports/avionics_plate.step) / [`.stl`](exports/avionics_plate.stl) | Avionics Plate |
| [`exports/spacer_sleeve.step`](exports/spacer_sleeve.step) | Sleeve/spacer OD 10 / ID 5.5 × 11 mm |
| [`exports/viterbo_payload_standard_assembly.step`](exports/viterbo_payload_standard_assembly.step) | Full named assembly |
| [`exports/standard_points.csv`](exports/standard_points.csv) | All 41 grid mounting points (label, kind, x, y) |
| [`exports/examples/example_payload_puck.step`](exports/examples/example_payload_puck.step) | Example custom payload mount |

## Adding a payload / making a mount

For computer-science students and AI agents: you do **not** need to redraw the standard. Use the Python CAD helpers:

```powershell
cd cad
python -m pip install -e .
python -m viterbo_payload_standard info                  # print dimensions
python -m viterbo_payload_standard points --kind hole   # the 20 exposed outer M3 holes
python examples/make_example_mount.py                  # example payload puck
```

```python
from viterbo_payload_standard import standard_points, mount_plate, export_step, export_stl

holes = standard_points("hole")   # 20 exposed outer points: (±60..±100, ±60..±100)
puck = mount_plate(
    circle_diameter=40, thickness=5, center=(80, 80),
    mount_points=[(80, 80)],
    extra_holes=[(92, 92, 3.2), (68, 92, 3.2), (92, 68, 3.2), (68, 68, 3.2)],
)
export_step(puck, "puck.step")
```

- Read [`cad/README.md`](cad/README.md) for the API and coordinate system.
- Read [`cad/AGENTS.md`](cad/AGENTS.md) (also [`cad/CLAUDE.md`](cad/CLAUDE.md)) before letting an AI agent modify the CAD.
- `python -m pytest -q` inside `cad/` checks the Python model against volumes/bboxes from the original Fusion 360 export.

## Repository contents

| Path | Contents |
|---|---|
| [`standard.md`](standard.md) | Specification: Bottom Plate / payload interface, Avionics Plate, stack and hardware |
| [`docs/images/`](docs/images/) | Schematic top views (Bottom Plate, Avionics Plate, assembly) and stack-up section |
| [`docs/provenance.md`](docs/provenance.md) | Source files and extraction notes |
| [`docs/status.md`](docs/status.md) | What is complete, what is still open, and questions for the team |
| [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/) | Untouched original `.step`, `.f3z`, `.zip` exports + checksums |
| [`cad/`](cad/) | CadQuery package `viterbo_payload_standard` + tests + example |
| [`exports/`](exports/) | Generated STEP/STL/CSV files ready to download |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

## Repository history

The repository is `payload-standard`, matching the name of the standard and the Fusion assembly. For part of 2026-12-25 a second repo (`avionics-plate-standard`) was split out and the main repo was briefly renamed `avionics-standards`; by the end of the day everything was reunited here as the single **Payload Standard**, with the Avionics Plate as Part B. The former `avionics-plate-standard` repo is archived with a redirect note. Requirement IDs (`PAY-*` and `AVP-*`) were kept unchanged.

## Related repositories

- [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) — the **unfinished KiCad carrier PCB** (a separate PCB project; its KiCad files have not been uploaded yet — the mechanical plates above come from the original Fusion 360 files)
- [`hw-610`](https://github.com/viterbo-hawkworks/hw-610), [`hw-620`](https://github.com/viterbo-hawkworks/hw-620), [`hw-630`](https://github.com/viterbo-hawkworks/hw-630) — aircraft built to this standard
- [HawkWorks Handbook](https://github.com/viterbo-hawkworks/hawkworks-handbook) — program context
