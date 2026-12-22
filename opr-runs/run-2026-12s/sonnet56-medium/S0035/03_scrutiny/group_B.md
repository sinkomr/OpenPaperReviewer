# Group B: Open-gate switching values

### B-01: Breakover voltage about 183 V

**Claim (verbatim).** "The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm" (Abstract; Fig. 1d; Conclusion)

**Internal evidence.** Fig. 1d shows one up-sweep turning at 183 +/- 2 V near 15 uA. Every other open-gate or CG = 0 result is far lower: Fig. 2d median about 68 V (45-86 V, about 20 points), Fig. 4c dark median about 70 V, Fig. 2a 53 V, Fig. 1g 29 V at 21 C, Fig. 2c 17-19 V. 183 V is 2.1 times the highest point in Fig. 2d and 2.7 times its median. The text calls it '(maximum)'; abstract and conclusion do not. The CG = 0 statistics are not the open-gate condition of Fig. 1d, but p.9 calls the Fig. 4 measurements open-gate, and their dark values are about 70 V. The trace starts near 30 V at zero current, which is not explained. Turn-over current in Fig. 1d (about 15 uA) is about 600 times that in Figs. 2a and 3a (about 25 nA). The 1.2 nm thickness wording is judged under B-07.

**Literature.** No outside benchmark is offered in the paper.

**Alternatives.** A different device geometry, contact degradation or a different current range could produce the single high curve; nothing excludes this.

**Standard practice.** Report the distribution, the device geometry and repeat sweeps (P-9). (P-2, P-7, P-9)

**Strongest reading.** One device, in one sweep, reached about 183 V; typical devices turn over near 70 V or below.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 2d, Fig. 4c
- **Would settle it:** Repeated sweeps of the Fig. 1d device with its geometry, and its position in the device distribution.
- **Summary:** One curve at 183 V; the device statistics reach at most 86 V.

### B-02: Forward-voltage drop of 175 V

**Claim (verbatim).** "Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V" (Abstract; Conclusion (quantity part; mechanism under C-03))

**Internal evidence.** Fig. 1d: 183 V falls to about 5 V, so the drop of one curve is consistent. Fig. 2d gives a median drop of about 46 V with a maximum of 66 V over about 20 devices.

**Literature.** None.

**Alternatives.** Same as B-01.

**Standard practice.** Quote the distribution. (P-7, P-9)

**Strongest reading.** A drop of about 175 V was seen in one curve; the typical drop is about 46 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 2d
- **Would settle it:** As B-01.
- **Summary:** Single-curve value, about four times the median.

### B-03: Snapback in the current-sourced I-V

**Claim (verbatim).** "this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback" (Abstract (observation part; mechanism under C-01))

**Internal evidence.** Under current sourcing, voltage rises to a maximum and then falls as current increases, in many curves at all gate voltages, temperatures and light levels. This is current-controlled negative differential resistance with a high-voltage, low-current branch. Whether it is thyristor action is C-01.

**Literature.** None needed.

**Alternatives.** The observation does not depend on the mechanism.

**Strongest reading.** The devices show a reproducible S-shaped (snapback) characteristic under current sweeps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 2a, 3a, 4b
- **Summary:** Seen repeatedly.

### B-04: Ultralow holding voltage

**Claim (verbatim).** "and a pronounced current surge and ultralow holding voltage." (Abstract)

**Internal evidence.** Fig. 1d holds near 5 V and Fig. 2h near 1.6 V. Fig. 2d, the device statistics at CG = 0, gives a holding voltage median of about 23 V (17-28 V), Fig. 3d an on-state voltage of 26 V at 21 C and Fig. 4b 32 V in the dark. No reference value is given for 'ultralow'. The 'current surge' is judged under B-05.

**Literature.** None.

**Standard practice.** Define the holding point and quote its distribution. (P-7)

**Strongest reading.** Some curves hold at 2-5 V; typical devices hold at about 20 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 3d, Fig. 4b
- **Would settle it:** A stated definition of V_H applied to all devices.
- **Summary:** Device statistics give about 23 V.

### B-05: Pronounced current surge

**Claim (verbatim).** "The abrupt forward voltage drops (snapback behavior) and sharp anode current increase, as indicated in the I–V curve, mark the transition from blocking to conduction state" (p.5)

**Internal evidence.** The current is set by the source (Methods p.12), so it cannot surge; the steep branch in Fig. 1d is the programmed ramp with nearly constant voltage. No time-resolved or voltage-sourced measurement shows a current step.

**Literature.** None needed.

**Standard practice.** A voltage sweep with a series resistor, or a transient. (P-10)

**Strongest reading.** The voltage collapses while the sourced current keeps rising.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.12, Fig. 1d
- **Would settle it:** I(t) under voltage bias through a load resistor.
- **Summary:** Current is imposed by the source.

### B-06: Critical field about 1 MV/cm

**Claim (verbatim).** "corresponding to a critical electric field of ~1 MV cm-1." (Abstract; p.5)

**Internal evidence.** The paper's formula with its own inputs gives 183 V / 1.0 um = 1.8 MV/cm, not about 1. With the typical 68 V it gives 0.7 MV/cm. p.5 ties the estimate to the CG = 0 V device rather than to 183 V; "~1" would then need a turn-over near 100 V, which no CG = 0 data reach, and the Abstract still attaches it to 183 V. The width of about 1 um is from unshown KPFM, which measures zero-bias surface potential, and the width at tens of volts would differ; V_BO also includes drops over the other domains and contacts.

**Literature.** None.

**Standard practice.** Measure the field-drop region under bias (for example biased KPFM) and propagate uncertainty. (P-2, P-8)

**Strongest reading.** Only the order of magnitude (about 0.7-1.8 MV/cm from the paper's own voltages), and only if the drop is confined to about 1 um; the value ~1 does not follow from the stated inputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, p.5
- **Would settle it:** Biased KPFM of the voltage profile at J2.
- **Summary:** 183 V over 1 um is 1.8 MV/cm.

### B-07: Voltage across the thickness

**Claim (verbatim).** "a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm" (Abstract)

**Internal evidence.** The device is lateral (Fig. 1c,d): anode-cathode voltage is applied in the plane over micrometres, not across the 1.2 nm thickness. The stated 1 MV/cm follows a 1 um length, not 1.2 nm (183 V over 1.2 nm would be 1.5 GV/cm).

**Literature.** None.

**Strongest reading.** The blocking voltage is dropped laterally in a film 1.2 nm thick.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p.5
- **Would settle it:** Reword to give the lateral distance.
- **Summary:** Voltage is applied in-plane.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
