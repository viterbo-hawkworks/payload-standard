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

## Resolved by creator clarification (2026-12-25)

- Why the standard exists: first-year payload team had to support two totally different drone setups (HW-600 and HW-800); third-year systems engineering made standards a hard requirement.
- Standard is **flight-controller agnostic**; Pixhawk 6X is a reference context, not required.
- **M3 holes in an X pattern on a 10 mm grid** (diagonal neighbour spacing 14.142 mm) is the core standard; number of holes = as many as fit; no hard min/max; reference stops at 200 × 200 mm; 3 mm thickness is only the default (not standard); 380 × 480 mm bottom plate is only the carbon sheet stock size (reference).
- **4 × Ø6 mm holes** at (±12.2, ±15.7): for attaching/removing the 6X to its carrier — required on any Bottom Plate that might see a 6X above it; recommended on Avionics Plate only if a 6X sits on a baseboard above it.
- **4 × Ø2 mm holes** on the reference Avionics Plate: convenience for mounting the standard Holybro baseboard; use whatever fits your FC.
- **Two cut-outs** (oval 35 × 15 at (0,+80) for general wiring; rounded rectangle 50 × 20 R5 at (0,−55) for big servo connectors): wire pass-through from Avionics Plate to payload, front and rear, to enable standard cable lengths; shapes somewhat arbitrary.
- **M3 press-fit inserts**: recommended for any grid hole covered above (reference puts them in the 21 holes under the Avionics Plate); not required.
- **Avionics Plate diamond**: chosen so the standard carrier still leaves room left/right/top/bottom; 200 mm dimension arbitrary.
- **11 mm spacing**: holds the Avionics Plate above the bottom plate so electronics/wiring pass under easily; exact why-11mm is forgotten. Reference hardware (press-fit standoffs + bushings) is a reference design; spacing is required, method is up to the implementer.

## Not specified in the CAD / still open

- [ ] **Why 11 mm exactly?** Creator does not remember. Clue: 11 mm gap + 3 mm plate = 14 mm, the same class as the 14 mm McMaster 93090A646 standoff. Recorded as open history.
- [ ] **Confirm wording:** "the spacing would be required" is read as the 11 mm vertical spacing; confirm whether the 200 mm reference hole spacing / 100 mm cardinal radius is also required.
- [ ] **Top plate reference drawing** described by the creator but not yet supplied: same outline(?), recommended 100 mm front-to-back × 70 mm side-to-side oval centred above the FC, reference top plate 30 mm above bottom plate. Add drawing + exact values when available.
- [ ] **Exact Holybro Pixhawk 6X carrier version** that was bought (four 6X units with standard carriers).
- [ ] **Exact use of the 4 × Ø6 mm holes** at hardware level (tool access vs fastener pass-through) — currently recorded as "for attaching/removing the 6X to the carrier".
- [ ] **Materials, finish, tolerances** beyond default carbon-fibre 3 mm bottom plates — especially Avionics Plate/top plate material.
- [ ] **Screw lengths and washers** for the implied M3 screws through the Avionics Plate into the 93090A646 standoffs.
- [ ] **Airframe attachment**: how the Bottom Plate attaches to HW-610 / HW-620 / HW-630 — not represented in the export.
- [ ] **Electrical function** on the plates (grounding/copper/shielding) — not represented in the CAD.
- [ ] **Physical check** against real hardware when available.

## What not to do

- Do not silently change the reference dimensions in `cad/src/viterbo_payload_standard/dims.py`; update `standard.md`, provenance, and tests if a verified correction is needed.
- Do not present reference-only values (380 × 480 plate, 3 mm thickness, 41-hole extent, hardware part numbers) as hard standard requirements.
- Do not assume materials or tolerances that are not in the CAD files or creator's notes — leave them as TBC/open.
