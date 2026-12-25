# AGENTS.md — working in this repository's CAD

This file is for AI coding agents (Claude, etc.) and students who want to generate or modify Python CAD for the Viterbo HawkWorks Payload Standard.

## Read first

1. [`../standard.md`](../standard.md) — recovered Bottom Plate / payload interface requirements.
2. [`https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md`](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md) — recovered Avionics Plate requirements.
3. [`README.md`](README.md) — API and coordinate system (origin at plate centre, +Z up, mm).
4. [`src/viterbo_payload_standard/dims.py`](src/viterbo_payload_standard/dims.py) — the single source of truth for every recovered dimension.

## Environment

From `cad/`:

```powershell
python -m pip install -e .
python -m pytest -q
```

CadQuery 2.4+ (currently tested with 2.8.0 / OCP 7.9). Python 3.10+.

## Rules

- **Never change the recovered default dimensions in `dims.py` without updating the standard docs and tests.** The defaults reproduce the Fusion 360 STEP export:
  - Bottom Plate volume ≈ 541,330.29 mm³ (with connector cut-outs), bbox 380 × 480 × 3 at z = -3..0.
  - Avionics Plate volume ≈ 64,086.68 mm³, bbox 210 × 210 × 3 at z = 11..14.
- **Backwards-compatible helpers:** new mounts should call `mount_plate`, `standard_points`, and export helpers rather than hard-coding hole coordinates. Use `standard_points("hole")` for the 20 exposed outer M3 mounting holes; use `standard_points("insert")` for the 21 inner press-fit-nut points.
- **Mount plates default to z = 0..thickness**, sitting on top of the Bottom Plate. Remember the Avionics Plate bottom is at z = 11; if a mount extends under the Avionics Plate diamond (`|x| + |y| ≲ 107–112`), keep its top below z = 11 or design clearance around the sleeves at (±100, 0) and (0, ±100).
- **Do not claim a design is flight-ready or certified.** This is recovered educational documentation; flag assumptions and unresolved items in your output.
- **When adding a new design output**, put generated STEP/STL under `out/` (git-ignored) for experiments; put curated, reviewed outputs in `../exports/` and document them in the repo READMEs.
- **Record uncertainty** as a note/issue rather than inventing tolerances, materials, or fasteners.

## Typical task: "draw a mount for X"

1. Decide where on the Bottom Plate it attaches. Candidate points = `standard_points("hole")` (outer exposed pattern). Print them with `python -m viterbo_payload_standard points --kind hole`.
2. Choose an outline: circle/rectangle via `mount_plate(width=..., depth=..., center=...)` or a custom `outline_polygon`.
3. Pass the chosen standard point coordinates as `mount_points` (absolute coordinates, in mm, same frame as the plates).
4. Add the payload's own holes via `extra_holes=[(x, y, dia), ...]`.
5. Export with `export_step` / `export_stl`; add a short README or print summary with the design.
6. Run `python -m pytest -q` to make sure the standard model still matches the recovered geometry.

## Do not edit

- The untouched Fusion export files under `../source/fusion-export-2026-12-25/` (STEP, F3Z, ZIP) — originals are preserved for provenance.
- Recovered geometry values in `dims.py` unless there is documented evidence (e.g. a corrected export or physical measurement); add a changelog/provenance note if changed.
