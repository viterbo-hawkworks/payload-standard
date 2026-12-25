# Status

## In the repo

- Original Fusion 360 project (`.f3z`), STEP (`.step`), and Inventor-format archive (`.zip`) — untouched, in [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/). The 02:31 export includes the two wire cut-outs in the Bottom Plate; the earlier 02:16 export did not.
- Specification in [`../standard.md`](../standard.md): required items, reference geometry, and hardware.
- Requirements SRS in [`SRS.md`](SRS.md): compact Fortney Manufacturing engineering-standards profile, validated with 0 errors / 0 warnings, CI in `.github/workflows/srs.yml`.
- build123d package in [`../cad/`](../cad/): both plates, sleeves, simplified standoff/insert envelopes, mount helper, tests and an example.
- Shared FortneyMFG hardware viewer with the Viterbo HAWK WORKS brand override and theme: manifest `viewer.json`, GLB `models/payload_standard.glb`, optional Pixhawk 6X reference layer `models/pixhawk6x_reference.glb` (official Holybro 6X + baseboard from `pixhawk-6x-reference`, illustrative placement), live page `docs/index.html`, offline copy `exports/payload-standard-viewer.html`; notes in [`viewer.md`](viewer.md), screenshot `images/viewer-hero.png`, brand assets in [`../assets/brand/`](../assets/brand/).
- Generated STEP/STL files and `standard_points.csv` in [`../exports/`](../exports/).
- Diagrams in [`images/`](images/).

## Still to sort out

- Top plate reference drawing — described (same outline, ~3 mm acrylic, 100 × 70 mm oval, 30 mm above bottom plate) but not in the repo yet. Reference only.
- Anything electrical or grounding-related, if it matters. Nothing was specified.
- Check key dimensions against real hardware when convenient.
- Avionics Plate material and tolerances are open by design: use what suits the build.
