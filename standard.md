# HAWK WORKS Payload Standard

Version 1.3 · 2026-12-25

- Reference CAD: [`source/fusion-export-2026-12-25/Viterbo Payload Standard.step`](source/fusion-export-2026-12-25/Viterbo%20Payload%20Standard.step) (corrected export, 02:31)
- Original files: `.step`, `.f3z`, `.zip` in the same folder
- Parametric model: [`cad/`](cad/)

## 1. Background

The first year of HAWK WORKS drones had two drone teams building HW-600 and HW-800 to different requirements and budgets. The payload team ("Team Guppy") had to build to two totally different hardware setups. When the third-year systems-engineering drone section (Jon Fortney as student instructor) set out to build the HW-6XX drones, a common payload standard was a hard requirement so that a payload could move between aircraft.

The intended workflow: build a payload, build an Avionics Plate for it if needed, test both on the bench, then bolt them onto any HAWK WORKS drone and fly.

The standard is flight-controller agnostic. The reference build uses the Holybro Pixhawk 6X because it is well documented and open source; nothing requires a 6X.

The Bottom Plate **is** the airframe's bottom plate — normally a carbon-fibre sheet. Payloads bolt directly into its M3 grid. There is no separate airframe interface and no standoffs on the payload holes; fastener length is whatever the payload needs.

## 2. What is required, and what is reference design

| Item | Status | What the standard says |
|---|---|---|
| M3 holes in an X pattern on a 10 mm grid | **Required** | Grid points at all (±10k, ±10k) mm. Neighbouring holes are 14.142 mm apart along the diagonal. Hole positions and spacing are locked — three drones were built to them. |
| Number of grid holes | Flexible | As many as fit your frame; no hard minimum or maximum. The reference has 41 holes from the centre out to ±100 mm (a 200 × 200 mm pattern). M3 throughout. |
| Bottom Plate size and thickness | Reference | 380 × 480 mm is the carbon-fibre sheet size used for the reference plate. 3 mm is the default stock thickness. Neither is fixed by the standard. |
| Bottom Plate material | Reference | Carbon-fibre sheet on the reference aircraft. |
| 4 × Ø6 mm holes at (±12.2, ±15.7) mm | **Conditional** | For attaching/removing the Pixhawk 6X to its carrier — both tool access and pass-through. Required on any bottom plate that might have a 6X above it. Recommended on an Avionics Plate that might have a 6X on a baseboard above it (not needed if the Avionics Plate is the baseboard). |
| 4 × Ø2 mm holes on the Avionics Plate | Reference / convenience | For holding the standard Holybro baseboard. Use whatever suits your flight controller or hardware. |
| Wire cut-outs front and rear, both plates | Required pass-throughs; reference shapes | Wire pass-through from the Avionics Plate to the payload so cables can be a standard length. Reference: oval 35 × 15 mm at (0, +80) for general wiring; rounded rectangle 50 × 20 mm, R5, at (0, −55) for big servo plugs that sit right above. Shapes are somewhat arbitrary. |
| M3 press-fit inserts | Recommended | Recommended for any grid hole that will be covered above, so you do not have to hold a nut under a mounted plate. The reference puts inserts in the 21 covered holes. Not required. |
| Avionics Plate concept | **Required part of the standard** | A plate designed with a payload so both can be bench-tested and then mounted on any aircraft. |
| Avionics Plate shape and material | Reference | Rounded 45° diamond: with the standard carrier fitted, it still leaves room left/right/top/bottom (a square does not). Reference hole radius 100 mm from centre. Material is whatever you want to make it from. |
| Plate spacing | **Required** | Avionics Plate sits 11 mm above the Bottom Plate top face. How you achieve the spacing is up to you. |
| Standoffs, sleeves, screws | Reference | Four sleeves (OD 10 / ID 5.5 × 11 mm) with press-fit threaded standoffs and M3 screws. Reference hardware only. |
| Top plate reference | Reference only | ~3 mm acrylic/plexiglass, same outline, 100 mm front-to-back × 70 mm side-to-side oval above the FC, about 30 mm above the Bottom Plate. Bigger oval is fine; smaller is not recommended. Drawing not supplied yet. |

## 3. Coordinate system and reference stack

- Origin at the centre of both plates. +X across the 380 mm reference width, +Y across the 480 mm reference depth, +Z up toward the Avionics Plate.
- Bottom Plate top face: z = 0; bottom face: z = −3 (3 mm reference thickness).
- Avionics Plate: z = 11..14 (11 mm spacing, 3 mm reference thickness).
- Full reference stack including the standoff hex flange: z = −3.64..+14.00 (17.64 mm).

![Reference stack-up section](docs/images/assembly_elevation.png)

## 4. Bottom Plate — reference geometry

![Bottom Plate top view](docs/images/bottom_plate_top.png)

| ID | Status | Value | Notes |
|---|---|---|---|
| **PAY-M-001** | Reference | 380 (X) × 480 (Y) mm rectangle, sharp corners | Carbon-sheet stock size; not a fixed standard size |
| **PAY-M-002** | Reference | 3.00 mm thick, z = −3.00..0.00 | Default stock thickness, not part of the standard |
| **PAY-M-003** | **Required** | 41-point diagonal X grid: centre (0,0) plus (±10k, ±10k) for k = 1..10; 10 mm grid, 14.142 mm diagonal spacing | Fit as many holes as your frame allows; reference extent 200 × 200 mm |
| **PAY-M-004** | Recommended | Inner 21 points (k = 0..5): Ø4.2 mm counterbore 1.50 mm deep from top, Ø3.0 mm through the rest. Reference inserts: McMaster-Carr 95117A499 M3 press-fit nuts (M3 × 0.5, 4.2 mm drill, 5.56 mm head, 1.5 mm high) | For holes covered by the Avionics Plate |
| **PAY-M-005** | Reference | Outer 20 points (k = 6..10): plain Ø3.0 mm through holes | Continue the grid as far as the frame allows |
| **PAY-M-006** | Required hole positions; reference hardware | 4 × Ø5.4 mm through holes at (+100, 0), (0, +100), (−100, 0), (0, −100). Reference standoffs: McMaster-Carr 93090A646 (M3 × 0.5, 5.4 mm OD, 14 mm class) | Cardinal hole positions are fixed; standoffs/sleeves are reference |
| **PAY-M-007** | Conditional | 4 × Ø6.0 mm through holes at (±12.2, ±15.7) mm — 24.4 × 31.4 mm pattern | For moving a Pixhawk 6X between carriers; access and pass-through |
| **PAY-M-008** | Reference shape | Oval/ellipse 35.0 (X) × 15.0 (Y) mm at (0, +80), through | General wiring/connectors; added to Bottom Plate in the corrected 02:31 export |
| **PAY-M-009** | Reference shape | Rounded rectangle 50.0 (X) × 20.0 (Y) mm, R5, at (0, −55); x −25..25, y −65..−45, through | Big servo connectors |

## 5. Avionics Plate — reference geometry

![Avionics Plate top view](docs/images/avionics_plate_top.png)

| ID | Status | Value | Notes |
|---|---|---|---|
| **AVP-M-001** | Required hole positions; reference outline | 45° diamond, R5 tips, bbox 210 × 210 mm. Corner arc centres at (±100, 0), (0, ±100); tips reach ±105 on the axes | 200 mm hole spacing was chosen arbitrarily but is locked |
| **AVP-M-002** | Required spacing; reference plate | 3.00 mm thick at z = 11.00..14.00 | Bottom face 11 mm above Bottom Plate top |
| **AVP-M-003** | Reference | Material is not specified — use whatever you want to make it from | Bottom plates are typically carbon-fibre sheet; reference top plate is ~3 mm plexi |
| **AVP-M-004** | Reference shape | Ellipse 35.0 (X) × 15.0 (Y) mm at (0, +80), through; aligned with PAY-M-008 | General wiring/connectors |
| **AVP-M-005** | Reference shape | Rounded rectangle 50.0 (X) × 20.0 (Y) mm, R5, at (0, −55), through; aligned with PAY-M-009 | Big servo connectors |
| **AVP-M-006** | Required hole positions; reference hardware | 4 × Ø3.0 mm through holes at (+100, 0), (0, +100), (−100, 0), (0, −100) | M3 screws through these into the four standoffs |
| **AVP-M-007** | Recommended / conditional | 4 × Ø6.0 mm through holes at (±12.2, ±15.7) mm | Same pattern as PAY-M-007; only needed if a 6X sits on a baseboard above this plate |
| **AVP-M-008** | Reference / convenience | 4 × Ø2.0 mm through holes at (+21.5, −26.0), (−21.5, −26.0), (+21.5, +32.0), (−21.5, +32.0) — 43 × 58 mm pattern | For holding the standard Holybro baseboard; not required for other hardware |

## 6. Reference assembly and hardware

The 11 mm spacing and cardinal hole positions are required; the parts below are just how the reference does it.

| Part | z range (mm) | Dimensions | Reference part |
|---|---:|---|---|
| Press-fit threaded standoff (×4, below plate) | flange −3.64..−3.00, body to +10.55 | 5.4 mm OD body through the Ø5.4 bottom-plate hole and sleeve bore; hex flange 6.4 mm across flats, 0.64 mm thick; M3 × 0.5 thread; 14 mm class length | McMaster-Carr 93090A646, 18-8 stainless, open end |
| Bottom Plate | −3.00..0.00 | 380 × 480 × 3 mm reference plate | STEP `Bottom Plate` |
| Sleeve / bushing (×4) | 0.00..11.00 | OD 10.0, ID 5.5, length 11.0 mm, at the four cardinal positions | STEP `Standoff`..`Standoff4`; volume 602.60 mm³ each |
| Avionics Plate | 11.00..14.00 | 3.00 mm thick reference plate | STEP `Avionics Plate` |
| M3 screws (×4, not in CAD) | from z = 14.00 into standoff | Through the Avionics Plate mounting holes into the 93090A646 threads | Length not specified; pick to suit |
| M3 press-fit inserts (×21) | in the 21 inner grid seats | McMaster-Carr 95117A499 or equivalent (M3 × 0.5, 4.2 mm drill, 1.5 mm min panel, 5.56 mm head) | 21 `M3 Press Fit Insert` bodies in the STEP |

### Where 11 mm came from

The 11 mm gap is there so electronics and wiring can pass under the Avionics Plate. The exact number was probably chosen around the 14 mm McMaster 93090A646 standoff that was picked for the stack: 14 mm − 3 mm bottom plate = 11 mm. That is the likely origin, not a hard design calculation.

## 7. Top plate reference

Not included in the Fusion export supplied so far; described from memory:

- Same outline as the reference plate (confirm from the drawing when supplied).
- ~3 mm acrylic/plexiglass. Tolerances are not critical; none were specified.
- Recommended oval 100 mm front-to-back × 70 mm side-to-side above the flight controller, for reaching the FC and plugging/unplugging. Bigger is fine; smaller is not recommended.
- Reference top plate is 30 mm above the Bottom Plate — recommended only.
- Reference only, not a requirement.

## 8. Materials, tolerances

- Bottom plate: carbon-fibre sheet, 3 mm default thickness (not fixed by the standard).
- Avionics Plate: any material you want.
- Top plate reference: ~3 mm acrylic/plexiglass, no specified tolerance.
- Everything else (finish, tolerances, manufacturing) is unspecified; pick sensible values when building.

## 9. Versions

- **v1.3** (2026-12-25): Avionics Plate material is unrestricted — whatever you want to make it from (bottom plate carbon-fibre reference and top plate ~3 mm acrylic noted); doc wording tightened. No geometry changes.
- **v1.2** (2026-12-25): hole positions marked required/locked; 4 × Ø6 holes serve access and pass-through; 11 mm likely tied to the 14 mm standoff; top plate ~3 mm plexi; Bottom Plate is the airframe bottom plate with no payload standoffs; removed carrier variant as a requirement.
- **v1.1** (2026-12-25): added design intent and separated required from reference items; added top plate description.
- **v1.0** (2026-12-25): first version from the corrected Fusion 360 export (02:31); Bottom Plate and Avionics Plate in one document.

If a verified correction comes up, update `standard.md`, `cad/src/viterbo_payload_standard/dims.py`, and the tests together and bump the version.

## 10. Still to confirm

- Top plate reference drawing (not supplied yet) and what "same outline" means.
- Electrical/grounding requirements, if any.
- Physical check against real hardware when available.
