<div align="center">
  <img src="assets/brand/banner.png" alt="HAWK WORKS Payload Standard — Bottom Plate, Avionics Plate, HW-610 / HW-620 / HW-630" width="100%">
</div>

![HAWK WORKS Payload Standard — exploded view of the Bottom Plate, sleeves, standoffs, M3 inserts and Avionics Plate](docs/images/hero_exploded.png)

<p align="center">
  <a href="CHANGELOG.md"><img alt="Standard v1.3" src="https://img.shields.io/badge/standard-v1.3-a51e36?style=flat-square"></a>
  <a href="standard.md"><img alt="Grid: 10 mm X-pattern" src="https://img.shields.io/badge/grid-10%20mm%20X--pattern-1f2f5f?style=flat-square"></a>
  <img alt="Flight controller agnostic" src="https://img.shields.io/badge/FC-agnostic-1f2f5f?style=flat-square">
  <a href="cad/"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-a51e36?style=flat-square"></a>
</p>

<p align="center">
  <strong>The payload interface for the HAWK WORKS third-year drones.</strong><br>
  Build a payload. Build an Avionics Plate for it. Bolt both onto any HAWK WORKS aircraft.<br>
  <a href="https://viterbo-hawkworks.github.io/payload-standard/"><strong>Open the interactive 3D viewer →</strong></a>
</p>

---

> **Part of HAWK WORKS.** This repository is part of Viterbo University's **HAWK WORKS** drone and avionics project stream. HAWK WORKS — *Holistic Alliances Whose Knowledge Will Offer Resources for Kickstarting Success* — is Viterbo's interdisciplinary innovation and capstone program; read [the program story](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/name-origin.md) and the [brand guide](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md).

This is the payload standard used on the **HW-610 / HW-620 / HW-630** aircraft. The **Bottom Plate is the airframe's bottom plate**; the **Avionics Plate** mounts 11 mm above it. It is flight-controller agnostic — the reference build uses a [Holybro Pixhawk 6X](https://holybro.com/products/pixhawk-6x) because it is well documented, but nothing here requires one.

## The standard in ten seconds

- **M3 holes in an X pattern on a 10 mm grid.** Grid points are all (±10k, ±10k) mm, so neighbouring holes are **14.142 mm apart diagonally**. Use as many as fit your frame — no fixed minimum or maximum. The hole positions are locked.
- **The Bottom Plate is the airframe.** It is the bottom carbon-fibre plate, 3 mm by default. The reference 380 × 480 mm is just the sheet size that was bought, not a standard size. The M3 holes are plain holes: no payload standoffs, pick your fastener length to suit the payload.
- **The Avionics Plate is yours to build.** A dedicated plate for your payload's electronics. The reference is a rounded diamond held **11 mm above the Bottom Plate** at four cardinal holes (100 mm from centre), and its material is whatever you want to make it from.
- **Two wire cut-outs, front and rear.** The same oval and rounded slot in both plates, lined up so cables can be a standard length. The oval toward +Y is for general wiring; the rounded slot toward −Y is for big servo plugs.
- **Move the flight controller, not the carrier.** Four Ø6 mm holes at (±12.2, ±15.7) mm give tool and fastener access for attaching/removing a Pixhawk 6X from its carrier. Required on any bottom plate that may have a 6X above it; recommended on the Avionics Plate when a 6X sits on a baseboard above it.
- **M3 press-fit inserts where holes get covered.** The reference has 21 inserts under the Avionics Plate so you are not fumbling for a nut behind a mounted plate. Recommended, not required.
- **Holes for the standard baseboard.** Four Ø2 mm holes in the reference Avionics Plate suit the Holybro baseboard; use whatever fits your flight controller.

## What is required vs reference

| Item | Status | Details |
|---|---|---|
| M3 X-grid, 10 mm pitch | **Required — locked** | 14.142 mm diagonal spacing; as many holes as fit; positions fixed |
| 11 mm plate spacing and four cardinal hole positions | **Required** | Hardware to achieve it is up to you |
| 4 × Ø6 mm holes at (±12.2, ±15.7) | **Conditional** | Required on bottom plates that may see a 6X above them; recommended on the Avionics Plate when a 6X sits on a baseboard above it |
| Wire cut-outs | Required pass-throughs; reference shapes | Oval 35 × 15 mm at (0, +80); rounded rectangle 50 × 20 mm R5 at (0, −55) |
| M3 press-fit inserts | Recommended | Reference: 21 inserts in the covered inner grid holes; not required |
| Bottom Plate size and thickness | Reference | 380 × 480 × 3 mm carbon-fibre sheet; thickness is not part of the standard |
| Avionics Plate outline and material | Reference / free | Rounded 45° diamond, holes 100 mm from centre; any material |
| Sleeves, standoffs, inserts, screws | Reference hardware | Sleeves OD 10 / ID 5.5 × 11 mm; McMaster-Carr 93090A646 standoffs; 95117A499 M3 inserts |
| Top plate | Reference only | ~3 mm acrylic, same outline, 100 × 70 mm oval above the FC, about 30 mm above the Bottom Plate |

Full dimensions, IDs and notes: [`standard.md`](standard.md). For formal requirements, verification and traceability, see [`docs/SRS.md`](docs/SRS.md).

| Bottom Plate (reference) | Avionics Plate (reference) |
|:--:|:--:|
| [![Bottom Plate top view](docs/images/bottom_plate_top.png)](docs/images/bottom_plate_top.png) | [![Avionics Plate top view](docs/images/avionics_plate_top.png)](docs/images/avionics_plate_top.png) |

## 3D viewer

[![HAWK WORKS Payload Standard 3D viewer](docs/images/viewer-hero.png)](https://viterbo-hawkworks.github.io/payload-standard/)

The interactive viewer from the shared [FortneyMFG hardware-viewer](https://github.com/FortneyManufacturingLLC/hardware-viewer) is live at **<https://viterbo-hawkworks.github.io/payload-standard/>**, with a self-contained offline copy at [`exports/payload-standard-viewer.html`](exports/payload-standard-viewer.html). It is themed in Viterbo Navy and Red with the V-Hawk mascot, and shows the reference assembly in 3D with layer toggles, an **Explode Avionics Plate** slider, click-to-inspect details, PNG/share controls, and an optional **Pixhawk 6X reference** layer with the official Holybro 6X module + Standard Baseboard v2A from [`pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference) sitting on the Avionics Plate (illustrative placement, not a fit check). See [`docs/viewer.md`](docs/viewer.md).

## Grab the files

| File | What it is |
|---|---|
| [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/) | Untouched original `.step`, `.f3z` and `.zip` exports (02:31 version, with the wire cut-outs in both plates) |
| [`exports/payload-standard-viewer.html`](exports/payload-standard-viewer.html) | Offline single-file 3D viewer |
| [`exports/bottom_plate.step`](exports/bottom_plate.step) · [STL](exports/bottom_plate.stl) | Corrected Bottom Plate |
| [`exports/avionics_plate.step`](exports/avionics_plate.step) · [STL](exports/avionics_plate.stl) | Avionics Plate |
| [`exports/viterbo_payload_standard_assembly.step`](exports/viterbo_payload_standard_assembly.step) | Named assembly: both plates, four sleeves, four standoffs, 21 inserts |
| [`exports/spacer_sleeve.step`](exports/spacer_sleeve.step) | Sleeve, OD 10 / ID 5.5 × 11 mm |
| [`exports/standard_points.csv`](exports/standard_points.csv) | All 41 grid mounting points with coordinates and type |
| [`exports/examples/example_payload_puck.step`](exports/examples/example_payload_puck.step) | Example mount (below) |

## Make a payload mount

The Python package in [`cad/`](cad/) builds both plates and gives you helpers for payload mounts.

```powershell
python -m pip install -e ./cad
python -m viterbo_payload_standard info                  # print the standard's dimensions
python -m viterbo_payload_standard points --kind hole   # the 20 outer holes not covered by the Avionics Plate
python cad/examples/make_example_mount.py               # regenerate the puck below
```

```python
from viterbo_payload_standard import standard_points, mount_plate, export_step

puck = mount_plate(
    circle_diameter=40, thickness=5, center=(80, 80),   # sits on the standard hole at (80, 80)
    mount_points=[(80, 80)],
    extra_holes=[(92, 92, 3.2), (68, 92, 3.2), (92, 68, 3.2), (68, 68, 3.2)],
)
export_step(puck, "puck.step")
```

<p align="center">
  <img src="docs/images/example_payload_puck.png" width="520" alt="Example 40 mm payload puck with one standard mounting hole and four M3 holes on a 24 mm square pattern">
</p>

`mount_plate` also takes `width` / `depth` for a rectangle or `outline_polygon` for any shape. `standard_points("hole")` gives the 20 exposed outer grid points; `standard_points("all")` gives all 41. The API and coordinate system are in [`cad/README.md`](cad/README.md); AI coding agents should also read [`cad/AGENTS.md`](cad/AGENTS.md) (or [`cad/CLAUDE.md`](cad/CLAUDE.md)). Run `python -m pytest -q` in `cad/` after changing anything.

## What is in the repo

```
standard.md                 Full specification: dimensions, required vs reference, stack, top plate
source/                     Original Fusion 360 .step / .f3z / .zip + SHA-256 checksums
cad/                        build123d package, tests, example mount, hero render script
models/payload_standard.glb 3D model for the shared FortneyMFG hardware viewer
models/pixhawk6x_reference.glb Pixhawk 6X + baseboard reference layer (from pixhawk-6x-reference)
viewer.json                 Viewer manifest (layers, explode, inspector cards, page text)
docs/index.html             Built single-file 3D viewer (GitHub Pages)
exports/                    Generated STEP/STL files, assembly, standard_points.csv, offline viewer HTML
docs/viewer.md              Viewer notes, rebuild steps and license
docs/status.md              What is done and what is still open
docs/SRS.md                 Requirements SRS (Fortney Manufacturing compact profile, validated)
docs/provenance.md          Where the files came from and how the numbers were checked
.github/workflows/srs.yml   CI check: runs the engineering-standards SRS validator
.github/workflows/pages.yml CI/deploy: builds and publishes the 3D viewer to GitHub Pages
docs/images/                Hero render, viewer screenshot and schematic diagrams
assets/brand/               HAWK WORKS banner, lockups, V-Hawk mascot, viewer wordmark/favicon, Viterbo signatures
tools/generate_viewer_model.py   GLB generator for the payload standard
tools/prepare_pixhawk6x_reference_glb.py  Transforms the 6X reference GLB for the viewer
CHANGELOG.md                Version history
```

## Background

**HAWK WORKS** is Viterbo University's interdisciplinary innovation and capstone program: students and faculty from across campus identify real needs, design and build solutions, and move projects toward commercialization. Its name began as a nickname from Richard Harned, inspired by Lockheed's Skunk Works and Viterbo's V-Hawks; the backronym came later. Read [Name origin](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/name-origin.md).

Within that program, the first-year drone teams built **HW-600** and **HW-800** to two different sets of requirements, and the payload team ("Team Guppy") had to build for both hardware setups. When the third-year systems-engineering drone section set out to build the HW-6XX aircraft, a common payload standard was a hard requirement.

The idea is simple: build a payload, build an Avionics Plate to go with it if needed, test the pair on the bench, then bolt both onto any HAWK WORKS drone and fly. The diamond Avionics Plate keeps room left, right, front and back around the flight controller carrier; the wire cut-outs at both ends let cables stay a standard length from frame to frame.

## Related

- [`pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference) — Pixhawk 6X / PAB carrier reference and the source of the 6X model shown in the optional viewer layer
- [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) — unfinished KiCad carrier PCB (KiCad files not uploaded yet)
- [`hw-61x`](https://github.com/viterbo-hawkworks/hw-61x) · [`hw-62x`](https://github.com/viterbo-hawkworks/hw-62x) · [`hw-63x`](https://github.com/viterbo-hawkworks/hw-63x) — class repos for the HW-610, HW-620 and HW-630 aircraft
- [`hawkworks-handbook`](https://github.com/viterbo-hawkworks/hawkworks-handbook) — program history, naming, brand guide and fleet register

## Brand and trademarks

The HAWK WORKS name, Viterbo University name and logos, and V-Hawk mascot are Viterbo University trademarks. Brand use in this repository follows the 2021 Viterbo Brand Guidelines and is documented in the [HAWK WORKS brand guide](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md); the assets are not licensed under an open license. This organization is an interim, alumni-maintained record and is not yet an official Viterbo University account.

---

<p align="center">
  <img src="assets/brand/viterbo-university-logo.png#gh-light-mode-only" width="140" alt="Viterbo University">
  <img src="assets/brand/viterbo-university-logo-white.png#gh-dark-mode-only" width="140" alt="Viterbo University">
</p>
<p align="center">
  <sub><strong>HAWK WORKS</strong> · Holistic Alliances Whose Knowledge Will Offer Resources for Kickstarting Success<br>
  Viterbo University · La Crosse, Wisconsin · <a href="https://www.viterbo.edu/academics/college-engineering-letters-sciences/school-stem/hawk-works">Program page</a> · <a href="https://github.com/viterbo-hawkworks/hawkworks-handbook">Handbook</a> · <a href="https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md">Brand guide</a></sub>
</p>
