# Phase 3: Group A

### A-01: Two lasers give the same result

**Check.** No spectrum or number comparing the 770 nm pulsed and 785 nm cw excitation is shown. The two lasers are also used on different samples (p. 2), so the comparison in Figs. 1 and 2 cannot test it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B
- **Would settle it:** One spectrum of the same sample with each laser.
- **Summary:** The comparison is asserted and no data are shown.

### A-02: Substrate does not emit

**Check.** No measurement of the bare substrate or of an unirradiated piece is shown (P-4). The point matters a little because a second ensemble with a different D is proposed later (B-07), and the substrate is one place to look for it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A
- **Would settle it:** ODMR or PL with the substrate face illuminated, or a depth scan.
- **Summary:** No substrate control is shown.

### A-03: RF field calibration

**Claim (verbatim).** "we consider the RF field strength in the ODMR simulation calibrated to the applied RF power in the experiment." (Sec. III A 1, p. 5 (repeated p. 6))

**Internal evidence.** The only support is that the applied power corresponds to an 'expected' Rabi frequency of about 1.2 MHz. No Rabi oscillation or other field measurement is reported. Two different RF structures (CPW at 30 dBm, five-turn coil at 15 dBm) are assigned the same value.

**Literature.** Barry et al. note that cw-ODMR optimization depends on the MW drive relative to other broadening [C-009].

**Alternatives.** The visual agreement of Figs. 1 and 2 does not fix B1: line positions barely depend on it and colour scales differ.

**Standard practice.** P-3. A reviewer estimate shows a calibration was available from the paper's own data. Inputs: Bres of f2,2 at 15 MHz is 0.7063 mT (25 dBm) and 0.6883 mT (30 dBm) (Table II); resonance condition of Eq. (53) with the shift of Eq. (54), g3⊥ = 0.1. One parameter, the drive at 30 dBm, reproduces both positions to about 2 µT with Ω = gµB B1/h ≈ 5.1 MHz (B1 ≈ 180 µT), which scales to B1 ≈ 33 µT at 15 dBm, against about 54 µT assumed. This assumes Eq. (54) holds, the shift is purely AC Stark and the coil response is linear in power; it is an estimate, not a measurement.

**Strongest reading.** The drive in the simulation is of the right order for the experiment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A 1; Table II
- **Would settle it:** Rabi oscillations, or a fit of the power-dependent shifts and widths, at the sample.
- **Summary:** Calibration rests on an expected Rabi frequency, not a measurement.

### A-04: Low-pass filter and the 17.2 MHz drive

**Claim (verbatim).** "a 15 MHz long pass filter (Minicircuits SLP-15+) was inserted after the RF amplifier to attenuate harmonics of the drive frequency." (Sec. II B, p. 2; Sec. IV A, p. 15)

**Internal evidence.** The text calls the SLP-15+ a '15 MHz long pass filter' used to attenuate harmonics. Attenuating harmonics requires passing low frequencies; 'long pass' is evidently meant in the wavelength sense. It was in line for both the 15 and the 17.2 MHz scans, and 17.2 MHz lies above the stated 15 MHz corner. The attenuation of the drive at 17.2 MHz is not given, so the dBm values for 17.2 MHz (Table I) are not the values delivered to the coil.

**Literature.** A search listing gives passband DC-15 MHz and 17 MHz cutoff; the datasheet itself could not be opened [C-010].

**Alternatives.** Attenuation at 17.2 MHz would matter only where the best power is the largest tried, which is the case for f2,2 (30 dBm): its 17.2 MHz responsivity and F* may be drive-limited.

**Standard practice.** P-3, P-9. The insertion loss at both frequencies should be stated.

**Strongest reading.** A filter was used to suppress harmonics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B and IV A
- **Would settle it:** Measured RF amplitude at the coil at 15 and 17.2 MHz.
- **Summary:** Mislabelled filter; drive loss at 17.2 MHz, above its corner, is not stated.

### A-05: Choice of g3⊥

**Check.** Simin et al. give g3⊥ + g3∥/2 = 0.5 ± 0.2 and g3⊥ − g3∥/2 = −0.1 ± 0.4 [C-002], that is g3⊥ = 0.2 with an uncertainty of about 0.2, so the description is correct. The choice of 0.1 sets the single-photon DQ strength and is declared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source gives 0.2 with a large uncertainty.

### A-06: Coherence-time bound

**Check.** From Eq. (11), 1/T2 = 3kT + 4kL ≥ 3kT = 3/(4T1), so T2 ≤ (4/3)T1. The algebra is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (11)
- **Summary:** Follows from Eq. (11).

### A-07: Nuclear configuration probabilities

**Check.** Recomputed from Eq. (16) with 1.1 % 13C and 4.7 % 29Si: P000 = 0.537, P001 = 0.318, P002 = 0.086, P100 = 0.018. All agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (16)
- **Summary:** Recomputation agrees.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
