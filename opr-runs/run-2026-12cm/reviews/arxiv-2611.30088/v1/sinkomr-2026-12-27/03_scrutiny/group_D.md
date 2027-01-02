# Group D: Temperature dependence near EF

### D-01: Marked temperature dependence near EF

**Claim (verbatim).** "High-resolution PES near EF exhibits the large T-dependent change in the spectral shape." (p.7)

**Internal evidence.** Fig. 3(b): monotonic change from 10 to 300 K, reversed on return to 10 K. Digitised raw curves lie, at equal intensity between about 40 and 100 meV, about 5, 12, 20 and 28 meV (±3) deeper in binding energy at 50, 100, 200 and 300 K than at 10 K.

**Literature.** Not needed.

**Alternatives.** Degradation is excluded by the return scan. Normalisation at a single point (0.17 eV) sets the size of the apparent change in part (P-6).

**Standard practice.** EF determination at each temperature should be stated (P-3); it is not.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The change is large, monotonic and reversible.

### D-02: Broadening can raise intensity at EF

**Check.** Fig. 4 inset: intensity at EF grows with Gaussian width, so a rise on warming is not by itself evidence that a gap closes. The wording claims no more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct and appropriately cautious.

### D-03: About 200 meV broadening reported for gold

**Check.** The abstract of ref. [28] reports Gaussian broadening linear in T of about 9 k_B T, which is 9 × 25.85 meV = 233 meV at 300 K [C-004]. Gold is a metal; the comparison shows the size is not unprecedented, not that it is expected here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The source's abstract agrees in size.

### D-04: Gaussian broadening alone does not explain the change

**Claim (verbatim).** "The spectral change cannot be explained by the Gaussian function broadening alone" (p.7)

**Internal evidence.** Fig. 4: no width from 50 to 250 meV follows the 300 K points between about 20 and 100 meV. Re-computation from the digitised model DOS reproduces the paper's 50 and 250 meV curves to 1–7 image pixels, and the best width alone (148 meV) leaves a maximum residual of 22 pixels, against a noise-level of a few.

**Literature.** The Gaussian phonon-broadening approach follows refs. [25]–[28] [C-004, C-008, C-009].

**Alternatives to the failure.** Choices inside the model (10 K spectrum as DOS, constant extrapolation above EF, one normalisation point, no energy shift, FD applied after broadening). Adding a shift or a scale factor reduces the mismatch (05_methods, Topic 4), which confirms that width alone is not enough but does not say what else is needed.

**Standard practice.** Fit with width, energy shift and intensity scale free, at every temperature.

**Strongest reading.** As written, for the stated model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A width-only model does not fit; see D-05 for what that implies.

### D-05: The change suggests a change in electronic structure

**Claim (verbatim).** "suggesting a change in the electronic structure possibly due to unknown electronic orderings." (p.7)

**Internal evidence.** The only test is D-04, which has no energy-shift freedom. The raw curves are displaced almost uniformly with binding energy and smoothly with temperature (D-01), roughly 0.1 meV/K. Re-fitting Fig. 4 with a rigid shift as well as a width: over −0.1 to 0.15 eV the maximum residual falls from 22 (published 150 meV model) to 7.5 pixels with a 20 meV shift and 125 meV width; over −0.1 to 0.33 eV the root-mean-square residual falls from 10.6 to 6.7 pixels (shift 14 meV), and to 4.4 with a free scale too (shift 37 meV). A residual of up to 12–17 pixels remains on the wider range. Part of the raw offset is expected within the paper's own model: at equal intensity between about 50 and 115 meV, the 300 K points lie about 20–37 meV deeper than the 10 K-based model DOS, but the Fermi factor and 150 meV broadening account for 6–24 meV of that, leaving about 13–18 meV.

**Literature.** Ref. [29] concerns La3Ni2O7, a metal with transport and thermodynamic anomalies [C-005]; it is no evidence for Sr3252.

**Alternatives.** (i) Movement of the chemical potential with T in a poorly conducting, possibly off-stoichiometric solid; k_B T at 300 K is 26 meV, larger than the shift needed. (ii) Surface photovoltage or surface band bending that varies with T. (iii) Normalisation and model-DOS choices. Simple positive charging of a resistive sample would move the low-T spectrum deeper, opposite to what is seen. None of (i)–(iii) is tested: no metal reference in contact, photon-flux dependence or core-level shift with T is reported (P-13).

**Standard practice.** Separate rigid shifts from line-shape changes, using core levels or deeper valence features at each T.

**Strongest reading.** The near-EF spectrum changes with T by more than zero-shift Gaussian broadening; a shift of about 15–45 meV, depending on window and scale, accounts for much of the excess, and a further change of shape is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 4
- **Would settle it:** peak B or a core level measured at the same temperatures, plus a flux-dependence test; then re-fit Fig. 4 with the measured shift applied.
- **Summary:** A change is possible, but a rigid shift is a live and untested explanation; no ordering is indicated.

### D-06: An ordered phase may block superconductivity

**Claim (verbatim).** "This, combined with the present study, might suggest that in Sr3252 some kind of ordered phase might form and obstacle superconductivity." (p.7)

**Internal evidence.** Only 300 K is modelled, so no onset temperature is set. The displacements at 50, 100, 200 and 300 K grow smoothly with no step at 200 K.

**Literature.** The 200 K slope change in [12] is faint and undiscussed there [C-001]. [29] is a different compound [C-005].

**What the paper already states.** The suggestion is worded "might", and p.7 adds that "limited data on the physical properties of this material make it difficult to further discuss the origin". No measured result rests on it, so the finding is a caveat.

**Alternatives.** Disorder, oxygen or chlorine deficiency, or a correlation gap would also give semiconducting transport; none is tested.

**Standard practice.** Diffraction, magnetisation, heat capacity or a spectral anomaly at the proposed transition.

**Strongest reading.** Ordering remains one untested possibility; the paper says the data are too limited to go further.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 4, p.7; C-001
- **Would settle it:** a T-dependence on a fine grid through 200 K together with thermodynamic or diffraction data.
- **Summary:** Nothing in the data marks an ordering transition.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
