# Source files and checks

The CAD, dimensions, and specification come from the Fusion 360 files for the **Viterbo Payload Standard** assembly, provided by Jon Fortney on 2026-12-25:

- `source/fusion-export-2026-12-25/Viterbo Payload Standard.step` — STEP AP242 export (02:31)
- `source/fusion-export-2026-12-25/Viterbo Payload Standard.f3z` — Fusion 360 archive
- `source/fusion-export-2026-12-25/Viterbo Payload Standard.zip` — Inventor-format assembly and parts

The 02:16 export had no wire cut-outs in the Bottom Plate. The 02:31 export adds them, matches the Avionics Plate cut-outs, and is what this repo documents.

## How the numbers were checked

- Read solid names and geometry from the STEP with OpenCASCADE: 31 solids — Bottom Plate, Avionics Plate, four sleeves, four standoff instances, 21 insert bodies and one separate nut product.
- Compared the Python model against the STEP volumes:
  - Bottom Plate: 541,330.29 mm³ in the STEP, 541,330.37 mm³ in Python.
  - Avionics Plate: 64,086.68 mm³ in the STEP, 64,086.61 mm³ in Python.
  - Sleeve: 602.60 mm³ each.
- Hole centres, radii, depths, cut-out shapes and z levels come straight from the STEP faces and live in `cad/src/viterbo_payload_standard/dims.py`; `cad/tests/test_geometry.py` guards them.
- McMaster-Carr listings were used to identify the parts named in the export: **93090A646** (press-fit threaded standoff, M3 × 0.5, 5.4 mm OD, 14 mm, open end) and **95117A499** (press-fit nut, M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head).

## Design intent and naming

Jon Fortney clarified on 2026-12-25 what is required vs reference, why the standard exists, and the purpose of the holes/cut-outs/plates. That is recorded in `standard.md`.

The repo spent part of 2026-12-25 split into `payload-standard` and `avionics-plate-standard` (and briefly renamed `avionics-standards`). It is settled as **`payload-standard`** with the Avionics Plate as Part of the same standard. The old `avionics-plate-standard` repo is archived with a redirect. Requirement IDs (`PAY-*`, `AVP-*`) never changed.
