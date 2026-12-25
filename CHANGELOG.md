# Changelog

## [v1.2] — 2026-12-25

- Creator clarifications:
  - Hole positions/spacing are **required/locked** (three drones were built to them); the originally arbitrary 200 mm diamond spacing is locked too. Only the number/extent of holes remains flexible by frame.
  - 4 × Ø6 mm holes serve **both** tool/fastener access and pass-through when attaching/removing the 6X to/from its carrier.
  - 11 mm spacing was likely chosen around the **14 mm** McMaster 93090A646 standoff (14 mm − 3 mm plate = 11 mm), not for a precise reason.
  - Reference **top plate** is ~3 mm plexiglass (acrylic); tolerances not specified / not critical.
  - The **Bottom Plate is the airframe bottom plate** itself; payload M3 holes have **no standoffs** — fastener length is determined by the payload requirement. No separate airframe attachment is specified.
  - Exact Holybro carrier variant does not matter for the standard.
- Updated status/provenance/open items accordingly. No geometry or CAD changes.

## [v1.1] — 2026-12-25

- Added the creator's design intent (year-1 payload-team origin, year-3 systems engineering motivation, FC-agnostic standard, Holybro Pixhawk 6X reference context).
- Classified every requirement as Standard / Conditional requirement / Recommended / Reference:
  - Core standard is M3 holes in an X-pattern on a 10 mm grid (14.142 mm diagonal spacing), as many holes as fit the frame; no hard min/max; reference stops at 200 × 200 mm (41 points).
  - Bottom Plate 380 × 480 × 3 mm is reference only (carbon sheet size; 3 mm default thickness, not part of the standard).
  - 4 × Ø6 mm holes: for attaching/removing the Pixhawk 6X to its carrier — required on bottom plates that may see a 6X above; recommended on Avionics Plate when a 6X sits on a baseboard above it.
  - 4 × Ø2 mm holes: reference convenience for the standard Holybro baseboard; use whatever fits your FC.
  - Connector cut-outs: oval for general wiring/connectors, rounded rectangle for large servo connectors; wire pass-through from Avionics Plate to payload; shapes somewhat arbitrary.
  - M3 press-fit inserts: recommended for grid holes covered above; reference puts them in the 21 holes under the Avionics Plate.
  - Avionics Plate diamond: chosen so the standard carrier leaves room around it; 200 mm size arbitrary.
  - 11 mm vertical spacing: required to allow electronics/wiring underneath; reference hardware (press-fit standoffs + bushings) is one way to achieve it; why 11 mm specifically is forgotten.
- Recorded the separate **top plate reference** described by the creator (not yet supplied as a drawing): recommended 100 × 70 mm oval above the FC, reference top plate 30 mm above bottom plate.
- No geometry/CAD changes.

## [v1.0] — 2026-12-25

- First published version of the Payload Standard, derived from the designer's original Fusion 360 export (corrected 02:31):
  - **Bottom Plate:** 380 × 480 × 3 mm; 41-point diagonal mounting grid (21 inner M3 press-fit nut seats Ø4.2 × 1.5 deep + Ø3.0 through; 20 outer Ø3.0 holes); 4 × Ø5.4 standoff holes; 4 × Ø6.0 centre holes; connector cut-outs ellipse 35 × 15 at (0,+80) and rounded slot 50 × 20 R5 at (0,−55).
  - **Avionics Plate:** rounded 45° diamond, 210 × 210 mm bounding box, R5 tips centred at (±100,0),(0,±100), 3 mm thick at z = 11..14; 4 × Ø3.0 mounting holes; same two connector cut-outs; 4 × Ø6.0 holes at (±12.2, ±15.7); 4 × Ø2.0 holes at (±21.5, −26) and (±21.5, +32).
  - **Stack and hardware:** 4 sleeves OD 10 / ID 5.5 × 11 at the cardinal positions; 4 × McMaster-Carr 93090A646 press-fit threaded standoffs; 21 × McMaster-Carr 95117A499 M3 press-fit nuts.
- The Avionics Plate is documented as Part B of the Payload Standard in the same repository (`payload-standard`); the former split `avionics-plate-standard` repo is archived with a redirect note. Requirement IDs (`PAY-*`, `AVP-*`) kept unchanged.
- Added CadQuery package `cad/` (`viterbo_payload_standard`) with parametric parts, point/mount helpers, tests and example payload puck.
- Added schematic drawings under `docs/images/`, original exports under `source/fusion-export-2026-12-25/`, and generated STEP/STL/CSV exports under `exports/`.
- Corrected 02:31 export includes the two connector cut-outs in the Bottom Plate (the earlier 02:16 export lacked them).
- Earlier same-day setup drafts: separate `payload-standard` and `avionics-plate-standard` repos with initial `draft-0` skeletons and `draft-1` geometry docs.
