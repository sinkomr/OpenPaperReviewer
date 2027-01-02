# Group D: Temperature dependence

### D-01: The two injection amplitudes track each other

**Claim (verbatim).** "The normalized temperature traces of A1 (T ) and A2 (T ) overlap perfectly, as both arise from injection processes." (p. 3; Fig. 2e)

**Internal evidence.** In Fig. 2e A2 lies near A1, with differences up to about 0.04. Both plotted series match the half-wave-plate fits of Fig. S4d, not the quarter-wave-plate fits of Fig. S4b that the caption also points to. The S4b A2, normalized to its 40 K value (about 0.024, 0.013 at 55 K, 0.011 at 61 K), does not fall in the same way, though these small values carry large reading error.

**Literature.** Not a literature matter.

**Alternatives.** None.

**Standard practice.** The source of each plotted series should be stated. (P-13, P-16)

**Strongest reading.** The linear-pump A2 falls roughly as A1 does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** State which scan each series comes from and show both normalized sets with error bars.
- **Summary:** The A2 plotted in Fig. 2e follows A1 only approximately and seems to come from the half-wave-plate scans.

### D-02: Temperature law of the helicity-odd term

**Claim (verbatim).** "we find C(T ) ∝ (TN − T )0.41" (p. 3; Figs. 2e, S4e)

**Internal evidence.** (28/28)^0.41 to (4/28)^0.41 gives 1.00, 0.86 (49 K), 0.57 (61 K), 0.45 (64 K), which matches Fig. 2e. The window 40–67 K is T/T_N = 0.59–0.99, mostly outside a critical region; T_N is fixed.

**Literature.** Not a literature matter.

**Alternatives.** The exponent depends on T_N and on the window.

**Standard practice.** Uncertainty and a fit-range test are needed for an exponent. (P-8, P-14, P-21)

**Strongest reading.** C(T) has an order-parameter shape with an effective exponent near 0.4 in this window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Quote the exponent with uncertainty for several windows and a free T_N.
- **Summary:** The plotted C follows the 0.41 law, but no uncertainty or range test is given.

### D-03: Agreement with the SHG exponent

**Claim (verbatim).** "consistent with the critical exponent extracted from second harmonic generation measurements45" (p. 3)

**Internal evidence.** A fit of my digitization of the paper's own SHG data (Fig. 1d, square root of intensity less a small background, T_N = 68 K, 40–67 K) gives β ≈ 0.33–0.36.

**Literature.** Ref. 45, arXiv version, reports β = 0.29 ± 0.01 for a 15 µm crystal and about 0.3 overall [C-001]; the published version was not opened.

**Alternatives.** The published article may quote another value.

**Standard practice.** Two exponents are consistent only within stated uncertainties. (P-14, P-18)

**Strongest reading.** Both quantities grow like an order parameter, with exponents of roughly 0.3–0.4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-001
- **Would settle it:** Give the uncertainty of 0.41 and the ref. 45 value being compared.
- **Summary:** The cited preprint gives 0.29 ± 0.01 for bulk, and no uncertainty on 0.41 is given to make the two agree.

### D-04: Temperature law of the injection amplitude

**Claim (verbatim).** "the injection current scales as A1 (T ) ∝ (TN − T )1.07" (p. 3; Figs. 2e, S4)

**Internal evidence.** Fig. 1g is the linearly pumped emission at 0 ps. Digitized, with the 1.7 V/cm background removed, it keeps about 0.65–0.75 of its 40 K value at 61 K and 0.5–0.7 at 64 K. A1 keeps 0.24 and 0.13 in the half-wave-plate fits (Fig. S4d, the values plotted in Fig. 2e) and 0.13 and 0.05 in the quarter-wave-plate fits (Fig. S4b). The raw linear-pump points of Fig. 2c at φ = 0° show it without a fit: about 8.9 V/cm at 40 K and 1.15 at 61 K. Power laws with T_N = 68 K fitted to Fig. 1g give β of about 0.25–0.4; S4b gives about 1.3.

**Literature.** Not a literature matter.

**Alternatives.** The authors can answer that the angle scans agree with each other: two waveplate series give a fast-falling A1, and the half-wave-plate A2, an oscillation amplitude, falls similarly. So Fig. 1g is the outlier, and a different spot, fluence or heating in that run could explain it; the paper states no such difference. Which measurement represents the injection current cannot be decided from the paper.

**Standard practice.** The same observable measured two ways must agree, or the difference be explained (P-13). (P-6, P-7, P-8, P-13, P-14)

**Strongest reading.** A1 in the angle scans falls much faster than the order parameter; it is not shown that the injection current does.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g against Figs. 2c, 2e, S4b,d
- **Would settle it:** Measure the fixed-polarization peak field and the angle scans in one cooldown at stated fluence, and say why Fig. 1g differs.
- **Summary:** The paper's own linear-pump sweep (Fig. 1g) falls far more slowly with temperature than the fitted A1.

### D-05: Temperature dependence separates shift from injection

**Claim (verbatim).** "we demonstrate that the circular shift and linear injection currents have different temperature dependence" (p. 3; abstract)

**Internal evidence.** Within the quarter-wave-plate scans (Figs. 2c, S4a,b), taken on one spot at one fluence, A1 and C plainly differ: C/A1 goes from about 0.2 at 40 K to 0.9 at 61 K. That much is shown. But Fig. 1g, a direct measurement of the linearly pumped emission, gives β of about 0.25–0.4, close to C or to the SHG order parameter (about 0.33 from Fig. 1d) as far as a comparison without uncertainties can tell (D-04). So it is not established that the currents, as opposed to the angle-scan terms, differ.

**Literature.** Not a literature matter.

**Alternatives.** Fig. 1g may have been taken under conditions that change the temperature law; the paper states none.

**Standard practice.** A discriminating test needs both channels from data that agree with the other measurement of the same current. (P-9, P-11, P-13)

**Strongest reading.** In the angle scans the helicity-independent and helicity-odd terms have different temperature laws.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 2c, S4a–d; Fig. 1g
- **Would settle it:** Measure A1, C and the fixed-polarization peak field in one cooldown at stated fluence.
- **Summary:** The angle-scan terms differ in temperature dependence, but Fig. 1g leaves the injection current's own temperature law in doubt.

### D-06: Lifetime explains the different exponents

**Claim (verbatim).** "This difference can be attributed to the additional temperature dependence of the injection current on the carrier lifetime" (p. 3)

**Internal evidence.** τ is extracted only at 15 K. If A1 ∝ L·τ with L ∝ (T_N−T)^0.41, then τ ∝ (T_N−T)^0.66, falling by a factor of about 3.6 from 40 K to 64 K; Fig. 3-type analysis at several temperatures would show it.

**Literature.** Theory has the injection current proportional to a relaxation time [C-004]; it does not give its temperature law in MnPSe3.

**Alternatives.** The 1.07 exponent may not describe the current at all (D-04).

**Standard practice.** An attribution needs the quantity attributed to be measured. (P-5)

**Strongest reading.** Injection currents depend on lifetime and shift currents, to first order, do not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Would settle it:** Extract τ(T) from difference-to-sum spectra between 15 K and 64 K.
- **Summary:** No lifetime was measured as a function of temperature, and the difference it explains is in doubt.

### D-07: The lattice background is temperature independent

**Check.** After subtracting 79 K, the 70–76 K curves lie within about ±0.25 V/cm of zero, consistent with Fig. 1g.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Subtracted curves from 70 to 76 K are flat and near zero.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
