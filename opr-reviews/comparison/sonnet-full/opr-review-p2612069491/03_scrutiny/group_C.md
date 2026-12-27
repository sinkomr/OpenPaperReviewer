# Group C: Laser-power dependence, I-V curves and the 15 nm film

Passages and figures were re-read before this group was judged. Checklist items (P-n) are in `01_checklist_and_references.md`. Claim ids look like C-01; citation ids (C-001 and so on) have three digits.

### C-01: Slight Tc enhancement (Dome I)

**Claim (verbatim).** "Tconset first undergoes a slight enhancement from 86.1 K to 87.1 K at low power densities (up to 27.7 mWcm-2)." (p. 6, Fig. 2g)

**Internal evidence.** Fig. 2g shows Tc onset rising from about 86.1 K (dark) to about 87.0 K over three points up to 27.7 mW/cm2. The dark Tc onset of the same film is about 87.1 K in Fig. 2d and 86.57 K in Fig. 1g (A-08), so a 1 K shift is the size of the baseline spread between runs. No uncertainty or repeat is given. Tc zero and Tc0.5Rn rise by about 0.5 K and 0.8 K.

**Literature.** E-03 covers the cited prior work (ref. 9, unreadable). C-005 (abstract) reports light-induced Tc increases in oxygen-deficient metallic YBCO that persist after illumination; the film here is claimed optimally doped (A-06).

**Alternatives.** Run-to-run baseline offset; a small thermometer offset; a real, persistent photodoping effect; noise in the onset criterion.

**Standard practice.** Effects of 1 K need repeats, a stated baseline spread and the order of powers (P-19, P-6, P-30).

**Strongest reading.** In one run Tc onset appears about 1 K higher at 14-28 mW/cm2 than in the dark point of that run, a difference similar to the baseline spread across runs.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; paper: Fig. 2d; paper: Fig. 1g
- **Would settle it:** Several dark and low-power R(T) curves taken in random order on one film, with the spread of Tc stated.

### C-02: Suppression to a minimum

**Check.** In Fig. 2g the minimum of the Tc onset (gray squares) near 156 mW/cm2 is about 74.2 K, and the Tc zero (blue triangles) minimum is about 71.2 K. The text assigns 71.2 K to the onset. The value 71.4 K does appear for the onset at the last plotted point, about 417 mW/cm2. Fig. 5 shows a minimum near 74.7 K, consistent with the figure and not the text. The suppression itself is real in the plot. Would settle it: the tabulated values.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### C-03: Sharp recovery and second suppression

**Claim (verbatim).** "Subsequently, upon increasing the intensity to 181.4 mWcm-2, Tconset rapidly recovers to 81.6 K. A second suppression of Tc is observed at higher intensities." (p. 6, Fig. 2g)

**Internal evidence.** Fig. 2g shows onset values near 80.3 K at about 120, 77 K at 138, 74.2 K at 156, about 75-78 K at 163-173 and 81.6 K at 181 mW/cm2, then a fall to 71.4 K at about 417 mW/cm2. The dip is therefore reasonably sampled in one run. Not shown: a repeat, the order of the powers, whether the dark point was re-measured, and the 833 mW/cm2 point (Fig. 2e shows a transition near 50 K) which is omitted from Fig. 2g and Fig. 5. The 15 nm film has its minimum at the same nominal power (155.9 mW/cm2) although its thickness and absorbed power per unit volume differ by about twenty times; a shared instrumental setting would also produce this coincidence.

**Literature.** No prior report of this feature is offered. C-005 and C-012 (abstracts) concern persistent photodoping in underdoped YBCO.

**Alternatives.** A non-linearity or step in the power calibration; beam position or profile change, or mode hopping at that laser setting; thermal contact changes; a hysteretic or persistent photoinduced state, so that results depend on order; sample drift.

**Standard practice.** A reported non-monotonic dependence needs a reversed power sequence, a repeat, an independent power calibration and a statement of power order (P-5, P-6).

**Strongest reading.** In one run the apparent Tc onset shows a narrow minimum near 156 mW/cm2, a recovery to about 81.6 K at 181 mW/cm2 and a decrease at higher power. Whether the feature belongs to the film is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; paper: Fig. 2e vs 2g (833 mW/cm2 omitted)
- **Would settle it:** Repeating the series with reversed and randomised power order, on a second sample and with an independent power calibration.

### C-04: Tc zero and half-Rn follow

**Check.** The three Tc definitions in Fig. 2g follow the same shape, with onset, half-Rn and zero separated by 1.5-3 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Three classes of I-V curve

**Check.** Fig. 2h shows flat curves at the lowest temperatures, loops with non-linearity at intermediate ones and straight lines at the highest, as stated. Fig. S6 (the classification) was not supplied, but the figure shown carries the claim. The measurement current reaches 10 mA, and the R(T) current is not stated (P-24).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Meaning of hysteretic I-V loops

**Check.** Ref. 17 (C-017, abstract) is a review of weak links in Josephson junctions and grain boundaries; it does not address illuminated films. Loops in the resistive state at up to 10 mA are also the signature of Joule self-heating, which the paper invokes in the following sentence (C-07). The two explanations are not separated, for example by varying the substrate thermal link or the sweep time. The loops are not needed for the Tc claims but they bear on current-induced heating in R(T) (P-24). Would settle it: R(T) at several measurement currents with and without light.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### C-07: Hot spots under illumination

**Check.** Abstracts of both references were read (C-010 critical current versus bridge cross-section in Nb/NbN; C-011 self-heating hysteresis in NbN microbridges). Ref. 19 supports self-heating hysteresis in current-biased bridges. Neither mentions light. The narrower statement 'self-heating hot spots appear in current-biased superconducting bridges' is supported; 'under light illumination' is not shown by these sources. Only abstracts were read. Would settle it: the full texts of refs 18 and 19, or a source on hot spots in illuminated YBCO.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### C-08: No photovoltage observed

**Check.** No voltage trace, noise level or detection limit is given for the open-circuit voltage, and the I-V data in Fig. 2h are not compared with dark curves. Ref. 20 (C-004, full text read) reports a photovoltage of about 0.03 mV at about 0.5 W/cm2 in an Ag-paste contacted ceramic, so values at this scale need a stated sensitivity. Would settle it: the open-circuit voltage against power with the noise floor.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### C-09: Low oxygen-defect concentration

**Check.** The full text of ref. 20 (C-004) reports photovoltage in YBCO ceramic between silver-paste electrodes, attributes it to the metal-superconductor interface and a quasi p-n junction, and does not discuss oxygen defects or defect concentration. The inference from absent photovoltage to low oxygen-defect concentration therefore has no support in the cited work, and no film oxygen measurement is offered (P-32). Would settle it: oxygen content of the films by an independent method.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-08

### C-10: 15 nm film: two features

**Claim (verbatim).** "Tconset first increases slightly from 81.7 K to 82.1 K, then decreases rapidly to 75.9 K at a power intensity of 155.9 mWcm-2." (p. 7, Fig. 3c)

**Internal evidence.** Fig. 3c shows onset 81.7 to 82.1 K (+0.4 K), a minimum near 76 K at 156-173 mW/cm2 and a single recovered point of 79.1 K at 241.8 mW/cm2 followed by 75.5 K at 417.6 mW/cm2. The sentence 'Further increasing the laser intensity to 241.8 mWcm-2 leads to a recovery of Tconset, which reaches a second peak of 79.1 K' therefore rests on one point (Tc zero and Tc0.5Rn recover by about 2-3 K at that point). Tc zero and Tc0.5Rn are flat at low power (no first dome). Baseline spread of about 0.4 K (onset, vs. 82.10 K in Fig. 1g) is as large as the first rise.

**Literature.** No prior report cited.

**Alternatives.** Same as C-03: instrument settings, calibration non-linearity, order effects, noise on a single point.

**Standard practice.** A 'second peak' needs more than one point on it, a repeat and error bars (P-19, P-18).

**Strongest reading.** The 15 nm film shows a dip near 156-173 mW/cm2 and a higher Tc at 241.8 mW/cm2; the first rise is within baseline scatter.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** A finer power grid around 200-300 mW/cm2 with repeats.

### C-11: 15 nm similar, less suppressed

**Check.** Qualitatively similar (dip near 156 mW/cm2 in both, smaller suppression for 15 nm: 6 K to the minimum against about 13 K, onset). Not the same shape: the recovery peak is at 181 mW/cm2 for 300 nm and 242 mW/cm2 for 15 nm, and the first rise is 0.4 K against 1 K. The paper's statement in the next sentence of Sec. 'Phase diagram' that the behaviour is 'consistent across both film thicknesses' is wider than the figures. Would settle it: a third thickness and repeats.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium

### C-12: Intrinsic, not substrate

**Claim (verbatim).** "This behavior points to the intrinsic complex carrier dynamics in YBCO films under photoexcitation, rather than effects originating from substrate interactions." (p. 7; p. 9)

**Internal evidence.** The only argument is similarity between the 300 nm and 15 nm films, both on MgO. That argument excludes at most a substrate-thickness-dependent effect. It does not distinguish intrinsic carrier dynamics from sample heating, thermometer offset or instrument non-linearities, each of which would also appear in both. Nothing measures carrier dynamics. No bare-substrate or substrate-only control is shown (P-34).

**Literature.** C-006 and C-007 (abstracts) show that optical and thermal stimulation, and bolometric components, are found in YBCO films, so these are standard alternatives.

**Alternatives.** Heating of the film relative to the thermometer; bolometric response; calibration non-linearity; contacts illuminated.

**Standard practice.** A claim of intrinsic origin needs a thermal control in which a known heater, not light, shifts the film, and a null on a non-superconducting reference (P-5, P-34).

**Strongest reading.** Two films on MgO show a similar apparent Tc dependence on nominal power; origin not assigned.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2g, 3c; paper: p. 7, no bare-substrate control
- **Would settle it:** Replace light with a known heating power, and compare the shift against the film's own calibrated temperature.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-10
- Registry changes made in this phase: none
