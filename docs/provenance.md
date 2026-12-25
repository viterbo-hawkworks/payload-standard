# Provenance and extraction notes

## Source

All geometry and requirements in this repository come from the designer's original Fusion 360 files for the **Viterbo Payload Standard** assembly, provided by Jon Fortney (creator) on 2026-12-25:

- `source/fusion-export-2026-12-25/Viterbo Payload Standard.step` (corrected export, 02:31) — STEP AP242 neutral export
- `source/fusion-export-2026-12-25/Viterbo Payload Standard.f3z` — Fusion 360 archive (native editable project)
- `source/fusion-export-2026-12-25/Viterbo Payload Standard.zip` — Inventor-format assembly and part files

An earlier export at 02:16 on 2026-12-25 lacked the **two connector cut-outs in the Bottom Plate** (ellipse 35 × 15 at (0,+80) and rounded slot 50 × 20 R5 at (0,−55)). The 02:31 export supersedes it and is the one archived in `source/`. All dimensions and the CAD package correspond to the corrected 02:31 files.

## Extraction and cross-checks

- Solid names and geometry were read from the STEP using OpenCASCADE: 31 solids (Bottom Plate, Avionics Plate, 4 sleeves, 4 standoff instances, 21 insert bodies + 1 separate nut product).
- The Python CadQuery model was checked against the original BREP volumes:
  - Bottom Plate: 541,330.29 mm³ (original) vs 541,330.37 mm³ (Python model), relative difference < 2e-7.
  - Avionics Plate: 64,086.68 mm³ (original) vs 64,086.61 mm³ (Python model).
  - Sleeve: 602.60 mm³ each.
- Hole centres, radii, depths, cut-out dimensions and z-levels were read from the B-rep faces (cylinders, planes, ellipse wall) and are encoded in `cad/src/viterbo_payload_standard/dims.py`; `cad/tests/test_geometry.py` protects them.
- Purchased parts appearing in the export were confirmed against McMaster-Carr listings: **93090A646** (Press-Fit Threaded Standoffs, M3 × 0.5, 5.4 mm OD, 14 mm, open end, 18-8 stainless) and **95117A499** (Press-Fit Nut for Soft Metal and Plastic, M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head, 1.5 mm height).
- Avionics Plate feature extraction: 31 faces (10 planes, 20 cylinders, 1 BSpline surface forming the ellipse wall). Outline planar edges at 45° tangent to R5 arcs centred at (±100, 0), (0, ±100), bbox ±105. Cut-outs: ellipse bbox x −17.5..17.5, y 72.5..87.5 (35 × 15 centred (0,80)); rounded slot planes x ±25, y −65/−45 with r=5 cylinders at (±20,−60),(±20,−50) (50 × 20 R5 centred (0,−55)). Holes: r=1.5 at (±100,0),(0,±100); r=3.0 at (±12.2,±15.7); r=1.0 at (±21.5,−26) and (±21.5,+32).

## Design intent clarification

On 2026-12-25 the creator (Jon Fortney) also supplied the design reasoning and clarified which parts of the reference assembly are normative requirements and which are reference implementation (see `standard.md` §1–2 and `docs/status.md`): the core requirement is M3 holes on an X-pattern 10 mm grid (14.142 mm diagonal pitch) with as many holes as fit; hole positions/spacing and the 11 mm vertical spacing are locked requirements (three drones were built to them); the standard is flight-controller agnostic; the Bottom Plate is the airframe bottom plate (380 × 480 × 3 mm is the carbon-sheet reference size/default); the 4 × Ø6 holes serve both access and pass-through for moving the 6X between carriers; 4 × Ø2 holes are a Holybro baseboard convenience; the two wire cut-outs, M3 inserts, diamond Avionics Plate, and reference hardware have the roles recorded in `standard.md`. A separate top plate reference (same outline, ~3 mm plexi, 100 × 70 mm oval above the FC, 30 mm above the bottom plate) was described but has not been supplied to the repository yet.

## Notes

- The exported CAD does not specify material, finish, tolerances, or manufacturing process — these remain open items (see `standard.md` §8/§10 and `docs/status.md`).
- Physical hardware has not been measured against the CAD model.

## Repository history

This repository is `payload-standard`, matching the name of the standard and the Fusion assembly. During setup on 2026-12-25 the Avionics Plate material briefly lived in a separate `avionics-plate-standard` repo and the combined repo was briefly named `avionics-standards`; both were brought back under the Payload Standard name the same day, with the Avionics Plate as Part B. The former `avionics-plate-standard` repo is archived with a redirect note. Requirement IDs (`PAY-*` and `AVP-*`) were kept unchanged.
