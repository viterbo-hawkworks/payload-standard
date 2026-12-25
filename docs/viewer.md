# 3D viewer

Live viewer (GitHub Pages): **<https://viterbo-hawkworks.github.io/payload-standard/>**

Offline copy: [`../exports/payload-standard-viewer.html`](../exports/payload-standard-viewer.html) — the same page as [`index.html`](index.html), fully self-contained (GLB, CSS and JS embedded; no network needed once downloaded).

![HawkWorks Payload Standard 3D viewer](images/viewer-hero.png)

*The reference assembly in the shared FortneyMFG hardware viewer, with the Avionics Plate exploded off the stack.*

## What it shows

The reference CAD assembly built from the original Fusion 360 geometry:

| Layer | GLB node | What it is |
|---|---|---|
| **Plates** → Bottom Plate | `bottom_plate` | 380 × 480 × 3 mm reference plate: 41-point X-grid, 21 M3 insert seats, 20 outer Ø3.0 mm holes, four Ø5.4 mm standoff holes, four Ø6.0 mm access holes, oval and rounded-slot wire cut-outs |
| **Plates** → Avionics Plate | `avionics_plate` | Rounded 45° diamond, 210 × 210 × 3 mm reference, sits 11 mm above the Bottom Plate; matching wire cut-outs, 4 × Ø3.0 mm mounting holes, 4 × Ø6.0 mm access holes, 4 × Ø2.0 mm baseboard holes |
| **Hardware** → Sleeves ×4 | `sleeves` | OD 10 / ID 5.5 × 11 mm sleeves at the four cardinal positions |
| **Hardware** → Standoffs ×4 | `standoffs` | Simplified McMaster 93090A646 press-fit threaded standoff envelopes |
| **Hardware** → M3 inserts ×21 | `m3_inserts` | Simplified McMaster 95117A499 press-fit nut envelopes at the 21 covered grid holes |
| **Pixhawk 6X reference** → 6X module (REV8) | `pixhawk6x_module` | Official Holybro Pixhawk 6X module (case, PCB, PAB plugs, internals). Context only — not required by the Payload Standard |
| **Pixhawk 6X reference** → Standard Baseboard v2A (RC08) | `pab_baseboard_v2a` | Official Holybro baseboard housing, PCB and ports (side bracket detached so it does not hang through the plate); sits on the Avionics Plate for illustration |

Controls: orbit/zoom, `3/4 Top`, `3/4 Bottom`, `Top`, `Front`, `Side`, `Fit`, `Reset`, `PNG`, `Full`; **Explode Avionics Plate** slider (lifts the Avionics Plate, and the 6X model sitting on it, up to 42 mm); **Layers** popover for per-part visibility and Solo; click any part for its inspector card with dimensions and links.

### Pixhawk 6X reference model

The `Pixhawk 6X reference` group comes from [`viterbo-hawkworks/pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference). Its GLB is derived from `pixhawk-6x-reference/models/pixhawk6x_basev2a.glb` (official Holybro `pixhawk6x-REV8-basev2-A-rc08.stp`, converted there for the web). [`../tools/prepare_pixhawk6x_reference_glb.py`](../tools/prepare_pixhawk6x_reference_glb.py) rotates it +90° about Y, shifts it +3 mm in Z so the 6X module's four mounting holes line up with the Avionics Plate's Ø6 access holes, lifts it +19.8 mm in Y so the baseboard sits just above the Avionics Plate top face, and detaches the long side bracket.

Placement is **illustrative, not a fit check**: the baseboard's own mounting holes, standoffs, exact baseboard revision and hardware interference have not been verified. Toggle the group off in **Layers** to inspect the Payload Standard parts on their own.

## How the model was made

| Path | Purpose |
|---|---|
| [`../tools/generate_viewer_model.py`](../tools/generate_viewer_model.py) | Reads the build123d CAD package, tessellates each part, assigns materials/node groups and writes an indexed GLB (Y-up, metres) |
| [`../models/payload_standard.glb`](../models/payload_standard.glb) | Committed model: ~1.17 MB, 24,428 triangles, 8 nodes |
| [`../models/pixhawk6x_reference.glb`](../models/pixhawk6x_reference.glb) | Pixhawk 6X reference GLB derived from `pixhawk-6x-reference` (official Holybro 6X REV8 + Standard Baseboard v2A RC08), placed on the Avionics Plate (5.35 MB) |
| [`../tools/prepare_pixhawk6x_reference_glb.py`](../tools/prepare_pixhawk6x_reference_glb.py) | Rebuilds the transformed 6X reference GLB from a sibling `pixhawk-6x-reference` checkout |
| [`../viewer.json`](../viewer.json) | Manifest for the shared viewer: page text, HawkWorks `brand` override, groups/layers (including optional Pixhawk 6X reference), explode settings, inspector cards, output paths |
| [`index.html`](index.html), [`../exports/payload-standard-viewer.html`](../exports/payload-standard-viewer.html) | Built single-file pages (about 1.7 MB; embed GLB, CSS and JS) |
| [`assets/hawkw-wordmark-white.svg`](assets/hawkw-wordmark-white.svg), [`assets/hawkw-favicon.svg`](assets/hawkw-favicon.svg) | HawkWorks masthead mark and favicon used through the manifest `brand` override |
| [`../.github/workflows/pages.yml`](../.github/workflows/pages.yml) | Calls the shared `FortneyManufacturingLLC/hardware-viewer/.github/workflows/pages.yml@main` reusable workflow to build and deploy `docs/` |

The viewer engine and builder live in [`FortneyManufacturingLLC/hardware-viewer`](https://github.com/FortneyManufacturingLLC/hardware-viewer). This repo carries only the manifest, GLB and HawkWorks brand SVGs — no viewer fork.

### Rebuild

```powershell
# 1. GLB from the build123d model (build123d >= 0.15 + pygltflib)
python tools/generate_viewer_model.py

# 1b. Optional: rebuild the Pixhawk 6X reference layer from a sibling pixhawk-6x-reference checkout
python tools/prepare_pixhawk6x_reference_glb.py

# 2. Validate and build the single-file viewer from a sibling hardware-viewer checkout
python ..\..\hardware-viewer\tools\build_viewer.py viewer.json --check
python ..\..\hardware-viewer\tools\build_viewer.py viewer.json
```

The model is tessellated for web display; hardware standoffs and inserts are simplified envelopes without threads, and the implied top M3 screws are not modelled. Colours are HawkWorks' own. Treat the viewer as a visual/assembly reference, not as dimensional or fabrication data.

## Licensing

- Embedded viewer code in `docs/index.html` and `exports/payload-standard-viewer.html`: **GPL-3.0-only**, from [`FortneyManufacturingLLC/hardware-viewer`](https://github.com/FortneyManufacturingLLC/hardware-viewer) (license text: [`../LICENSES/GPL-3.0-only.txt`](../LICENSES/GPL-3.0-only.txt)).
- `viewer.json`, `models/payload_standard.glb`, generator and docs: first-party HawkWorks work.
- **Pixhawk 6X reference model** (`models/pixhawk6x_reference.glb`): derived from the official Holybro CAD conversion in [`viterbo-hawkworks/pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference). Holybro's CAD download carries no license statement; it is used as reference at the interim custodian's discretion and will be removed on request — see the [rights review](https://github.com/viterbo-hawkworks/pixhawk-6x-reference/blob/main/docs/rights.md). Not affiliated with or endorsed by Holybro.
- HawkWorks mark and favicon in `docs/assets/`: HawkWorks first-party marks.
