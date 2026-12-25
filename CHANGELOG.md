# Changelog

## [draft-1] — 2026-12-25

- Recovered full geometry from the corrected Fusion 360 export (02:31) — original `.step`, `.f3z`, `.zip` archived under `source/fusion-export-2026-12-25/`.
- Wrote recovered requirements into `standard.md`:
  - Bottom Plate 380 × 480 × 3 mm with 41-point diagonal grid (21 inner M3 press-fit nut seats, 20 outer Ø3.0 holes), 4 × Ø5.4 standoff holes, 4 × Ø6.0 centre holes, and two connector cut-outs (ellipse 35 × 15 at (0,+80); rounded slot 50 × 20 R5 at (0,−55)).
  - Sleeve/spacer OD 10 / ID 5.5 × 11 at four cardinal positions; McMaster 93090A646 standoffs; McMaster 95117A499 M3 press-fit nuts.
- Added CadQuery package `cad/` (`viterbo_payload_standard`) with parametric parts, point/mount helpers, tests, example payload puck.
- Added schematic drawings under `docs/images/` and generated exports under `exports/`.
- Corrected export adds the two connector cut-outs to the Bottom Plate (the 02:16 export lacked them).

## [draft-0] — 2026-12-25

- Repository created as a recovery stub.
- Added skeleton `standard.md`, recovery plan, provenance.
- No requirements recovered yet.
