# Phase 3: Group E, Spectral weight at high energy

### E-01: Weight redistributed far above the gap

**Claim (verbatim).** "and spectral weight redistributes to energies far exceeding the gap scale." (Abstract)

**Internal evidence.** Fig. 3d: the 1.5 K ratio exceeds 1 by 1 to 11 percent at high abscissa while the 6 K ratio is 1.00 +/- 0.01. Fig. 5 (2.5 K) shows the 0 T raw curve 1 to 4 percent above the 9 T curve between about 3 and 15 mV. No integral or sum rule is evaluated.

**Literature.** Bouadim et al. state that maximum entropy is much less reliable for high-energy features [C-003], which limits the support from Fig. 3a-c.

**Alternatives.** Field dependence of the background (high-field magnetoconductance of the junction or film), drift between the 0 T and 9 T sweeps, or a film voltage drop would each give a percent-level excess that grows with bias.

**Standard practice.** P-24 and P-11 are needed for percent-level effects.

**Strongest reading.** At 1.5 K the 0 T conductance exceeds the 9 T conductance by a few percent at bias above the gap in the sample shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d and 5; C-003
- **Would settle it:** Integrate the deficit and the excess of the ratio up to stated cut-offs for several samples, with raw 0 T and 9 T data and a drift check.
- **Summary:** A small excess in the ratio above the gap is measured in one sample; that it is the missing gap weight is not shown.

### E-02: Extent of nearly two orders of magnitude

**Claim (verbatim).** "In the calculations, the shift is limited to the same order of magnitude as ∆, whereas experimentally it extends nearly two orders of magnitude." (p.4)

**Internal evidence.** Fig. 3d plots 'Log(omega)' from 1e-4 to about 0.8. In volts the data would reach about 800 mV, while App. A gives -100 to 100 mV; in millivolts the gap edge would sit below 1 microvolt, under the 0.1 mV excitation. Neither reading is consistent with the text.

**Literature.** No outside source was used.

**Alternatives.** A mislabelled or rescaled axis would explain it; the extent cannot then be read.

**Standard practice.** P-18.

**Strongest reading.** The excess grows towards the highest bias plotted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; App. A sweep range
- **Would settle it:** Replot Fig. 3d with units, both bias signs, raw curves and the integrated excess.
- **Summary:** The abscissa has no unit, and read as volts it runs past the stated sweep range.

### E-03: Bandwidth explains the scale mismatch

**Claim (verbatim).** "We attribute this discrepancy to the finite bandwidth inherent to the numerical model." (p.4)

**Internal evidence.** Asserted. The calculated omega_max reaches about 8t, i.e. well above the model gap already.

**Literature.** None.

**Alternatives.** See E-01: a background artefact would give an excess with no scale.

**Standard practice.** P-8.

**Strongest reading.** A single-band model has a finite bandwidth; whether that is the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; Fig. 3c
- **Would settle it:** Repeat the calculation with a larger bandwidth (for example next-neighbour hopping or two bands) and test the experimental tail against the normalization.
- **Summary:** No test of the attribution is made, and an instrumental origin of the experimental tail is not excluded.

### E-04: Caption: more states at high energy at higher temperature

**Claim (verbatim).** "Note the relative increase in the density of states at high energies at higher temperatures." (Fig. 3 caption, p.4)

**Internal evidence.** Fig. 3b: between the gap edge and omega_max the T/t = 0.1 curve lies above the T/t = 2.5 curve over most of the range (not near |omega/t| = 2 to 4 on the negative side or 3 to 5 on the positive side), and it is still slightly higher or equal from there to 10t. Fig. 3d likewise has the 1.5 K ratio above the 6 K ratio at high bias.

**Literature.** None.

**Alternatives.** The caption may mean energies beyond omega_max only.

**Standard practice.** P-18.

**Strongest reading.** At V = 0.5t the high-temperature curve is higher at high energy; at V = 6t no such excess is visible within +/-10t.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d
- **Would settle it:** Reword, or state the energy window meant.
- **Summary:** True for V = 0.5t; at V = 6t the low-temperature curve is higher over most of the range between the gap and omega_max.

### E-05: omega_max as a measure of redistribution

**Claim (verbatim).** "This gives a quantitative measure for the depletion of states around the coherence energy and an increase at higher energies." (Fig. 3 caption, p.4)

**Internal evidence.** Fig. 3a,b: the whole band widens between V = 0.5t and 6t. omega_max rises from 1 to about 8t.

**Literature.** The cited QMC study warns that high-energy features from maximum entropy are much less reliable [C-003].

**Alternatives.** Single-particle disorder broadening alone moves weight outward with V.

**Standard practice.** P-27.

**Strongest reading.** A defined cut-off that rises with V in these spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; C-003
- **Would settle it:** Subtract the same quantity computed at U = 0 and propagate the continuation uncertainty.
- **Summary:** omega_max also grows because disorder widens the band, and its high-energy inputs are the least reliable output of the continuation.

### E-06: Measured increase at high energy

**Check.** Fig. 3d shows the rise in the 1.5 K conductance ratio. Calling it a density of states assumes the normalization of A-05; units and meaning of its extent are judged in E-02 and E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The 1.5 K ratio rises from about 1.01 to about 1.11 over the upper two decades plotted.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
