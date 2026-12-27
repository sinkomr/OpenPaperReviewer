# Group B: Antiferromagnetic order and fluctuations

### B-01: Internal field 25 mT along c

**Check.** Recomputed: (0.275 + 0.10) MHz / 2 / 7.29 MHz/T = 25.7 mT. Ref. 19 [C-003] gives 25 mT and uses H parallel to [110] data to establish the c orientation. The peaks at 1.2 T are weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A; C-003
- **Summary:** Splitting of about 0.375 MHz gives 26 mT; ref. 19 reports 25 mT and fixes the c orientation with [110] data.

### B-02: AFM persists at 4.5 T

**Check.** Fig. 2E: As(2) FWHM rises from about 0.03 to 0.27 MHz between 0.25 and 0.15 K, far outside the error bars. The broadening is site selective, which points to a static internal field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2E
- **Summary:** As(2) FWHM jumps from about 0.03 to 0.27 MHz below TSC at 4.5 T.

### B-03: No AFM at 8 T

**Check.** Fig. 2F: both FWHMs stay between 0.045 and 0.075 MHz. A change of 0.02 MHz corresponds to about 1 mT of half-splitting, so a 25 mT-scale field is excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F
- **Summary:** FWHM changes at 8 T are within about 0.02 MHz, bounding any static splitting at a few mT.

### B-04: AFM critical field about 7 T

**Check.** Fig. 3A: 10±3 mT at 6 T and 1±2 mT at 8 T, nothing between. The data establish disappearance between 6 and 8 T. The value 7 T is taken over from the Phase I kink, not measured from H_int. The 6 and 8 T points also come from different setups.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Would settle it:** Measure H_int at 6.5, 7 and 7.5 T in one setup.
- **Summary:** The data bracket the disappearance between 6 T (10±3 mT) and 8 T (about 0); there is no point that selects 7 T.

### B-05: AFM originates from phase I

**Claim (verbatim).** "Unlike early-stage samples, the AFM state persists in the SC2 phase and vanishes only when phase I is suppressed at 𝐻0 , demonstrating that the AFM order originates from phase I." (Conclusion, p. 10; also p. 4-5)

**Internal evidence.** AFM is present at 6 T and absent at 8 T (Fig. 3A); the Phase I kink is near 7.1 T (Fig. 3C). The early-to-new sample comparison moves both scales upward.

**Literature.** Ref. 19 [C-003] reports the same crystals have AFM onset at TN close to TSC, below T0 of about 0.5 K, and that sample quality changes the magnetism. Ref. 10 [C-009] places the Phase I boundary meeting Tc near 6 T.

**Alternatives.** Both orders may improve together with disorder reduction without one producing the other; AFM may be tied to superconductivity (onset at TSC).

**Standard practice.** A causal statement needs a control that moves one scale and watches the other (P-6). Two samples from different studies, one bracket of 2 T, do not provide it.

**Strongest reading.** In this crystal the AFM and Phase I field ranges are compatible, and both are larger than in early samples, which suggests a link.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A; C-003; C-009
- **Would settle it:** Vary H0 independently (pressure, field angle, samples) and show that the AFM critical field follows it.
- **Summary:** A coincidence of two critical fields within a 6-8 T bracket supports a link; it does not demonstrate that the magnetic order originates from phase I.

### B-06: Sample homogeneity explains robustness

**Check.** This paper shows no homogeneity measure. Ref. 19 [C-003] reports NQR widths less than half those of the early crystal, supporting the premise. That homogeneity alone raises H0 is inferred from two samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Report linewidth and TSC for this crystal against the early crystal.
- **Summary:** Better homogeneity is documented in ref. 19, not in this paper; that it causes the higher H0 is plausible but untested.

### B-07: 1/T2 tracks phase I at 1.2 T

**Check.** Fig. 4A (1.2 T) rises from about 0.6 K and flattens below 0.35 K, as does the As(1) FWHM in Fig. 2D. The muSR comparison (ref. 12) was not checked. The wording is a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A
- **Summary:** The rise of 1/T2 below T0 and its plateau below TSC follow the As(1) FWHM in Fig. 2D; the claim is hedged.

### B-08: Fluctuations slowed by field

**Check.** Ref. 19 [C-003] also attributes the NQR/muSR difference to time scales. The field-induced slowing needs a zero-field 1/T2 reference, which Fig. 4 lacks (lowest field 1.2 T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** Measure 1/T2 at zero field (NQR) in the same crystal.
- **Summary:** The NQR/muSR time-scale difference is reasonable; slowing under field is not tested because no zero-field 1/T2 is compared.

### B-09: Curie-Weiss-like divergence

**Check.** The rise on cooling is clear at both fields. No functional form is fitted. At 8 T the As(1) maximum is near 0.25 K, above TSC of about 0.2 K (Fig. 4A).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A
- **Would settle it:** Fit 1/T2(T) and state the Curie-Weiss temperature and range.
- **Summary:** 1/T2 rises on cooling, but no Curie-Weiss fit is shown, and at 8 T the maximum lies above TSC, not below it.

### B-10: Quantum critical point near 4.5 T

**Claim (verbatim).** "The divergence of 1/𝑇2 is strongest at 4.5 T, suggesting the proximity of a quantum critical point or the critical end point near this field (23)." (p. 6)

**Internal evidence.** 1/T2 at 4.5 T exceeds that at 1.2 and 8.0 T (Fig. 4). Three fields give no location better than "between 1.2 and 8 T".

**Literature.** Ref. 23 [C-004] (specific heat to 21 T) argues that field-induced Phase-I and SC2 quantum critical points do not produce the non-Fermi-liquid behaviour, which varies weakly with field. It does not support this use.

**Alternatives.** Enhanced 1/T2 near 4.5 T may reflect the spread of internal fields in the AFM state or the SC1-SC2 boundary.

**Strongest reading.** Fluctuations seen by 1/T2 are stronger at 4.5 T than at the other two fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A; C-004
- **Would settle it:** Map 1/T2 at several fields between 2 and 7 T and fit the field dependence of the characteristic temperature.
- **Summary:** Three fields cannot locate a critical point, and ref. 23 reports that field-induced quantum critical points do not explain the non-Fermi-liquid behaviour.

### B-11: AFM fluctuations from As(2)

**Check.** From Fig. 4 at 4.5 T, 1/T2 rises about 6-fold at As(1) and about 11-fold at As(2) between 0.9 and 0.25 K. The wording is a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Summary:** The relative rise of 1/T2 is larger at As(2); the inference is hedged.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
