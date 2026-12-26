# Group F: Window transmission

### F-01: transmission formula

**Check.** Derivation: a load at TL seen through a window of transmission τ at Tp presents τ TL + (1-τ) Tp. The same output then gives TRF,ref = τ TRF,win - (1-τ) Tp, so τ = (TRF,ref + Tp)/(TRF,win + Tp). This is Eq. 13, neglecting reflections. [C-007] writes the same relation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from a one-element attenuator model.

### F-02: a second independent estimate

**Claim (verbatim).** "The ∆Tsys gives a second independent transmission estimate" (Sec. II-E)

**Internal evidence.** Tnoise = TRF + P*/m uses the same lines and spectra as TRF. Calculation: with TRF = -T* and P* = m T* + b, Eq. 5 gives Tnoise = b/m, the ordinary Y-factor noise temperature of that pump line. It is therefore a second estimator that does not need the crossing, but not independent data. The two also differ: above 325 GHz the traced mean transmission is 0.961 from ΔTsys and 0.969 from ΔTRF. Calculation: for a lossy element the P*/m term should rise by only about (1/τ - 1) × 25 K ≈ 0.8 K, but the traced ΔTsys exceeds ΔTRF by about 2.5 K on average there. So P*/m changed by more than the window explains, or TRF carries an error that P*/m compensates.

**Literature.** Not needed.

**Alternatives.** A change of pump or standing waves between the two configurations.

**Standard practice.** An independent check uses different data (P-12).

**Strongest reading.** A second (plain Y-factor) analysis of the same spectra, close to the first at low frequency and differing at high frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Fig. 7b,c
- **Would settle it:** Comparison with a measurement of the window that uses different data.
- **Summary:** A second estimate, but from the same spectra (by Eq. 5 the Y-factor result), differing from the first above 325 GHz.

### F-03: agreement with simulation

**Claim (verbatim).** "The agreement between the straight-line extraction and the simulated transmission gives a quality check of the calibration procedure" (Sec. II-E)

**Internal evidence.** Traced means over 283-364 GHz: 0.970 measured, 0.971 simulated. Point by point the rms difference is 0.007 and the correlation coefficient about 0.1-0.2 (depending on how the curve is traced), so the simulated ripple is not reproduced; the shaded band (about ±0.01) is as large as that ripple. TRF does not depend on KIF (C-03), so this comparison cannot check the IF calibration.

**Literature.** [C-007] reports 97-99 % transmission for its window from time-domain spectroscopy and Y-factor measurements; agreement at the percent level is expected.

**Alternatives.** Any method sensitive to a 3 % loss would agree in the mean.

**Standard practice.** State the comparison quantitatively and use a measured, not only simulated, reference (P-25).

**Strongest reading.** The band-average transmission agrees with the simulation to about 0.2 %, within a scatter of 0.7 %. The paper claims only "a quality check", shows the spread as shading (Fig. 7c), and TRF does not use the IF calibration, so no conclusion beyond the wording of this sentence changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; C-007
- **Would settle it:** Comparison with a measured transmission of the same window, with band-average uncertainty.
- **Summary:** Only the mean level agrees; the IF calibration is not tested at all.

### F-04: resolving small losses

**Claim (verbatim).** "the method can resolve small additional optical losses using only hot/cold receiver measurements performed in two configurations" (Sec. II-E)

**Internal evidence.** ΔTRF is about 9 K on average against a spread of a few kelvin (Fig. 7a,b), and the two spectra in Fig. 7a are separated at nearly every frequency. A 3 % loss is therefore detected on band average. Per-frequency precision is about ±1 % (shading), and repeatability is untested (see E-02).

**Literature.** [C-007] gives the same scale of added noise, 2-12 K, for its window.

**Alternatives.** A drift between configurations of the size of the Fig. 6a/7a difference would mimic or hide the effect; the agreement with the expected 3 % makes this unlikely for this run.

**Standard practice.** A repeat without insertion would give the noise floor (P-6); it would be good to have.

**Strongest reading.** The claim as written: a few-percent loss was resolved from two hot/cold configurations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 3 % loss is clearly detected and matches independent expectation; repeatability untested.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
