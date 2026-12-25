# Status and Open Items

**Status as of 2026-12-25:** both parts of the Payload Standard (Bottom Plate / payload interface and Avionics Plate) are documented from the designer's original Fusion 360 files (`source/fusion-export-2026-12-25/`, corrected export 02:31), with design intent and the required-vs-reference classification clarified by the creator (Jon Fortney).

## Complete

- [x] Original Fusion 360 project (`.f3z`), neutral STEP export (`.step`), and Inventor-format archive (`.zip`) stored untouched under [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/)
- [x] Solid/product names read from the STEP: `Bottom Plate`, `Avionics Plate`, `M3 Press Fit Insert` ×21, `Standoff` / `Standoff2` / `Standoff3` / `Standoff4`, purchased standoffs `93090A646_Press-Fit Threaded Standoffs` ×4, purchased nut `95117A499_Press-Fit Nut for Soft Metal and Plastic` ×1 instance
- [x] **Bottom Plate** reference geometry documented (outline, thickness, 41-point diagonal grid, 21 inner M3 insert seats, 20 outer Ø3 holes, 4 standoff holes, 4 centre holes, 2 connector cut-outs)
- [x] **Avionics Plate** reference geometry documented (rounded 45° diamond outline, thickness, 4 mounting holes, 2 connector cut-outs, 4 × Ø6 holes, 4 × Ø2 holes)
- [x] Reference stack/hardware documented (sleeves OD 10 / ID 5.5 × 11; standoffs 5.4 OD; z levels; 11 mm spacing)
- [x] Corrected export (02:31) archived; earlier 02:16 export lacked the two Bottom Plate connector cut-outs and is superseded
- [x] Design intent and **required vs reference** classification recorded (`standard.md` §1–2)
- [x] Specification in [`../standard.md`](../standard.md) (`PAY-M-*`, `AVP-M-*`, `PAY-S-*`)
- [x] Single repository (`payload-standard`); former split `avionics-plate-standard` repo archived with redirect note
- [x] Parametric CadQuery package, tests, example ([`../cad/`](../cad/))
- [x] Schematic figures ([`images/`](images/)) and STEP/STL/CSV exports ([`../exports/`](../exports/))

## Resolved by creator clarification

- **Why the standard exists:** first-year payload team ("Team Guppy") had to support two totally different drone setups (HW-600 and HW-800); third-year systems engineering (Jon as student instructor) made standards a hard requirement.
- **Flight-controller agnostic:** Pixhawk 6X is reference context, not required; exact carrier variant doesn't matter for the standard.
- **Core standard (locked):** M3 holes in an X-pattern on a 10 mm grid (diagonal neighbour spacing 14.142 mm). **Hole positions and spacing are required** — three drones were built to them; changing them is a breaking revision. Number of holes is flexible (as many as fit); reference stops at 200 × 200 mm (41 points). 3 mm thickness is only the default; 380 × 480 mm bottom plate is only the carbon-sheet stock size (reference).
- **Bottom Plate = airframe bottom plate:** typically carbon-fibre sheet. Payload M3 holes are just holes — no standoffs specified for them; fastener length is determined by the payload requirement. No separate airframe attachment is specified.
- **4 × Ø6 mm holes** at (±12.2, ±15.7): used **both** for tool/fastener access and pass-through when attaching/removing the 6X to/from its carrier. Required on any Bottom Plate that might see a 6X above it; recommended on an Avionics Plate only if a 6X sits on a baseboard above it.
- **4 × Ø2 mm holes** on the reference Avionics Plate: convenience for mounting the standard Holybro baseboard; use whatever fits your FC/hardware.
- **Two wire cut-outs** (oval 35 × 15 at (0,+80) for general wiring/connectors; rounded rectangle 50 × 20 R5 at (0,−55) for big servo connectors): wire pass-through from Avionics Plate to payload, front and rear, for standard cable lengths; shapes somewhat arbitrary.
- **M3 press-fit inserts:** recommended for any grid hole covered above (reference puts them in the 21 holes under the Avionics Plate); not required.
- **Avionics Plate:** diamond shape chosen so the standard carrier leaves room left/right/top/bottom; 200 mm hole spacing chosen arbitrarily but is now locked/required. Dedicated plate built with a payload so both can be bench-tested then mounted on any drone quickly.
- **11 mm spacing:** required vertical spacing; hardware method flexible. In fact likely chosen pragmatically around the **14 mm** McMaster 93090A646 standoff (14 mm − 3 mm plate = 11 mm), to leave room for electronics/wiring underneath.
- **Top plate reference:** ~3 mm plexiglass (acrylic), tolerances not specified/not critical; same outline, recommended 100 mm front-to-back × 70 mm side-to-side oval above the FC, reference 30 mm above the Bottom Plate; reference only.

## Still open

- [ ] **Top plate reference drawing** — not yet supplied; add it and confirm "same outline", mounting and exact oval/outline. It is reference-only.
- [ ] **Avionics Plate material/finish** — bottom plate is carbon-fibre sheet (3 mm default) and reference top plate is ~3 mm plexi; Avionics Plate material is not explicitly fixed.
- [ ] **Fastener lengths** — payload fastener length is set by the payload; nothing prescribed for the Avionics Plate-to-standoff M3 screws either — choose to suit.
- [ ] **Electrical/functional requirements** on the plates (grounding/copper/shielding) — not specified.
- [ ] **Physical check** — compare reference geometry against real hardware when available.

## What not to do

- Do not silently change the reference dimensions in `cad/src/viterbo_payload_standard/dims.py`; update `standard.md`, provenance, and tests if a verified correction is needed.
- Do not present reference-only values (380 × 480 plate, 3 mm thickness, 41-hole extent, hardware part numbers) as hard standard requirements.
- Treat hole positions/spacing and the 11 mm vertical spacing as required/locked — changes are breaking revisions.
- Do not assume materials or tolerances that are not in the CAD files or creator's notes — leave them as TBC/open.
