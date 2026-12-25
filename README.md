# HawkWorks Payload Standard

**Status: DRAFT — recovery stub. Not a usable specification.**

No requirements from the original standard have been recovered yet, so **nothing in this repository is complete, verified, or safe to design to**. Do not cut, print, wire, or buy payload hardware based on this repo.

## What this standard is

The third-year HW-6XX project (which produced **HW-610**, **HW-620**, and **HW-630**) introduced a new **payload standard**. It is the interface contract between a HawkWorks aircraft and its payload: what a payload may assume about the aircraft, and what the aircraft may assume about a payload.

## Current state

- [x] Repository created as a place for the standard (2026-12-25)
- [ ] Original standard text, drawing, or slides recovered
- [ ] Requirements reconstructed from the aircraft and payload hardware
- [ ] Reviewed against built examples (HW-610/620/630)
- [ ] Ratified and tagged `v1.0`

Until the boxes above are checked, treat this repository as an empty file folder with labels on it.

## What you will find here

| File | Contents |
|---|---|
| [`standard.md`](standard.md) | The standard itself — currently a skeleton listing what must be defined |
| [`docs/recovery-plan.md`](docs/recovery-plan.md) | Where the missing information might be and how to turn it into a ratified standard |
| [`docs/provenance.md`](docs/provenance.md) | Where current content came from |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

## How to help

If you have the original payload standard, payload drawings, payload hardware, slides, or remember how it worked: open an issue or see the [recovery plan](docs/recovery-plan.md). This repository is part of the [Viterbo HawkWorks](https://github.com/viterbo-hawkworks) organization; start at the [HawkWorks Handbook](https://github.com/viterbo-hawkworks/hawkworks-handbook) for the program context.

## Related repositories

- [`avionics-plate-standard`](https://github.com/viterbo-hawkworks/avionics-plate-standard) — the companion standard introduced by the same project
- [`avionics-plate`](https://github.com/viterbo-hawkworks/avionics-plate) — the unfinished Pixhawk 6X carrier / avionics plate PCB
- [`hw-610`](https://github.com/viterbo-hawkworks/hw-610), [`hw-620`](https://github.com/viterbo-hawkworks/hw-620), [`hw-630`](https://github.com/viterbo-hawkworks/hw-630) — the aircraft built to these standards
