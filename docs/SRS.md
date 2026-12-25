<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Compact SRS (org extension) following Fortney Manufacturing engineering-standards. -->

# HAWK WORKS Payload Standard System Requirements Specification (SRS)

*(Status: Draft)*

**Version:** 0.1.0
**Authors:** Jon Fortney
**Reviewers:** HAWK WORKS / Fortney Manufacturing Systems Engineering
**Created:** 2026-12-25
**Last Updated:** 2026-12-25

> **Compact profile:** single-file format from the Fortney Manufacturing
> [engineering-standards](https://github.com/FortneyManufacturingLLC/engineering-standards)
> org extension, used for a mechanical standard plus its small CAD tooling package. It
> shares the requirement table, IDs, verification and change-log conventions of the full
> SRS workspace.

## At a glance

| Item | Summary |
|---|---|
| Status | Draft — geometry verified in CAD (7 automated tests pass); physical-hardware verification planned |
| Baseline | Payload Standard v1.3 (2026-12-25), derived from the original Fusion 360 export (corrected 02:31) |
| Requirements | 16 requirements (`R-PAY-001`..`012`, `R-SW-001`..`003`, `R-DOC-001`) in one canonical table |
| Verification | Analysis / Inspection / Test records linked below; no waivers |
| Source export | [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/) |

## On this page

- [Purpose & Scope](#1-purpose--scope)
- [Context & Constraints](#2-context--constraints)
- [Requirements](#3-requirements)
- [Acceptance Criteria & Verification](#4-acceptance-criteria--verification)
- [Constraints, Risks & Open Issues](#5-constraints-risks--open-issues)
- [Options & Decisions](#6-options--decisions)
- [Traceability & Conformance](#7-traceability--conformance)
- [Interfaces & Cross-Repo Links](#8-interfaces--cross-repo-links)
- [Hazard Trace](#9-hazard-trace)
- [Open Requirements](#10-open-requirements)
- [Change Log](#change-log)

---

## 1. Purpose & Scope

- **Purpose:** Define what a conforming HAWK WORKS payload interface and Avionics Plate must satisfy, so payloads, plates and bracket designs can be built by different students and still bolt onto the HW-610 / HW-620 / HW-630 aircraft (and later HAWK WORKS builds) without redesigning the interface each time.
- **In Scope:** Bottom Plate payload mounting grid; conditional Pixhawk 6X access holes; wire pass-throughs; Avionics Plate interface, outline and spacing; materials freedom; reference hardware; CAD model and delivered exports.
- **Out of Scope:** Pixhawk 6X electrical/pinout design; the unfinished KiCad carrier PCB ([`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate)); flight-control firmware; vehicle performance; manufacturing tolerances of the plates; the top plate reference drawing (not yet supplied); certification.

## 2. Context & Constraints

In year one of HAWK WORKS drones, two teams built HW-600 and HW-800 to different requirements, and the payload team ("Team Guppy") had to build for two different hardware setups. In year three, the systems-engineering drone section made a common payload standard a hard requirement so that a student can build a payload, build an Avionics Plate for it, test both on the bench, and mount both onto any HAWK WORKS drone in a few minutes.

**Baseline and reference files:**

- Original Fusion 360 files (corrected export 02:31, which added the two wire cut-outs to the Bottom Plate): [`../source/fusion-export-2026-12-25/`](../source/fusion-export-2026-12-25/)
- Specification and dimensions: [`../standard.md`](../standard.md)
- CAD package (build123d) and tests: [`../cad/`](../cad/) and [`../cad/tests/test_geometry.py`](../cad/tests/test_geometry.py)

**Constraints and context:**

- **C1:** Coordinate frame: origin at plate centre; +X across the reference 380 mm width; +Y across the reference 480 mm depth; +Z up from the Bottom Plate toward the Avionics Plate. All dimensions in millimetres.
- **C2:** Flight-controller agnostic. The reference build uses a Holybro Pixhawk 6X because it is well documented, but the standard does not require any flight controller; the carrier variant is not part of the standard.
- **C3:** The X-grid hole positions and 10 mm pitch are locked by three aircraft already built to them.
- **C4:** The four Ø6 mm holes at (±12.2, ±15.7) mm are an access/pass-through aid for moving a 6X between carriers; carriers are cheap, the 6X is not.
- **C5:** M3 press-fit inserts are recommended where a grid hole is covered by the Avionics Plate, because holding a nut under a mounted plate is impractical.
- **C6:** The Avionics Plate sits 11 mm above the Bottom Plate (z = 0) at four cardinal holes 100 mm from centre. How that spacing is achieved is up to the builder; the reference sleeve + press-fit standoff stack is one way.
- **C7:** Reference Bottom Plate is 380 × 480 × 3 mm carbon-fibre sheet (sheet size, not a fixed standard size; 3 mm is only the default). Avionics Plate material is unrestricted. Reference top plate is about 3 mm acrylic.
- **C8:** A top plate reference (same outline, 100 × 70 mm oval above the flight controller, about 30 mm above the Bottom Plate) exists in the creator's notes but its drawing has not been supplied to the repository; it is reference only.
- **C9:** The CAD package must reproduce the reference export geometry and expose mount helpers; checked-in exports are generated from it.
- **C10:** The SRS follows the Fortney Manufacturing compact profile; the SRS validator must pass locally and in CI.
- **Definitions:** **Bottom Plate** = the airframe's bottom carbon-fibre plate carrying the M3 grid. **Avionics Plate** = the separate plate built with a payload for its electronics, mounted 11 mm above the Bottom Plate. **X-grid** = points (±10k, ±10k) mm, k integer, 10 mm pitch along each axis, 14.142 mm between diagonal neighbours. **Covered hole** = a Bottom Plate grid hole lying under a mounted Avionics Plate.

**Reference implementation (informative, not normative):** the Fusion assembly contains a 380 × 480 × 3 mm Bottom Plate with 41 grid holes (centre plus (±10k, ±10k), k = 1..10): 21 inner holes with Ø4.2 × 1.5 mm counterbores, Ø3.0 mm through and McMaster 95117A499 M3 inserts; 20 outer plain Ø3.0 mm holes; four Ø5.4 mm standoff holes at the cardinal points; four Ø6.0 mm holes at (±12.2, ±15.7); oval 35 × 15 mm wire cut-out at (0, +80); rounded slot 50 × 20 mm R5 at (0, −55). The Avionics Plate is a rounded 45° diamond (R5 tips, 210 × 210 mm bbox, hole centres at ±100 mm on the axes), 3 mm thick at z = 11..14, with matching wire cut-outs, four Ø3.0 mm mounting holes, four Ø6.0 mm holes at (±12.2, ±15.7) and four Ø2.0 mm baseboard holes at (±21.5, −26) and (±21.5, +32). Four sleeves OD 10 / ID 5.5 × 11 mm and four McMaster 93090A646 press-fit threaded standoffs sit at the cardinal positions; four M3 screws through the Avionics Plate into the standoffs are implied but not modelled.

## 3. Requirements

> **Rule:** Priorities follow RFC-2119: **MUST / MUST NOT** = mandatory with a verification; **SHOULD / SHOULD NOT** = strong recommendation; **MAY** = optional. The Priority column is authoritative; summaries state the requirement without repeating the modal verb.

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|----|----------|----------|---------|----------------|-----------------------------|
| R-PAY-001 | MUST | Geometry | Bottom Plate carries M3-compatible payload mounting holes at every (±10k, ±10k) mm point of a 10 mm X-pattern grid, with 14.142 mm diagonal pitch between adjacent holes. | C1, C3; standard.md PAY-M-003 | I/T: measured hole centres in the STEP and build123d model equal (±10k, ±10k) within 0.01 mm; test count 41 points, 10 mm pitch, 21 insert + 20 outer zones |
| R-PAY-002 | MUST | Configuration | The X-grid coordinates and 10 mm pitch are fixed; shifted, rotated or alternate-pitch hole patterns do not conform. | C3; standard.md §2, PAY-M-003 | I: review of standard.md, dims.py and conformance rules against baseline v1.3 shows one grid definition and no alternate-pitch allowance |
| R-PAY-003 | MUST | Geometry | Bottom plates that may have a Pixhawk 6X above them include four Ø6.0 mm through holes at (±12.2, ±15.7) mm for tool access and fastener pass-through when moving the 6X between carriers. | C2, C4; standard.md PAY-M-007 | I: STEP/model cylindrical faces r = 3.0 mm at (+12.2, +15.7), (−12.2, +15.7), (+12.2, −15.7), (−12.2, −15.7) ±0.01 mm |
| R-PAY-004 | SHOULD | Geometry | Avionics Plates that may have a 6X on a baseboard above them include the same four Ø6.0 mm holes at (±12.2, ±15.7) mm; this does not apply when the Avionics Plate is itself the carrier/baseboard. | C2; standard.md AVP-M-007 | I: reference Avionics Plate STEP contains four r = 3.0 mm holes at the nominal centres; design review records whether the plate is itself the carrier |
| R-PAY-005 | SHOULD | Design | Grid holes covered above by an Avionics Plate provide an M3 thread or press-fit nut; reference uses 21 inner points k = 0..5 with Ø4.2 mm × 1.5 mm top seat, Ø3.0 mm through and McMaster 95117A499 inserts. | C5; standard.md PAY-M-004, PAY-S-004 | I: count 21 `M3 Press Fit Insert` bodies and measure seat diameters/depths (4.2 mm, 1.5 mm, 3.0 mm) in STEP and model |
| R-PAY-006 | MUST | Interface | Both plates provide aligned front and rear wire pass-throughs for cables between Avionics Plate and payload; reference shapes are oval 35 × 15 mm at (0, +80) and rounded slot 50 × 20 mm R5 at (0, −55). | C1; standard.md PAY-M-008/009, AVP-M-004/005 | I: measure cut-outs in both plates in STEP/model; centres, sizes and alignment equal nominal within 0.05 mm; test_geometry.py plate volumes confirm both cut-outs present |
| R-PAY-007 | MUST | Geometry | Avionics Plate mounts at four cardinal holes 100 mm from centre ((±100, 0), (0, ±100) mm) and its bottom face sits 11.0 mm above the Bottom Plate top face (z = 0). | C6; standard.md PAY-S-003, AVP-M-001/002/006 | I: STEP/model hole centres equal ±100 mm on axes; plate z range 11.0..14.0 mm; bbox 210 × 210 mm; test_geometry.py volume and bbox pass |
| R-PAY-008 | MAY | Design | The 11 mm spacing and Avionics Plate mounting may use any hardware; reference uses four sleeves OD 10 / ID 5.5 × 11 mm, McMaster 93090A646 press-fit standoffs and M3 screws. | C6; standard.md §6 | I: reference sleeve and standoff envelopes measured in model; test_geometry.py sleeve/standoff bbox and volume checks pass |
| R-PAY-009 | MUST | Interoperability | Conformance does not require a specific flight controller; the reference build's Holybro Pixhawk 6X is context only. | C2; standard.md §1–2 | D/I: review of standard.md requirements confirms no flight controller is mandatory |
| R-PAY-010 | MUST NOT | Mechanical | The standard does not require payload standoffs or a separate airframe interface; the Bottom Plate is the airframe bottom plate and payloads fasten directly to its M3 grid. | C1; standard.md §1–2 | D: review of standard.md §1–2 confirms no mandatory standoff or adapter; fastening length is left to the payload |
| R-PAY-011 | MAY | Materials | Avionics Plate material is unrestricted (any material); Bottom Plate reference uses carbon-fibre sheet (3 mm default) and reference top plate uses about 3 mm acrylic. | C7; standard.md §2, §8 | D: review of standard.md material clauses confirms no mandatory Avionics Plate material |
| R-PAY-012 | MAY | Reference design | Optional reference top plate uses the same outline, about 3 mm acrylic, a 100 × 70 mm oval above the flight controller and sits about 30 mm above the Bottom Plate; it is not a conformance requirement. | C8; standard.md §7 | I: reference drawing not supplied yet (planned); inspect drawing against these values when provided |
| R-SW-001 | MUST | CAD model | The cad/ build123d package reproduces the reference Bottom Plate (541,330.29 mm³) and Avionics Plate (64,086.68 mm³) volumes within 0.01% and the documented bounding boxes. | C9; standard.md §4–5 | T: pytest cad/tests/test_geometry.py passes 7 tests; volume relative error measured < 1e-5 |
| R-SW-002 | MUST | Tooling | The package exposes standard_points(kind) with 41 grid points split 21 insert / 20 outer, and mount_plate() supporting circle, rectangle or polygon outlines with bolt and extra through holes. | C9; README "Make a payload mount", cad/README.md | T: pytest cad/tests/test_geometry.py covers point filters and circle/polygon mount plates with holes cut |
| R-SW-003 | MUST | Deliverables | The CLI exports STEP and STL parts, a labeled assembly STEP and standard_points.csv from the build123d model; checked-in exports/ files match the current model. | C9; exports/README.md | T: run python -m viterbo_payload_standard build --out exports; verify files exist and assembly STEP contains Bottom Plate and Avionics Plate product labels |
| R-DOC-001 | MUST | Documentation | standard.md, dims.py and tests record the same dimensions and classify each item as required or reference; the version is v1.3 or later and CHANGELOG.md matches. | C9, C10; standard.md, CHANGELOG.md | I: SRS validator passes on this file; version and cross-links checked; test_geometry.py passes |

### 3.1 Requirement Sources & Rationale

| Req ID | Source (issue/discussion/standard) | Rationale (one line) |
|---|---|---|
| R-PAY-001 | standard.md PAY-M-003; C1, C3 | The X-grid is the core reusable interface; arbitrary 10 mm spacing scales from 20 mm to 200 mm patterns. |
| R-PAY-002 | standard.md §2; C3 | Three drones were already built to this grid; changing it would orphan existing hardware. |
| R-PAY-003 | standard.md PAY-M-007; C2, C4 | Moves the expensive 6X between inexpensive carriers and gives tool access through the airframe bottom plate. |
| R-PAY-004 | standard.md AVP-M-007; C2 | Extends the same access where a 6X sits on a baseboard above the Avionics Plate, but not when the plate is the carrier. |
| R-PAY-005 | standard.md PAY-M-004, PAY-S-004; C5 | Avoids holding a loose nut under a mounted Avionics Plate. |
| R-PAY-006 | standard.md PAY-M-008/009, AVP-M-004/005 | Front/rear aligned pass-throughs let cables between electronics and payload be a standard length on any frame. |
| R-PAY-007 | standard.md PAY-S-003, AVP-M-001/002/006; C6 | Fixes the four cardinal mounting positions and raises the electronics plate above the airframe bottom plate. |
| R-PAY-008 | standard.md §6; C6 | Spacing is the requirement; press-fit standoffs and sleeves are a reference way to achieve it. |
| R-PAY-009 | standard.md §1–2; C2 | Keeps the standard usable with any flight controller, not tied to the reference Holybro Pixhawk 6X. |
| R-PAY-010 | standard.md §1–2; C1 | The Bottom Plate is the airframe's own bottom plate; no extra adapter or payload standoffs are part of the standard. |
| R-PAY-011 | standard.md §2, §8; C7 | Leaves material choice to the builder; reference materials are only examples. |
| R-PAY-012 | standard.md §7; C8 | Records the optional top plate reference without making it a conformance gate. |
| R-SW-001 | cad/tests/test_geometry.py; C9 | Keeps the parametric model tied to the original STEP volumes so edits cannot drift silently. |
| R-SW-002 | cad/src/viterbo_payload_standard/mounts.py | Gives students and agents a direct way to build mounts against the standard grid. |
| R-SW-003 | cad/src/viterbo_payload_standard/cli.py | Makes the model usable without running Python by providing STEP/STL/CSV files. |
| R-DOC-001 | standard.md, CHANGELOG.md; C9, C10 | Keeps the written standard, CAD constants and evidence consistent and machine-validated. |

## 4. Acceptance Criteria & Verification

Verification types: **I** inspection/measurement of the STEP or CAD model, **T** automated test, **D** document review. Geometry requirements are verified for the reference design in CAD and the archived STEP export; no physical plate or hardware has been measured yet, so physical verification remains open.

### 4.1 Verification map

| Req ID | Verification Type | Artifact / Location | Pass/Fail Threshold |
|---|---|---|---|
| R-PAY-001 | Inspection / Test | `source/.../Viterbo Payload Standard.step`; `cad/src/viterbo_payload_standard/dims.py`; `cad/tests/test_geometry.py` | 41 grid points at (±10k, ±10k), pitch 10.000 mm, diagonal 14.142 mm, ±0.01 mm |
| R-PAY-002 | Inspection | `standard.md` §2; `cad/src/viterbo_payload_standard/dims.py` | Single grid definition; no alternate-pitch option in the standard |
| R-PAY-003 | Inspection | `source/.../Viterbo Payload Standard.step`; `cad/src/viterbo_payload_standard/parts.py` | Four Ø6.000 mm holes at the nominal centres, ±0.01 mm |
| R-PAY-004 | Inspection | `exports/avionics_plate.step`; `cad/src/viterbo_payload_standard/dims.py` | Four Ø6.000 mm holes at (±12.2, ±15.7) mm in the Avionics Plate, ±0.01 mm |
| R-PAY-005 | Inspection | `exports/viterbo_payload_standard_assembly.step`; `cad/src/viterbo_payload_standard/dims.py` | 21 insert bodies; seat Ø4.2 mm × 1.5 mm deep and Ø3.0 mm through, ±0.05 mm |
| R-PAY-006 | Inspection / Test | STEP and both model plates; `cad/tests/test_geometry.py` | Oval 35 × 15 mm at (0, +80); rounded slot 50 × 20 mm R5 at (0, −55); aligned in plan ±0.05 mm; plate volumes match |
| R-PAY-007 | Inspection / Test | STEP and model; `cad/tests/test_geometry.py` | Cardinal hole centres ±100.000 mm; z bottom 11.000 mm, top 14.000 mm; bbox 210 × 210 mm, ±0.01 mm |
| R-PAY-008 | Inspection / Test | STEP; `cad/tests/test_geometry.py` | Sleeve OD 10.0 / ID 5.5 × 11.0 mm; standoff body Ø5.4 mm; test values pass |
| R-PAY-009 | Document review | `standard.md` §1–2 | No flight controller named as mandatory |
| R-PAY-010 | Document review | `standard.md` §1–2 | No mandatory payload standoff or airframe adapter requirement |
| R-PAY-011 | Document review | `standard.md` §2, §8 | No mandatory Avionics Plate material; reference materials identified as examples |
| R-PAY-012 | Inspection (planned) | Top plate reference drawing (not yet in repo) | Drawing shows same outline, 100 × 70 mm oval, about 30 mm above Bottom Plate, about 3 mm acrylic |
| R-SW-001 | Test | `cad/tests/test_geometry.py` | 7 tests pass; volume relative error < 0.01% |
| R-SW-002 | Test | `cad/tests/test_geometry.py` | Point counts 41/21/20; mount plate volumes equal analytic expectation within 0.1% |
| R-SW-003 | Test | `exports/`; CLI command in `cad/README.md` | All listed files present; assembly STEP contains Bottom Plate and Avionics Plate labels |
| R-DOC-001 | Inspection | `docs/SRS.md`; `standard.md`; `CHANGELOG.md`; validator output | `validate_srs.py --profile compact docs/SRS.md` passes; version v1.3 or later |

### 4.2 Verification evidence & waivers

| Requirement ID | Priority | Verification | Evidence | Status | Waiver |
|---|---|---|---|---|---|
| `R-PAY-001` | MUST | I/T | STEP hole-centre extraction; `cad/src/viterbo_payload_standard/dims.py`; `cad/tests/test_geometry.py` | verified (CAD) | — |
| `R-PAY-002` | MUST | I | `standard.md` §2 required-vs-reference table; `docs/status.md` | verified | — |
| `R-PAY-003` | MUST | I | STEP faces r = 3.0 mm at (±12.2, ±15.7); `parts.py` | verified (CAD) | — |
| `R-PAY-004` | SHOULD | I | `exports/avionics_plate.step`; `dims.py` AvionicsPlateSpec.pattern6_points | verified (CAD) | — |
| `R-PAY-005` | SHOULD | I | 21 `M3 Press Fit Insert` bodies in STEP; `dims.py`; `exports/press_fit_insert_simplified.step` | verified (CAD) | — |
| `R-PAY-006` | MUST | I/T | STEP cut-outs; `cad/tests/test_geometry.py` plate volume/bbox checks pass | verified (CAD) | — |
| `R-PAY-007` | MUST | I/T | STEP z levels; `cad/tests/test_geometry.py` avionics plate bbox/volume pass | verified (CAD) | — |
| `R-PAY-008` | MAY | I/T | STEP sleeve/standoff geometry; `cad/tests/test_geometry.py::test_sleeve_and_hardware_envelopes` | verified (reference hardware) | — |
| `R-PAY-009` | MUST | D | `standard.md` §1–2 | verified | — |
| `R-PAY-010` | MUST NOT | D | `standard.md` §1–2 | verified | — |
| `R-PAY-011` | MAY | D | `standard.md` §2, §8 | verified | — |
| `R-PAY-012` | MAY | I | Top plate reference drawing not supplied yet | planned | — |
| `R-SW-001` | MUST | T | `cad/tests/test_geometry.py`: 7 passed; volumes 541,330.3 mm³ / 64,086.6 mm³ | verified | — |
| `R-SW-002` | MUST | T | `cad/tests/test_geometry.py`: point-filter and mount-plate tests pass | verified | — |
| `R-SW-003` | MUST | T | `exports/` regenerated with build123d CLI; assembly STEP labels checked | verified | — |
| `R-DOC-001` | MUST | I | Local `validate_srs.py --profile compact docs/SRS.md` pass; CI workflow in `.github/workflows/srs.yml` | verified (local) | — |

## 5. Constraints, Risks & Open Issues

- **Constraints:** dimensions in mm; origin at plate centre; grid positions locked; flight-controller agnostic; Avionics Plate material unrestricted; 11 mm spacing required with free hardware choice; no physical measurements yet.
- **Design considerations:** the grid was chosen to scale from small (20 × 20 mm) to large (200 × 200 mm) payload footprints with one rule; the diamond Avionics Plate leaves front/back/left/right room around the carrier; front and rear wire cut-outs allow standard cable lengths; 21 press-fit inserts cover the region hidden by the Avionics Plate.

| ID | Risk / Open Issue | Impact | Mitigation / Next Action | Owner |
|---|---|---|---|---|
| RISK-PAY-1 | No physical plate or hardware has been measured against the CAD model. | Medium | Measure a real plate and sleeve/standoff stack; record results in `docs/status.md` and update verification evidence. | HAWK WORKS |
| RISK-PAY-2 | Top plate reference drawing is not in the repo. | Low | Add the drawing when supplied; confirm "same outline" and mounting; keep reference-only status. | Jon Fortney / HAWK WORKS |
| RISK-PAY-3 | Plate material, finish and tolerances are not fixed (by design), so builders can make dimensional choices that cause fit problems. | Medium | Use the 11 mm spacing and cardinal hole positions as fixed checks; document actual material/finish/tolerance per build. | Builders |
| RISK-PAY-4 | Hole positions or spacing revised later would break the three existing drones. | High | Treat R-PAY-002 and R-PAY-007 as locked; any revision requires a new standard version and migration note. | HAWK WORKS |
| RISK-PAY-5 | Relationship between the mechanical Avionics Plate and the unfinished KiCad carrier PCB is unresolved until the KiCad files are uploaded. | Medium | Track in [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate); do not assume carrier shape or mounting until files are reviewed. | HAWK WORKS |

### 5.1 Open requirements / questions

| ID | Open requirement / question | Owner / next step |
|---|---|---|
| OPEN-PAY-1 | Provide and review the top plate reference drawing (same outline, 100 × 70 mm oval, about 30 mm above Bottom Plate). | Jon Fortney / HAWK WORKS |
| OPEN-PAY-2 | Measure a physical Bottom Plate and Avionics Plate against the model when hardware is available. | HAWK WORKS |
| OPEN-PAY-3 | Record any electrical/grounding requirements for the plates if they become relevant. | HAWK WORKS |
| OPEN-PAY-4 | Confirm how the KiCad carrier PCB relates to the mechanical Avionics Plate once its files are uploaded. | HAWK WORKS |

## 6. Options & Decisions

| Option ID | Status | Summary | Decision / ADR |
|---|---|---|---|
| PAY-O1 | Accepted baseline | Shared M3 X-pattern on a 10 mm grid with locked hole positions; as many holes as fit the frame. | Selected (R-PAY-001, R-PAY-002); baseline v1.3 |
| PAY-O2 | Rejected | Per-drone or per-payload custom hole layouts. | Rejected: caused the year-one payload team to build for two different hardware setups |
| PAY-O3 | Rejected | Unlocked or adjustable grid positions. | Rejected: three drones already built to the grid; changes break existing hardware |
| PAY-O4 | Accepted baseline | Separate Avionics Plate held 11 mm above the Bottom Plate on four cardinal mounts. | Selected (R-PAY-007, R-PAY-008); diamond reference shape, any material (R-PAY-011) |
| PAY-O5 | Not selected | Integrate avionics directly on the Bottom Plate only, without a dedicated Avionics Plate. | Not selected: a dedicated plate lets a payload and its electronics be bench-tested together and mounted quickly |
| PAY-O6 | Not selected | Fix one material and manufacturing process for the Avionics Plate. | Not selected: material is left unrestricted (R-PAY-011) |

**Decision summary:** the standard keeps the reference geometry and requirements from Payload Standard v1.3. No formal ADR file is created in this initial SRS; decisions are the creator's baseline decisions recorded here and in [`../standard.md`](../standard.md). Future changes to locked geometry (R-PAY-002, R-PAY-007) or to the SRS should be recorded as ADRs.

## 7. Traceability & Conformance

- **Traceability:** every requirement above maps to a verification method, evidence row, and option in the table below.
- **Conformance:** an implementation conforms when all MUST requirements are verified, all SHOULD requirements are met or explicitly waived with justification, and no MUST NOT requirement is violated. MAY requirements are optional; omitting them does not break conformance.

| Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation Reference |
|---|---|---|---|---|
| R-PAY-001 | PAY-O1 | SRS §6 decision summary | `cad/tests/test_geometry.py`; `source/.../Viterbo Payload Standard.step` | `cad/src/viterbo_payload_standard/dims.py`; `parts.py` |
| R-PAY-002 | PAY-O1, PAY-O3 | SRS §6 decision summary | `standard.md` §2; `docs/status.md` | `cad/src/viterbo_payload_standard/dims.py` |
| R-PAY-003 | PAY-O1, PAY-O4 | SRS §6 decision summary | STEP faces in `source/`; `exports/` | `cad/src/viterbo_payload_standard/dims.py`; `parts.py` |
| R-PAY-004 | PAY-O4 | SRS §6 decision summary | `exports/avionics_plate.step` | `cad/src/viterbo_payload_standard/dims.py` |
| R-PAY-005 | PAY-O4 | SRS §6 decision summary | STEP `M3 Press Fit Insert` bodies; `exports/viterbo_payload_standard_assembly.step` | `cad/src/viterbo_payload_standard/dims.py`; `parts.py` |
| R-PAY-006 | PAY-O4 | SRS §6 decision summary | `cad/tests/test_geometry.py`; `docs/images/assembly_top.png` | `cad/src/viterbo_payload_standard/parts.py` |
| R-PAY-007 | PAY-O4 | SRS §6 decision summary | `cad/tests/test_geometry.py`; `docs/images/assembly_elevation.png` | `cad/src/viterbo_payload_standard/dims.py`; `parts.py` |
| R-PAY-008 | PAY-O4 | SRS §6 decision summary | `cad/tests/test_geometry.py::test_sleeve_and_hardware_envelopes` | `cad/src/viterbo_payload_standard/parts.py` |
| R-PAY-009 | PAY-O1, PAY-O4 | SRS §6 decision summary | `standard.md` §1–2 | `standard.md` |
| R-PAY-010 | PAY-O1 | SRS §6 decision summary | `standard.md` §1–2 | `standard.md` |
| R-PAY-011 | PAY-O6 | SRS §6 decision summary | `standard.md` §2, §8 | `standard.md` |
| R-PAY-012 | PAY-O4 | SRS §6 decision summary | Top plate drawing (pending) | `standard.md` §7 |
| R-SW-001 | PAY-O1 | SRS §6 decision summary | `cad/tests/test_geometry.py` | `cad/src/viterbo_payload_standard/parts.py` |
| R-SW-002 | PAY-O1 | SRS §6 decision summary | `cad/tests/test_geometry.py` | `cad/src/viterbo_payload_standard/mounts.py` |
| R-SW-003 | PAY-O1 | SRS §6 decision summary | `exports/`; `cad/README.md` | `cad/src/viterbo_payload_standard/cli.py` |
| R-DOC-001 | PAY-O1 | SRS §6 decision summary | `docs/SRS.md`; `.github/workflows/srs.yml` | `standard.md`; `CHANGELOG.md` |

## 8. Interfaces & Cross-Repo Links

| Interface / counterpart | Direction | Contract / requirement IDs | Counterpart repo/doc | Status / notes |
|---|---|---|---|---|
| Payload-to-airframe mechanical mount | provides | R-PAY-001, R-PAY-002, R-PAY-010 | `hw-61x/hw-610`, `hw-62x/hw-620`, `hw-63x/hw-630` READMEs (this org) | Reference geometry documented; physical check planned |
| Avionics Plate-to-Bottom Plate stack | provides | R-PAY-007, R-PAY-008 | `standard.md` §6; `exports/viterbo_payload_standard_assembly.step` | Reference stack in CAD verified |
| KiCad carrier PCB | consumes / constrains | R-PAY-003, R-PAY-004 | [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) | KiCad files not uploaded; interface relation open (OPEN-PAY-4) |
| CAD package and mount helper | provides | R-SW-001, R-SW-002, R-SW-003 | `cad/README.md`; `cad/AGENTS.md` | Verified by pytest |
| Engineering standards / SRS rules | follows | R-DOC-001 | [FortneyManufacturingLLC/engineering-standards](https://github.com/FortneyManufacturingLLC/engineering-standards) | Compact profile; validator + CI workflow |

## 9. Hazard Trace

Informative only; the standard is not a safety-certified document.

| Hazard ID | Hazard / failure mode | Requirement(s) | Mitigation | Verification / evidence | Status |
|---|---|---|---|---|---|
| HAZ-PAY-1 | Wrong fastener length on payload grid holes loosens payload or damages plate. | R-PAY-010 | Fastener length chosen for the payload; no standoff prescribed; inspect before flight. | Design review / build check (planned) | planned |
| HAZ-PAY-2 | Loose nut spins under a mounted Avionics Plate where a covered hole lacks an insert. | R-PAY-005 | Recommend M3 press-fit nuts in covered holes (reference: 21 inserts). | STEP insert count / CAD inspection | verified in reference CAD |
| HAZ-PAY-3 | Wires chafe or become too short for a frame because cable cut-outs differ between plates. | R-PAY-006 | Aligned front and rear wire cut-outs in both plates; standard cable length. | STEP cut-out alignment / model volume test | verified in reference CAD |

## 10. Open Requirements

Open items are tracked in §5.1 and repeated here as open requirements. No requirement is waived.

| ID | Open requirement / question | Owner / next step |
|---|---|---|
| OPEN-PAY-1 | Top plate reference drawing: supply and confirm outline/oval/mounting. | Jon Fortney / HAWK WORKS |
| OPEN-PAY-2 | Physical measurement of plates and stack against the model. | HAWK WORKS |
| OPEN-PAY-3 | Electrical or grounding requirements for plates (if any). | HAWK WORKS |
| OPEN-PAY-4 | KiCad carrier PCB relation to mechanical Avionics Plate. | HAWK WORKS |

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-25 | Initial compact SRS for Payload Standard v1.3; covers 16 requirements, options, verification map, traceability, hazards, risks and open items. | Jon Fortney | |

---

**Read next:** [`../standard.md`](../standard.md) · [`../cad/README.md`](../cad/README.md) · [`../docs/status.md`](../docs/status.md) · [Fortney Manufacturing engineering-standards](https://github.com/FortneyManufacturingLLC/engineering-standards)
