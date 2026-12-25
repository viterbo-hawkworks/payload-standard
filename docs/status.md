# Status

## In the repo

- Original Fusion 360 exports in [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/): `.f3z`, `.step`, and Inventor-format `.zip`. The 02:31 export includes both Bottom Plate wire cut-outs; the earlier 02:16 export did not.
- Specification in [`../standard.md`](../standard.md).
- Requirements SRS in [`SRS.md`](SRS.md), validated with 0 errors and 0 warnings.
- build123d package in [`../cad/`](../cad/): plates, sleeves, simplified standoff and insert envelopes, mount helper, tests, example.
- Viewer: manifest `viewer.json`, model `models/payload_standard.glb`, optional 6X layer `models/pixhawk6x_reference.glb`, built page `docs/index.html`, offline copy `exports/payload-standard-viewer.html`. See [`viewer.md`](viewer.md).
- Generated STEP/STL files and `standard_points.csv` in [`../exports/`](../exports/).
- Diagrams in [`images/`](images/).

## Open

- Top plate reference drawing. Described as same outline, ~3 mm acrylic, 100 × 70 mm oval, 30 mm above the Bottom Plate; not supplied yet. Reference only.
- Electrical or grounding requirements, if any. None were specified.
- Check key dimensions against real hardware.
- Avionics Plate material and tolerances are open by design.
- `tools/prepare_pixhawk6x_reference_glb.py` needs updating for the split module/baseboard GLBs in `pixhawk-6x-reference`.
