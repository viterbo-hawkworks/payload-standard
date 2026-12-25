# Recovery Plan — Payload Standard

This standard exists in memory only right now. The job is to find the original, or reconstruct it from the built hardware, and then ratify it as a real document.

## 1. Search for original sources

- [ ] Original standard document / drawing / presentation (Viterbo course files, Google Drive, email attachments)
- [ ] HW-610 / HW-620 / HW-630 design reports and presentations
- [ ] Payload design files or payload hardware, if a payload was built
- [ ] CAD models and drawings of the aircraft showing the payload mount
- [ ] Photos of the payload area on each aircraft
- [ ] The physical aircraft and any prototype plates

## 2. Recover facts area by area

For every number or rule, record where it came from (document, measured part, interview) in [`provenance.md`](provenance.md).

- **Mechanical:** measure the actual mounting interface on each built aircraft; photograph it; note hole size/spacing, plate thickness, material, fastener type, orientation, clearances. Compare across HW-610, HW-620, and HW-630 — differences may be team-specific or allowed by the standard.
- **Electrical:** trace/inspect the payload connector(s) and power source; identify the connector part numbers; measure rails if safe and documented; write down pinouts from harnesses or labels, not guesses.
- **Data:** identify which signals reach the payload connector and what protocol/firmware was used (Pixhawk 6X configuration, parameters, companion scripts).
- **Environmental / verification:** check reports, slides, and flight logs for stated limits and test criteria.
- **Scope:** confirm whether one standard covered all three aircraft as a shared brief, and whether it was ever revised.

## 3. Draft, review, ratify

1. Fill in `standard.md` with **Proposed** requirements and mark their sources.
2. Have at least one original team member and the current HawkWorks advisor/students review it.
3. Resolve conflicts between aircraft (is the difference intentional or a deviation?).
4. Replace "Proposed" with ratified text, update `CHANGELOG.md`, tag `v1.0`.

## Questions for original team members

- What problem was the new payload standard solving compared with how payloads were mounted before?
- Was there a physical payload plate or bolt pattern everyone had to use?
- What electrical/data connector did payloads plug into, and what signals were on it?
- How was a payload supposed to be verified before flight?
- Were the three teams' payload interfaces identical, or did the standard only set certain constraints?

## What not to do

- Do not fill in numbers from general hexacopter practice and present them as the HawkWorks standard.
- Do not delete a statement because it is uncertain — mark it **TBC** and note what would settle it.
