# Phase 3: Group G, modelling and X-ray diffraction

### G-01: Threshold behaviour

**Check.** Both curves are flat then rise steeply. The simulated onset is near 4.3–4.5 mA against about 2.5–2.8 mA measured; the claim is only qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shape agrees; threshold current differs (about 4.4 vs 2.7 mA).

### G-02: Role of heating in the model

**Claim (verbatim).** "The simulations therefore support an EM-dominated interpretation, with heating acting primarily as an enabling factor for oxygen diffusion rather than as the main directional driving force." (Sec. 3.5, p. 10)

**Internal evidence.** Eq. (1) contains Fickian diffusion and field drift only. There is no thermal-gradient (Soret) flux, although Fig. 6k shows several hundred kelvin of difference over micrometres. With thermomigration absent by construction, directional motion in the model can only come from the field.

**Alternatives.** The experimental polarity reversal (D-03) is the evidence for field-driven motion; it does not come from the simulation.

**Strongest reading.** A model with electromigration and diffusion alone is enough to give fronts of the observed direction; it does not test the role of thermomigration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.6, Eq. (1)
- **Would settle it:** Add a Soret term with a range of heats of transport and compare both polarities.
- **Summary:** Eq. (1) has no thermomigration term, so the model cannot compare it with electromigration.

### G-03: XRD comparison

**Claim (verbatim).** "This behavior is consistent with Nanoprobe X-ray Diffraction experiments performed on these devices." (Sec. 3.5, p. 8; S3)

**Internal evidence.** Fig. S3a shows a c maximum growing over runs 2 and 3 to about 0.013 Å above background, several times the stated 0.0017 Å, with a minimum nearer the node, as expected for depletion and accumulation. The position differs from the model (5 vs 2.7 µm), which the paper states.

**Strongest reading.** Qualitative agreement, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3a; C-006
- **Summary:** c-axis peak grows with run number above the 0.0017 Å scan uncertainty.

### G-04: Initial decrease

**Check.** Fig. 6o falls about 3 Ω before rising; Fig. 6j is flat at about 671.5 Ω. The simulations show refilling accompanies a decrease in one case, not a general feature of subsequent steps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6j,o
- **Would settle it:** Resistance of each arm from the same simulation.
- **Summary:** Only the third simulated configuration shows an initial decrease; the second is flat.

### G-05: Simulated relaxation

**Check.** Fig. 7 shows a monotonic decay from about 729 to 710 Ω. It matches in kind only: τ is 81 min against 13.75 min and β 0.7 against 0.455, and the model parameters are not an established set (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both are slow stretched decays; τ differs sixfold.

### G-06: Qualitative reproduction

**Claim (verbatim).** "Finite-element modeling and nanoprobe X-ray diffraction qualitatively reproduce the observed vacancy redistribution." (Abstract)

**Internal evidence.** The model gives a front moving into the driven arm and, for reversed polarity, depletion near the node (Figs. 6, S2); XRD gives a c-axis peak and valley (Fig. S3a).

**Limits.** The model uses an unestablished (D0, Ea) pair and unstated Z* (A-05), needs higher currents, and omits thermomigration (G-02). These limit what it shows about mechanism and magnitude, not the qualitative resemblance claimed.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S2, Fig. S3
- **Summary:** Simulated and XRD patterns have the observed direction and depletion/accumulation form.

## Group G summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
