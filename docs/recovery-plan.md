# Recovery Notes — Payload Standard

**Status as of 2026-12-25:** the main geometry has been recovered from Jon Fortney's corrected Fusion 360 export. The remaining work is review, intent questions, and physical verification.

## Recovered

- [x] Original Fusion 360 project (`.f3z`) and neutral STEP export archived untouched under [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/)
- [x] Solid/product names read from the STEP: `Bottom Plate`, `Avionics Plate`, `M3 Press Fit Insert` ×21, `Standoff` / `Standoff2` / `Standoff3` / `Standoff4`, purchased standoffs `93090A646_Press-Fit Threaded Standoffs` ×4, purchased nut `95117A499_Press-Fit Nut for Soft Metal and Plastic` ×1 instance
- [x] All Bottom Plate features extracted: outline, thickness, 41-point diagonal grid, 21 inner M3 insert seats, 20 outer Ø3 holes, 4 standoff holes, 4 centre holes, 2 connector cut-outs
- [x] Avionics Plate features extracted (see [`avionics-plate-standard`](https://github.com/viterbo-hawkworks/avionics-plate-standard))
- [x] Stack/hardware dimensions extracted (sleeves OD10 / ID5.5 × 11; standoffs 5.4 OD; z levels)
- [x] Corrected export (02:31) obtained after noticing the first export (02:16) lacked the two connector cut-outs in the Bottom Plate
- [x] Requirements written into [`../standard.md`](../standard.md)
- [x] Parametric CadQuery package built and tested ([`../cad/`](../cad/))
- [x] Schematic figures generated ([`images/`](images/))
- [x] STEP/STL/CSV exports generated ([`../exports/`](../exports/))

## Still to do

- [ ] **Review with Jon / original team**: confirm the design intent behind each feature (see open questions in `standard.md`, especially the 4 × Ø6 holes, Avionics Plate hole patterns, connector cut-outs, and the 21 inner inserts under the Avionics Plate).
- [ ] **Decide material and process** for the plates and sleeves (not in the export); record as an ADR in the appropriate repo.
- [ ] **Physical check**: measure a real plate if one exists (thickness 3.0, key hole spacings, cut-out sizes) and compare to the model; record here.
- [ ] **Check screws/fasteners**: M3 screw length through Avionics Plate into 93090A646 standoffs; whether the bottom plate actually holds the avionics stack via those four points on the aircraft.
- [ ] **Clarify edge/corner condition** if plates are manufactured (export has sharp corners on Bottom Plate; Avionics tips R5).
- [ ] Ratify as `v1.0` when reviewed; tag the repo.

## Questions for original team members

- What payload was mounted using the diagonal pattern — and which holes were used?
- What plugs through the ellipse at (0, +80) and the rounded slot at (0, −55)? Are those connectors on a Pixhawk 6X carrier or other avionics?
- What mounts on the 4 × Ø6 holes at (±12.2, ±15.7)?
- Was the Bottom Plate the interface to the airframe, the payload, or both? How did it attach to HW-610/620/630?
- Why were 21 M3 press-fit nuts placed in the centre region if the Avionics Plate sits above them?
- Were the sleeves (`Standoff` bodies, OD10 × ID5.5 × 11) 3D printed or purchased spacers?

## What not to do

- Do not silently change the recovered dimensions in `cad/src/viterbo_payload_standard/dims.py`; update `standard.md`, provenance, and tests if a verified correction is needed.
- Do not assume materials or tolerances that were never recorded — leave them as TBC.
