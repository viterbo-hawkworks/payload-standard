# HawkWorks Payload Standard — recovered specification

- **Document status:** DRAFT for review — recovered from the Fusion 360 export, not yet verified against hardware or reviewed by the original team
- **Version:** `draft-1` (2026-12-25; supersedes `draft-0` placeholder)
- **Source of truth:** [`source/fusion-export-2026-12-25/Viterbo Payload Standard.step`](source/fusion-export-2026-12-25/Viterbo Payload Standard.step) (corrected export, 2026-12-25 02:31)
- **Executable model:** [`cad/`](cad/) (CadQuery)
- **Introduced by:** third-year HW-6XX project (HW-610 / HW-620 / HW-630)

![Bottom Plate top view](docs/images/bottom_plate_top.png)

## 1. Scope

This document records the recovered geometry of the **Viterbo Payload Standard** assembly. The assembly defines the payload mounting interface (the **Bottom Plate** and its mounting grid) and carries the **Avionics Plate** above it. The Avionics Plate's own requirements are in the companion [HawkWorks Avionics Plate Standard](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md).

All dimensions are in millimetres and were extracted from the corrected Fusion 360 STEP export. Unless marked **[TBC]**, values are direct measurements of the exported geometry.

## 2. Coordinate system and stack

- Origin at the centre of the Bottom Plate and the Avionics Plate.
- +X across the 380 mm width; +Y across the 480 mm depth; +Z upward from the Bottom Plate toward the Avionics Plate.
- **Bottom Plate top surface = z 0**, bottom surface = z −3 (thickness 3).
- **Avionics Plate** bottom = z +11, top = z +14 (thickness 3), per the corrected export.
- Full stack including the hex flange under the Bottom Plate: z −3.64 .. +14.00 (17.64 mm).

![Stack-up section](docs/images/assembly_elevation.png)

## 3. Requirements

### 3.1 Bottom Plate

| ID | Requirement | Value | Source / verification |
|---|---|---|---|
| **PAY-M-001** | Bottom Plate outline | Rectangle **380 (X) × 480 (Y) mm**; sharp corners, no fillets or chamfers modelled | STEP solid `Bottom Plate`; bbox −190..190, −240..240; `test_bottom_plate_matches_recovered_export` |
| **PAY-M-002** | Bottom Plate thickness | **3.00 mm**, occupying z = −3.00 .. 0.00 (top face at z = 0) | STEP solid `Bottom Plate`; above test |
| **PAY-M-003** | Diagonal mounting grid | **41 points**: centre (0,0) plus all (±10k, ±10k) for k = 1..10 (10 mm pitch along both X and Y; 4 points per k step) | STEP cylindrical hole centres; `BottomPlateSpec.grid_points()` |
| **PAY-M-004** | Inner 21 grid points (k = 0..5, max(\|x\|,\|y\|) ≤ 50) | Each is an **M3 press-fit nut seat**: **Ø4.2 mm** counterbore from the top face, **1.50 mm deep**, then **Ø3.0 mm** through the remaining 1.50 mm. Fitted with 21 × M3 press-fit nuts (STEP bodies named `M3 Press Fit Insert`; modelled with McMaster-Carr **95117A499**, M3 × 0.5, KF2-M3-ET style, 4.2 mm drill, 5.56 mm head, 1.5 mm height) | STEP holes; purchased part geometry from McMaster; insert solids in export |
| **PAY-M-005** | Outer 20 grid points (k = 6..10, 60 ≤ max(\|x\|,\|y\|) ≤ 100) | Plain **Ø3.0 mm through holes** (M3 clearance) | STEP cylindrical hole centres |
| **PAY-M-006** | Standoff holes | **4 × Ø5.4 mm through holes** at **(+100, 0), (0, +100), (−100, 0), (0, −100)** (on the X and Y axes, 100 mm from centre). Accept the 4 × McMaster-Carr **93090A646** press-fit threaded standoffs from below | STEP; standoff product 93090A646 (M3 × 0.5, 5.4 mm OD, 14 mm, open end) |
| **PAY-M-007** | Centre hole pattern | **4 × Ø6.0 mm through holes** at **(+12.2, +15.7), (−12.2, +15.7), (+12.2, −15.7), (−12.2, −15.7)** (rectangular pattern 24.4 × 31.4 mm) | STEP solid `Bottom Plate` |
| **PAY-M-008** | Connector cut-out — ellipse | **Ellipse 35.0 (X) × 15.0 (Y) mm**, centred at **(0, +80)**, through. Present in both Bottom Plate and Avionics Plate, aligned in plan | Corrected STEP export only (added 2026-12-25 02:31); bbox x −17.5..17.5, y 72.5..87.5; `test_bottom_plate_matches_recovered_export` |
| **PAY-M-009** | Connector cut-out — rounded slot | **50.0 (X) × 20.0 (Y) mm, corner radius 5.0 mm**, centred at **(0, −55)** (x −25..25, y −65..−45), through. Present in both plates, aligned in plan | Corrected STEP export; `test_bottom_plate_matches_recovered_export` |

### 3.2 Plate stack and hardware

| ID | Requirement | Value | Source / verification |
|---|---|---|---|
| **PAY-S-001** | Sleeve / spacer | **4 ×** sleeve at the four cardinal positions (±100, 0), (0, ±100): **OD 10.0 mm, ID 5.5 mm, length 11.0 mm**, occupying z = 0..11 between the plates. STEP solid names `Standoff` / `Standoff2` / `Standoff3` / `Standoff4` | STEP; volume 602.60 mm³ each; `spacer_sleeve()` |
| **PAY-S-002** | Press-fit threaded standoff | 4 × **McMaster-Carr 93090A646** press-fit threaded standoff, M3 × 0.5, 18-8 stainless, 5.4 mm OD, 14 mm long, open end. In the export: 5.4 mm body passes through the Ø5.4 Bottom Plate hole and the sleeve bore; hex flange (6.4 mm across flats, 0.64 mm thick) sits under the Bottom Plate at z −3.64..−3.00; body top at z = 10.55 | STEP product `93090A646_Press-Fit Threaded Standoffs`; McMaster listing; `standoff_simplified()` |
| **PAY-S-003** | Plate spacing / Avionics Plate mounting | Avionics Plate bottom face at **z = 11.00** (11 mm above Bottom Plate top face); mounted at the four cardinal positions, **Ø3.0 mounting holes** in the Avionics Plate aligned with the standoff axes. M3 screws down through the Avionics Plate into the standoffs are **implied** by the geometry but **not modelled** in the export | STEP; see [Avionics Plate Standard](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md) |
| **PAY-S-004** | M3 press-fit nuts | 21 × M3 press-fit nut (McMaster-Carr **95117A499** or equivalent: M3 × 0.5, 4.2 mm drill, 1.5 mm minimum panel, 5.56 mm head) in the 21 inner seats (PAY-M-004); visible only when the Avionics Plate is removed | STEP: 21 `M3 Press Fit Insert` bodies (20 inside Part6 + 1 placed as product 95117A499) |

### 3.3 Material, finish, tolerances

**[TBC]** — not recorded in the export or accompanying files. No material, finish, tolerance, or manufacturing process was assigned in the geometry. Any 3D-print/CNC/laser process and material choice for the Bottom Plate, Avionics Plate, or sleeves is an open decision for the current HawkWorks team, to be recorded as an ADR.

## 4. Versioning and change control

- `draft-0` (2026-12-25): placeholder skeleton, no content.
- `draft-1` (2026-12-25): recovered from corrected Fusion 360 export (02:31), adding the two Bottom Plate connector cut-outs.
- Proposed: once reviewed against physical hardware/team feedback, tag the first ratified `v1.0`; record subsequent dimension changes with a new version and compatibility notes.

## 5. Open questions

1. What material/process were the Bottom Plate, Avionics Plate, and sleeves intended to be made from? (3 mm plates with 380 × 480 footprint suggest printed, laser-cut, or machined — not recorded.)
2. What do the 4 × Ø6.0 mm holes at (±12.2, ±15.7) mount, and what do the Avionics Plate 4 × Ø6 / 4 × Ø2 patterns mount?
3. Why are the 21 M3 insert points placed under the Avionics Plate? Are they intended for payload mounting with the Avionics Plate removed, or for another purpose?
4. Which connectors pass through the two cut-outs (ellipse at (0, +80) and rounded slot at (0, −55))?
5. What screw lengths are required for the implied M3 screws through the Avionics Plate into the 93090A646 standoffs?
6. How does the Bottom Plate attach to the HW-610 / HW-620 / HW-630 airframe? No airframe mounting points other than the grid/standoff/centre patterns are present in the exported assembly.
7. Were the sleeve/spacer bodies (`Standoff`..`Standoff4`, OD 10 × ID 5.5 × 11) printed, purchased, or modelling aids?
8. Physical hardware checks: confirm plate thickness, hole positions and the corrected connector cut-outs against real parts.
