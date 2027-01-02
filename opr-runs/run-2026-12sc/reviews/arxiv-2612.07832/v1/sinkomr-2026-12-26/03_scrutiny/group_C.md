# Group C

### C-01: Cell L and C against simulation

**Check.** Read from Fig. 4(a): 14.66 to 14.20 pH (3 %); simulation 15.5–15.7 pH (8 % above). Recomputed Z ratio √(0.92/1.01) = 0.95 and vp ratio 1/√(0.92×1.01) = 1.04, so Z 5 % low and vp 4 % high, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure and derived percentages agree.

### C-02: Cause of the 8 % inductance offset

**Check.** No measurement tests the stated cause. The ordinary alternative, an etched line wider than the nominal 250 nm, would lower L and raise C slightly, which is the observed pattern; the width is given only as approximately 250 nm. A different sheet inductance in a 250 nm line than in the 1 µm test inductors is another.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, p. 5; Fig. 4(a,b)
- **Would settle it:** SEM metrology of the etched line and finger widths, fed back into the EM simulation.
- **Summary:** Geometry-model cause is not tested; line width is not measured.

### C-03: Stopband centres agree

**Check.** Fig. 4(e,f) agrees; an independent Bloch calculation from the Table I cell values gives a centre of 8.72 GHz (this review).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the printed parameters.

### C-04: Fitted finger-inductance factor

**Check.** Recomputed: with χf = 0.657 (App. E), χf × 9.5 pH × ℓ/0.25 µm = 354 and 117 pH, as quoted. It is a single effective parameter fitted to Fig. 4(g), with no uncertainty, and it may absorb other dispersion (feeds, nearby fingers).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An effective fit parameter; arithmetic agrees.

### C-05: Model reproduces dispersion and predicts phase matching

**Claim (verbatim).** "resolving the contribution of the capacitor-finger inductance allows the circuit model to reproduce the measured dispersion and predict the phase-matching region."

**Internal evidence.** Fig. 4(g) is a fit of χf, so reproduction of k* is not a prediction. For the amplifier, χf is reset from 0.66 to 0.50 and L scaled by 1.055 to match the data (IV A). With those values and 220 µA, an independent Bloch calculation in this review gives a lower stopband edge of 8.18 GHz and phase matching near 11.1 GHz, consistent with the paper.

**Literature.** No outside source needed.

**Alternatives.** Agreement of 10.96 GHz with the 11.0 GHz pump is partly incidental, since the device-adjusted parameters differ from those used for that number.

**Standard practice.** A prediction test would fix all parameters from test structures before comparing with the amplifier (P-11). The adjustments are stated in the text.

**Strongest reading.** Including a finger inductance lets the model fit the short-line dispersion, and, after two device-specific adjustments, reproduce the amplifier gain region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV A, p. 7; Table I; Fig. 4(g)
- **Would settle it:** A blind prediction of a second device or second bias point with parameters fixed beforehand.
- **Summary:** Dispersion is reproduced by fitting; the amplifier region needed a re-adjusted χf and 5.5 % inductance scale.

### C-06: Predicted phase-matching frequency

**Check.** An independent Bloch calculation with the printed cell values gives 10.95 GHz (10.96 GHz with χf = 0.657).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

### C-07: Scaling currents

**Check.** Recomputed Δθ/θ0 at 237 µA from I2*, I4*: 1.32 %, as quoted. The quartic term is justified by the reduced χ² (13 against 0.29). Values are at 4 K and used at 10 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit is self-consistent with stated uncertainties.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
