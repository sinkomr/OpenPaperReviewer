# Phase 3: Group D, Hysteresis and stability

### D-01: Hysteresis after exceeding Vsurf

**Check.** Down sweep II in A2 is displaced by a few hundred mV; A1 by tens of mV. A1 was not taken as far past saturation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4b shows a large shift and Fig. 4a almost none.

### D-02: Shift without crossing Vsurf

**Check.** Fig. 4c: III starts near 0.30 V against 0 V for I, several hours later.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sweep III turns on about 0.3 V higher.

### D-03: Capless device much less hysteretic

**Claim (verbatim).** "the presence of a residual Si cap significantly affects the electrostatic stability of the device, introducing pronounced and abrupt gate voltage hysteresis that is much less pronounced in device A1." (Conclusions; Abstract; Fig. 4)

**Internal evidence.** Fig. 4d-e: at 0.32 V, about 0.02 V (A1) against 0.33 V (A2); at 0.45 V, about 0.12 against 0.37 V. A1's shift is still rising at 0.53 V (0.21 V).

**Literature.** Gate-induced trap filling and hysteresis are established in SiGe stacks [C-017].

**Alternatives.** A device-specific difference cannot be excluded with one device of each kind; history of the two is not stated.

**Standard practice.** Replicate devices and a matched overdrive protocol (P-20). (P-15, P-20)

**Strongest reading.** As written for device A2 against A1 over the range measured; A1 is not hysteresis-free.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-e
- **Summary:** At equal gate excursion the ladder shift is far larger in A2 than in A1.

### D-04: Cap removal may improve reproducibility

**Check.** Hedged with 'may'. Stability follows from D-03; no repeated devices address reproducibility, and A1 itself shifts 0.2 V at 0.53 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Threshold drift statistics on several devices of each kind.
- **Summary:** Stability is compared on one device pair; reproducibility is not tested.

### D-05: n and Vthr decouple in A2

**Check.** Fig. 4e shows the shift growing while n follows its initial line. The text leaves the mechanism open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A uniform charge sheet that shifts threshold by 0.3 V would also shift n(VG), which stays linear.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
