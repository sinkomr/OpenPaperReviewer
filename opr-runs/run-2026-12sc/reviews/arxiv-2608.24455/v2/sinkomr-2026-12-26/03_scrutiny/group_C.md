# Group C: Cooling performance

### C-01: Cooling from 0.6 to 3.5 K

**Claim (verbatim).** "electronic cooling of a TiW-based metallic island is achieved at bath temperatures between 0.6 and 3.5 K" (Abstract; p. 8)

**Internal evidence.** All 29 curves of Fig. 2a dip below their zero-bias value. The recovered reductions run from about 0.1 K at 0.60 K (calibration-limited) to 23 mK at 3.44 K (0.7 %). Dips are smooth, with minima near 1–1.4 mV, and turn into heating at high bias.

**Literature.** SINIS electron cooling is established [C-001]; Nb-based AlOx coolers have cooled from 2.4 K [C-002].

**Alternatives.** A bias-dependent artefact of the thermometer (pick-up, current through the island) would have to lower T_N in a narrow voltage window and raise it above; this is not a natural artefact shape. No negative-bias or thermometer-off control is shown (P-7); this is an optional control here.

**Standard practice.** One device, one plotted sweep per temperature, no uncertainty (P-12). Cooling is well above what the scatter would mimic.

**Strongest reading.** The island is cooled at all bath temperatures from 0.6 to about 3.45 K (the highest curve reads 3.44 K at zero bias).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Every curve shows a bias-induced temperature minimum.

### C-02: Maximum absolute reduction 217 mK

**Claim (verbatim).** "with maximum absolute and relative temperature reductions of 217 mK" (Abstract; p. 8)

**Internal evidence.** Fig. 2b and the recovered curve agree: 217 mK at 1.70 K (T_N from 1.697 to 1.480 K). Both ends lie above the 1.3–1.4 K calibration step.

**Literature.** No outside benchmark is involved.

**Alternatives.** Calibration scatter: with smooth calibrations (degrees 3–5 above 1.35 K) δT at 1.7 K is 200–208 mK and at 1.6 K 205–251 mK, so the value is good to roughly ±30 mK and the temperature of the maximum is not fixed. The refits are my own sensitivity test, not a measured uncertainty.

**Standard practice.** No uncertainty or repeat sweep is given (P-3, P-11).

**Strongest reading.** A largest reading of 217 mK was obtained; the maximum is about 0.2 K near 1.6–1.7 K. No conclusion depends on the third digit or on the exact temperature, so the missing uncertainty is noted and the claim stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2b
- **Summary:** The reading is correct; it should carry an uncertainty of order tens of mK.

### C-03: Maximum relative reduction 27 %

**Claim (verbatim).** "and 27 %, respectively." (Abstract; p. 8)

**Internal evidence.** The 0.70 K curve reaches the 0.5 K calibration floor. Its recovered values are T_N(0) = 0.702 K and minimum 0.505 K (0.599 and 0.504 K for the 0.6 K curve); Fig. 2c plots 27.9 %. The text and abstract give 27 %. Because the curve is clipped, the true reduction is at least this large.

**Literature.** No outside benchmark is involved.

**Alternatives.** Below 0.5 K there is no calibration, so the depth of the dip is unknown; the paper says the curves reach the limit and marks the points.

**Standard practice.** A lower bound should be written as one (P-6).

**Strongest reading.** A reduction of at least 27 % (28 % from Fig. 2c) at 0.7 K. The next unclipped value is 22 % at 0.8 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2c
- **Summary:** The figure shows at least 27 %; it is a calibration-limited lower bound.

### C-04: Reduced cooling at 1.3–1.5 K

**Claim (verbatim).** "At TBath = 1.3–1.5 K, we observe reduced cooling performance compared to the adjacent operating temperature points." (p. 5)

**Internal evidence.** δT falls to 125, 56 and 123 mK at 1.3, 1.4, 1.5 K against 163 mK at 1.2 K and 198 mK at 1.6 K. Inverting the calibration recovers the raw resistance change at the cooling optimum: ΔR = 1.45, 1.44, 1.57, 1.52, 1.37 kΩ for T_N(0) = 1.2, 1.3, 1.4, 1.5, 1.6 K. The sensor signal shows no reduction; it is largest at 1.4 K. The dip in δT comes from the steeper calibration slope: about 28 kΩ/K in the 1.30–1.40 K step, which sets the 1.4 K point. The 1.3 K curve stays below the step, where the slope (about 12 kΩ/K) is already above that lower down (about 9 kΩ/K). The minima for 1.4, 1.5 and 1.6 K (1.343, 1.375, 1.399 K) all fall in or at that step.

**Literature.** None needed.

**Alternatives.** (i) The island really cools less there, and ΔR stays smooth by coincidence. (ii) The step does not track T_N (for example it follows the lead temperature), and the conversion compresses the temperature change. Nothing in the paper excludes (ii). Under (i), the sharp step would be a real property of the thermometer and δT as plotted would follow from linear interpolation, whose shape inside the step is unmeasured.

**Standard practice.** A claim of a temperature-specific loss of cooling needs a thermometer whose response has no anomaly at the same temperature (P-8, P-14). The paper notes the coincidence with the calibration jump but presents the reduced performance as observed.

**Strongest reading.** The converted δT has a dip at 1.3–1.5 K that coincides with the calibration anomaly. A reduced island temperature drop is not established. The paper flags the coincidence (p. 5), says the step may reflect the thermometer response without a shown connection (pp. 7–8), and carries the dip into neither abstract nor summary, so no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2a, 2b
- **Would settle it:** A thermometer without the step (or the same one with the leads held above 1.4 K while the island is cooled) measuring δT at 1.2–1.7 K.
- **Summary:** The dip appears only after conversion through the anomalous part of the calibration; the raw resistance change has none. No conclusion rests on it.

### C-05: Literature comparison values

**Check.** Nguyen et al. reach 65 mK from 200 mK, 67.5 % [C-010]; Mykkänen et al. report 40 % at 170 mK [C-008]; Ref. [9] 34 % from 2.4 K [C-002]. The paper states that temperatures and architectures differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010; C-008; C-002
- **Summary:** Values match the sources.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
