# Phase 3: Group C, Third harmonic in the Bi2Se3 SSRR

### C-01: THG peak and polarization

**Claim (verbatim).** "signature of THG, at the 3rd order harmonic of the pump beam (Fig.2c, green and blue curves, acquired on two different samples from separated fabrication runs) was only measured when the polarization of the pump beam coincides with the dipolar orientation of the SSRR" (Section 2.2, p. 6)

**Internal evidence.** Green and blue peaks are at 9.68 and 9.65 ± 0.02 THz with heights about 0.29 and 0.26 above baseline; other excursions reach about 0.15 and 0.12. 3 × 3.22 THz = 9.66 THz. The red crossed trace is flat at that position. The traces differ in fine structure. The red trace looks smoother than the others, which is not explained.

**Literature.** Reference 27 reports no signal from a bare metal ring array on the same substrate type [C-003], for a different but similar geometry.

**Alternatives.** Pump leakage: excluded by the frequency. QCL emission at 9.7 THz: unlikely in a GaAs active region. Harmonic from the metal rings or the Si substrate: would also follow polarization; not measured here.

**Standard practice.** Film-free control (P-25) and power exponent at the line (P-24) are normal; the former is answered only indirectly by [C-003].

**Strongest reading.** A third-harmonic line from these two resonator devices under co-polarized pumping. Two devices and two ~7 h scans make chance coincidence unlikely.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c; C-003
- **Summary:** Two devices show a peak near 3 times the pump frequency at about twice the largest noise excursion, absent with crossed polarization; film-free control and line-resolved power law are missing.

### C-02: Third-harmonic frequency

**Check.** 9.75 THz is 3 × 3.25 THz (nominal). The measured pump line is 3.22 THz and the peaks in Fig. 2c sit at 9.65-9.68 THz; the simulations use 9.63 THz. The thickness unit is missing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c
- **Would settle it:** Quote the measured peak position.
- **Summary:** The plotted peaks are at 9.65 to 9.68 THz, matching 3 × 3.22 THz, not 9.75 THz.

### C-03: Conversion efficiency

**Claim (verbatim).** "a consistent intensity was measured for the THG signal ~ (1.3 ± 0.3)×10-5 of the pump signal" (Section 2.2, p. 6)

**Internal evidence.** Only "gain conversion of the lock-in amplifier and FTIR aperture diameter" are named. Fig. 2c is normalized. The Ta filter transmission at 9.7 THz, the ratio of bolometer and interferometer response at 9.7 and 3.22 THz, and the way a peak height (or area) in a step-scan spectrum was turned into a power are not given. The 2, 4 and 1 mm filter thicknesses differ between sections.

**Literature.** Reference 27 states Ta-filter transmissions of about 55-65% at about 6 THz cut-off and assumes a flat bolometer response from 3 to 10 THz [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Calibrated relative response and stated formula.

**Strongest reading.** A third-harmonic signal of order 10^-5 relative to the pump at the detector.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 17; C-003
- **Would settle it:** Give the raw pump and harmonic lock-in spectra with gains, filter curve and response correction.
- **Summary:** The order of magnitude may be right, but no calibration chain, filter transmission, detector response or uncertainty budget is given, so the value cannot be reproduced.

### C-04: Noise floor

**Check.** Largest off-peak excursions 0.15 and 0.12 against peaks 0.29 and 0.26: 0.5 to 0.7 × 10^-5. The definition of the noise level (rms or maximum) is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** State rms noise and how it was computed.
- **Summary:** Fig. 2c noise excursions are about half the peak height, about 0.7 × 10^-5 on the quoted scale, so the margin is about a factor of two.

### C-05: Crossed polarization

**Check.** Fig. 2c covers 8.8 to 10.3 THz only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Show the 6.4 THz region.
- **Summary:** The third-harmonic band is shown; no spectrum at the second harmonic is shown for this sample.

### C-06: SHG null in Bi2Se3

**Check.** Neither figure nor SI shows sample A below 8.8 THz, so the sensitivity of the null is unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Show the sample A spectrum from 5 to 12 THz with its noise floor.
- **Summary:** The spectrum around 6.4 THz for sample A is not shown.

### C-07: Comparison with graphene

**Check.** [C-003]: experimental THG 0.95 × 10^-5, comparable with 1.3 × 10^-5 as both were defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reference 27 reports 0.95 × 10^-5 for its graphene array.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: splits or merges, or none: none
