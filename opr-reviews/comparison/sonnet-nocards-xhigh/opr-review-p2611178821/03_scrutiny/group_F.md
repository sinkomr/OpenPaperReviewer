# Group F: Microscopic model

Fig. 4 was re-read. Its experimental panel (4b) is the same data as Fig. 3a (traces offset by 1 kΩ), and its model panel (4c) is plotted against ε (meV), not I_dc (nA); no mapping, parameters or fit procedure are given in the main text. [71] and [72] were read in full (C-006, C-005).

### F-01: simulation in qualitative agreement with experiment

**Check.** Fig. 4b and 4c both show a dip at zero bias at 0.2 to 0.3 T that fills in near 0.32 to 0.4 T and turns into a zero-bias peak that grows with field. The dip depths at 0.2 T are similar (about 2 kΩ above zero in both). The simulated peak is a cusp that rises to about 5.8 kΩ above its baseline at 1 T (own reading) against about 2.7 kΩ measured and has a divergent tip, and the traces are plotted against different axes, so only the sequence is compared. "Qualitative" is the paper's own qualifier; the hedge is accurate. No parameter values or fitted curves are shown (P-2, P-10).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: field acts through two cooperative effects (weaker J_coh and weaker Andreev protection G_A)

**Claim (verbatim).** "Magnetic field therefore drives the SIT through two cooperative effects: it weakens the coherent inter-puddle coupling J_ij^coh and, at the same time, suppresses the Andreev dissipative protection G_A, thereby restoring E_C* and enhancing quantum phase fluctuations." (Sec. II.D, p.8; Sec. III; Fig. 4a)

**Internal evidence.** The statement is a model assumption. No G_A(B), E_C, J(B) or E_C* is measured or fitted in the main text, and the formula E_C* = E_C exp(-πG_A/4) is given without the unit of G_A. The simulation (Fig. 4c) has free parameters whose values are not given, so that agreement with a peak shape does not test the two effects separately.

**Literature.** [72] (C-005) derives the exponentially renormalized charging energy for superconducting islands coupled to a dirty normal-metal film; the formula in the paper is the same expression with G_A in a particular unit. In that theory the zero-temperature transition is between a superconductor and a normal metal as the island-metal coupling is varied, not a superconductor-insulator transition. [71] (C-006) treats Andreev subgap conductance and its suppression by Coulomb effects in disordered superconductors; the formula is not in [71]. A conducting normal background in ATTG and its coupling to puddles are not shown.

**Alternatives.** Field acts by pair breaking and vortex proliferation without any Andreev dissipation; the model would give a similar zero-bias shape.

**Standard practice.** P-2, P-8, P-12: a mechanism for a transition needs a measured parameter that moves in the stated direction.

**Strongest reading.** A phenomenological model with an Andreev-protected charging energy can reproduce the shape of the zero-bias feature. That the field acts through these two effects is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D p.8, Fig. 4; C-005; C-006
- **Would settle it:** G_A, E_C and J extracted from fits at each field with uncertainties, and shown to vary as stated.

### F-03: high-field spectra are well fitted by the insulating channel alone

**Check.** The fit and its quality are in the Supplemental Material, which was not supplied. Fig. 4c is a simulation, not a fit shown on the data.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.D p.8 cites the SM, not supplied
- **Would settle it:** The fitted curves overlaid on the measured spectra with residuals and the fitted C* values.

### F-04: an emergent moiré network of local paired puddles in a conducting background

**Claim (verbatim).** "Thus, the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background." (Sec. II.D, p.8; Fig. 4a)

**Internal evidence.** No spatial probe, spectroscopic map or other direct evidence of puddles or of a conducting background is shown. The picture is the model of Fig. 4a and is assumed, not measured; "thus" refers to a model.

**Literature.** The same-class twisted trilayer of [64] (C-003) is described as a quantum Griffiths phase, in which rare superconducting regions sit in a globally disordered normal background for B⊥, with a sharp, Griffiths-free transition in B∥. That is a disorder-driven puddle picture; whether puddles here are structural or "emergent" is therefore a further, untested claim.

**Alternatives.** Structural inhomogeneity (twist-angle disorder, strain) giving a granular film; or a homogeneous 2D system.

**Standard practice.** P-8, P-12, P-13.

**Strongest reading.** A network-of-puddles picture is used as the model's framework.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D p.8, Fig. 4a (no spatial probe); C-003
- **Would settle it:** A local probe (scanning SQUID, STM or local capacitance) showing the length scale of puddles, or variation of the transition between contact pairs.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02 and F-04 (G-01, D-09 by reference to the model)
- Registry changes made in this phase: none
