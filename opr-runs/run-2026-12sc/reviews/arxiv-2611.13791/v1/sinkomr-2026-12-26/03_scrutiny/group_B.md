# Group B: LSM imaging

The reviewer read the site colours of Figs. 2, 4, 6 and 7 from the vector graphics of the PDF and matched each to its colour bar. Checks of the method: mean participation ratio of the six bare-device LSM maps is 27.0, close to the measurement line in Fig. 3; Fig. 2d gives a sublattice polarization of 0.283 against the quoted 0.28; simulated panels that should be mirror symmetric give an asymmetry of 0.

### B-01: LSM images the eigenmodes

**Claim (verbatim).** See registry.

**Internal evidence.** Correlation between measured and simulated site values is 0.78, 0.87, 0.94 (Fig. 2), 0.72, 0.73, 0.53 (Fig. 6). Non-matching pairs are mostly near zero or negative (for example 2d against 2f: −0.27; 2e against 2g: −0.30), so the maps are mode specific.

**Literature.** Laser-scanning imaging of lumped-element and honeycomb microwave arrays is established [C-002, C-003, C-007].

**Alternatives.** A position-dependent response unrelated to the mode (laser coupling, wiring) would give similar maps at all frequencies; the cross-correlations exclude this.

**Standard practice.** No laser-off repeat or repeat scan is shown (P-4). Degenerate groups give weighted sums, which the paper says.

**Strongest reading.** LSM resolves the spatial weight of port-coupled modes or near-degenerate groups at site level, with some smearing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 6; C-003
- **Summary:** Measured maps correlate with the matching simulation and not with others.

### B-02: All port-coupled eigenmodes imaged

**Check.** The text counts 14 peaks; maps are shown for six, and no list of the 14 frequencies or their maps is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; paper: Figs. 2, 6
- **Would settle it:** All 14 maps with their frequencies, A and PR.
- **Summary:** Only six of the 14 maps are shown.

### B-03: Good agreement with simulation

**Claim (verbatim).** See registry.

**Internal evidence.** Correlations as under B-01. Localization differs: participation ratio 26.7 measured against 14.4 simulated for the edge subspace, 26.9 against 21.1 for Fig. 2c/f; the paper says the calculations are more localized. Fig. 6d against 6g is the weakest (0.53). The frequencies printed on Fig. 2c–e (3.228, 3.375, 3.665 GHz) lie 11, 13 and 22 MHz below the arrows in Fig. 2a,b, with a stated window of 16.5 MHz. Integrating the two traces of Fig. 2b at the arrows, with the upper trace's constant offset removed, reproduces the ratios of the two circled sites' map values at all three modes (for example 5.0 against 4.75 at mode II); integrating at the printed values does not. The same comparison shows that the star trace belongs to the lower circled site and the square trace to the upper one, the reverse of the markers in Fig. 2c, which appear exchanged (a labelling error that leaves the maps unaffected).

**Alternatives.** Printed values may be simulated frequencies.

**Strongest reading.** Qualitative, mode-specific agreement with less contrast in the measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 6
- **Summary:** Agreement is mode specific, with the loss of contrast acknowledged.

### B-04: No defect-like localized profiles

**Check.** None of the six shown maps is concentrated on a few sites (PR 26–28 of 33), and the mean measurement PR in Fig. 3 is 26.8. The other eight maps are not shown, and the low measured contrast (B-06) would soften a localized feature without hiding a strong one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 6
- **Summary:** Shown maps and the mean participation ratio give no sign of localized defect modes.

### B-05: Measured sublattice polarization 0.28

**Check.** Digitizing Fig. 2d and applying Eq. 7 gives 0.286. The map integrates the edge subspace of three states, and no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Eq. 7
- **Summary:** Reproduced from the plotted map.

### B-06: Reduced polarization caused by probe non-locality

**Claim (verbatim).** See registry.

**Internal evidence.** η is one free parameter adjusted to the mean PR; in Fig. 3, η = 0 gives PR near 22 or below at every σ shown, against 26.8 measured, and the same η ≈ 0.25 gives P ≈ 0.26 against 0.28. This supports a smoothing effect of the probe. No measurement of the non-locality itself is reported; the SiO2 guiding mechanism is offered as something that "could" occur. A site-independent noise floor in the integrated magnitude |S21,on − S21,off| is not discussed, but the paper's data bound it: the lowest site of Fig. 2d holds 0.0055, so a flat floor carries at most about 18% of the weight (added to the ideal edge map, that leaves P ≈ 0.8), and the off-band level of the lower trace of Fig. 2b corresponds to under 10%.

**Literature.** Related laser-scanning work on honeycomb arrays modulates the laser and records the demodulated in-phase signal [C-003].

**Alternatives.** A flat pedestal is too small to explain the value (above); the simulated profile of Fig. 2g without non-locality stays strongly polarized; NV imaging (E-04) argues against a lattice origin. Other probe-related smoothing is not tested directly.

**Standard practice.** A fine scan across one resonator and its neighbours would measure η (P-5).

**Strongest reading.** The reduction is a probe effect that a neighbour-site perturbation describes well; the non-locality is inferred from a model fit, not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; paper: Figs. 2b, 2d, 3
- **Would settle it:** A scan across one resonator and its neighbours giving η independently of the fit.
- **Summary:** A one-parameter fit supports probe non-locality, but it is not measured directly.

### B-07: Simulated polarization with non-locality

**Check.** The simulation with η = 0.25 is not shown and cannot be recomputed without its perturbation strength.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The simulated edge map at η = 0.25 and the simulation code.
- **Summary:** The simulated map behind 0.26 is not shown.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06
- Registry changes made in this phase: none
