# Status and Open Items

**Status as of 2026-12-25:** both sides of the standard are documented from the designer's original Fusion 360 files (`source/fusion-export-2026-12-25/`, corrected export 02:31).

## Complete

- [x] Original Fusion 360 project (`.f3z`), neutral STEP export (`.step`), and Inventor-format archive (`.zip`) stored untouched under [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/)
- [x] Solid/product names read from the STEP: `Bottom Plate`, `Avionics Plate`, `M3 Press Fit Insert` ×21, `Standoff` / `Standoff2` / `Standoff3` / `Standoff4`, purchased standoffs `93090A646_Press-Fit Threaded Standoffs` ×4, purchased nut `95117A499_Press-Fit Nut for Soft Metal and Plastic` ×1 instance
- [x] **Bottom Plate** dimensions documented: outline, thickness, 41-point diagonal grid, 21 inner M3 insert seats, 20 outer Ø3 holes, 4 standoff holes, 4 centre holes, 2 connector cut-outs
- [x] **Avionics Plate** dimensions documented: rounded 45° diamond outline, thickness, 4 mounting holes, 2 connector cut-outs, 4 × Ø6 holes, 4 × Ø2 holes
- [x] Shared stack/hardware documented (sleeves OD 10 / ID 5.5 × 11; standoffs 5.4 OD; z levels)
- [x] Corrected export (02:31) archived; the earlier 02:16 export lacked the two Bottom Plate connector cut-outs and is superseded
- [x] Combined specification in [`../standard.md`](../standard.md) (`PAY-M-*`, `AVP-M-*`, `PAY-S-*`)
- [x] Single combined repository (`avionics-standards`); former `avionics-plate-standard` repo archived with redirect note
- [x] Parametric CadQuery package, tests, example ([`../cad/`](../cad/))
- [x] Schematic figures ([`images/`](images/))
- [x] STEP/STL/CSV exports ([`../exports/`](../exports/))

## Not specified in the CAD / still open

- [ ] **Material and manufacturing process** for the Bottom Plate, Avionics Plate, and sleeves — not assigned in the export; record the choice as an ADR when made.
- [ ] **Purpose of the two connector cut-outs** (ellipse 35 × 15 at (0,+80); rounded slot 50 × 20 R5 at (0,−55)) and what connectors pass through them.
- [ ] **Purpose of the 4 × Ø6.0 holes** at (±12.2, ±15.7) and the Avionics Plate **4 × Ø2.0 holes** at (±21.5, −26) / (±21.5, +32).
- [ ] **Why the 21 M3 insert points** sit in the centre region underneath the Avionics Plate.
- [ ] **Screw lengths and washers** for the implied M3 screws through the Avionics Plate into the 93090A646 standoffs.
- [ ] **Airframe attachment**: how the Bottom Plate attaches to HW-610 / HW-620 / HW-630 — not represented in the export.
- [ ] **Sleeves**: whether the `Standoff` bodies (OD 10 × ID 5.5 × 11) are printed, purchased, or modelling aids.
- [ ] **Pixhawk 6X / carrier relation**: whether the unfinished KiCad carrier PCB (`avionics-plate` repo) was meant to replace the mechanical Avionics Plate, stack on it, or integrate with it. The export has no carrier-specific footprint beyond the hole patterns above.
- [ ] **Physical check**: compare plate thickness, hole positions and cut-outs against real hardware if available.
- [ ] **Electrical function** on the Avionics Plate (grounding/copper/shielding) — not represented in the STEP.
- [ ] Update `standard.md` and tests if any verified corrections arise; bump the version and record in `CHANGELOG.md`.

## What not to do

- Do not silently change the default dimensions in `cad/src/viterbo_payload_standard/dims.py`; update `standard.md`, provenance, and tests if a verified correction is needed.
- Do not assume materials or tolerances that are not in the CAD files — leave them as TBC/open.
