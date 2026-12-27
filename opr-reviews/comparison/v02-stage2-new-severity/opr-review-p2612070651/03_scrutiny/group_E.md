# Group E: The coherent oscillation: observation and quantities

### E-01: A damped coherent oscillation at about 1.4 THz

**Claim (verbatim).** "The resulting residual reveals a clear damped coherent oscillation, which is described well by a damped-sinusoid fit (Methods), yielding a period of T = 715.9 ± 13.2 fs (frequency f = 1.397 THz), decay time of τ = 411.8 ± 29.3 fs" (p. 15)

**Internal evidence.** The arithmetic is right (1/0.7159 ps = 1.397 THz; the stated uncertainty on T is 1.8%). The feature exists in the data: Fig. 2b shows a minimum at about 0.25 ps and a rebound to about -0.06 at about 0.5-0.65 ps in the raw trace, and SI Fig. 7b shows the same dip and partial recovery at three fluences after division by fluence. What is less secure is that it is a periodic oscillation. (i) The decay time of 0.41 ps against a period of 0.72 ps gives Q = π f τ ≈ 1.8; the amplitude falls to 18% after one period, so the record (3 ps in 30-fs steps) contains about one dip, one rebound and a possible weak second excursion within the noise (Fig. 3a residual after about 1.2 ps is within about +-0.005, against a first amplitude of about 0.04). (ii) The residual is the data minus a fitted background that steps to -0.065 within the instrument response; the +0.04 residual at t0 and hence the "positive first half-cycle" are products of that assumed step, with τbg, t0 and the fit window unreported (Methods p. 27-28). (iii) The FFT in Fig. 3b of a 3-ps window has a resolution of about 0.33 THz; its maximum (about 0.35) is at about 1.4-1.5 THz but bins of about 0.2 stand at 0.7-1.0 and 2.5 THz. (iv) The uncertainties are the standard errors of one least-squares fit to one trace, and do not include the effect of the background model or of t0. A two-exponential background with a partial recovery of time constant about 0.3 ps, which the SHG trace of the same sample shows (Fig. 2c) and ref. 22 fits (τ2 ≈ 0.29 ps, C-002), would also produce a dip and rebound without periodicity. The paper does not compare such a background.

**Literature.** DECP and ISRS oscillations in absorbing solids are standard (refs. 47, 49); the oscillation is in a different observable (X-ray superlattice intensity) from the reflectivity of ref. 47, for which the theory was derived.

**Alternatives.** A relaxational overshoot of the electronic response; a coherent mode at a somewhat different frequency within the FFT resolution; a beating of two modes. Only the first is a different physical statement from the one in the paper, and nothing in the paper excludes it.

**Standard practice.** A coherent-oscillation claim is normally supported by several resolved periods, a fit repeated with different backgrounds and windows, and a fit uncertainty that includes them (P-10, P-21). Here one trace, one model, and one cycle and a half.

**Strongest reading.** A damped transient with a dip near 0.25 ps and a rebound near 0.6 ps, reproduced at three fluences, which is consistent with a heavily damped (Q ≈ 2) mode near 1.4 THz; the frequency to two significant figures is not established, and an overshoot without periodicity is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b, Fig. 3a,b, SI Fig. 7b, Methods p. 27-28
- **Would settle it:** The fit repeated with alternative backgrounds (two exponentials) and windows with the parameter spread reported, and a longer, finer scan of the 0.2-2.5 ps window.
- **Summary:** A dip and rebound at about 0.25 and 0.6 ps are reproducible; a periodic 1.4-THz oscillation with a 1.8% period uncertainty rests on one trace, one background model and one and a half cycles.

### E-02: Acoustic deformations cannot account for the 1.4-THz oscillation

**Check.** For a 100-nm film with v = 5.88 nm ps^-1, the lowest standing-wave frequency is v/2d = 0.029 THz (29 GHz); 1.4 THz would be the 48th harmonic, and a q → 0 shear strain has comparable or lower frequencies. The argument is sound as an order-of-magnitude estimate, and the paper limits itself to q → 0 acoustic deformations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Film acoustic modes lie in the tens-of-GHz range, far from 1.4 THz.

### E-03: Phase close to the cosine limit supports the displacive assignment

**Claim (verbatim).** "The phase obtained from fitting the oscillation residual, φ = 26.6 ± 4.6° (Methods), lies close to the cosine limit (φ = 0°) and well away from the sine limit expected for an impulsively driven mode (φ = 90°), providing independent support for the displacive assignment." (p. 19)

**Internal evidence.** The stated phase is 26.6° with a standard error of 4.6°, which is 5.8 standard errors away from the cosine limit and about 14 from the sine limit. "Close to the cosine limit" therefore describes a phase that, by the paper's own statistics, is not the DECP value; tan(26.6°) = 0.5, so the fitted waveform has a sine admixture of half the cosine amplitude. Two things are missing from the error bar. (i) The phase is defined relative to t0 and the oscillation period is 716 fs: a timing error of 10 fs changes φ by 5°; the XFEL timing accuracy of 7 fs rms (Methods p. 26) is stated for the shot-to-shot correction, but how t0 was set in the fit is not. (ii) The step in the background and the oscillation start at the same instant in the model, so φ and the background step are correlated, and no variation of the background model is reported (P-10). The conclusion that the phase is nearer cosine than sine survives an additional error of about +-20°.

**Literature.** Zeiger et al. predict cos(ω0 t) for A1 modes excited displacively, with t = 0 at the pump peak (C-006, abstract). Stevens et al. show that impulsive and displacive generation are the two limits of a general scheme with real and imaginary parts of the Raman tensors, and that a displacive character appears when the imaginary part dominates (C-010, abstract), so an intermediate phase is expected in an absorbing medium, and a cosine phase is the displacive limit, not an exclusive signature of one specific model.

**Alternatives.** A mixed displacive and impulsive generation (as the intermediate phase indicates); a phase set by the background model or t0; a relaxational overshoot (E-01).

**Standard practice.** A phase claim needs a stated t0 and a systematic error on it (P-26).

**Strongest reading.** The fitted waveform is nearer to a cosine than to a sine with respect to the assumed t0, which is compatible with predominantly displacive generation; the phase departs from the pure DECP value by 27° and no uncertainty from t0 or background was propagated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 3a, p. 15, p. 19; C-006; C-010
- **Would settle it:** The phase fitted with t0 as a free parameter and with alternative backgrounds, with the spread reported.
- **Summary:** The phase is nearer cosine than sine but 27° (5.8 standard errors) from the DECP value, and the error bar omits t0 and background-model effects.

### E-04: Decomposition of the fast descent into a step plus the first half-cycle

**Check.** Fig. 3a shows the fitted background and oscillation reproducing the measured trace, and the paper's explanation of the 0.3-ps descent follows from that fit. As a description of the fit it is accurate; whether the decomposition is unique is a matter for E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit in Fig. 3a does reproduce the descent as a step plus a half-cycle.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-01, F-09), E-03 (F-09)
- Registry changes made in this phase: none
