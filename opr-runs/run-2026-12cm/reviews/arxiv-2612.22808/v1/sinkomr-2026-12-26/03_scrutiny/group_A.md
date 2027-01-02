# Group A: Device and transport

### A-01: Twist angle below 1 degree

**Claim (verbatim).** "Two TMD monolayers (MoS2 , MoSe2 , WS2 , WSe2 ) with negligible twist angle (< 1◦ ) are stacked" (p. 2; Methods p. 9)

**Internal evidence.** Methods (p. 9) give a nominal 0° from straight edges, "< 1° based on visual inspection". The ±0.1° stage setting does not fix the crystal angle. No second-harmonic or diffraction check is reported. The abstract of the MoSe2 homobilayer case is different: it was exfoliated as a natural bilayer, so it is not two stacked monolayers.

**Alternatives.** Edge misidentification (armchair against zigzag) or 60° stacking; neither is excluded.

**Standard practice.** Polarization-resolved second harmonic generation is the usual check (not a benchmark the review verified).

**Strongest reading.** Edges were aligned to nominally 0°.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 9
- **Would settle it:** SHG on the stacks, or the statement reworded as nominal.
- **Summary:** The angle rests on visual edge alignment; no measurement confirms it, and edges cannot separate 0° from 60° stacking.

### A-02: Probed without gate or applied field

**Claim (verbatim).** "The TMD bilayer sits on the grounded graphene electrode, outside the hBN tunnel barrier, allowing its electronic states to be probed without a separate electrostatic gate or applying an electric field." (abstract)

**Internal evidence.** Fig. 1a shows the geometry. The bias field sits in the hBN; with no second electrode above the TMD, Gauss's law leaves no applied field across a neutral TMD. Graphene still changes carrier density with bias, which matters for the energy scale (B-07) but not for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: abstract
- **Summary:** With no top gate and the TMD beyond grounded graphene, the barrier field is screened from the TMD to good approximation.

### A-03: Spectra reflect intrinsic structure

**Claim (verbatim).** "Since the TMD heterostructure is located outside the region of the strongest electric field in the tunnel barrier, the measured spectra predominantly reflect the intrinsic electronic structure of the heterostructure." (p. 3)

**Internal evidence.** The argument addresses only Stark distortion. The paper's own control (p. 6) shows that adding a second layer changes the spectrum, so the TMD affects dI/dV. It also notes that the MoS2-graphene interface may contribute.

**Literature.** A study of the same geometry attributes dI/dV peaks of monolayer TMDs on graphene to exciton-assisted inelastic tunneling, with the TMD outside the current path [C-001].

**Alternatives.** Exciton-assisted tunneling (not excluded, see B-10); defect resonances in hBN (argued from temperature only, see C-02); electrode density of states (A-05).

**Standard practice.** A TMD-free reference junction is not shown for these devices (P-21).

**Strongest reading.** The spectra depend on the TMD stack and are obtained with little applied field across it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 6; C-001
- **Would settle it:** Spectra from TMD-free and monolayer reference junctions on the same hBN flake for each material, with exciton energies marked.
- **Summary:** Low field on the TMD does not show the features are its intrinsic states; inelastic exciton channels, graphene screening and contacts also shape dI/dV.

### A-04: I-V shape consistent with tunneling

**Claim (verbatim).** "The measured I-V characteristics are strongly nonlinear, with a steep increase in current magnitude at larger absolute bias. This behavior is consistent with tunneling through the hBN barrier." (p. 2)

**Internal evidence.** Fig. 1b shows near-zero current at low bias and a steep rise beyond about 1.5 V. The claim says only "consistent with".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** The I-V curves shown are strongly nonlinear, as expected for a few-nanometre hBN barrier.

### A-05: Origin of bias asymmetry

**Claim (verbatim).** "A pronounced asymmetry between positive and negative bias can be observed, which originates from the asymmetric density of states of the Au electrode together with the band alignment across the Au-graphene-TMD stack." (p. 3)

**Internal evidence.** Figs. 1b and 4 show the asymmetry. No Au density of states or transport model is given.

**Literature.** The same geometry's large negative-bias current was attributed to Au 5d states [C-001].

**Alternatives.** Barrier-shape asymmetry and graphene density of states.

**Strongest reading.** Au density of states and band alignment are plausible contributors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** A tunneling model including the Au density of states, or a junction with another metal.
- **Summary:** Asymmetry is visible, and a Au d-band contribution at negative bias is documented elsewhere, but the paper shows no calculation or test of the stated cause.

### A-06: STM fields alter states

**Claim (verbatim).** "The required strong local electric fields inevitably cause band bending and alter the underlying quantum states [23, 24]." (p. 1)

**Internal evidence.** No evidence in the paper.

**Literature.** The abstracts of [23] and [24] report temperature-dependent resistivity of electrolyte-gated graphene [C-006] and a gate-tunable gap in bilayer graphene measured by infrared microspectroscopy [C-007]. Neither mentions STM. Quantitative STS of TMD critical points has been reported [C-002].

**Alternatives.** Tip-induced band bending is a real effect on weakly screened samples; "inevitably" is what is not shown.

**Strongest reading.** Electric fields can change band structure; STM tips can induce band bending in some samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-002
- **Would settle it:** A citation that measures tip-induced band bending in TMDs, and softer wording.
- **Summary:** Neither cited work concerns STM: one is electrolyte-gated graphene transport, the other optical spectroscopy of gated bilayer graphene.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
