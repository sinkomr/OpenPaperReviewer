# Group D: Angle correction, resolution and broadening

### D-01: High-accuracy recovery

**Claim (verbatim).** "Here we show that the electronic structure can be recovered from magneto-ARPES spectra with high accuracy" (Abstract; Sec. VI; Fig. 5(d,j,e,k))

**Internal evidence.** Raw (Fig. 5(c,i)) and corrected (d,j) data are shown side by side, which is a strength: rotations of up to about 355° and contraction to about a quarter of the zero-field radius are undone and the hexagon and cone return. The residual ΔθF reaches −1.1° on θF of about 11° (10%). At 6.7 mT a gap-like suppression appears (Fig. 6), at −8.6 mT the x-direction MDC peaks nearly merge into the background (Fig. 5(k)), and deviations near the low-energy cut-off are stated.

**Literature.** Huang et al. describe compensation of rotation and contraction as relatively straightforward and broadening as the harder problem [C-001].

**Alternatives.** Residuals could come from the spot-field offset the paper proposes, from pattern-centre or angle-zero choices, from the B = 0 scaling, or from model parameters (B-04; work-function difference, Topic 2 [C-002]). None is separated by measurement.

**Standard practice.** No quantitative metric beyond ΔθF, no uncertainty, no scale factor, no code or data (P-2, P-3).

**Reply from the paper.** Sec. IV sets the ±1° residual against an intrinsic width of 0.8° to 1.1°. That gives its size, not an uncertainty, and says nothing about line shapes.

**Strongest reading.** Rotation and contraction are removed well enough to recover the Fermi-surface contour to about 10% and the Dirac-cone dispersion qualitatively at the fields shown away from the focal point; spectral line shapes are not recovered, because broadening remains.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(f,l), Fig. 6, Sec. IV
- **Would settle it:** A quantitative comparison of corrected and zero-field cubes (peak positions and widths against energy and azimuth) with uncertainties, on repeated field settings.
- **Summary:** Fermi-surface size and shape are recovered to about ±1° (about 10% of kF); the Dirac-point region is not recovered at the higher fields, and no error budget is given.

### D-02: Fermi angle deviations within ±1°

**Check.** The Angle y point at 6.7 mT in Fig. 5(f) reads −1.10 ± 0.05°. All other points are within ±1°. No uncertainties are given for ΔθF.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(f)
- **Would settle it:** State 'about 1°' or give uncertainties on ΔθF.
- **Summary:** Fig. 5(f) shows ΔθF = −1.10° along y at 6.7 mT, just outside ±1°.

### D-03: Sign pattern of the residuals

**Check.** Opposite signs hold for the four other non-zero-field settings in Fig. 5(f,l) but not at −5.4 mT, where x ≈ −0.31° and y ≈ −0.77°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(l)
- **Would settle it:** Uncertainties on ΔθF would show whether the −0.31° is distinct from zero.
- **Summary:** At −5.4 mT, Fig. 5(l) shows both components negative (about −0.31° and −0.77°).

### D-04: Offset as cause

**Claim (verbatim).** "These deviations are attributed to a slight offset between the beam spot and the magnetic-field center." (Sec. IV)

**Internal evidence.** Only the asymmetry itself is offered.

**Literature.** No source.

**Alternatives.** Pattern-centre or normal-emission calibration, sample tilt, work-function patch fields, coil tilt, or model parameter errors would also give asymmetric residuals.

**Standard practice.** Vary the spot position at fixed field and show the residual change (P-7).

**Strongest reading.** An estimate supports plausibility: in the independent trajectory calculation (sample 2.0 to 3.0 mm above the coil centre), a 10 µm lateral displacement changes the inferred angle by about 0.2° to 2° at 4.3 to 8.6 mT and by at most 0.3° at 3.6 mT, so an offset of order 10 to 20 µm could produce residuals of the observed size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** ΔθF against deliberate spot displacement at fixed field.
- **Summary:** The offset is plausible in size but is neither measured nor varied.

### D-05: Zero-field distortions

**Check.** Pfau et al. model a sample-to-holder work-function difference producing a local potential that a large bias overcomes [C-006]. The attribution is routine; no measurement here isolates it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-006
- **Summary:** A known effect for small samples with low-energy photoelectrons, though not tested here.

### D-06: High momentum resolution kept

**Claim (verbatim).** "while maintaining high momentum resolution even when strong trajectory aberrations are present" (Abstract; Fig. 5(b,h))

**Internal evidence.** Field broadening is 0.29° at 3.6 mT and 1.17 ± 0.35° at 6.7 mT on 0.8° (80 V); 0, 0.42° and 1.60 ± 0.48° at 4.3, 5.4 and 8.6 mT on 1.1° (20 V). Total widths at the largest fields are 1.42° and 1.94°, about 0.016 and 0.022 Å−1 (E = 1.7 eV, θ = 11°). The broadening is enough to produce an apparent gap (Fig. 6).

**Literature.** Huang et al. report 4.4° broadening at 3.2 mT with a larger source and a different coil [C-001], so the improvement is large, though other conditions differ too.

**Alternatives.** None needed: the paper's own numbers decide.

**Standard practice.** State the resolution achieved against field (P-3).

**Reply from the paper.** Sec. IV bounds the broadening by 2Δθ0 and Sec. VI says focal regions prevent high resolution. The Abstract states neither limit, and at 6.7 and 8.6 mT the width is 1.8 times the zero-field one.

**Strongest reading.** Up to about 4 mT the added broadening is small (at most 0.3°); at 6.7 to 8.6 mT it is comparable to or larger than the intrinsic width, still far narrower than earlier coil results.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,h,k), Fig. 6
- **Would settle it:** Restate with numbers: width against field for each bias.
- **Summary:** Line widths grow by about 1.8 times at 6.7 mT (80 V) and −8.6 mT (20 V); resolution stays near the zero-field width only at lower fields.

### D-07: Whole accessible range

**Claim (verbatim).** "Furthermore, we can maintain high momentum resolution over the whole accessible field range." (Sec. I)

**Internal evidence.** Sec. IV: close to the critical field 'no angle distribution can be resolved'. Sec. VI: focal points prevent high-resolution measurements 'regardless of the spot size'. The coil reaches 10 mT and the 20 V focus is near 6.6 mT. Data stop at 8.6 mT.

**Literature.** No source.

**Alternatives.** None.

**Reply from the paper.** 'Accessible' could mean only the fields between focal windows (Sec. VI). The sentence does not say so, and widths still grow by about 1.8 times at −8.6 mT.

**Standard practice.** Conclusions matched to results (P-12).

**Strongest reading.** High resolution is kept over parts of the range, away from focal points. Not marked headline: the sentence is in Sec. I only; the abstract form is D-06.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Sec. VI, Fig. 5(g,h)
- **Would settle it:** Replace with the field intervals, per bias, where a stated width is achieved.
- **Summary:** The paper states that near the 7 mT focal point, inside the 10 mT range, no angular distribution can be resolved.

### D-08: Broadening agrees with simulation

**Claim (verbatim).** "The results in Fig. 5(b,h) show that the field broadening is less than 2∆θ0 and in agreement with our simulations." (Sec. IV, Fig. 5(b,h))

**Internal evidence.** Read from the embedded Fig. 5 image: 80 V points (0.29, 1.17°) sit on the curve. At 20 V only the −8.6 mT point (1.60 ± 0.48° against 1.33°) agrees; the −4.3 and −5.4 mT points lie below the curve by more than five and ten error bars. The 2Δθ0 bound is satisfied everywhere.

**Literature.** No source.

**Alternatives.** The curve's definition (maximum deviation over the spot) need not equal a quadrature-subtracted width; that would need a conversion, not given, that applies to 80 V too. An independent estimate for ±10 µm gives about 0.2 to 0.5° at 4.3 mT and 0.5 to 1.5° at 5.4 mT, below the curve; the range covers sample heights of 2.0 to 3.0 mm above the coil centre and two angle definitions.

**Standard practice.** State how the simulated Δθ is computed and compare like with like (P-26).

**Reply from the paper.** The points lie at or below the curve and under the 2Δθ0 bound (Sec. IV, Fig. 5(h)), so the model errs towards more broadening than observed.

**Strongest reading.** The broadening is no larger than simulated, and below 2Δθ0; quantitative agreement holds at 80 V and at −8.6 mT only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(h)
- **Would settle it:** The definition and parameters of the simulated Δθ, and a comparison of the same width measure for data and simulation.
- **Summary:** The 80 V points match their curve and the 2Δθ0 bound holds, but at 20 V the curve is about 0.8° at 4.3 mT (data 0, +0.15) and 2.1° at 5.4 mT (data 0.42 ± 0.13).

### D-09: Origin of broadening

**Claim (verbatim).** "Broadening is therefore dominated by the different fields that the electrons from different locations of the sample experience." (Sec. IV)

**Internal evidence.** Data do not exceed the spot-size simulation.

**Literature.** The virtual-spot mechanism is discussed by Huang et al. [C-001].

**Alternatives.** Statistics, fitting choices, field noise and lens effects are not tested. No spot-size variation.

**Standard practice.** A spot-size series at fixed field (P-7).

**Strongest reading.** The data are compatible with finite-spot broadening as the main source; they do not isolate it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,h)
- **Would settle it:** Width against spot size at fixed field.
- **Summary:** Finite-spot broadening bounds the data, leaving little room for other sources, but only one spot size was measured and the 20 V comparison fails quantitatively.

### D-10: Apparent gap is an artifact

**Claim (verbatim).** "However, it is most likely an artifact related to momentum broadening as discussed in previous magneto-ARPES studies" (Sec. IV, Fig. 6)

**Internal evidence.** Convolving the zero-field cube by 1.2° deepens the EDC dip from about 0.78 to 0.68 (6.7 mT: 0.64).

**Literature.** Huang et al. showed the same for Bi2Se3 [C-001]. Fu et al. define the gap as gµB B and measure g = 18 [C-004]: 7 µeV at 6.7 mT, against structure tens of meV wide. (Eq. (3) as written, without a factor 1/2, would give twice that with the same g.)

**Alternatives.** A Zeeman gap is excluded by size.

**Standard practice.** Control by convolution (P-23) done.

**Strongest reading.** The claim holds, more firmly than the paper argues.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001; C-004
- **Summary:** Convolved zero-field data reproduce the dip, and the expected Zeeman gap of about 7 µeV is thousands of times smaller than the feature.

### D-11: What would reveal the gap

**Claim (verbatim).** "Larger fields and/or a smaller spot size are required to unambiguously observe the gap opening." (Sec. IV)

**Internal evidence.** The paper states 1 meV energy resolution.

**Literature.** Fu et al. measure a surface-state g factor of 18 and define the gap as gµB B [C-004]: about 10 µeV at 10 mT. Huang et al. likewise call their field too small for Zeeman splitting [C-001].

**Alternatives.** A proximity or exchange gap in a magnetic sample is a different case.

**Standard practice.** Compare effect size with resolution (P-24).

**Strongest reading.** 'Larger fields' is right, by two orders of magnitude (about 1 T for a 1 meV gap); the 'or a smaller spot' route does not exist in this coil.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Eq. (3); C-004
- **Would settle it:** State the expected gap size next to the resolution.
- **Summary:** Much larger fields are required; a smaller spot alone cannot reveal a gap of about 10 µeV with 1 meV resolution and far broader lines.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
