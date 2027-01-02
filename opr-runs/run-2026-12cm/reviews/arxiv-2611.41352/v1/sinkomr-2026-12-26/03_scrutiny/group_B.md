# Group B: Devices and measurements

### B-01: Two devices fabricated and measured

**Check.** Figs. 2-4 show data from a 101-element and a 79-element array. No image of the 79-element chip is given, and SM p. 23 says both arrays were measured by DSB, while the 101-element data are SMU (p. 12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Data from two arrays are shown; one SM sentence misnames the instrument.

### B-02: DSB noise floor under 100 nΩ/Ω

**Claim (verbatim).** "a dual source bridge (DSB), or Wheatstone-style bridge, is used at and above MΩ levels, and it can achieve noise levels slightly under 100 nΩ/Ω" (Sec. II.B)

**Internal evidence.** The paper's own DSB runs give 1.26 to 30.5 µΩ/Ω, 13 to 300 times the quoted floor.

**Literature.** [23] is a direct-current-comparator ratio bridge for four-terminal resistances, suited to 100 Ω down to a fraction of a mΩ, with accuracy better than 1 µΩ/Ω [C-007]: it does not concern DSB or MΩ. [24] is an adapted Wheatstone bridge for 10^9 to 10^14 Ω [C-008]. [25] reports agreement within 1 µΩ/Ω between two bridges from 10 MΩ [C-009]; its abstract states no 100 nΩ/Ω noise level and the full text was not available.

**Alternatives.** The floor may be attainable at 1 MΩ with long averaging; the accessible sources do not show it.

**Standard practice.** P-10: not met.

**Strongest reading.** Precision high-resistance bridges reach about the µΩ/Ω level; 100 nΩ/Ω is not established here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-007, C-008, C-009
- **Would settle it:** A published or measured DSB noise level at each resistance and integration time used in the projections.
- **Summary:** The accessible cited work does not establish the floor, and the data here are far above it.

### B-03: SMU standard deviations

**Claim (verbatim).** "yielding a measurement standard deviation of 3564.122 μΩ/Ω ... yielding a combined measurement standard deviation of 8290.45817 μΩ/Ω" (Fig. 3)

**Internal evidence.** The shaded bands match these half-widths. The captions say the values include the point error bars, without saying how, so they cannot be recomputed from the figure. The two nominally equal 51-element paths differ by about 6000 µΩ/Ω, which is pooled without comment.

**Literature.** None.

**Alternatives.** Contact, lead or leakage offsets of the SMU set-up could give the difference between the paths.

**Standard practice.** P-5, P-7: combination rule and number of significant digits are not justified.

**Strongest reading.** The SMU resolves these paths only to several mΩ/Ω.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** The formula for the combined standard deviation and the raw readings.
- **Summary:** Order of magnitude is clear; the exact values cannot be reconstructed.

### B-04: DSB standard deviations

**Claim (verbatim).** "The relative standard deviations of the time-series measurements for the 40-element, 78-element, and 79-element Y-Δ configuration are about 30.5 μΩ/Ω, 1.257 μΩ/Ω, and 10.7 μΩ/Ω, respectively" (Sec. IV.B)

**Internal evidence.** From points read off Fig. 4 I get sample standard deviations of 30.5 (9 points), 1.256 (13) and 10.72 µΩ/Ω (23). The first point of the 78-element run raises its value from 0.69 to 1.26; no series looks stationary white noise for certain, and (c) drifts downward late in the run.

**Literature.** None.

**Alternatives.** Settling after connection would explain the first points.

**Standard practice.** P-6: no Allan or autocorrelation analysis; treated under B-05 and Topic 2.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the plotted points.

### B-05: Window from scatter, offsets left to a budget

**Claim (verbatim).** "Ultimately, the SPQR criterion gives weight to the deviation of the measurements (𝜖) as opposed to offsets that may be common to all data (and thus accountable in an uncertainty budget)." (SM p. 26)

**Internal evidence.** A breakdown shift is itself a constant offset from nominal, so it cannot be separated from instrumental offsets by the scatter of repeated readings. A 1 Ω fault on the 78-element path is 0.99 µΩ/Ω of 1.0067 MΩ. Detecting it needs the offset known to better than that, including the standard resistors. The paper gives no uncertainty budget and no uncertainty for the Fluke 742A values. The plotted means are +0.86 µΩ/Ω (78-element, about 0.9 Ω) and +6.5 µΩ/Ω (Y-Δ, about 134 Ω), and the criterion uses neither.

**Literature.** The companion guide [C-002] treats Type A evaluation with autocorrelation in mind and corrections with uncertainties.

**Alternatives.** The offsets are probably calibration offsets; nothing shows it.

**Standard practice.** P-7, P-8: not met.

**Strongest reading.** ε describes repeatability only; a fault test also needs an accuracy budget. The authors' answer, that offsets belong in an uncertainty budget (SM p. 26, and [13] likewise), is right in principle, but no budget is given and the reported Φ does not include one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM p. 26, Fig. 4; C-002
- **Would settle it:** An uncertainty budget for each path, and a criterion that compares mean deviation plus expanded uncertainty with the fault shift.
- **Summary:** A fault is an offset, so window width from scatter cannot exclude it.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
