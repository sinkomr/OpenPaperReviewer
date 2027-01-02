# Phase 3: Group F, Harmonics in heterostructures and derived quantities

### F-01: Second harmonic in H1 and H2

**Claim (verbatim).** "Remarkably, we retrieved clear SHG peaks" (Section 2.4, p. 14)

**Internal evidence.** Measured on the Fig. 5 raster (45 px/THz): H1 peak 6.42 ± 0.02 THz (at 2 × 3.22 = 6.44), height about 1.0; largest other excursion about 0.67 (near 5.3 THz), and about 0.47 between 6 and 7.5 THz. H2 peak 6.58 ± 0.02 THz, height 0.96; largest other about 0.63. 2 × 3.22 = 6.44 THz; the H2 THG feature (9.75 THz) would imply 6.50 THz. The pump shoulder near 3.3 THz is much weaker than the main line, so it is a poor source for 6.58 THz. Each trace has hundreds of points, so a single spike of this size is weak evidence. The figure shows one trace per device and no repeat.

**Literature.** SHG in Bi2Se3 is established as possible [C-001], with a smaller yield than THG there.

**Alternatives.** Noise spike or lock-in pickup; SHG from the metal rings, which split-ring arrays are known to produce in another frequency range [C-005]; QCL or ambient emission. None is tested.

**Standard practice.** Repeat scans, film-free DSRR, crossed polarization, power law at the line: all absent. SI S11 uses a broadband bolometer signal whose quadratic coefficient is consistent with zero (F-05).

**Strongest reading.** H1-DSRR shows a candidate feature at twice the pump frequency, about twice the nearby noise. Unlike the sample A line (C-01), it has no second device, repeat or polarization null.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 5; SI Fig. S9b
- **Would settle it:** Repeated H1/H2 spectra with crossed-polarization and bare-DSRR controls, and P² scaling of the 6.44 THz line.
- **Summary:** H1 has one unrepeated feature at 6.42 THz, 1.5 times the largest noise spike; the H2 feature is at 6.58 THz, not twice the 3.22 THz pump; no control or polarization test exists.

### F-02: Third harmonic in H1 and H2

**Claim (verbatim).** "and slightly weaker THG peaks in both H1 and H2 for the DSRR array" (Section 2.4, p. 14)

**Internal evidence.** H1: 9.64 THz, height 0.63, against noise up to about 0.67. H2: 9.75 THz, height 0.55, against several excursions of 0.58-0.63. The labels pick these features because of where they are, not because they stand out. H1's feature is broader than single spikes and stands about 1.8 times above the excursions between 8.5 and 11 THz (about 0.37), which favours it; H2's does not stand out locally either.

**Literature.** Not a literature matter.

**Alternatives.** Random noise.

**Standard practice.** A detection criterion (for example a stated multiple of rms noise) and repeats.

**Strongest reading.** A possible weak feature near 9.65 THz in H1; nothing demonstrable in H2.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Averaged repeat spectra with stated rms noise.
- **Summary:** H1 has a locally prominent but unrepeated, uncontrolled feature at 9.64 THz; H2's marked feature is smaller than several noise excursions.

### F-03: No harmonics in H SSRRs

**Check.** Black traces: noise only. The null is limited by a noise amplitude comparable to the DSRR features. The proposed cause (weak enhancement) is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The SSRR traces show no feature at either harmonic above their noise.

### F-04: Up-conversion at 6.4 and 9.7 THz

**Claim (verbatim).** "to achieve up-conversion in the 6.4 (even) – 9.7 (odd) THz frequency range." (Abstract)

**Internal evidence.** Rests on C-01 (holds), F-01 and F-02 (do not).

**Literature.** See C-01 and F-01.

**Alternatives.** As there.

**Standard practice.** As there.

**Strongest reading.** Third-harmonic generation at about 9.66 THz from two SSRR devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 5
- **Would settle it:** As F-01.
- **Summary:** Third-harmonic output near 9.7 THz is shown for the transferred-film SSRR; even-order output at 6.4 THz is not established.

### F-05: Quadratic term in power fit

**Claim (verbatim).** "while contains both a 2nd and 3rd order power law in panel b, retrieved on sample H1" (SI S11)

**Internal evidence.** A = 0.10 ± 0.36 (0.3σ), B = 0.079 ± 0.011. Data span only 1.8-2.5 W, where x² and x³ are nearly degenerate, and the signal is the total filtered bolometer output with a negative offset (−0.87), not the 6.4 THz line.

**Literature.** Not a literature matter.

**Alternatives.** Bolometer threshold, QCL mode changes or thermal signal.

**Standard practice.** Wider power range and spectrally selected detection.

**Strongest reading.** The filtered signal rises superlinearly with pump power.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S9 caption
- **Would settle it:** Power dependence of the 6.44 THz line over a decade in power.
- **Summary:** The fitted quadratic coefficient is 0.10 ± 0.36, consistent with zero, so no second-order term is shown.

### F-06: A/B ratio

**Claim (verbatim).** "we extract a ratio A/B = 1.25±0.37, in agreement with the experimental ratio 1.296" (SI S11)

**Internal evidence.** σ(A/B) ≈ (A/B) √((0.36/0.10)² + (0.011/0.079)²) = 1.27 × 3.6 ≈ 4.6 (covariance not given). The ratio of the two terms at pump power x is A/(B x): 0.63 at 2 W, 0.51 at 2.5 W. 1.296 = 3.5/2.7 from Table 1.

**Literature.** Not applicable.

**Alternatives.** The match of 1.25 with 1.296 carries no weight given the error.

**Standard practice.** Propagate with the fit covariance.

**Strongest reading.** None for the ratio.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S9 caption, Table 1
- **Would settle it:** Fit covariance, or drop the comparison.
- **Summary:** The quoted coefficients give A/B = 1.3 ± 4.6, and A/B has units of power, so it cannot be compared with a dimensionless efficiency ratio.

### F-07: Cubic law for sample A

**Claim (verbatim).** "The results agree with a polynomial fit accounting for a purely 3rd order power law (S8a), for the sample A" (SI S11)

**Internal evidence.** y = −0.48 + 0.098 x³. Points jump from about 0.33 to 0.65 near 2.1 W and then plateau, well outside the 0.07 error bars. The exponent was fixed, not fitted; no alternative exponent is compared. Detection is broadband after a Ta filter.

**Literature.** Reference 27 used the same kind of fit [C-003].

**Alternatives.** Any convex function, including a thermal or threshold response, fits comparably over a 1.4-fold power range.

**Standard practice.** Free exponent, wider range, spectral selection.

**Strongest reading.** The filtered signal increases with pump power. The third harmonic of sample A rests on frequency and polarization (Section 2.2, Fig. 2c), not on this fit, so no conclusion depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S9a
- **Would settle it:** Log-log power dependence of the 9.66 THz line with a free exponent.
- **Summary:** A cubic with a free negative offset over 1.8-2.5 W does not fix the exponent, and the data show a step the fit misses.

### F-08: Common origin of THG

**Claim (verbatim).** "The THG retrieved on both the H1 and H2 DSRRs are in broad agreement with the CE values found on the simple Bi2Se3 SRR transferred on SiO2/Si, testifying to the very similar origin of the nonlinear process." (Discussion, p. 14)

**Internal evidence.** Table 1: 1.3, 2.7, 1.9 × 10^-5. A is measured in transmission with an SSRR, H1 and H2 in reflection with DSRRs.

**Literature.** Not applicable.

**Alternatives.** Noise peaks normalized the same way give values of the same size.

**Standard practice.** Same geometry and calibration.

**Strongest reading.** The three quoted numbers have the same order of magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 5
- **Would settle it:** Establish F-02 first, then compare power and polarization dependence.
- **Summary:** The H1 and H2 third-harmonic values come from features at noise level, and similar magnitude in different geometries would not show a common origin.

### F-09: Contrast with other reports

**Check.** [C-001]: about 0.005% SHG against about 0.04% THG. The quoted table values (3.5 ± 1 against 2.7 ± 0.7) overlap within uncertainty, so the excess itself is not significant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reference 39 indeed finds SHG weaker than THG, so a reported SHG above THG differs from it.

### F-10: Table 2 recomputation

**Claim (verbatim).** "By estimating the electric field at the TH from the experimental CE, we then obtain the χ3 shown in the following table." (Discussion, p. 15, Table 2)

**Internal evidence.** χ3 = E_TH/(L E0³) × 4 c n/(3π ν), E_TH = E0 √CE, E0 = 8.7e4 V/m, L = 2e-9 m, n = 1.8, ν = 9.63e12 Hz. L E0³ = 1.32e6 V³/m²; 3πν/(4cn) = 4.20e4 m⁻¹. E_TH = 314, 452, 379 V/m for A, H1, H2, giving χ3 = 5.7e-9, 8.2e-9, 6.9e-9. Any common power of CE fails too: the table ratios H1/H2 = 1.33 and A/H2 = 0.48 need exponents 0.8 and 1.9.

**Literature.** Relation from reference 14 not opened.

**Alternatives.** A per-sample L or E0 could explain it; none is stated.

**Standard practice.** Give inputs per sample and uncertainties.

**Strongest reading.** Values of order 10^-8 m²/V² follow from the inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15, Tables 1, 2
- **Would settle it:** State per-sample inputs.
- **Summary:** With the stated inputs only H2 reproduces; H1 gives 8.2e-9 instead of 9.2e-9 and sample A 5.7e-9 instead of 3.3e-9 m²/V².

### F-11: χ3 comparable to graphene

**Claim (verbatim).** "The extrapolated χ3 values, in the combined TI/resonator system, are of the same order of magnitude than those retrieved in graphene χ(3)~10-9 m2/V2" (Discussion, p. 15)

**Internal evidence.** E0 = 8.7e4 V/m equals √(Z0 P/A) for 2.5 W (source peak output) on a 0.4 mm spot; with 0.7 mm it is 5.0e4 V/m and χ3, scaling as E0⁻² at fixed CE, would be about 3 times larger. The resonator enhancement is not included, so the value is a device-effective one, not a film property. L = 2 nm is assumed; SI S1 uses about 1 nm per surface. No uncertainty. H1 and H2 values rest on noise-level features.

**Literature.** The graphene comparison value was not checked at source (reference 14 full text not opened).

**Alternatives.** Not applicable.

**Standard practice.** Error budget and stated field at the sample.

**Strongest reading.** An effective χ3 of order 10^-9 to 10^-8 m²/V² for sample A, if CE is right.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 15; C-003
- **Would settle it:** Calibrated CE, measured spot and on-sample power, error propagation.
- **Summary:** At most an effective value of order 10^-9 to 10^-8 for the Bi2Se3 SSRR follows; it uses an uncalibrated CE, an assumed 2 nm thickness and source-output rather than measured on-sample field.

### F-12: Seven orders above QCLs

**Check.** [C-006], abstract: |χ3ω| ≈ 1e-14 (m/V)² at 10.7 µm. Against it, 1e-9 is five orders larger. Even the paper's 7e-16 gives log10(1.4e6) = 6.1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite the source of 7e-16 or use the measured value with its wavelength.
- **Summary:** The cited measurement (reference 19) is 1e-14 (m/V)² for a mid-infrared coupled quantum well at 10.7 µm, not 7e-16 for a THz QCL; 1e-9/7e-16 is also about six orders.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-04
- Registry changes made in this phase: splits or merges, or none: none
