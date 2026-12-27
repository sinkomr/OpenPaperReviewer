# Group B: Forward blocking and snapback

### B-01: 183 V breakover, 175 V drop

**Claim (verbatim).** "a high forward breakover voltage (VBO) of ~183V and a sharp voltage drop of ~175V, indicating the OFF-to-ON transition" (Abstract; Fig. 1 caption, p. 4; Fig. 1d; Conclusion)

**Internal evidence.** Fig. 1d reads VBO = 183 ± 3 V at about 15 µA and a minimum of 5 ± 2 V at about 21 µA, so the drop is 178 ± 4 V, in agreement with ~175 V. The curve is single valued in current, as a current-driven sweep of an S-type characteristic must be.

**Literature.** No conflict found.

**Alternatives.** The observation does not depend on the mechanism, which is judged in group C.

**Standard practice.** A repeat sweep and the substrate condition would help; neither is needed for the observation (P-5).

**Strongest reading.** One device showed breakover at 183 V followed by a fall to about 5-8 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Fig. 1d shows breakover at 183 V and a fall of about 175-178 V in one device.

### B-02: Critical field

**Claim (verbatim).** "The critical electric field (ECritical=VBO/WDepletion) is estimated to be ~ 1MV/cm (WDepletion: space charge region J2)" (Abstract; p. 5)

**Internal evidence.** 183 V / 1 µm = 1.83 MV/cm, not 1. The text assigns the field to the device "at CG=0V", but at that condition Fig. 2d gives 45-86 V, or 0.45-0.86 MV/cm. The width is a KPFM value given without a bias. The abstract also places the voltage "across an active-material thickness of ~1.2 nm"; the field is in the plane, and the thickness does not enter it.

**Literature.** In a 2D junction the depletion width is linear in the potential drop [C-004]. A width of 1 µm at a sub-volt built-in potential would grow, at 183 V, far beyond the micrometre-wide domains, so the field would be set by the domain lengths, not by 1 µm.

**Alternatives.** Full depletion or reach-through of n1 and p2; part of the voltage dropped at contacts and in the neutral regions.

**Standard practice.** Width under bias, or an electrostatic calculation with measured doping, and an uncertainty (P-3, P-8).

**Strongest reading.** The average lateral field at breakover is of order 0.1-2 MV/cm, depending on the width assumed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. 1d; Fig. 2d; C-004
- **Would settle it:** Potential profile across J2 near breakover.
- **Summary:** 183 V over 1 µm is 1.8 MV/cm, and the width used carries no bias condition; only an order of magnitude stands.

### B-03: Ultralow holding voltage

**Claim (verbatim).** "a pronounced current surge and ultralow holding voltage" (Abstract)

**Internal evidence.** Holding voltage is about 5 V in Fig. 1d and below 2 V in Fig. 2h. The paper's own statistics at gate 0 V (Fig. 2d) give 17-28 V, median 23 V, a third of the median breakover voltage. The dark on-state in Fig. 4b is 32-36 V.

**Literature.** No source is cited for what counts as ultralow, and none is needed to see the spread.

**Alternatives.** Device-to-device variation; series and contact drops.

**Standard practice.** State the holding voltage of the population, not of one device (P-5).

**Strongest reading.** The 183 V device holds at about 5 V, 3% of its breakover voltage; typical devices hold near 23 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; Fig. 4b
- **Would settle it:** Holding voltage for every device under the same gate condition as Fig. 1d.
- **Summary:** True of one device (about 5 V); the device statistics give 17-28 V, a third of the breakover voltage.

### B-04: Representative curve

**Claim (verbatim).** "A representative I–V characteristic curve of the 2D thyristor is shown in Fig. 1d in the open gate condition." (p. 3; Fig. 1d)

**Internal evidence.** Fig. 2d shows about 20 devices with VBO from 45 to 86 V, median 68 V. The 183 V device is 2.1 times the largest of them. Its breakover current, about 15 µA, is 600 to 6000 times the 2.5-25 nA of Figs 1g, 2a, 2h, 3a and 4b. The text itself calls 183 V the "(maximum)". Fig. 1d is open gate and Fig. 2d is gate 0 V, but no comparison of the two conditions is shown, and Fig. 4, also open gate, gives 65-75 V in the dark.

**Literature.** Not needed.

**Alternatives.** A different conduction path or scale in that device.

**Standard practice.** Show where the example lies in the distribution (P-5).

**Strongest reading.** Fig. 1d is the highest-voltage device, not a typical one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; Fig. 4c; p. 4
- **Would settle it:** Open-gate statistics for all devices, with Fig. 1d marked.
- **Summary:** The 183 V device lies at twice the maximum of the paper's own statistics and at about a thousand times the usual current.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
