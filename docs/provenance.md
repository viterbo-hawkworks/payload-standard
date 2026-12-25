# Provenance

| Date | Source | What it covers | Reliability |
|---|---|---|---|
| 2026-12-25 | Jon Fortney (alumnus), in conversation while setting up the org | That a new payload standard was introduced by the third-year HW-6XX project alongside an avionics plate standard; repository created as a draft stub | First-hand recollection that the standard existed |
| 2026-12-25 | **`source/fusion-export-2026-12-25/Viterbo Payload Standard.step`** (corrected export, 02:31), plus `.f3z` and `.zip` | Full 3D assembly: Bottom Plate (380 × 480 × 3 mm, 41-point diagonal grid, 21 M3 insert seats, 4 standoff holes, 4 centre holes, both connector cut-outs); Avionics Plate; 4 sleeves; 4 × 93090A646 standoffs; 21 × M3 press-fit inserts | **Primary source** — geometry measured directly from the STEP solids. Reviewed against Python CAD by automated tests (volume/bbox match). Not yet verified against physical hardware. |

## Corrected export note

An earlier export at 02:16 on 2026-12-25 lacked the **two connector cut-outs in the Bottom Plate** (ellipse 35 × 15 at (0,+80) and rounded slot 50 × 20 R5 at (0,−55)). The 02:31 export supersedes it and is the one archived in `source/`. All recovered dimensions and the CAD package correspond to the corrected 02:31 files.

## Verification performed

- Extracted solid names and geometry from the STEP using OpenCASCADE: 31 solids (Bottom Plate, Avionics Plate, 4 sleeves, 4 standoff instances, 21 insert bodies + 1 separate nut product).
- Cross-checked the Python CadQuery model against the original BREP volumes:
  - Bottom Plate: 541,330.29 mm³ (original) vs 541,330.37 mm³ (Python model), rel. difference < 2e-7.
  - Avionics Plate: 64,086.68 mm³ vs 64,086.61 mm³.
  - Sleeve: 602.60 mm³ each.
- Hole centres, radii, depths, cut-out dimensions and z-levels were read from the B-rep faces (cylinders, planes, ellipse/BSpline wall) and are encoded in `cad/src/viterbo_payload_standard/dims.py`; `cad/tests/test_geometry.py` protects them.
- McMaster-Carr product pages used only to confirm the two purchased part numbers appearing in the export: **93090A646** (Press-Fit Threaded Standoffs, M3 × 0.5, 5.4 mm OD, 14 mm, open end, 18-8 stainless) and **95117A499** (Press-Fit Nut for Soft Metal and Plastic, M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head, 1.5 mm height).

## Not yet verified

- No physical plate, sleeve, standoff, or insert has been measured.
- Material, finish, tolerances, and manufacturing process are not in the export.
- No review by other original team members or Viterbo faculty has happened yet.
