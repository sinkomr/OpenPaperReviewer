# Scrutiny, group E: Mechanism and modelling

### E-01: interaction-driven mechanism

**Claim (verbatim).** "Self-consistent mean-field calculations allow us to identify an interaction-driven charge-redistribution mechanism at play" (p. 5, 11; abstract; Fig. 5a)

**Internal evidence.** The Hartree model produces a moiré potential on the top layer with the right period. No measurement distinguishes this origin from others; the model omits the layer dependence of the interaction (E-02) and its hBN amplitude is tied to the data (E-03).

**Literature.** The same imprinting mechanism is proposed independently in theory [C-003] [C-005] [C-004]. A concurrent STM study attributes the same kind of modulation in R4G and R5G to a deformation potential from atomic corrugation [C-002].

**Alternatives.** Deformation potential from the corrugation seen in the paper's own topographs (ridges about 2 Å high, conformal through all layers): not modelled and not excluded. A single-particle top-layer moiré term, as used for trilayer [C-006]: not excluded.

**Defence.** Methods neglects in-plane hopping variations and co-moving displacement terms (p. 27) but gives no estimate of a deformation potential. The concurrent study does not test Coulomb imprinting in its main text either, so it is a competing proposal, not a refutation.

**Standard practice.** A mechanism claim needs a test whose outcome differs between the candidates, for example dependence on hBN-side screening, layer number, or valence filling.

**Strongest reading.** A Coulomb imprinting of the interface charge is a plausible and likely important contribution to the observed potential.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 27-28; C-002; C-003; C-005
- **Would settle it:** Quantify the deformation potential from the measured relaxation, and repeat the Hartree calculation with layer-dependent interaction; compare both amplitudes with experiment across θ.
- **Summary:** Plausible mechanism; competing corrugation origin and layer screening are not tested.

### E-02: neglect of Coulomb decay

**Claim (verbatim).** "The decay of Coulomb potential across R6G is neglected as the R6G thickness (~1.7 nm) is small." (Methods, p. 28)

**Internal evidence.** The relevant length is 1/G, not the sample size. For λ = 14.1 nm, G = 4π/(√3 λ) = 0.515 nm⁻¹; with d = 5 × 0.335 nm = 1.675 nm, G·d = 0.86 and exp(−G·d) = 0.42. For λ = 8.4 nm, G = 0.864 nm⁻¹ and exp(−G·d) = 0.23. Dropping the factor overstates the first-harmonic potential on the top layer about 2.4 times at 0.28° and 4 times at 1.40°.

**Literature.** Reference 78 keeps exp(−d|l−l′||G|) and uses it to estimate the top-layer amplitude [C-003]; reference 28 accounts for the three-dimensional interaction [C-004].

**Alternatives.** Anisotropic or internal screening changes the exponent but does not justify setting it to zero; a fitted V1 can absorb the factor at one angle, not at all angles.

**Standard practice.** Use the layer-dependent kernel (P-22).

**Strongest reading.** The approximation is a simplification that changes amplitudes by factors of 2–4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 28; C-003; C-004
- **Would settle it:** Rerun the self-consistent calculation with the layer-resolved Coulomb kernel.
- **Summary:** The neglected decay factor is about 0.42 at 0.28 degrees and 0.23 at 1.40 degrees.

### E-03: theory reproduces experiment

**Claim (verbatim).** "This picture well explains the experimental observations: the theoretical local density of states (LDOS) line cuts and maps" (p. 12; Fig. 3i–k, 5e; SI Figs. 4, 5)

**Internal evidence.** Calculated line cuts reproduce the sign and period of the shift qualitatively. Methods takes V1 = 20 meV from reference 59, while SI 5 says the observed strength is what determines V1 = 20–30 meV. Capacitance and tip work function are fitted, and the screening constant is set to 14 without a source. The amplitude agreement is therefore not a prediction. No quantitative comparison is given.

**Alternatives.** Any moiré potential with the same extrema would give similar line cuts.

**Standard practice.** Fix parameters independently, then compare amplitudes and their θ dependence (P-23).

**Strongest reading.** A Hartree model with adjusted parameters can reproduce the qualitative patterns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 27; paper: SI 5 p. 64; paper: Fig. 3i-k
- **Would settle it:** Predicted versus measured peak-to-peak shift for D1–D7 with one parameter set and the layer-resolved kernel.
- **Summary:** Qualitative agreement with parameters tied to the data being reproduced.

### E-04: size of hBN potential

**Check.** The published source reports a peak-to-peak amplitude of about 60 mV, ranging from 52 to 62 mV with filling, not 40–50 meV [C-008]. V1 = 20 meV is described in Methods as based on this measurement.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Quote the source value and show what V1 it implies.
- **Summary:** The cited measurement reports about 60 mV.

### E-05: direct potential negligible

**Claim (verbatim).** "Direct (emanated) moiré potential experienced by the moiré-distant surface is known to be negligible given the hexalayer separation from the moiré interface" (p. 11)

**Internal evidence.** A direct potential with in-plane wavevector G decays through the layers, and continuum theories apply hBN terms to the bottom layer only. 'Known' is stronger than this.

**Literature.** Reference 60, cited here, reports ARPES evidence that electrons on the moiré-distant surface of R5G/hBN feel a moiré-periodic potential larger than calculations give [C-007]; it does not separate direct from interaction-induced parts. STM on trilayer requires a top-layer potential [C-006].

**Alternatives.** The measured distant-side effects may be interaction-induced, as the paper argues.

**Standard practice.** Cite a calculation of the direct term.

**Strongest reading.** Direct single-particle coupling is expected to be small; this is a model expectation, not a measured fact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-006
- **Would settle it:** A first-principles estimate of the top-layer potential including corrugation.
- **Summary:** Theoretically expected, but one cited experiment reports a distant-side moiré effect.

### E-06: weak modulation at 1.40°

**Check.** The layer-resolved charge maps show contrast only on the interface layer. Adding the omitted layer decay would weaken the top-layer response further.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** Model output as shown.

### E-07: nesting explanation of θ dependence

**Claim (verbatim).** "The distinction between large- and small-twist-angle moiré lattices can be understood by considering whether the moiré reciprocal lattice vectors" (p. 12; Fig. 5d,f)

**Internal evidence.** The argument is the standard perturbative one and matches the two calculated angles. No θ sweep is shown.

**Literature.** Concurrent work ties the disappearance to the loss of lattice relaxation and corrugation at large angle [C-002].

**Alternatives.** Relaxation amplitude and layer decay exp(−G·d) also fall with θ; their shares are not separated.

**Standard practice.** A calculated amplitude versus θ with each ingredient switched off in turn.

**Strongest reading.** Band folding within the flat bottom is one reason for the weaker response at large angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,c,d,f; C-002
- **Would settle it:** The θ sweep just described.
- **Summary:** A reasonable heuristic, not separated from other θ-dependent factors.

### E-08: relaxation required

**Claim (verbatim).** "Only these post-relaxation electronic structures are consistent with our imaging results" (Methods, p. 29)

**Internal evidence.** ED Fig. 2 shows that without relaxation the trans-potential has a single minimum per cell, and the distant-surface line cuts separate CBN from CN, unlike the data's connected network. No unrelaxed LDOS maps of the distant surface are shown against Fig. 4, and no goodness of fit.

**Alternatives.** Other parameter choices without relaxation were not explored.

**Standard practice.** Side-by-side maps.

**Strongest reading.** Relaxation helps produce the connected CBN–CN network within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2d-g
- **Would settle it:** Unrelaxed and relaxed distant-surface maps at the Fig. 4 parameters.
- **Summary:** Supported by line cuts within the model; the decisive map comparison is not shown.

### E-09: Chern miniband in both stackings

**Claim (verbatim).** "the lowest-energy moiré miniband can carry a Chern number of |C| = 1 in the parameter regime of interest (ν = 1 at large negative D for both stacking orientations" (p. 13; Fig. 5e; SI Fig. 4)

**Internal evidence.** SI Fig. 4, read at 300 dpi: ξ = 1 gives C = −1 at D = −0.84, −0.63 and −0.42 V/nm; ξ = 0 gives C = −1 only at −0.84 and C = 0 at −0.63 and −0.42. The paper's own caption puts the transport onset at −0.45 V/nm. The lowest band is barely separated (well under 1 meV), valley polarization is assumed, and a Fock term, which the authors say reverses the sign of C (p. 15; |C| unchanged), is not shown. The model has the defect in E-02.

**Literature.** Transport on R6G finds Chern insulators for both stackings, and its authors report that mean-field theory gives the wrong twist-angle trend for the ν = 1 state [C-001].

**Defence.** The claim says "can carry" at "large negative D", and ξ = 0 does give |C| = 1 at −0.84 V/nm, a field inside the transport range. The cited transport study, however, reports C = 1 in both stackings already near |D| ≈ 0.63–0.66 V/nm [C-001], where the model gives C = 0 for ξ = 0 (field conventions of the two may differ).

**Alternatives.** Stoner polarization, Fock exchange and correlation can change which band is topological.

**Standard practice.** A phase diagram over D, ξ and θ with the chosen scheme.

**Strongest reading.** Within a Hartree-only model, ξ = 1 gives a |C| = 1 lowest miniband over the fields shown; ξ = 0 does so only at the largest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 4a-f; paper: p. 15; C-001
- **Would settle it:** Chern number and indirect gap versus D, θ and ξ with layer-resolved Hartree–Fock.
- **Summary:** ξ = 0 is trivial at two of the three fields shown, including near transport onset.

### E-10: large-D amplitude in theory

**Check.** The number is read from the model that omits interlayer decay; with a factor near 0.4 at fixed interface charge it would be roughly 1.5 meV, though refitting V1 would change this. No measurement exists at this D and ν = 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: SI Fig. 4g; C-003
- **Would settle it:** Recompute with the layer-resolved kernel.
- **Summary:** A model number that depends on the neglected decay factor.

### E-11: effect of Fock term

**Check.** No Fock-term result, gap or band structure appears in the paper or its supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** Show the Hartree–Fock bands and parameters.
- **Summary:** No calculation with a Fock term is shown.

### E-12: evidence on reference field

**Claim (verbatim).** "providing direct experimental evidence for the use of reference fields that do not suppress valence-band contributions" (SI 6, p. 68)

**Internal evidence.** The data show a moiré potential on the distant surface. They do not show that it comes from valence-band charge.

**Defence.** Methods (p. 28) notes that a charge-neutral reference for the hBN-aligned stack predicts negligible top-surface modulation, so the data would reject it. That inference holds only if valence charge is the sole possible source.

**Alternatives.** A deformation potential [C-002] or a single-particle top-layer term [C-006] would give a moiré potential under any reference field.

**Standard practice.** Exclude the other sources before using the data to choose a scheme.

**Strongest reading.** Any faithful model of R6G/hBN must produce a sizeable moiré potential on the distant surface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: SI 6; C-002; C-006
- **Would settle it:** As for E-01.
- **Summary:** The imaging does not identify the source of the potential.

## Group E summary

- Verdicts: 1 Supported, 7 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-09
- Registry changes made in this phase: none
