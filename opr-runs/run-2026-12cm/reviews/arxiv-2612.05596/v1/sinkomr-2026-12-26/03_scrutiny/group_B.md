# Phase 3: Group B, Perovskite films before cycling

### B-01: Cubic perovskite on all three layers

**Check.** Fig. 2a shows the same reflection set in all three traces. A weak reflection near 12.5° (the position expected for PbI2) is visible and not discussed; it does not change the statement. The composition itself is not stated anywhere. The peak positions listed in the accompanying text are garbled and the cited source [4] could not be read (C-001).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The same reflections appear for all three films.

### B-02: Peak shift as relief of compressive strain

**Claim (verbatim).** "the observed shift of the main diffraction plane to, the lower diffraction angle for the TCA films grown on solvent treated 2PACz films imply a lattice expansion or relaxation of residual compressive strain" (p. 7, Fig. S2a)

**Internal evidence.** The paper's own Fig. 2a shows that ET minus control is about -0.14° for every reflection from 13.8° to 50°: (100) -0.14, (110) -0.15, (111) -0.14, (200) -0.14, (210) -0.14, (220) -0.13, 43° -0.13, 50° -0.14 (measured from the embedded figure, ±0.05°). The broad substrate reflection near 30° (assigned here to ITO) moves by -0.14° too. A lattice strain e gives Δ(2θ) = -2 tanθ · e, so a -0.14° shift at (100) (e ≈ 1.0 %) would be -0.43° at (220) and -0.54° at 50°. A constant offset is what a sample-height or zero error produces. The sign is also wrong: a film under in-plane compression is expanded out of plane (e_zz = -2ν e_xx/(1-ν)), so relaxing it moves symmetric-scan peaks to higher 2θ, not lower. Relaxing in-plane tension would give the observed sign, but not the rigid shift.

**Literature.** Perovskite films annealed on ITO/glass are reported to be in in-plane tension with out-of-plane compression, from thermal-expansion mismatch with the substrate [C-002, C-006]. A nanometre-thick monolayer does not replace the substrate in setting film stress.

**Alternatives.** Sample-height or zero offset between mounts fits a constant shift; a composition difference would scale with tanθ.

**Standard practice.** Substrate reference, several reflections, and sin²ψ (GIXRD) measurement (P-11).

**Strongest reading.** Same phase; peak positions differ by a rigid offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-002; C-006
- **Would settle it:** Re-measure with an internal standard (or refit using the ITO peaks) and do a sin²ψ measurement.
- **Summary:** The shift is the same at all angles, including the substrate peak, so it is not strain; the sign argument is also reversed.

### B-03: PL quenching means better extraction and less recombination

**Claim (verbatim).** "the solvent-modified 2PACz interfaces has suppressed interfacial recombination and extract holes more efficiently than the untreated control" (p. 7, Fig. 2b)

**Internal evidence.** Fig. 2b shows peak counts control > DMF > ethanol (about 3.7, 3.0, 2.45 ×10^6); the text writes the order as 'control > ET > DMF' while saying ET quenches most. One film each, no absolute calibration, no lifetime.

**Literature.** Steady-state intensity falls both when carriers leave and when they recombine non-radiatively at the interface; transport layers commonly add non-radiative recombination [C-003]. The paper later (p. 9) reads the same quenching as 'reduced non-radiative recombination', which lower luminescence does not show.

**Alternatives.** Added non-radiative recombination at the washed interface; different film thickness, optical out-coupling or excitation spot. None excluded.

**Standard practice.** Time-resolved PL or absolute PLQY / quasi-Fermi-level splitting on neat and contacted films (P-12).

**Strongest reading.** PL counts are lower on the washed layers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-003
- **Would settle it:** Absolute PLQY and TRPL with and without the HTL.
- **Summary:** Lower steady-state PL cannot by itself show faster extraction or less recombination.

### B-04: Perovskite surface onset converges

**Check.** The three curves in Fig. 2c overlap and extrapolate to 5.55 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Curves overlap in Fig. 2c.

### B-05: Grain area rises 3-7 %

**Claim (verbatim).** "the mean domain area increases from 0.028 µm² (control) to 0.030 µm² (ethanol) and 0.029 µm² (DMF), i.e., roughly a 3-7% increase" (p. 8, Fig. 2d-f, S3)

**Internal evidence.** The percentages follow from the means (+7.1 %, +3.6 %). No uncertainty, image count or grain count is given, and the distributions are in Fig. S3, not supplied. A 3-7 % area difference (1.7-3.5 % in diameter) is used later to explain higher current.

**Alternatives.** Threshold and segmentation choices, and choice of image, can move a mean by this much.

**Strongest reading.** The reported means differ by 3-7 % in the analysed images.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Grain counts, standard errors over several images and samples.
- **Summary:** The difference is small and given without any uncertainty.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
