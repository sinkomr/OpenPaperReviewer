# Group D: Symmetry analysis and model

### D-01: Selection rule

**Check.** A spin operator connects a spin singlet only to states with S = 1 in a two-electron description; the step from a Cooper condensate to these two-body states is the paper's model assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard spin selection rule within the stated description.

### D-02: PDW mirror parity

**Check.** dx2−y2 changes sign under x↔y and a c-axis moment is odd under a mirror with in-plane normal, so the invariant requires an even third factor. This holds given the assumed coupling to a triplet PDW; Gerber et al. made a closely related symmetry argument [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct parity bookkeeping within the PDW assumption.

### D-03: Wavevector selection

**Check.** A field along [1-10] breaks the mirror protecting nodes along one diagonal; the conclusion that order favours Q perpendicular to the field matches diffraction [C-005]. The link from residual quasiparticles to the chosen Q is heuristic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with the observed domain selection.

### D-04: Splitting from in-plane/out-of-plane coupling

**Claim (verbatim).** "We find that the field-induced splitting originates from the coupling between the in-plane and out-of-plane components of the triplet order parameter" (p. 6)

**Internal evidence.** In Eq. 1 the linear-in-field separation comes from the iλH term between d and z. λ is an input, not derived or measured. At H = 0 the two modes are already distinct (0.55 and 0.647 in matrix units) because α_z and the d-block differ.

**Literature.** Other mechanisms give the doublet [C-009, C-001].

**Alternatives.** Anisotropic spin exciton; crystal-field doublet Zeeman splitting.

**Standard practice.** Show a test that separates the mechanisms, such as polarization (P-11).

**Strongest reading.** In this model, the splitting's field dependence is produced by the λ coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 4c
- **Would settle it:** polarization analysis of both branches under field.
- **Summary:** True inside the model; not shown to be the origin in the material.

### D-05: Model reproduces energies and intensity ratio

**Claim (verbatim).** "For a representative choice of parameters, we can reproduce both the linear evolution of the energies of the two branches…and their relative intensity" (p. 6-7)

**Internal evidence.** Diagonalising Eq. 1 with the caption's six parameters gives, in units of μ0, 0.919 and 1.081 at H = 0, that is a zero-field doublet (0.55 and 0.65 meV for μ0 = 0.6 meV). Fig. 4c draws it and its caption calls μ0 the centre of the split pair, but the text does not compare it with the single observed zero-field peak, and Fig. 1c draws one zero-field energy. The lower/upper intensity ratio in Fig. 4d is about 9.5 at H = 0 and 2.0-2.4 for H/H* ≥ 0.2. The upper branch at 8 T is 1.04 meV against the paper's 0.90 ± 0.06; at 11.1 T 1.24 against 1.20 ± 0.10. Parameters are not fitted.

**Literature.** High-resolution zero-field data show a single peak of width 0.069 meV [C-001], and polarized data find only c-axis fluctuations at 0.54 meV [C-003]; the model's second mode is in-plane polarized. At the predicted ratio near 10 it might escape both.

**Authors' possible reply.** The parameters are called representative (p. 6) and p. 8 says a microscopic theory is needed for the quantitative relation to measured energies. Accepted: the claim stands for the trend and the ratio at intermediate field (Fig. 4c,d), and what remains is a caveat (Minor).

**Alternatives.** Many six-parameter choices may give similar curves.

**Standard practice.** Fit parameters to the data and report them with errors, including H = 0 (P-13).

**Strongest reading.** A choice of parameters gives two roughly linear branches with a ratio near 2 at intermediate field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 4c,d, Fig. 1c
- **Would settle it:** a global fit to all energies and intensities from 0 to 11 T, and a search for the zero-field in-plane mode near 0.65 meV.
- **Summary:** Unfitted parameters give the trend and ratio; the zero-field doublet they imply is not discussed.

### D-06: Constant calculated intensity

**Claim (verbatim).** "we find an almost constant intensity as a function of magnetic field, in agreement with our triple-axis neutron scattering data between 𝐻 = 8 − 11.1 T" (p. 7)

**Internal evidence.** The calculation is in the missing supplement. In the stated scheme the initial state is α|d⟩ + β|PDW⟩, so the intensity of this channel scales as |β|². The PDW accompanies the Q-phase order, which starts continuously at 9.8 T and grows with field [C-005]; β should then vanish at 8 T and vary strongly between 10 and 11.1 T. A constant result is what a fixed β would give.

**Literature.** [C-005].

**Alternatives.** Fluctuating PDW below HQ; not modelled.

**Standard practice.** State β(H) used (P-14).

**Strongest reading.** For fixed condensate amplitude the calculated matrix element depends weakly on field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 10; C-005
- **Would settle it:** the calculation with β(H) tied to the measured order parameter, compared with fitted intensities.
- **Summary:** A condensate-enabled channel should follow the condensate, which is absent at 8 T.

### D-07: Explanation of field-independent energy

**Claim (verbatim).** "…can also account for its nearly field-independent energy, since both the ground and excited-state homogeneous orders are similarly suppressed by magnetic fields." (p. 7)

**Internal evidence.** No energy for the Ag state is calculated; in Fig. 4c its line is placed at about 1.33 μ0 by hand. The initial state in the channel is the PDW component, not the homogeneous order, and the argument about cancellation is not quantified.

**Literature.** None.

**Alternatives.** Any field-insensitive excitation.

**Standard practice.** An estimate of the two energies against field (P-13).

**Strongest reading.** A qualitative possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 4c
- **Would settle it:** a calculation of the mode energy against field.
- **Summary:** Asserted without calculation.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
