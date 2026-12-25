# HawkWorks Payload Standard

The payload standard for the HawkWorks third-year drones (HW-610 / HW-620 / HW-630). It defines the mounting grid on the airframe's bottom plate and the Avionics Plate that sits above it.

The standard does not care which flight controller you use. The reference build uses a [Holybro Pixhawk 6X](https://holybro.com/products/pixhawk-6x) because it is well documented and open, but a 6X is not required.

The original Fusion 360 assembly and exports are in [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/): a Bottom Plate, an Avionics Plate, four sleeves, four press-fit standoffs, and 21 M3 press-fit inserts. Everything in [`cad/`](cad/) builds the same geometry in CadQuery and adds helpers for making payload mounts.

![Reference assembly, top view](docs/images/assembly_top.png)

## The short version

- **Payload mounting:** M3 holes in an X pattern on a 10 mm grid. Holes are 14.142 mm apart along the diagonal (10√2). Hole positions are fixed — the pattern was used on three drones. Use as many holes as fit your frame; there is no fixed minimum or maximum (the reference stops at 200 × 200 mm).
- **Bottom Plate:** this is the airframe's bottom plate. It is normally 3 mm carbon-fibre sheet. The 380 × 480 mm reference plate is just the size of the sheet that was bought — not a fixed standard size, and 3 mm is only a default thickness. The M3 payload holes have no standoffs; screw length depends on what you are mounting.
- **Avionics Plate:** sits 11 mm above the bottom plate (measured from the bottom plate's top face), mounted on the four cardinal holes at 100 mm from centre. The 11 mm gap and the hole positions are required; how you hold the spacing is up to you. The reference uses sleeves with press-fit threaded standoffs.
- **Avionics Plate shape:** reference shape is a rounded 45° diamond with mounting holes 100 mm forward/back/left/right of centre. The shape leaves room around the carrier. Material is whatever you want to make the plate from.
- **Wire cut-outs:** both plates have the same two cut-outs, lined up. The oval toward +Y is for general wiring; the rounded rectangle toward −Y is for big servo connectors. Having them match lets cables be a standard length regardless of frame.
- **4 × Ø6 mm holes** at (±12.2, ±15.7) mm: pass-through and tool access for moving a Pixhawk 6X between carriers. Required on any bottom plate that might have a 6X above it; recommended on an Avionics Plate that might have a 6X on a baseboard above it (not needed if the Avionics Plate is the baseboard).
- **4 × Ø2 mm holes** on the Avionics Plate: convenience pattern for the standard Holybro baseboard. Use whatever fits your flight controller.
- **M3 press-fit inserts:** recommended for grid holes that end up under the Avionics Plate — otherwise you have to hold a nut behind a mounted plate. Not required. The reference has inserts in the 21 covered holes.
- **Top plate reference:** ~3 mm acrylic/plexiglass, same outline, with a 100 × 70 mm oval above the flight controller. Sits about 30 mm above the bottom plate. Recommended only; the drawing is not in the repo yet.

Full dimensions and the required-vs-reference breakdown are in [`standard.md`](standard.md).

## Files

| Path | Contents |
|---|---|
| [`standard.md`](standard.md) | Dimensions, what is required, and what is just the reference design |
| [`source/fusion-export-2026-12-25/`](source/fusion-export-2026-12-25/) | Untouched `.step`, `.f3z` and `.zip` exports plus SHA-256 checksums |
| [`cad/`](cad/) | CadQuery package `viterbo_payload_standard`, tests, and an example mount |
| [`exports/`](exports/) | Generated STEP/STL files, the full assembly, and `standard_points.csv` |
| [`docs/images/`](docs/images/) | Top-view diagrams and a stack-up section |
| [`docs/status.md`](docs/status.md) | What is done and what is still uncertain |
| [`docs/provenance.md`](docs/provenance.md) | Where the files came from and how dimensions were checked |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

## Making a payload mount

The Python package installs from `cad/`:

```powershell
cd cad
python -m pip install -e .
python -m viterbo_payload_standard info                  # print dimensions
python -m viterbo_payload_standard points --kind hole   # the 20 exposed outer M3 holes
python examples/make_example_mount.py                  # sample 40 mm puck
```

From Python:

```python
from viterbo_payload_standard import standard_points, mount_plate, export_step

holes = standard_points("hole")   # 20 outer grid points not covered by the Avionics Plate
puck = mount_plate(
    circle_diameter=40, thickness=5, center=(80, 80),
    mount_points=[(80, 80)],
    extra_holes=[(92, 92, 3.2), (68, 92, 3.2), (92, 68, 3.2), (68, 68, 3.2)],
)
export_step(puck, "puck.step")
```

`mount_plate` also accepts `width`/`depth`, `outline_polygon`, and arbitrary `extra_holes`. See [`cad/README.md`](cad/README.md) for the API and coordinate system. AI agents should also read [`cad/AGENTS.md`](cad/AGENTS.md). Run `python -m pytest -q` in `cad/` after changing anything; the tests check the plates against the original STEP volumes.

## Related repos

- [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) — unfinished KiCad carrier PCB; KiCad files not uploaded yet
- [`hw-610`](https://github.com/viterbo-hawkworks/hw-610), [`hw-620`](https://github.com/viterbo-hawkworks/hw-620), [`hw-630`](https://github.com/viterbo-hawkworks/hw-630) — the aircraft this was built for
- [`hawkworks-handbook`](https://github.com/viterbo-hawkworks/hawkworks-handbook) — program history and fleet index
