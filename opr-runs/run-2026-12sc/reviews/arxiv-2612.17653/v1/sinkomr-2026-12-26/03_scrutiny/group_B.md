# Group B: Base-temperature calibration

### B-01: Midpoint T_c and its uncertainty

**Claim (verbatim).** "midpoint of a logistic fit to R(T ), uncertain by ±0.02 K" (Table 1 caption; Methods p.12)

**Internal evidence.** The Table 1 caption states what the ±0.02 K is: the temperature step between successive points of the transport sweep. The logistic fits lie 4–5% above the data at 4 K for C, D, E (Fig. 1). Crossings of half R(4 K), interpolated between the plotted points (vector graphic of Fig. 1), are 2.218, 2.117, 1.727, 1.766, 1.779 and 2.368 K for A–F, each within 0.01 K of Table 1.

**Reply from the paper.** The caption gives the basis of the uncertainty, and the data points confirm the midpoints. The misfit matters for the 10% and 90% points (B-06), not for the midpoint.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1 caption; Fig. 1
- **Summary:** Model-free 50% crossings read from Fig. 1 agree with all six midpoints within 0.01 K.

### B-02: Agreement within 8%

**Claim (verbatim).** "With measured device widths, a coupling-capacitance correction and the midpoint transition temperature, the two determinations agree within 8% for all six films." (Abstract; p.4; Discussion p.9)

**Internal evidence.** Recomputed L_tr from ħR_n/(1.764πk_BT_c): 0.3205, 0.684, 4.163, 1.969, 1.336, 0.2908 nH/□, matching Table 1. Ratios L_mw/L_tr: 0.975, 1.077, 0.964, 1.046, 1.026, 0.980; largest deviation 7.7% (B). B carries ±2%, so 8% describes these central values and is not a bound.

**Literature.** Rotzinger et al. find coupling capacitors shift f0 by about 3% and neglect it [C-004]; here it is included.

**Alternatives.** Open-end capacitance (neglected) would lower all L_mw by roughly 2–3% (B-11), giving 0.94–1.05; substrate permittivity ±2% could add 2% more (C then ≈0.92, about 8%). The T_c convention matters (B-06) and is stated in the claim.

**Standard practice.** Six independent depositions, measured widths, two techniques (P-11, P-17). No blind choice of T_c convention is possible to verify; the alternatives are disclosed (P-9).

**Strongest reading.** For these six films, with these conventions, the two determinations agree to about 8%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 3; Methods, Uncertainties; C-004
- **Summary:** Ratios recomputed; the named omitted systematics do not push them clearly past 8%.

### B-03: Largest sheet inductances

**Check.** From L = 4.012 nH/□, w = 5.99 µm, gap 28.5 µm, the 260-square C resonator comes out at 1.52 GHz; from 2.062 nH/□ and w = 2.56 µm the longest D resonator at 1.38 GHz. Both match Fig. 2 (±0.05 GHz).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 2
- **Summary:** Frequencies recomputed from the quoted values match Fig. 2.

### B-04: Summary statistics of the discrepancy

**Check.** Mean of the six deviations +1.1%. Without C_c (Supp. Table 3): 1.003, 1.118, 0.998, 1.081, 1.048, 1.003. A, C and F then agree within 0.3%, so the correction improves B, D, E and worsens A, C, F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Supplementary Table 3
- **Summary:** Recomputed; without coupling correction the mean is +4.2% and the maximum 11.8%.

### B-05: Excess scatter

**Check.** χ² from Table 1 = 19.0 (B contributes 12.5); with 3.4% added in quadrature χ² = 6.0 for six films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputed: χ² ≈ 19; adding 3.4% in quadrature gives χ² ≈ 6.

### B-06: Sensitivity to the T_c convention

**Claim (verbatim).** "with the 10% or 90% points of the transition instead" (Results p.4; Supp. Table 2)

**Internal evidence.** Supplementary Table 2 reproduces the quoted 0.84–1.09 (C) and 0.94–1.16 (D). These are points of the fitted logistic. Interpolating the plotted data of Fig. 1 (vector graphic) to 10% and 90% of R(4 K) gives T = 1.55 and 2.11 K (C), 1.63 and 2.16 K (D), 1.68 and 2.15 K (E), against fitted 90% points of 1.94, 1.94 and 1.92 K. The ratios L_mw/L_tr then span 0.87–1.18 (C), 0.97–1.29 (D) and 0.97–1.24 (E).

**Literature.** Not a literature question.

**Alternatives.** Superconducting fluctuations round the upper knee; which point is physical is not settled by either definition, and a data-based 90% point depends on the normal-state background chosen.

**Reply from the paper.** The Discussion (p.9) says 'of the fitted transition', and Supplementary Table 2 says the same. The Results sentence does not, and Fig. 1 shows that the fit departs from the data at the upper knee.

**Standard practice.** Model-free crossings (P-16).

**Strongest reading.** The midpoint ratio is robust; the convention sensitivity is at least as large as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Supplementary Table 2
- **Would settle it:** Recompute Supplementary Table 2 from interpolated data.
- **Summary:** The spans hold for the fitted curve; the data's own 90% points give higher ratios: 1.18 (C), 1.29 (D), 1.24 (E).

### B-07: Error in predicted frequency

**Check.** √1.077 − 1 = 3.8%; D: √1.046 − 1 = 2.3%; C: −1.8%. Holds at fixed geometry and capacitance, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** √1.077 − 1 = 3.8%; other films at most 2.3%.

### B-08: No ordering of deviations

**Check.** In order of ρ: 0.975, 1.077, 0.980, 0.964, 1.026, 1.046.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** Ratios are non-monotonic in ρ.

### B-09: Practical use of Eq. (1)

**Check.** Follows from B-02; the text disclaims a universal accuracy and excludes the 10 nH/□ regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Discussion
- **Summary:** Scoped to the measured range and the stated corrections.

### B-10: Gap insensitivity

**Check.** C′ ∝ 1/ln[4(w+2s)/w] for narrow strips: a 1 µm gap change alters C′ by 0.67% (D) and 0.8% (C).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods, Dimensions
- **Summary:** Conformal-map estimate gives 0.7–0.8%.

### B-11: Open-end fringing capacitance

**Claim (verbatim).** "would lower L□k,mw by up to a few percent; its fractional effect depends on the length and geometry of each resonator, so it is not a common offset" (Methods p.13–14)

**Internal evidence.** The size ('a few percent') agrees with a rule of thumb that each open end adds about (w+2s)/4 ≈ 16 µm (recalled, not checked against a source; hence Low). On 950–1450 µm resonators two ends give 2.2–3.4%. Per resonator it varies, but all chips have similar w+2s (about 63–64 µm, using measured widths and the gaps of the analysis) and lengths, so the per-film shift differs by well under 1%.

**Literature.** No source opened.

**Alternatives.** The coupled end is partly covered by C_c, which would roughly halve the estimate.

**Standard practice.** An electromagnetic simulation of one resonator per geometry (P-22).

**Reply from the paper.** The paper states the omission and leaves it out of the error bars (p.13–14), and the effect does differ from resonator to resonator. Between films, which share the design lengths, the difference is small.

**Strongest reading.** The omission shifts all films by a similar few percent in the same direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Methods, Uncertainties; Fig. 2
- **Would settle it:** EM simulation of open ends and coupler.
- **Summary:** The size is plausible, but the film-level effect is nearly common to all films.

## Group B summary

- Verdicts: 9 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, C-01
- Registry changes made in this phase: none
