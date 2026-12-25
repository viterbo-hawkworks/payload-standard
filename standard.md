# HawkWorks Payload Standard — draft 0 (recovery skeleton)

- **Document status:** DRAFT — skeleton only, no requirements recovered
- **Version:** none ratified (placeholder: `draft-0`)
- **Introduced by:** third-year HW-6XX project (HW-610 / HW-620 / HW-630)
- **Date started:** 2026-12-25

> **Warning:** This is a list of questions, not a standard. Every section below is to be recovered and verified before any version is tagged. Do not treat headings or examples as requirements.

## 1. Purpose and scope

To be recovered. Expected scope: defines how a payload mechanically and electrically attaches to, and exchanges data with, a HawkWorks aircraft; introduced with HW-610/620/630. Whether it was intended to apply to other airframes is **TBC**.

## 2. Conformance language

Once requirements exist, this document will state what MUST / SHOULD / MAY means for a payload or aircraft claiming conformance. No conformance claim is currently possible.

## 3. Definitions

To be recovered: payload, payload bay, mounting interface, etc.

## 4. What the standard must define

The original standard is assumed to have covered the areas below. Each row lists what needs to be found or reconstructed; none of it is known yet.

| Area | What must be specified | Status |
|---|---|---|
| Mechanical mounting | Interface plate/pattern, hole sizes and spacing, tolerances, fastener/insert type, orientation, retention | TBC |
| Envelope and mass | Allowed payload size/envelope, mass limit, centre-of-gravity limits, prop/landing-gear clearance | TBC |
| Electrical power | Voltage rail(s), current limits, connector type and pinout, polarity, protection/fusing | TBC |
| Data and communications | Protocol(s), physical connector, pinout, data rate, message format, addressing | TBC |
| Environmental | Operating limits, ingress protection, vibration, temperature | TBC |
| Marking and documentation | Labels, serialization, required payload documentation | TBC |
| Verification | Inspections, fit checks, electrical checks, flight-test acceptance criteria | TBC |

### 4.1 Mechanical interface — questions to answer

- Is there a standard mounting plate or hole pattern? Drawing number? Dimensions?
- Which fasteners and inserts are required (screw size, thread, material)?
- Where may the payload sit relative to the aircraft (above/below/inside, fore/aft limits)?
- How is the payload retained and released or removed for service?
- Are there access or connector-clearance requirements?

### 4.2 Electrical interface — questions to answer

- What power rails are made available to the payload, at what voltage and maximum current?
- What connector(s) are used, and what is the pinout?
- Is power switched or fused, and from which battery/regulator?
- What grounding or isolation rules apply?

### 4.3 Data / communications interface — questions to answer

- What buses or signals are exposed to the payload (serial, CAN, I2C, PWM, Ethernet, etc.)?
- Which connector and pins carry them? What are the electrical levels and data rates?
- Is the protocol custom, MAVLink, or something else? Where is the message/command definition kept?

### 4.4 Environmental and operational limits

To be recovered: weather/wind limits, temperature range, vibration, IP rating if any, flight envelope constraints on payloads.

### 4.5 Marking, documentation, and verification

To be recovered: payload identification/labelling, documentation requirements, fit and function checks before flight, acceptance sign-off.

## 5. Versioning and change control

Once the recovered content is agreed, proposed approach:

- Tag a Git release (`v1.0`) for each ratified version of the standard; the text of `standard.md` on that tag is the normative version.
- Record changes in [`CHANGELOG.md`](../CHANGELOG.md).
- Substantive changes to a ratified version should record who approved them and why (an ADR or issue link).
- Do not silently change dimensions or pinouts after aircraft have been built; issue a new version and record compatibility.

## 6. Open questions

See [`docs/recovery-plan.md`](../docs/recovery-plan.md) and the program [open questions](https://github.com/viterbo-hawkworks/hawkworks-handbook/blob/main/docs/open-questions.md).
