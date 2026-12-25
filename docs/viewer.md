# 3D viewer

Live: <https://viterbo-hawkworks.github.io/payload-standard/>

Offline: [`../exports/payload-standard-viewer.html`](../exports/payload-standard-viewer.html) (one file; no network needed).

![Payload Standard 3D viewer](images/viewer-hero.png)

## What it shows

| Layer | GLB node | Geometry |
|---|---|---|
| **Plates** → Bottom Plate | `bottom_plate` | 380 × 480 × 3 mm reference plate: 41-point X-grid, 21 M3 insert seats, 20 outer Ø3.0 mm holes, four Ø5.4 mm standoff holes, four Ø6.0 mm access holes, oval and rounded-slot wire cut-outs |
| **Plates** → Avionics Plate | `avionics_plate` | Rounded 45° diamond, 210 × 210 mm reference, 11 mm above the Bottom Plate; matching wire cut-outs, 4 × Ø3.0 mm mounting holes, 4 × Ø6.0 mm access holes, 4 × Ø2.0 mm baseboard holes |
| **Hardware** → Sleeves ×4 | `sleeves` | OD 10 / ID 5.5 × 11 mm sleeves at the four cardinal positions |
| **Hardware** → Standoffs ×4 | `standoffs` | Simplified McMaster 93090A646 press-fit threaded standoff envelopes |
| **Hardware** → M3 inserts ×21 | `m3_inserts` | Simplified McMaster 95117A499 press-fit nut envelopes at the 21 covered grid holes |
| **Pixhawk 6X reference** → 6X module (REV8) | `pixhawk6x_module` | Holybro Pixhawk 6X module (case, PCB, PAB plugs, internals). Context only; not required by the Payload Standard |
| **Pixhawk 6X reference** → Standard Baseboard v2A (RC08) | `pab_baseboard_v2a` | Holybro baseboard housing, PCB and ports. The side bracket is removed so it does not pass through the plate |

Controls: orbit and zoom; `3/4 Top`, `3/4 Bottom`, `Top`, `Front`, `Side`, `Fit`, `Reset`, `PNG`, `Full`; **Explode Avionics Plate** slider (up to 42 mm, lifting the Avionics Plate and anything on it); **Layers** for visibility and Solo; click a part to inspect it.

### Pixhawk 6X reference layer

`models/pixhawk6x_reference.glb` contains the official Holybro Pixhawk 6X module (REV8) and Standard Baseboard v2A (RC08) from [`pixhawk-6x-reference`](https://github.com/viterbo-hawkworks/pixhawk-6x-reference). It is rotated −90° about Y and shifted +19.8 mm in Y and −3 mm in Z so the module's mounting pattern lines up with the Avionics Plate's Ø6 access holes. The long side bracket is removed.

The placement is illustrative, not a fit check. The baseboard mounting holes, standoffs, hardware clearance, and exact baseboard revision have not been verified. Hide the group in **Layers** to inspect the standard parts alone.

## Files

| Path | Purpose |
|---|---|
| [`../tools/generate_viewer_model.py`](../tools/generate_viewer_model.py) | Builds `payload_standard.glb` from the build123d package (Y-up, metres) |
| [`../models/payload_standard.glb`](../models/payload_standard.glb) | Payload Standard model: 1.17 MB, 24,428 triangles, 8 nodes |
| [`../models/pixhawk6x_reference.glb`](../models/pixhawk6x_reference.glb) | Pixhawk 6X and Standard Baseboard reference layer: 5.37 MB |
| [`../tools/prepare_pixhawk6x_reference_glb.py`](../tools/prepare_pixhawk6x_reference_glb.py) | Preparer for the 6X reference layer. It still expects the older combined `pixhawk6x_basev2a.glb` and needs updating for the split module/baseboard GLBs in `pixhawk-6x-reference` |
| [`../viewer.json`](../viewer.json) | Viewer manifest: page text, brand override, layers, explode, inspector cards, outputs |
| [`index.html`](index.html), [`../exports/payload-standard-viewer.html`](../exports/payload-standard-viewer.html) | Built viewer (about 8.9 MB; both GLBs, CSS and JS embedded) |
| [`../assets/brand/`](../assets/brand/) | Banners, lockups, V-Hawk mascot, viewer wordmark and favicon, Viterbo signatures |
| [`../.github/workflows/pages.yml`](../.github/workflows/pages.yml) | Calls the shared `FortneyManufacturingLLC/hardware-viewer/.github/workflows/pages.yml@main` workflow |

The viewer engine is [`FortneyManufacturingLLC/hardware-viewer`](https://github.com/FortneyManufacturingLLC/hardware-viewer). This repo carries only the manifest, models, and brand SVGs.

### Branding

`viewer.json` sets `brand.wordmark`, `brand.favicon`, `brand.wordmark_width` and `brand.theme`; the builder turns the theme into CSS custom properties. Palette and usage rules are in the [HAWK WORKS brand guide](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md#3d-viewers).

### Rebuild

```powershell
# Payload Standard GLB
python tools/generate_viewer_model.py

# Validate and build the viewer (from a sibling hardware-viewer checkout)
python ..\..\hardware-viewer\tools\build_viewer.py viewer.json --check
python ..\..\hardware-viewer\tools\build_viewer.py viewer.json
```

Standoffs and inserts are simplified envelopes without threads, and the top M3 screws are not modelled. Use the viewer for assembly context, not dimensions or fabrication.

## Licensing

- Viewer code embedded in `docs/index.html` and `exports/payload-standard-viewer.html`: GPL-3.0-only, unmodified from [`FortneyManufacturingLLC/hardware-viewer`](https://github.com/FortneyManufacturingLLC/hardware-viewer). License text: [`../LICENSES/GPL-3.0-only.txt`](../LICENSES/GPL-3.0-only.txt).
- `viewer.json`, `models/payload_standard.glb`, generator and docs: first-party HAWK WORKS work, no license chosen yet.
- `models/pixhawk6x_reference.glb`: derived from Holybro CAD in `pixhawk-6x-reference`. Holybro's download has no license statement; it is used at the interim custodian's discretion and will be removed on request. See the [rights review](https://github.com/viterbo-hawkworks/pixhawk-6x-reference/blob/main/docs/rights.md). Not affiliated with or endorsed by Holybro.
- Brand assets in `assets/brand/`: Viterbo University and HAWK WORKS trademarks, not open licensed. See [Trademarks and permissions](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/brand.md#trademarks-and-permissions).
