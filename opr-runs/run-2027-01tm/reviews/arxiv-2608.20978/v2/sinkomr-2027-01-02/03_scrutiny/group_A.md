# Phase 3: Group A, Sample, structure and doping

### A-01: Measurement settings

**Check.** Routine values for a 6 eV laser µ-ARPES system. No Fermi-edge or calibration data are shown, which is usual for a letter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** Routine instrument settings; no calibration data shown.

### A-02: Monolayer identification

**Check.** The stack is shown (Fig. 1a) and the measured bands show no second-layer doubling and agree in outline with monolayer DFT (Fig. 1d). The contrast calibration itself is stated, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; SI p. 14
- **Summary:** Optical contrast plus a single-layer-like band structure consistent with monolayer DFT.

### A-03: Glide symmetry protects crossings

**Check.** Muechler et al. give this mechanism for nonsymmorphic monolayer tellurides without spin-orbit coupling [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010
- **Summary:** Standard nonsymmorphic argument, as in the cited work for the isostructural tellurides.

### A-04: Inversion symmetry

**Check.** Jiang et al. call monolayer TaIrTe4 centrosymmetric [C-004] and Li et al. impose inversion symmetry [C-003]. The preprint of ref. 24 instead says the lattice symmetry permits a Berry curvature dipole [C-002], which needs broken inversion; that concerns its devices and is not resolved here. This matters for claim G-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-003
- **Summary:** Agrees with two cited works; the preprint of ref. 24 treats its devices as non-centrosymmetric.

### A-05: Fermi level relative to band top

**Claim (verbatim).** "we find that our samples are degenerately doped with the chemical potential lying ∼ 7 meV below the valence band maximum" (p. 7)

**Internal evidence.** A Fermi-surface pocket at Γ is visible (Fig. 2a), so the sample is hole doped. The band maximum lies above EF, where this photoemission data has no signal. The 7 meV is said to be "estimated in Figure 1"; no fit, form of extrapolation or uncertainty is given. It is probably read from the DFT curve pinned to kF (Fig. 1d caption), which would make it a model value.

**Literature.** No external source bears on it.

**Alternatives.** A flatter or sharper band top would give a different value with the same kF.

**Standard practice.** An extrapolated energy is normally given with its fit and uncertainty (P-3).

**Strongest reading.** The sample is degenerately hole doped, with the band top a few meV above EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; p. 7
- **Would settle it:** State the fit used to extrapolate the band top above EF, with its uncertainty, or measure it on an electron-doped or thermally broadened spectrum.
- **Summary:** Hole doping is visible; the 7 meV is above EF and its extrapolation is not described.

### A-06: Hole pocket density

**Claim (verbatim).** "The Fermi surface … consists of a very small elliptical hole pocket at Γ with a carrier density of 7 · 1011 cm−2 (0.0016 holes per Ta)" (p. 7)

**Internal evidence.** The unit conversion checks: 7·10¹¹ cm⁻² × 46.8·10⁻¹⁶ cm² = 0.0033 per cell, and with two Ta per cell 0.0016 per Ta. No kF values are given. Fig. 3b shows about 0.28 states (u.c. eV)⁻¹ at EF, and the DOS of a hole pocket falls or stays level going up to the band top, so 7 meV of it holds at most about 0.28 × 0.007 = 0.002 per cell (4·10¹¹ cm⁻²), if the histogram counts both spins.

**Literature.** None needed.

**Alternatives.** The difference may come from the extrapolation of A-05, the histogram near its edge, or the spin convention, which is not stated.

**Standard practice.** A Luttinger area with uncertainties (P-26).

**Strongest reading.** A very small hole pocket with a density of order 10¹¹ to 10¹² cm⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2a, 3b
- **Would settle it:** Give kF along kx and ky with uncertainties and the area calculation.
- **Summary:** Pocket shown; density given without method or uncertainty and not obviously consistent with the DOS histogram.

### A-07: Device-to-device reproducibility

**Claim (verbatim).** "Fig. 4 of the main text shows good reproducibility of the data along the ΓX high-symmetry line" (SI p. 15; Fig. 4a)

**Internal evidence.** Fig. S1 shows two devices at ky = 0.09 Å⁻¹ differing by about 5 meV in the flat part, as stated. In Fig. 4a the right branches of S1–S3 agree closely. The left branches do not: at −0.15 eV, S2 is near −0.061 Å⁻¹ and S1 near −0.076 Å⁻¹ (read at 400 dpi, ±0.003), about 20 % apart. A momentum offset or angle miscalibration could cause it.

**Literature.** None needed.

**Alternatives.** Sample tilt, momentum-scale calibration, or a real difference in dispersion.

**Standard practice.** Three devices is good practice for µ-ARPES (P-19).

**Strongest reading.** The dispersion is reproducible to roughly 5 meV in energy and 20 % in the steepest branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. S1
- **Would settle it:** Tabulate kF and velocity per device and branch.
- **Summary:** Flat-band energy agrees to about 5 meV, but one branch of one device differs by about 20 % in momentum.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
