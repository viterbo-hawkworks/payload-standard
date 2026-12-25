# HawkWorks Payload Standard

- **Document status:** Published — derived from the designer's original Fusion 360 files, with design intent and normative/reference classification clarified by the creator (Jon Fortney) on 2026-12-25.
- **Version:** `v1.2` (2026-12-25)
- **Source of truth for dimensions:** [`source/fusion-export-2026-12-25/Viterbo Payload Standard.step`](source/fusion-export-2026-12-25/Viterbo%20Payload%20Standard.step) (corrected export, 2026-12-25 02:31); originals `.step` / `.f3z` / `.zip` are in the same folder.
- **Executable model:** [`cad/`](cad/) (CadQuery package `viterbo_payload_standard`)
- **Introduced by:** third-year HW-6XX project (HW-610 / HW-620 / HW-630)

## 1. Purpose and design intent

In the first year of HawkWorks drones, two drone teams built **HW-600** and **HW-800**, each to its own requirements and budget. The payload team ("Team Guppy") wanted to support both, but had to build to two completely different hardware setups. Removing that friction became a hard requirement when the third-year systems-engineering drone section (run as a student instructor by Jon Fortney) set out to build the HW-6XX aircraft.

The goal of the standard is that a student can:

1. build a payload;
2. build a dedicated **Avionics Plate** to go with that payload if needed;
3. test the pair on the bench; and
4. walk into the lab and mount both on any HawkWorks drone in a few minutes.

The standard is **flight-controller agnostic**. It does not require a Pixhawk 6X. However, much of the reference design is built around the **[Holybro Pixhawk 6X](https://holybro.com/products/pixhawk-6x)**: four Pixhawk 6X units with standard carriers were bought for the third-year project because they are very well documented and their standards are open source. The exact carrier variant does not matter for the standard.

**The Bottom Plate is the airframe's bottom plate** — typically a carbon-fibre sheet. Payloads mount directly into its M3 grid; there is no separate airframe interface and no standoffs are specified for those M3 payload holes. Fastener length is determined by the payload.

## 2. What is actually required (normative) vs reference

The Fusion 360 assembly named *"Viterbo Payload Standard"* is the **reference design**. Several of its dimensions are reference choices, not hard requirements. Per the creator:

| Topic | Status | What the standard actually says |
|---|---|---|
| Payload mounting holes | **Standard (locked)** | **M3 holes in an X pattern on a 10 mm grid**. Grid points are all (±10k, ±10k) mm; neighbouring holes along a diagonal are 10√2 ≈ **14.142 mm** apart. The value was chosen arbitrarily, only to be *a* standard. |
| Hole positions | **Required (locked)** | Hole positions and spacing are required. The standard has been used to build three drones; changing the pattern now is a breaking revision. |
| Number / extent of grid holes | **Flexible** | "As many holes as you can fit in your frame." There is no hard minimum or maximum. The reference stops at a 200 × 200 mm pattern (k = −10..10, 41 points). M3 is suitable throughout. |
| Bottom plate thickness | **Reference / default** | Plate thickness is **not** part of the standard; **3 mm is the default** because the drones use carbon-fibre sheet plates. |
| Reference Bottom Plate size | **Reference only** | 380 × 480 mm is simply the size of the carbon-fibre sheet bought to make plates. Do not treat it as a fixed standard size. |
| 4 × Ø6 mm holes near the centre | **Conditional requirement / recommendation** | Pattern (±12.2, ±15.7) mm, Ø6.0 mm through. For attaching/removing the Pixhawk 6X to/from its carrier — used **both** for tool/fastener access and pass-through. Carriers are cheap and can be built in quantity; the 6X is expensive and should move easily. **Required for any Bottom Plate that may see a 6X above it.** **Recommended for any Avionics Plate that may see a 6X on a baseboard above the Avionics Plate** (not applicable if the Avionics Plate is itself the baseboard). |
| 4 × Ø2 mm holes on Avionics Plate | **Reference convenience** | Provided for holding the standard Holybro baseboard/carrier on the Avionics Plate. Use whatever is appropriate for your flight controller or hardware; included because the program had only standard Holybro baseboards at the time. |
| Wire pass-through cut-outs (front & rear, both plates) | **Standard concept; reference shapes** | To pass wires from the Avionics Plate to the payload and make standard-length cables possible on any frame. Reference shapes/positions: **oval/ellipse 35 × 15 mm at (0, +80)** for general wiring/connectors; **rounded rectangle 50 × 20 mm, R5 at (0, −55)** for big servo connectors that plug in right above. Shapes are "somewhat arbitrary". |
| M3 press-fit inserts | **Recommended, not required** | Recommended for any payload-standard hole that will be **covered above** (so a nut does not have to be held underneath a mounted Avionics Plate). The reference puts inserts in the 21 holes covered by the Avionics Plate; open outer holes need none. |
| M3 payload fastening | **No standoffs specified** | The Bottom Plate's M3 grid holes are just holes (plain Ø3.0 or press-fit insert seats). No standoffs are specified for payload mounting; fastener length is determined by the payload requirement. |
| Avionics Plate — concept | **Standard concept** | A dedicated plate designed with a payload so the student can bench-test the pair and then mount both on any drone quickly. |
| Avionics Plate — diamond shape and size | **Hole positions required; reference outline** | Rounded 45° diamond chosen because, with the standard carrier in place, it leaves usable room left/right/top/bottom (a square does not). The 200 mm mounting-hole spacing (holes 100 mm from centre forward/left/right/back) was chosen arbitrarily — but the resulting hole positions are now **required/locked**, as three drones were built to them. |
| Vertical plate spacing | **Required spacing; reference hardware** | The Avionics Plate is held **11 mm above the Bottom Plate top face**; the spacing is required, but **how you achieve it is up to you**. The reference implementation is four press-fit threaded standoffs with bushings/sleeves at the cardinal holes. The reason 11 mm was chosen is not remembered — likely the creator picked the **14 mm** McMaster standoff part and designed around it (14 mm − 3 mm plate = 11 mm). The general intent is to raise the plate so electronics and wiring can pass underneath easily. |
| Mounting hardware (standoffs, sleeves) | **Reference design** | Press-fit threaded standoffs + bushings that stay put once pressed in. Nothing fancy; a reference implementation of the required spacing/hole positions. |
| Top plate reference | **Reference only** | A separate reference drawing (not part of the Fusion export supplied so far): same outline as the reference plate, **~3 mm plexiglass (acrylic)**, ~3 mm thick; tolerances not specified/not critical ("never heard of her"). Recommended **100 mm front-to-back × 70 mm side-to-side oval** centred above the flight controller for access and plugging/unplugging. Bigger is fine; smaller is not recommended. Reference top plate sits **30 mm above the Bottom Plate** (recommended only). See §7. |

## 3. Coordinate system and stack

- Origin at the centre of the Bottom Plate and the Avionics Plate.
- +X across the 380 mm reference width; +Y across the 480 mm reference depth; +Z upward from the Bottom Plate toward the Avionics Plate.
- Reference Bottom Plate: top surface **z = 0**, bottom surface **z = −3** (3 mm default).
- Reference Avionics Plate: bottom **z = +11**, top **z = +14** (11 mm spacing; 3 mm plate).
- Full reference stack including the hex flange under the Bottom Plate: z −3.64 .. +14.00 (17.64 mm).

![Stack-up section](docs/images/assembly_elevation.png)

## 4. Part A — Bottom Plate and payload interface

![Bottom Plate top view](docs/images/bottom_plate_top.png)

| ID | Class | Value (reference geometry unless noted) | Source / verification |
|---|---|---|---|
| **PAY-M-001** | Reference only | Bottom Plate outline **380 (X) × 480 (Y) mm** (carbon-fibre sheet size); sharp corners, no fillets/chamfers modelled | STEP solid `Bottom Plate`; bbox −190..190, −240..240; `test_bottom_plate_matches_step_export` |
| **PAY-M-002** | Reference / default | Bottom Plate thickness **3.00 mm** at z = −3.00..0.00 (thickness is not a standard; 3 mm is the default) | STEP solid `Bottom Plate`; above test |
| **PAY-M-003** | **Standard (locked)** | Diagonal X-grid: **M3 holes** at all (±10k, ±10k) mm; adjacent diagonal holes are **14.142 mm** apart. Hole positions/spacing required; number of holes = as many as the frame allows; no hard min/max. Reference grid: 41 points from centre (0,0) to k = ±10 (200 × 200 mm pattern) | STEP cylindrical hole centres; `BottomPlateSpec.grid_points()` |
| **PAY-M-004** | Recommended | Inner 21 grid points (k = 0..5, up to ±50 mm): **M3 press-fit nut seat** — **Ø4.2 mm** counterbore **1.50 mm deep** from the top, then **Ø3.0 mm** through the remaining 1.50 mm. Reference inserts: 21 × McMaster-Carr **95117A499** (M3 × 0.5, 4.2 mm drill, 5.56 mm head, 1.5 mm height). Recommended for grid holes covered above; not strictly required | STEP holes; 21 `M3 Press Fit Insert` bodies in export |
| **PAY-M-005** | **Standard (reference implementation)** | Outer 20 grid points (k = 6..10, ±60..±100 mm): plain **Ø3.0 mm through holes** for M3. Reference stops at 200 × 200 mm; a frame with room can carry more, a smaller frame fewer | STEP cylindrical hole centres |
| **PAY-M-006** | Required hole positions; reference hardware | 4 × **Ø5.4 mm through holes** at (+100, 0), (0, +100), (−100, 0), (0, −100) for the reference press-fit threaded standoffs (McMaster-Carr **93090A646**, M3 × 0.5, 5.4 mm OD, 14 mm class). Cardinal hole positions are required; the standoff/bushing hardware is reference — achieve the spacing however you like | STEP; standoff product names |
| **PAY-M-007** | **Conditional requirement** | **4 × Ø6.0 mm through holes** at (±12.2, ±15.7) mm (24.4 × 31.4 mm pattern) for attaching/removing the Pixhawk 6X to/from its carrier — both for tool/fastener access and pass-through. Required on any Bottom Plate that may see a 6X above it; recommended on any Avionics Plate that may see a 6X on a baseboard above it; not applicable if the Avionics Plate is itself the baseboard | STEP solid `Bottom Plate` and `Avionics Plate` |
| **PAY-M-008** | Standard concept (reference shape) | Wire pass-through — **oval / ellipse 35.0 (X) × 15.0 (Y) mm** centred at **(0, +80)**, through both plates, aligned in plan. For general wiring/connectors ("anything else"); shape somewhat arbitrary | Present in corrected STEP export (02:31; absent from 02:16 export); bbox x −17.5..17.5, y 72.5..87.5 |
| **PAY-M-009** | Standard concept (reference shape) | Wire pass-through — **rounded rectangle 50.0 (X) × 20.0 (Y) mm, corner radius 5.0 mm** centred at **(0, −55)** (x −25..25, y −65..−45), through both plates, aligned. For large servo connectors that plug in right above; shape somewhat arbitrary | Corrected STEP export; x ±25, y −65/−45, r=5 corners |

## 5. Part B — Avionics Plate

![Avionics Plate top view](docs/images/avionics_plate_top.png)

| ID | Class | Value (reference geometry unless noted) | Source / verification |
|---|---|---|---|
| **AVP-M-001** | **Hole positions required**; reference outline | Outline is a 45°-rotated square ("diamond") with **R5 rounded tips**, corner arc centres at **(±100, 0), (0, ±100)**, tips reaching ±105 on axes; overall bbox **210 × 210 mm**. Chosen so the standard carrier still leaves room left/right/top/bottom; the 200 mm hole spacing was picked arbitrarily but is now locked | STEP solid `Avionics Plate`; bbox ±105; `test_avionics_plate_matches_step_export` |
| **AVP-M-002** | Required spacing / reference geometry | **3.00 mm thick**, occupying z = 11.00..14.00 in the reference assembly (bottom face 11 mm above Bottom Plate top). Spacing required; method/plate details flexible | STEP; CadQuery model volume 64,086.61 mm³ vs 64,086.68 mm³ export |
| **AVP-M-003** | Reference / TBC | Material/finish not specified. Bottom plates are carbon-fibre sheet (3 mm default; reference top plate ~3 mm plexi); Avionics Plate material is not fixed by the standard | — |
| **AVP-M-004** | Standard concept (reference shape) | Wire pass-through — **ellipse 35.0 (X) × 15.0 (Y) mm** centred at **(0, +80)**, through, aligned with Bottom Plate PAY-M-008. General wiring/connectors | STEP; area 412.3 mm² |
| **AVP-M-005** | Standard concept (reference shape) | Wire pass-through — **rounded rectangle 50.0 (X) × 20.0 (Y) mm, R5**, centred at **(0, −55)**, through, aligned with Bottom Plate PAY-M-009. Large servo connectors | STEP; area 978.5 mm² |
| **AVP-M-006** | Required hole positions; reference hardware | **4 × Ø3.0 mm through holes** at **(+100, 0), (0, +100), (−100, 0), (0, −100)** for mounting the Avionics Plate on the four cardinal standoff/bushing positions. Positions required; hardware implementation flexible. Reference uses M3 screws through these into the standoffs | STEP; cylindrical faces r = 1.5 mm |
| **AVP-M-007** | **Recommended / conditional** | **4 × Ø6.0 mm through holes** at (±12.2, ±15.7) mm — same pattern as Bottom Plate PAY-M-007, both access and pass-through for attaching/removing the 6X to/from its carrier. Recommended where the Avionics Plate may see a 6X on a baseboard above it; not needed when the Avionics Plate itself is the baseboard/carrier | STEP; cylindrical faces r = 3.0 mm |
| **AVP-M-008** | Reference convenience | **4 × Ø2.0 mm through holes** at (+21.5, −26.0), (−21.5, −26.0), (+21.5, +32.0), (−21.5, +32.0) — 43 × 58 mm pattern — for holding the standard Holybro baseboard on the Avionics Plate. Use whatever is appropriate for your FC/hardware | STEP; cylindrical faces r = 1.0 mm |

## 6. Reference assembly stack and hardware

![Standard assembly — top view](docs/images/assembly_top.png)

The vertical spacing (Avionics Plate 11 mm above Bottom Plate top face) and the cardinal hole positions are the requirements; the hardware below is the **reference implementation** ("nothing fancy; how you get there is up to you"). The Bottom Plate is the airframe's bottom plate; payload M3 holes have no specified standoffs — choose fastener length for the payload.

| Layer / part | z range (mm) | Key dimensions | Reference part |
|---|---:|---|---|
| Press-fit threaded standoff (×4, below plate) | flange −3.64 .. −3.00; body to +10.55 | 5.4 mm OD body through the Ø5.4 Bottom Plate hole and sleeve bore; hex flange 6.4 mm across flats, 0.64 mm thick; M3 × 0.5 internal thread; 14 mm class length | McMaster-Carr **93090A646**, 18-8 stainless, open end |
| Bottom Plate | −3.00 .. 0.00 | 380 × 480 × 3.00 mm reference plate (airframe bottom plate; typical carbon-fibre sheet) | STEP solid `Bottom Plate` |
| Sleeve / bushing (×4) | 0.00 .. 11.00 | **OD 10.0, ID 5.5, length 11.0 mm**, at (±100, 0), (0, ±100). STEP names `Standoff`..`Standoff4` | STEP; volume 602.60 mm³ each |
| Avionics Plate | 11.00 .. 14.00 | 3.00 mm thick reference plate | STEP solid `Avionics Plate` |
| Implied M3 screws (×4, not in export) | from top face z = 14.00 into standoff | M3 through the Avionics Plate mounting holes into the 93090A646 threads; length not specified — pick to suit | Implied by geometry |
| M3 press-fit inserts (×21) | in the 21 covered inner grid seats | Reference: McMaster-Carr **95117A499** (M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head) | STEP: 21 `M3 Press Fit Insert` bodies |

| ID | Class | Value | Source / verification |
|---|---|---|---|
| **PAY-S-001** | Reference hardware | 4 sleeves at the four cardinal positions: **OD 10.0 mm, ID 5.5 mm, length 11.0 mm**, occupying z = 0..11 | STEP; volume 602.60 mm³ each; `spacer_sleeve()` |
| **PAY-S-002** | Reference hardware | 4 × **McMaster-Carr 93090A646** press-fit threaded standoffs: M3 × 0.5, 5.4 mm OD, 14 mm class, open end; hex flange under Bottom Plate; body top z = 10.55 | STEP product; McMaster listing; `standoff_simplified()` |
| **PAY-S-003** | **Required spacing** (reference hardware) | Avionics Plate bottom face at **z = 11.00**, 11 mm above Bottom Plate top face, mounted at the four cardinal positions. Spacing required; hardware is up to the implementer. M3 screws through Avionics Plate into standoffs are implied but not modelled | STEP; AVP-M-006; `standoff_simplified()` / `spacer_sleeve()` |
| **PAY-S-004** | Recommended | 21 × M3 press-fit nuts in the inner grid seats (PAY-M-004). Recommended for any grid hole covered above; not required | STEP: 21 `M3 Press Fit Insert` bodies |

### Why 11 mm?

The creator does not remember deliberately choosing 11 mm — **most of the numbers were picked pragmatically**. The likely origin is the **14 mm** McMaster 93090A646 standoff that was selected: with a 3 mm plate, 14 mm − 3 mm = **11 mm** gap, matching the rest of the reference stack. The general intent is simply to hold the Avionics Plate above the Bottom Plate so electronics and wiring can pass underneath easily. The 11 mm spacing is still the required reference spacing; if a future revision changes it, treat that as a breaking change.

## 7. Top plate reference (drawing not yet supplied)

The creator describes a separate **top plate reference drawing** that is not part of the Fusion 360 assembly supplied so far:

- Same outline as the reference plate (TBC whether that means the rounded diamond; confirm from the drawing).
- **~3 mm plexiglass (acrylic)**, tolerances not specified / not critical.
- Recommended **100 mm front-to-back × 70 mm side-to-side oval**, centred above the flight controller, for reaching the FC and plugging/unplugging connectors. Bigger is fine; smaller is not recommended.
- Reference top plate sits **30 mm above the Bottom Plate** — recommended only.
- Status: **reference only**; not a requirement. Drawing/export still to be added to this repository.

## 8. Material, finish, tolerances

- Bottom plates are **carbon-fibre sheet**; **3 mm** is the default thickness, but plate thickness is not part of the standard. The Bottom Plate is the airframe bottom plate itself.
- Reference top plate is **~3 mm plexiglass (acrylic)**; tolerances not specified / not critical.
- Avionics Plate material/finish and all other tolerances and manufacturing details are **[TBC]** — not specified in the CAD files or creator's notes so far. Record choices for current builds as an ADR.

## 9. Versioning and change control

- `v1.2` (2026-12-25): clarified from creator: hole positions locked/required (used on three built drones); 4 × Ø6 holes serve both access and pass-through; 11 mm likely tied to the 14 mm standoff; top plate ~3 mm plexi, tolerances not specified; Bottom Plate is the airframe bottom plate and payload M3 holes have no standoffs (length set by payload). No geometry changes.
- `v1.1` (2026-12-25): added design intent; classified items as Standard / Conditional / Recommended / Reference; added top plate reference description; documented 11 mm spacing intent. No geometry changes.
- `v1.0` (2026-12-25): first published version, derived from the designer's corrected Fusion 360 export (02:31); Bottom Plate side and Avionics Plate side in one document.
- The source of truth for reference geometry is the STEP file in `source/`; update `standard.md`, `cad/src/viterbo_payload_standard/dims.py`, and tests together if a verified correction arises, bump the version, and record what changed and why.

## 10. Open items

1. **Top plate reference drawing** — not yet supplied; add it and record its exact outline, oval size, thickness, and mounting method. Confirm whether it is purely a reference drawing or part of the standard, and what "same outline" means.
2. **Avionics Plate material/finish** — bottom plate carbon-fibre and reference top plate ~3 mm plexi are recorded; Avionics Plate material is not explicitly fixed.
3. **M3 screw lengths** — payload fastener length is set by the payload requirement; nothing is prescribed for the Avionics Plate-to-standoff screws either — choose to suit.
4. **Electrical/functional requirements** on the plates (grounding/copper/shielding) — not specified.
5. **Physical check** — compare reference geometry against real plates/hardware when available.
