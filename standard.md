# HawkWorks Payload Standard

- **Document status:** Published — derived directly from the designer's original Fusion 360 files. Geometry is measured from the STEP export; items not present in the CAD are listed as open items.
- **Version:** `v1.0` (2026-12-25)
- **Source of truth:** [`source/fusion-export-2026-12-25/Viterbo Payload Standard.step`](source/fusion-export-2026-12-25/Viterbo%20Payload%20Standard.step) (corrected export, 2026-12-25 02:31); originals `.step` / `.f3z` / `.zip` archived in the same folder
- **Executable model:** [`cad/`](cad/) (CadQuery package `viterbo_payload_standard`)
- **Introduced by:** third-year HW-6XX project (HW-610 / HW-620 / HW-630)

## 1. Scope — the payload standard includes the Avionics Plate

The third-year HW-6XX project introduced a new **payload standard**. It covers the payload interface — the **Bottom Plate** and its diagonal mounting grid — together with the **Avionics Plate** that mounts above it as part of the same assembly. The Fusion 360 model is named *"Viterbo Payload Standard"* and contains both plates and their shared hardware. The Avionics Plate is an integral part of this standard, not a separate one:

- **Part A — Bottom Plate and payload interface** (`PAY-M-*`): the large plate and its diagonal mounting grid where payloads mount.
- **Part B — Avionics Plate** (`AVP-M-*`): the smaller rounded-diamond plate that mounts above the Bottom Plate and carries the avionics-side cut-outs and hole patterns.
- **Shared assembly stack and hardware** (`PAY-S-*`): the four cardinal standoff positions, sleeves, press-fit threaded standoffs, and M3 press-fit inserts that hold the two plates together.

All dimensions are in millimetres and are measured directly from the original Fusion 360 STEP export. Unless marked **[TBC]**, values are direct measurements of the exported geometry. Requirement IDs keep their prefixes (`PAY-` for Parts A and the shared stack, `AVP-` for the Avionics Plate).

![Standard assembly — top view](docs/images/assembly_top.png)

## 2. Coordinate system and stack

- Origin at the centre of the Bottom Plate and the Avionics Plate.
- +X across the 380 mm width; +Y across the 480 mm depth; +Z upward from the Bottom Plate toward the Avionics Plate.
- **Bottom Plate top surface = z 0**, bottom surface = z −3 (thickness 3).
- **Avionics Plate** bottom = z +11, top = z +14 (thickness 3).
- Full stack including the hex flange under the Bottom Plate: z −3.64 .. +14.00 (17.64 mm).

![Stack-up section](docs/images/assembly_elevation.png)

## 3. Part A: Bottom Plate and payload interface

![Bottom Plate top view](docs/images/bottom_plate_top.png)

| ID | Requirement | Value | Source / verification |
|---|---|---|---|
| **PAY-M-001** | Bottom Plate outline | Rectangle **380 (X) × 480 (Y) mm**; sharp corners, no fillets or chamfers modelled | STEP solid `Bottom Plate`; bbox −190..190, −240..240; `test_bottom_plate_matches_step_export` |
| **PAY-M-002** | Bottom Plate thickness | **3.00 mm**, occupying z = −3.00 .. 0.00 (top face at z = 0) | STEP solid `Bottom Plate`; above test |
| **PAY-M-003** | Diagonal mounting grid | **41 points**: centre (0,0) plus all (±10k, ±10k) for k = 1..10 (10 mm pitch along both X and Y; 4 points per k step) | STEP cylindrical hole centres; `BottomPlateSpec.grid_points()` |
| **PAY-M-004** | Inner 21 grid points (k = 0..5, max(\|x\|,\|y\|) ≤ 50) | Each is an **M3 press-fit nut seat**: **Ø4.2 mm** counterbore from the top face, **1.50 mm deep**, then **Ø3.0 mm** through the remaining 1.50 mm. Fitted with 21 × M3 press-fit nuts (STEP bodies named `M3 Press Fit Insert`; modeled with McMaster-Carr **95117A499**, M3 × 0.5, KF2-M3-ET style, 4.2 mm drill, 5.56 mm head, 1.5 mm height) | STEP holes; purchased part geometry from McMaster; insert solids in export |
| **PAY-M-005** | Outer 20 grid points (k = 6..10, 60 ≤ max(\|x\|,\|y\|) ≤ 100) | Plain **Ø3.0 mm through holes** (M3 clearance) | STEP cylindrical hole centres |
| **PAY-M-006** | Standoff holes | **4 × Ø5.4 mm through holes** at **(+100, 0), (0, +100), (−100, 0), (0, −100)** (on the X and Y axes, 100 mm from centre). Accept the 4 × McMaster-Carr **93090A646** press-fit threaded standoffs from below | STEP; standoff product 93090A646 (M3 × 0.5, 5.4 mm OD, 14 mm, open end) |
| **PAY-M-007** | Centre hole pattern | **4 × Ø6.0 mm through holes** at **(+12.2, +15.7), (−12.2, +15.7), (+12.2, −15.7), (−12.2, −15.7)** (rectangular pattern 24.4 × 31.4 mm) | STEP solid `Bottom Plate` |
| **PAY-M-008** | Connector cut-out — ellipse | **Ellipse 35.0 (X) × 15.0 (Y) mm**, centred at **(0, +80)**, through. Present in both Bottom Plate and Avionics Plate, aligned in plan | Present in the corrected STEP export (2026-12-25 02:31; absent from the earlier 02:16 export); bbox x −17.5..17.5, y 72.5..87.5; `test_bottom_plate_matches_step_export` |
| **PAY-M-009** | Connector cut-out — rounded slot | **50.0 (X) × 20.0 (Y) mm, corner radius 5.0 mm**, centred at **(0, −55)** (x −25..25, y −65..−45), through. Present in both plates, aligned in plan | Corrected STEP export; `test_bottom_plate_matches_step_export` |

## 4. Part B: Avionics Plate

![Avionics Plate top view](docs/images/avionics_plate_top.png)

| ID | Requirement | Value | Source / verification |
|---|---|---|---|
| **AVP-M-001** | Outline | 45°-rotated square ("diamond") with **R5 rounded tips**. Corner arc centres at **(±100, 0), (0, ±100)**; straight edges tangent at 45°; tips reach **±105 mm** on the X/Y axes. Overall bounding box **210 × 210 mm**. (Equivalent to offsetting the 100 mm-radius diamond outward by 5 mm with round joins.) | STEP solid `Avionics Plate`; bbox −105..105 in X and Y; `test_avionics_plate_matches_step_export` |
| **AVP-M-002** | Thickness and height | **3.00 mm**, occupying z = 11.00..14.00 in the assembly (bottom 11.00 mm above the Bottom Plate top face) | STEP; CadQuery model matches exported volume 64,086.68 mm³ (64,086.61 mm³ in Python model) |
| **AVP-M-003** | Material / finish | **[TBC]** — not specified in the CAD files | — |
| **AVP-M-004** | Connector cut-out — ellipse | **Ellipse 35.0 (X) × 15.0 (Y) mm**, centred at **(0, +80)**, through. Same as Bottom Plate PAY-M-008, aligned in plan | STEP; bbox x −17.5..17.5, y 72.5..87.5; area 412.3 mm² |
| **AVP-M-005** | Connector cut-out — rounded slot | **50.0 (X) × 20.0 (Y) mm, corner radius 5.0 mm**, centred at **(0, −55)** (x −25..25, y −65..−45), through. Same as Bottom Plate PAY-M-009, aligned in plan | STEP; plane/cylinder faces; area 978.5 mm² |
| **AVP-M-006** | Mounting holes | **4 × Ø3.0 mm through holes** at **(+100, 0), (0, +100), (−100, 0), (0, −100)** (at the corner arc centres). Attach with M3 screws through the sleeves into the four press-fit threaded standoffs (see PAY-S-002/003) | STEP; cylindrical faces r = 1.5 mm |
| **AVP-M-007** | Centre hole pattern A | **4 × Ø6.0 mm through holes** at **(+12.2, +15.7), (−12.2, +15.7), (+12.2, −15.7), (−12.2, −15.7)** — rectangular pattern 24.4 × 31.4 mm; same positions as the 4 × Ø6.0 holes in the Bottom Plate (PAY-M-007) | STEP; cylindrical faces r = 3.0 mm |
| **AVP-M-008** | Centre hole pattern B | **4 × Ø2.0 mm through holes** at **(+21.5, −26.0), (−21.5, −26.0), (+21.5, +32.0), (−21.5, +32.0)** — 43 mm (X) × 58 mm (Y) pattern, offset +3 mm in Y from the plate centre | STEP; cylindrical faces r = 1.0 mm |

## 5. Assembly stack and hardware

The standard assembly stacks the two plates on four sleeves at the cardinal positions:

| Layer / part | z range (mm) | Key dimensions | Part |
|---|---:|---|---|
| Press-fit threaded standoff (×4, below plate) | flange −3.64 .. −3.00; body to +10.55 | 5.4 mm OD body through the Ø5.4 Bottom Plate hole and sleeve bore; hex flange 6.4 mm across flats, 0.64 mm thick; M3 × 0.5 internal thread; 14 mm class length | McMaster-Carr **93090A646**, 18-8 stainless, open end |
| Bottom Plate | −3.00 .. 0.00 | 380 × 480 × 3.00 mm; see Part A | STEP solid `Bottom Plate` |
| Sleeve / spacer (×4) | 0.00 .. 11.00 | **OD 10.0, ID 5.5, length 11.0 mm**, at (±100, 0), (0, ±100). STEP solid names `Standoff`, `Standoff2`, `Standoff3`, `Standoff4` | STEP; volume 602.60 mm³ each; `spacer_sleeve()` |
| Avionics Plate | 11.00 .. 14.00 | 3.00 mm thick; see Part B | STEP solid `Avionics Plate` |
| Implied M3 screws (×4, not in export) | from top face z = 14.00 down into standoff | M3 through the 4 × Ø3.0 Avionics Plate mounting holes into the 93090A646 threads; **length/washers [TBC]** | Geometry implies them; not modelled in the export |
| M3 press-fit inserts (×21) | in the 21 inner grid seats | McMaster-Carr **95117A499** or equivalent: M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head; 20 bodies inside Part6 + 1 placed as product 95117A499 | STEP: 21 `M3 Press Fit Insert` bodies |

| ID | Requirement | Value | Source / verification |
|---|---|---|---|
| **PAY-S-001** | Sleeve / spacer | **4 ×** sleeve at the four cardinal positions (±100, 0), (0, ±100): **OD 10.0 mm, ID 5.5 mm, length 11.0 mm**, occupying z = 0..11 between the plates. STEP solid names `Standoff` / `Standoff2` / `Standoff3` / `Standoff4` | STEP; volume 602.60 mm³ each; `spacer_sleeve()` |
| **PAY-S-002** | Press-fit threaded standoff | 4 × **McMaster-Carr 93090A646** press-fit threaded standoff, M3 × 0.5, 18-8 stainless, 5.4 mm OD, 14 mm long, open end. In the export: 5.4 mm body passes through the Ø5.4 Bottom Plate hole and the sleeve bore; hex flange (6.4 mm across flats, 0.64 mm thick) sits under the Bottom Plate at z −3.64..−3.00; body top at z = 10.55 | STEP product `93090A646_Press-Fit Threaded Standoffs`; McMaster listing; `standoff_simplified()` |
| **PAY-S-003** | Plate spacing / Avionics Plate mounting | Avionics Plate bottom face at **z = 11.00** (11 mm above Bottom Plate top face); mounted at the four cardinal positions, **Ø3.0 mounting holes** in the Avionics Plate aligned with the standoff axes. M3 screws down through the Avionics Plate into the standoffs are **implied** by the geometry but **not modelled** in the export | STEP; AVP-M-006; `standoff_simplified()` / `spacer_sleeve()` |
| **PAY-S-004** | M3 press-fit nuts | 21 × M3 press-fit nut (McMaster-Carr **95117A499** or equivalent: M3 × 0.5, 4.2 mm drill, 1.5 mm minimum panel, 5.56 mm head) in the 21 inner grid seats (PAY-M-004); visible only when the Avionics Plate is removed | STEP: 21 `M3 Press Fit Insert` bodies (20 inside Part6 + 1 placed as product 95117A499) |

## 6. Material, finish, tolerances

**[TBC]** — not specified in the CAD files. No material, finish, tolerance, or manufacturing process was assigned in the geometry. Any 3D-print/CNC/laser process and material choice for the Bottom Plate, Avionics Plate, or sleeves is an open decision for the current HawkWorks team, to be recorded as an ADR.

## 7. Versioning and change control

- `v1.0` (2026-12-25): first published version, derived from the designer's corrected Fusion 360 export (02:31). Combines the earlier draft-1 payload side (`PAY-*`) and avionics plate side (`AVP-*`) into one document with the shared stack.
- The source of truth is the STEP file in `source/`; if a verified correction or revision is needed, update `standard.md`, `cad/src/viterbo_payload_standard/dims.py`, and the tests together, bump the version, and record what changed and why.
- `draft-0` / `draft-1`: short-lived setup drafts from earlier the same day (placeholder skeletons and separately split payload/avionics plate specs).

## 8. Open items

1. What material/process were the Bottom Plate, Avionics Plate, and sleeves intended to be made from? (3 mm plates with 380 × 480 footprint suggest printed, laser-cut, or machined — not recorded.)
2. What connectors pass through the **ellipse at (0, +80)** and the **rounded slot at (0, −55)**? Which face of each plate do they exit, and are both cut-outs meant for the same connectors?
3. What do the 4 × Ø6.0 mm holes at (±12.2, ±15.7) mount (present in both plates), and what do the Avionics Plate 4 × Ø2.0 holes at (±21.5, −26) / (±21.5, +32) mount?
4. Are the 21 M3 insert points intended for payload mounting with the Avionics Plate removed, or for another purpose?
5. Why is the Avionics Plate a 45° diamond of this exact size (210 mm tip-to-tip, arc centres at 100 mm)?
6. What screw lengths (and washers?) are required for the implied M3 screws through the Avionics Plate into the 93090A646 standoffs?
7. How does the Bottom Plate attach to the HW-610 / HW-620 / HW-630 airframe? No airframe mounting points other than the grid/standoff/centre patterns are present in the exported assembly.
8. Were the sleeve/spacer bodies (`Standoff`..`Standoff4`, OD 10 × ID 5.5 × 11) printed, purchased, or modelling aids?
9. Is there any electrical function on the Avionics Plate (grounding, copper, shielding), or is it purely mechanical? The STEP export contains no material/electrical properties.
10. Does the Avionics Plate carry the Pixhawk 6X directly, or via the unfinished KiCad carrier PCB described in the `avionics-plate` repo? The exported plate shows no carrier-specific footprint beyond the hole patterns above — confirm what those mount.
11. Physical hardware checks: confirm plate thickness, hole positions, cut-outs, and both connector cut-outs against real parts.
