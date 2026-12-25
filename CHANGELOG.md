# Changelog

## Viterbo HAWK WORKS identity and themed viewer — 2026-12-25

- Adopted the Viterbo University **HAWK WORKS** identity across the README and viewer:
  - README opens with a HAWK WORKS banner (V-Hawk mascot, Viterbo Navy, 55° Flood Blue accent), uses the official **HAWK WORKS** styling and acronym, explains the program and name origin, and closes with the Viterbo University signature.
  - Added `assets/brand/` with the banner, color and white stacked lockups, V-Hawk mascot, viewer wordmark/favicon, and Viterbo University signatures; retired the placeholder diamond marks under `docs/assets/`.
  - `viewer.json` now passes the HAWK WORKS masthead lockup, favicon, `wordmark_width: 260` and the Viterbo Navy/Red `brand.theme` to the shared viewer. Masthead, headings, primary controls, kicker, stage mark and inspector accents now follow Viterbo's palette.
  - Rebuilt `docs/index.html` and `exports/payload-standard-viewer.html` and refreshed `docs/images/viewer-hero.png`; docs updated in `docs/viewer.md` and the [brand guide](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md).
- Viterbo University and V-Hawk marks remain Viterbo University trademarks; see the brand guide's trademark section.

## Pixhawk 6X reference layer in viewer — 2026-12-25

- Brought the Pixhawk 6X reference model into the payload-standard viewer from [`viterbo-hawkworks/pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference):
  - New `models/pixhawk6x_reference.glb` derived from `pixhawk6x_basev2a.glb` (official Holybro 6X REV8 + Standard Baseboard v2A RC08) by `tools/prepare_pixhawk6x_reference_glb.py`: rotated −90° about Y (a 180° turn from the original +90° placement), shifted so the module mounting pattern aligns with the Avionics Plate Ø6 holes and the baseboard sits above the plate; side bracket detached.
  - `viewer.json` gains the optional **Pixhawk 6X reference** group with separate module and baseboard layers, which lift with the Avionics Plate in Explode; inspector cards added for module and baseboard parts; page text credits official CAD and notes placement is illustrative, not a fit check.
  - Rebuilt `docs/index.html` and `exports/payload-standard-viewer.html` (8.86 MB); refreshed `docs/images/viewer-hero.png` with the 6X mounted and exploded.
  - Documented the 6X layer, provenance and Holybro CAD rights note in `docs/viewer.md` and README.

## 3D viewer — 2026-12-25

- Added a 3D viewer using the shared **FortneyManufacturingLLC/hardware-viewer**:
  - `tools/generate_viewer_model.py` builds `models/payload_standard.glb` (1.17 MB, 24,428 triangles) from the build123d CAD with layers Bottom Plate, Avionics Plate, Sleeves, Standoffs and M3 inserts.
  - `viewer.json` configures the page with HAWK WORKS brand assets, layer toggles, an **Explode Avionics Plate** slider, inspector cards for every part, and outputs `docs/index.html` + `exports/payload-standard-viewer.html`.
  - Added `.github/workflows/pages.yml` calling the shared Pages workflow; screenshot in `docs/images/viewer-hero.png`; notes and rebuild steps in `docs/viewer.md`.
- Documented GPL-3.0-only viewer embed in `LICENSES/GPL-3.0-only.txt` and `docs/viewer.md`.

## CAD migration and SRS — 2026-12-25

- Ported the CAD package in `cad/` from CadQuery to **build123d** (`build123d>=0.15`). Geometry and public Python API are unchanged; `bottom_plate`, `avionics_plate`, `mount_plate`, etc. now return build123d objects. Regenerated all exports/STEP/STL files and example puck from build123d; tests pass 7/7.
- Added the compact **SRS** at `docs/SRS.md` following Fortney Manufacturing `engineering-standards` (16 requirements, sources/rationale, verification map, evidence status, options, risks, traceability, hazards). `validate_srs.py --profile compact docs/SRS.md` passes with 0 errors/warnings; CI workflow `.github/workflows/srs.yml` added.
- Updated README badge/docs to build123d and linked the SRS.

## v1.3 — 2026-12-25

- Avionics Plate material is unrestricted: use whatever you want to make it from.
- Rewrote README/spec/status in plainer language; removed meta commentary and references to a "creator".
- No CAD geometry changes.

## v1.2 — 2026-12-25

- Hole positions/spacing marked required (locked; three drones built to them). Number/extent of holes still flexible by frame.
- 4 × Ø6 mm holes serve both tool/fastener access and pass-through when moving the 6X between carriers.
- 11 mm spacing likely came from the 14 mm 93090A646 standoff (14 − 3 mm plate = 11 mm).
- Reference top plate is ~3 mm acrylic/plexiglass, tolerances unspecified.
- Bottom Plate is the airframe's bottom carbon plate; payload M3 holes have no standoffs, fastener length is set by the payload.
- Avionics Plate material is open — whatever you want to make it from.
- Holybro carrier variant dropped; irrelevant to the standard.
- No CAD geometry changes.

## v1.1 — 2026-12-25

- Added design intent: first-year payload team (Team Guppy) supporting two different drone setups; standards made a hard requirement in third-year systems engineering; standard is flight-controller agnostic, with Pixhawk 6X as reference context.
- Split required items from reference choices (grid is required; 380 × 480 × 3 mm plate, hole count, cut-out shapes and hardware are reference).
- Documented purposes for the Ø6 holes, Ø2 holes, wire cut-outs, M3 inserts, diamond Avionics Plate and 11 mm spacing.
- Noted the top plate reference (~3 mm acrylic, 100 × 70 mm oval, 30 mm above bottom plate).
- No CAD geometry changes.

## v1.0 — 2026-12-25

- First version from the corrected Fusion 360 export (02:31): Bottom Plate 380 × 480 × 3 mm with 41-point diagonal grid, 21 inner M3 insert seats, 20 outer Ø3.0 holes, four Ø5.4 standoff holes, four Ø6.0 centre holes, and the two wire cut-outs; Avionics Plate rounded diamond 210 × 210 × 3 mm at z = 11..14 with matching cut-outs and hole patterns.
- Added build123d package `cad/`, generated exports, diagrams, provenance.
- Avionics Plate lives in the same `payload-standard` repo; former `avionics-plate-standard` repo archived.
