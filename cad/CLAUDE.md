# CLAUDE.md

See [AGENTS.md](AGENTS.md) for how to work in this repository's CAD code and documentation.

Quick reminders:

- Read [`../standard.md`](../standard.md), [`https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md`](https://github.com/viterbo-hawkworks/avionics-plate-standard/blob/main/standard.md), and [`README.md`](README.md) first.
- Recovered dimensions live in [`src/viterbo_payload_standard/dims.py`](src/viterbo_payload_standard/dims.py); keep the defaults matching the Fusion 360 export and the geometry tests passing (`python -m pytest -q` from `cad/`).
- Typical job: "make a mount for a payload" → use `standard_points("hole")` and `mount_plate(...)`, then export STEP/STL.
- The corrected Fusion export includes the two connector cut-outs (ellipse 35×15 at (0,+80); rounded slot 50×20 R5 at (0,-55)) in **both** plates — do not remove them.
- Flag assumptions; do not present generated designs as flight-ready.
