# Group A: Sample, tip and the definition of the measured quantity

### A-01: Pb substitution suppresses the supermodulation

**Check.** [42] (C-003, full text of the preprint) reports that Pb substitution weakens the incommensurate superstructure and that it "nearly disappears" at x = 0.8, the nominal composition of the paper; a weak residual modulation is still seen by 10.9 eV ARPES. The paper's Fig. 1b shows no obvious supermodulation but the image is dominated by larger features, so it adds little. "Strongly suppresses" matches the source (P-12).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Pb tip verified on Pb films

**Check.** The statement is a routine method claim, asserted without a spectrum of the Pb film. Fig. 1c itself shows gapped spectra with gap-edge features near ±1.5 mV, as expected from a superconducting Pb tip, and the tip gap in C-002 (1.33 meV for a Pb proximity tip) is close. Tip verification on Pb films is standard practice (P-5, P-6, P-9); a missing spectrum is a note, not a reason to lower the verdict.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Pb tip gap about 1.4 meV

**Check.** Fig. 1c marks gap-edge features at ±1.4 to ±1.5 mV (read from the figure); the Fig. 3a,b insets show edges at about ±1.5 mV. The value is within the range of C-002 (1.33 meV). No uncertainty is given (P-3), but the value is used only as a model input (Δt = 1.4 meV in Fig. 4) and the choice is not sensitive to a few percent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: g0 recorded as the local Josephson response

**Claim (verbatim).** "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0 (r), was recorded as the local Josephson response." (p. 2)

**Internal evidence.** g0 is the raw dI/dV at zero bias. The inset of Fig. 1c shows the peak sitting on a baseline: at the highest conductance the minima at about ±0.3 mV are near 15 nS while the zero-bias value is about 38 nS, so a large part of "g0" in Fig. 1d is not the peak above its baseline (P-8, P-23). Diagonal values in Fig. 2d of 1 to 4.7 nS, which the paper itself attributes to quasiparticles, are the same size as the Cu-site values in Fig. 2c (about 2 nS), so the same background is present at all sites. The text does not say whether the setpoint was re-established at each pixel of the map or set once (constant height), and no normalisation by local junction conductance is described (P-24, P-10).

**Literature.** The concurrent study C-005 subtracts the average conductance at ±140 µV from the zero-bias value "in order to exclude the contributions from other tunneling processes" (Fig. S11 caption); the Naaman analysis (C-002) fits the Josephson peak on the I–V curve.

**Alternatives.** Quasiparticle conductance at zero bias (small for a 1.4 meV gap at 1.6 K: Δ/kB T = 10.2, e^(-10.2) ≈ 4×10⁻⁵, so it must come from sub-gap states or broadening); site-dependent junction conductance at constant height, to which g0 ∝ 1/R_J² is sensitive. Nothing in the paper separates these.

**Standard practice.** A Josephson map normally reports the peak above a stated baseline and states how the tip height was controlled (P-23, P-24). Both are missing here. The gap does not remove the O/Cu contrast (the baseline is roughly uniform, per Fig. 2d), so it is a limit on quantitative statements.

**Strongest reading.** g0 is the zero-bias differential conductance at the stated setpoint. It contains the Josephson peak plus an unquantified, roughly site-independent background, and its dependence on the junction state at each pixel is not stated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 definition; Fig. 1c inset; Fig. 2c,d; C-005
- **Would settle it:** the peak above a stated baseline (for example the ±140 µV subtraction of C-005) for every pixel, plus a statement of whether the setpoint was re-established at each pixel.

### A-05: assigned Cu and O positions

**Claim (verbatim).** "The assigned Cu and O positions in the underlying CuO2 plane are superimposed on both images to establish the correspondence between the local tunneling response and the crystallographic lattice." (p. 3)

**Internal evidence.** Fig. 2a,b show the overlay. No procedure for the assignment is given (P-8, P-25). The tip images the BiO surface, so the CuO2 positions are inferred. In Fig. 2a the topograph at 85 nA is dominated by large features and the atomic lattice cannot be followed by eye at the figure resolution, so the registry cannot be re-derived from the image. The lattice overlay in Fig. 2b is slightly sheared. In Fig. 2c the Cu spacing along A (markers at about 0.26, 0.62, 0.97 and 1.33 nm, read by eye) is about 0.357 nm, 7% below a = 0.383 nm.

**Literature.** C-005 states that the visualized Bi atoms "reside right above the Cu atoms in the CuO2 plane underneath", which makes a Bi-based registry well defined, and C-004 notes that the apical O of the SrO layer lies directly above a Cu in the CuO2 plane.

**Alternatives.** A registry error of (a/2, a/2) would map O sites onto O sites and Cu sites onto plaquette centres; both lie on the diagonal nodal lines of the model, so the qualitative conclusion survives. An error of a/2 along one bond direction would swap Cu and O and would change the conclusion; this is unlikely given a Bi-above-Cu registry but is not excluded by anything shown.

**Standard practice.** State the registry rule and its uncertainty (P-25) and calibrate the length scale (P-5).

**Strongest reading.** The O/Cu labels are plausible and consistent with an independent registry rule, but their derivation is not shown. The pattern (maxima on bond centres, minima along diagonals) is symmetry-defined and survives a (a/2, a/2) offset.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 2a,b,c; C-005; C-004
- **Would settle it:** the stated registration procedure (which topographic feature was taken as a Cu-above site, and how) and a length-scale calibration.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-01, C-03, C-10), A-05 (C-01, C-05, C-06)
- Registry changes made in this phase: none
