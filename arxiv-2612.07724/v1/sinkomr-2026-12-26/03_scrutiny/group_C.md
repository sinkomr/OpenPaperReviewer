# Phase 3: Group C, Scaling and comparison

### C-01: Fast-quench plateau

**Claim (verbatim).** "For fast ramps (τq ≲ 1 ms), nd becomes almost independent of τq." (p.3; Fig. 4)

**Check.** Experiment: n_d = 0.116–0.137 µm⁻¹ for τq from 0.11 to 0.86 ms; simulation flat near 0.25 µm⁻¹. A plateau is a known feature of fast quenches [C-001, C-004]. The experimental level may depend on threshold (B-04) and on tw (B-03); its independence of τq is visible at fixed processing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-004
- **Summary:** Both data sets show a clear plateau.

### C-02: KZ scaling for slow quenches

**Claim (verbatim).** "covering both slow quenches, where the Kibble–Zurek scaling applies" (Abstract; p.3; Fig. 4)

**Check.** n_d falls by a factor of about 3 between 3.6 and 97 ms, roughly as a power law. Unweighted log-log fits that keep all points up to 97 ms and start between 2.4 and 4.9 ms (within the stated τq ≳ 2 ms) give α = 0.33–0.38, compatible with the mean-field 1/3 [C-001]; starting at 7 or 9.7 ms gives 0.30(3) and 0.27(3), within about two standard errors of 1/3. Caveats that do not change the verdict: the range is about 1.4 decades, the slowest points lie somewhat above the drawn lines, and no scan of the counting threshold or post-selection cut is shown. [P-10, P-11]

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p.3; C-001
- **Summary:** A power law compatible with the mean-field KZ exponent is seen over about 1.4 decades.

### C-03: Experimental exponent

**Claim (verbatim).** "A fit to the experimental data provides α = 0.37(3)" (p.3; Fig. 4(a))

**Check.** An unweighted log-log fit to the plotted points from 2.9 to 97 ms gives α = 0.370(31), reproducing the quoted value; from 2.4 ms it gives 0.378(27). The drawn line (slope 0.367) starts at 3.56 ms and is matched by an unweighted linear-space power-law fit from there (0.36), while a log-log fit of the same points gives 0.335(24). Caveat: the paper states neither the exact window nor the weighting. Truncating the slow end (2.9–29 ms, 0.44) or starting late (9.7–97 ms, 0.27) moves α further, but those windows drop points the paper's criterion τq ≳ 2 ms includes. [P-2, P-10]

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), p.3
- **Summary:** The quoted exponent is reproduced from the plotted points; the fit window and weighting are not stated.

### C-04: Simulated exponent

**Claim (verbatim).** "from the simulations we obtain α = 0.34(2)" (p.3; Fig. 4(b))

**Check.** Unweighted log-log fits to the 1.87–120 ms points give α = 0.30(2); 3.75–120 ms gives 0.28(1); 7.5–120 ms gives 0.26. Log-log values near 0.34 need another window, for example 1.87–30 ms, leaving out the two slowest points. A linear-space fit from 1.87 ms gives 0.33 and the drawn line has slope 0.322, both within 0.34(2). The number therefore depends on an unstated fitting choice, and the local slope is about 0.2–0.25 above 30 ms. All of 0.30–0.34 remain compatible with about 1/3, so the KZ comparison stands. Sabbatini et al. report 0.341(6) for their own ring simulation [C-001]. [P-8]

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), p.3; C-001
- **Would settle it:** State the fitted points and weighting, and explain the flattening above 30 ms.
- **Summary:** 0.34(2) matches the drawn line but a log-log fit over the stated range gives 0.30.

### C-05: Mean-field prediction

**Check.** For the mean-field transition ν=1/2, z=1 and point defects in one dimension, α = ν/(1+zν) = 1/3; the same result is stated in [30] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Standard KZ estimate.

### C-06: Same behaviour in experiment and simulation

**Claim (verbatim).** "Qualitatively, experiments and simulations give the same behavior nd vs. τq" (p.3; Fig. 4)

**Check.** Both panels of Fig. 4 show plateau, steep crossover and slow decay with similar crossover times. The claim is qualified as qualitative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The shape of the two curves agrees.

### C-07: Agreement supports observations

**Claim (verbatim).** "The agreement with Gross-Pitaevskii simulations supports the observations" (Abstract)

**Check.** Plateau, crossover time and slow decay with a similar exponent agree. The densities do not: plateau 0.13 (experiment) against 0.25 µm⁻¹ (simulation), a factor 1.9; factors of about 2.5–2.6 between 8 and 97 ms. The two panels of Fig. 4 have different vertical ranges and the text does not mention the offset. The paper does limit the agreement it claims: it is described as qualitative plus scaling (p.3), and the End Matter expects the 1D model to capture the scaling while non-universal quantities may differ (p.7). The density prefactor is such a quantity, so the claim holds in that sense; the offset deserves an explicit statement. [P-13]

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p.3, p.7
- **Summary:** Shape and scaling agree; densities differ by about 2 to 2.6 times, a non-universal offset the text should state.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
