# Phase 3: Group A, Sample, data and temperature dependence

### A-01: Sample Tc and doping

**Check.** Tc is stated with its method; p follows from the cited Tc(p) relation, which was not opened. Ref. 24 lists the same crystal as p = 0.10 [C-011], a rounding or relation difference that changes nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-011
- **Summary:** Routine characterization, stated with method and uncertainty.

### A-02: Linear in-field data

**Check.** The plotted points (recovered from the vector figure) refit linearly with rms residuals 0.15–0.24 mW/K²m over 0.1–0.8 K and slopes 17.9–18.9 mW/K³m. A shared free exponent came out at 0.99 (0.1–0.8 K) and 1.05 (all points), near the paper's 0.96.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; paper: footnote 25
- **Summary:** Refit of the plotted points confirms linear behaviour at 1–15 T.

### A-03: Zero-field downturn as decoupling

**Claim (verbatim).** "a low-temperature downturn for B = 0 (likely an artifact of electron-phonon decoupling [26])" (Sec. III, p. 3; Appendix, p. 5, Fig. 4)

**Internal evidence.** The Eq. A.1 fit describes the data; a refit of the plotted points gives Tdec ≈ 0.135 K, r ≈ 0.13 and α ≈ 13.1, α/(1+r) ≈ 11.6 mW/K²m. The paper quotes Tdec but not r, n, α or β, and reports no contact resistance.

**Literature.** Smith et al. derive downturns from phonon–electron decoupling and compare with data in normal and superconducting states [C-010].

**Alternatives.** An intrinsic zero-field effect would give the same curve shape. The fit has five parameters and cannot separate the two. The downturn disappears at 1 T, where κ0/T has risen by only about 6 %; the paper infers Tdec ≲ 60 mK there but does not say why Tdec should fall by more than a factor of 2.5.

**Standard practice.** A contact-resistance value or a second contact preparation on the same crystal would test decoupling (P-22).

**Strongest reading.** The zero-field curve is consistent with decoupling from a κ/T whose intercept is about 13 mW/K²m.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-010
- **Would settle it:** Remake the contacts (different resistance) and repeat the B = 0 sweep, reporting contact resistance.
- **Summary:** Fit is consistent with decoupling, but no independent test of that cause is shown.

### A-04: Direct evidence of weaker coupling

**Claim (verbatim).** "Direct evidence that electrons and phonons are more weakly coupled at B = 0 is the fact that the κ/T curve at B = 0 exceeds the B = 1 T curve at temperatures above ∼ 0.4 K" (Appendix, p. 5, Fig. 4(a))

**Internal evidence.** The crossing is real. Refits give a zero-field slope of 23.6–23.8 mW/K³m above 0.25 K, against 17.9–18.9 at 1, 3, 8 and 15 T: about 30 % higher at zero field and flat from 1 to 15 T.

**Literature.** No source is cited.

**Alternatives.** If phonons are scattered by quasiparticles, more field-induced quasiparticles should lower the slope further between 1 and 15 T, where κ0/T rises from 15 to 23. It does not. Vortex scattering or a change in the phonon term for another reason is not excluded.

**Standard practice.** A comparison across fields of the fitted phonon term, with an account of its field dependence, is what the statement needs.

**Strongest reading.** The phonon-like T slope is larger at B = 0 than in any finite field measured; that alone does not show weaker electron–phonon energy coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1 and 4
- **Would settle it:** Fields between 0 and 1 T, to see how the slope goes from 23.6 to 18.
- **Summary:** Higher zero-field slope is indirect, and its field dependence is unexplained.

### A-05: Linear zero-field fit

**Check.** Refits give 12.9–13.0 mW/K²m for lower limits of 0.25–0.5 K, inside 14 ± 2. The dashed line is in Fig. 4(b), not 4(a) as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** Reproduced: 12.9–13.0 mW/K²m; panel label is wrong.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
