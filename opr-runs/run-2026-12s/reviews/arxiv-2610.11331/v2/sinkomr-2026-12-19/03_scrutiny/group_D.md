# Group D: Two-component analysis of PL

### D-01: AIC from 434.0 to 378.4

**Check.** Fig. 4's legend gives 434.0 and 378.4. Back-calculation from Eq. 3 (N = 49): single MAE = 14.5, two-component MAE = 7.9 yield ΔAIC = 55.6, consistent with 56 and with the residual scales in Fig. 4 (about ± 45 for the single fit, about ± 20 for the two-component fit). A single spectrum (the 30th) is shown; the median over the series, 53, is stated in S4.3 (C-09). Not recomputed from the spectrum (data on GitHub, not reached).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the reported AICs are mutually consistent with the Eq. 3 and the residual amplitudes.

### D-02: DW from 0.86 to 1.99

**Check.** Both values appear in Fig. 4 and the residuals visibly change from a smooth undulation to scatter. A model with two more free parameters, fitted by MAE to the same 49 points, will usually reduce the autocorrelation of the residuals; the value 1.99 is what that implies, not a separate test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the values appear in Fig. 4 and agree with the residual traces.

### D-03: Thresholds 4.70 and 5.28 eV

**Claim (verbatim).** "In the optimum, the n = 1 component sets in at 4.70 eV and the n = 2.5 component at 5.28 eV." (Sec. 4.3, p. 7; Abstract)

**Internal evidence.** The values are the optimum of a five-parameter MAE fit to one spectrum with the exponents fixed at 1 and 2.5; Fig. 4 shows the n = 1 component as a straight line reaching about 750 at 6.2 eV and the n = 2.5 component reaching about 490 (± 30, read by eye). No uncertainty, no confidence region and no result for other spectra of the PL series are given, although 60 spectra were measured; the order of the thresholds in the unconstrained fit is reversed relative to Gobeli and Allen, and the paper uses that order for its interpretation (D-06, D-07). The thresholds depend on the fixed exponents, and no other exponent pair is tried; the paper says the exponents were fixed "to avoid local minima". The abstract states "with fixed exponents (n = 1 and 2.5)", so the limitation is stated.

**Literature.** [2] for the exponents (C-002, recall).

**Alternatives.** Other exponent pairs (for example 1.5 and 3, 2 and 3) or a free n would move the thresholds; a time-averaged threshold shift during the scan would also produce a low-threshold, slowly rising component.

**Standard practice.** A fit result carries an uncertainty (P-3) and a statement of its sensitivity to fixed inputs (P-11).

**Strongest reading.** The numbers are the optimum for this model and this spectrum, with fixed exponents; they are not shown to be properties of the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4; S5; Abstract
- **Would settle it:** the thresholds with confidence intervals across all 60 PL spectra and for a grid of fixed exponent pairs.
- **Summary:** model-conditional fit values for one spectrum, with no uncertainty.

### D-04: The two-component fit confirmed the breakdown

**Claim (verbatim).** "A two-component fit confirmed the breakdown for the p-type sample" (Conclusions, p. 9; Sec. 4.3)

**Internal evidence.** Fig. 4: ΔAIC = 56, DW 0.86 → 1.99, residual undulation removed; S4.3: median ΔAIC 53 across the PL series (stated, not shown). The ΔAIC far exceeds 10 whatever the exact rule, and the constrained fit in S5 (same k, ΔAIC < 1) shows that the gain comes from the model structure, not from extra parameters. So the single power law is inadequate for PL, as the DW flag said. The check is not independent in the strong sense (same data, same residuals, a more flexible model), and the AIC is computed with an independent-error likelihood that the single-law residuals violate, which inflates ΔAIC but not its sign. The paper itself words the finding as the order of thresholds and "two possible origins", not as proof of two emitters (Sec. 4.3).

**Literature.** [10] for ΔAIC > 10 (C-006, abstract only; the abstract does not state the rule; unverified).

**Alternatives.** Any sufficiently flexible smooth curve (five parameters instead of three) would also remove the structure; see F-01 for what that does to "requires a multi-component analysis".

**Standard practice.** Model comparison by AIC at equal data is standard; a second model class of equal complexity would make the comparison informative about the cause (P-8, P-13).

**Strongest reading.** A five-parameter two-power-law model with fixed exponents fits PL (spectrum 30, and by the paper's statement the series) much better than the three-parameter single power law, and removes the residual structure. This confirms that the single power law is inadequate; it does not by itself show two emitting components.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 4.3; S4.3; S5; C-006
- **Summary:** a better-fitting two-law model confirms inadequacy of the single law, not the presence of two emitters.

### D-05: The gain comes from the order of the thresholds

**Check.** S5, Fig. S10: constrained fit (n = 2.5 below n = 1 threshold) reaches AIC 433.4 (ΔAIC < 1), DW 1.08; the free fit is 378.4. Equal k means the difference is structural. The constrained optimum is one local solution from a single optimiser start as described; whether it is the global constrained optimum is not stated, but the n = 2.5 term at 4.10 eV and n = 1 at 5.85 eV looks like a single-component fit and is plausible as the constrained optimum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** equal-parameter models differ by ΔAIC ≈ 55, so the structure, not k, carries the gain.

### D-06: The direct transition near the surface is not supported as the origin

**Check.** The sentence is conditional on the fixed exponents and rests on D-05: when the n = 1 term is forced above the n = 2.5 term, the fit collapses to a single component. This follows from the fits shown. The conclusion about the direct transition as the origin would change with different exponents (the paper says so in S5: n1 = 1 "does not discriminate between these origins").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** conditional on the fixed exponents, the constrained model fails to describe the data.

### D-07: Two possible origins, not distinguished

**Claim (verbatim).** "The spectrum is consistent with two possible origins that the present data do not distinguish: the valence band on the bulk side, raised toward the Fermi level by downward band bending, and surface or gap states near the Fermi level" (Sec. 4.3, p. 7)

**Internal evidence.** The statement is hedged, and neither origin is tested. Each faces a difficulty visible in the paper. Origin (i): a depletion-approximation estimate (my calculation: W = √(2εVbi/qN) with ε = 11.7 ε0, Vbi = 0.9 eV from the paper's pinning estimate) gives W = 34, 18 and 11 nm for N = 10¹⁸, 3.5 × 10¹⁸ and 10¹⁹ cm⁻³, and a change of band bending within the 2.5 nm escape depth of 0.13, 0.23 and 0.37 eV, against the 0.6 eV threshold difference to be explained; about 0.84 eV needs N near 10²⁰. S5 itself says the condition "is marginal at 10¹⁸–10¹⁹ cm⁻³". Origin (ii): S4.2 argues that gap-state density (10¹²–10¹³ cm⁻²) is small compared with the valence band within the escape depth (10¹⁵ cm⁻²), so its emission "is weak" and not seen in PH, NH, NL; but in the PL fit the n = 1 component is about 750 of about 1250 at 6.2 eV and carries all of the yield below 5.28 eV (Fig. 4, ± 50 read by eye), so gap-state emission would have to be some 10²–10³ times stronger per state than the valence band, which is not argued. A third explanation, surface change under UV during the scan, is not discussed.

**Literature.** [3] (C-003, metadata only) for gap-state emission on H-terminated n⁺ Si; this is a different doping type.

**Alternatives.** Drift of the surface potential (Table S3: PL's Φ falls by 0.36 eV after one scan); scattering; a different exponent assignment.

**Standard practice.** Alternatives are normally tested by a measurement with a different outcome (P-8): angle-resolved or photon-flux-dependent PYS, or the same sample in vacuum.

**Strongest reading.** The fit's low-threshold component could come from emission close to EF; the two candidate origins are named and the paper says it cannot choose. Each has a quantitative strain that the paper partly states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: S4.2; S5; Fig. 4; C-003
- **Would settle it:** PYS on PL in vacuum and at different times after HF treatment, with CPD taken immediately after each scan, and a PH or n⁺ control.
- **Summary:** hedged, but each origin has a size problem the paper only partly states.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (E-04), D-04 (F-01)
- Registry changes made in this phase: none
