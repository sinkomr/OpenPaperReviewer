# Group B: Thermometry

### B-01: Thermometry over 0.5–8.32 K

**Claim (verbatim).** "Local electron thermometry is demonstrated over a temperature range of 0.5–8.32 K" (Abstract; p. 8)

**Internal evidence.** Fig. 1b gives R_ZB against T_bath at 185 points from 0.5 K to above T_c; the values recovered from the figure fall monotonically from 22.7 kΩ at 0.5 K to the 1.24 kΩ floor at 8.3 K. Sensitivity is uneven: about 1.5–3 % per 0.1 K at the low end, a 17 % drop between 1.30 and 1.40 K, and it vanishes at the top.

**Literature.** NIS zero-bias thermometry against a bath calibration is standard [C-001]; Nb-based examples exist [C-005, C-006].

**Alternatives.** R_ZB could respond to the superconducting leads and not the island. That does not affect the bath calibration itself (all parts at T_bath) but affects its use out of equilibrium (B-05).

**Standard practice.** No temperature resolution or reproducibility over thermal cycles is given (P-3, P-12).

**Strongest reading.** A monotonic zero-bias-resistance calibration exists from 0.5 to 8.3 K, which is what a demonstration of this kind of thermometry normally means. The reading is exercised with the cooler biased only up to about 3.5 K, and sensitivity vanishes near the top of the range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-001
- **Summary:** The calibration spans the stated range and is monotonic.

### B-02: Monotonic calibration

**Check.** The recovered points are monotonic below 8.3 K, including across the 1.3–1.4 K step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Monotonic in the plotted data.

### B-03: Self-heating of 1.1 pW

**Check.** (7 nA)² × 22.7 kΩ = 1.11 pW at 0.5 K. This is far below the nanowatt-scale tunnel heat currents of the cooler junctions (model estimate, D-02) (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, p. 4
- **Summary:** Recomputed value agrees.

### B-04: Which junction Fig. 1b calibrates

**Check.** Fig. 1b caption: "top junction". The text (p. 4) and Fig. 1a make the small bottom junction the thermometer and use the upper one as the potential probe. Both cannot describe the calibration used in Fig. 2 (P-5).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, p. 4, Fig. 1b caption
- **Would settle it:** State which junction was calibrated and used.
- **Summary:** Caption and body name different junctions.

### B-05: Bath calibration and linear interpolation give T_N

**Claim (verbatim).** "A linear interpolation of the measured resistance values is used to map the measured RZB to temperature values of the normal-metal island TN when the cooler junctions are biased." (p. 4)

**Internal evidence.** The calibration is taken with T_N = T_S = T_bath, then applied with only the island cooled or heated. Between 1.30 and 1.40 K the plotted resistance drops by 2.8 kΩ (slope about 28 kΩ/K; about 12 kΩ/K below, 8.7 kΩ/K above), with no calibration point inside the step. Elsewhere the point-to-point slope is irregular (3.2 then 6.8 kΩ/K around 2.0 K; 2.0 kΩ/K at 2.90–3.08 K), and δT in Fig. 2b has outliers at 2.0 K (192 mK against 95 mK at 2.1 K) and 3.04 K (81 mK against 41 and 32 mK). Replacing interpolation above 1.35 K by a smooth polynomial in ln R (degrees 3–5, rms residual 0.6–0.8 %) changes δT at 2.0 K to 147–159 mK and at 1.6 K from 198 to 205–251 mK.

**Literature.** The method assumes the reading is set by the normal electrode [C-001]. Ref. [9] saw supercurrent-like thermometer behaviour once its 20 nm Al film superconducted near 1.4 K [C-002].

**Alternatives.** The 1.3–1.4 K step may follow the temperature of the Al in the leads or wiring (which stays near T_bath) instead of T_N. Nothing in the paper separates the two (P-14). The paper raises Al superconductivity as a possible influence and says the data do not establish it.

**Standard practice.** A careful treatment gives the calibration uncertainty, a finer grid across the step, and a test of lead-temperature dependence (P-3, P-4, P-11).

**Strongest reading.** The interpolation converts R_ZB to an effective T_N that is usable to roughly tens of mK away from the step; readings between 1.3 and 1.4 K, and individual δT points, depend strongly on the calibration details. The headline cooling range and maxima stand, so this calls for uncertainties and a caveat (C-02, C-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2b; C-002
- **Would settle it:** A finer calibration through 1.2–1.5 K, repeated, with the leads held at fixed temperature or a second thermometer junction, and an uncertainty band on T_N.
- **Summary:** The conversion has no uncertainty, an unexplained step and scatter in δT; the headline cooling results stand without change.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 (all of group C)
- Registry changes made in this phase: none
