# Phase 3: Group D, Interpretation, models and theory

### D-01: Exclusion of ordinary explanations

**Claim (verbatim).** "This anomalous behavior cannot be explained by instrumental resolution, static disorder or thermal broadening" (Abstract; Results p.4-5)

**Internal evidence.** The body argues only that instrumental resolution is temperature independent and thermal broadening falls on cooling (p.4-5). "Static disorder" appears in the abstract and nowhere else as an argument. Resolution is assumed, not measured, to be temperature independent (sample position, surface and space charge can differ). The authors could reply that static disorder is also temperature independent, so the p.4-5 argument extends to it; the paper does not say so.

**Alternatives.** Fit instability and the signal-to-noise dependence of P(2) widths; drift between detectors; surface ageing.

**Standard practice.** P-5: alternatives argued, not tested.

**Strongest reading.** If the trend of C-01 were established, a fixed resolution and Fermi-Dirac broadening alone would not produce it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: p.4-5
- **Would settle it:** Measured resolution at each temperature, a statement of the disorder argument, and matched-exposure widths.
- **Summary:** A temperature-independent resolution and ordinary thermal broadening would not make widths grow on cooling; the body never discusses disorder, and noise and statistics are not addressed.

### D-02: Collective-excitation mechanism

**Claim (verbatim).** "instead points to scattering processes involving collective excitations of the superconductor." (Abstract; Results p.5)

**Internal evidence.** Calculation: if electron i loses energy w_i to the material, E_i -> E_i - w_i, so δE+ = -(w1+w2) and δE- = -(w1-w2). For independent losses Var(E+) = Var(E-). Keeping E+ fixed needs w1 = -w2, that is direct exchange between the two electrons. The text (p.5) says scattering transfers energy to the electronic system, which does not satisfy this. SI V makes E+ follow the mode spectrum S(Q, E+ - Ω) and gives no temperature dependence.

**Literature.** [40] reports order-parameter fluctuations whose weight grows as T falls, from THz conductivity [C-005]; it does not concern photoelectron scattering.

**Alternatives.** Coulomb interaction between the two outgoing electrons conserves their total energy and changes only the sharing; not considered quantitatively.

**Standard practice.** No model comparison with data.

**Strongest reading.** Final-state interactions can in principle redistribute energy between the electrons.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p.5; paper: SI IV; paper: SI V; paper: Fig. 4
- **Would settle it:** A calculation giving E+ and E- widths versus temperature from a stated mode, compared with established data.
- **Summary:** The trend it explains is not established, no linewidth is calculated, and independent energy exchange with excitations would broaden E+ as much as E-.

### D-03: Intermediate-state scattering scenario

**Claim (verbatim).** "Such scattering processes transfer energy and momentum between the first photoelectron and the electronic system, thus naturally explaining the relative difference in two photo-electrons’ energies." (Results, p.5; SI IV)

**Internal evidence.** SI IV writes Hamiltonian terms and states that the analysis is reserved for future work. See D-02 for the E+ argument.

**Alternatives.** Scattering would equally broaden E+.

**Standard practice.** A mechanism offered as natural explanation needs at least an estimate.

**Strongest reading.** Such scattering can change individual energies. The paper offers this only as a scenario and says the mechanism is beyond its scope (p.5); the stronger abstract claim is judged under D-02.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI IV; paper: p.5
- **Would settle it:** A computed (E1, E2) distribution showing E- broadening without comparable E+ broadening.
- **Summary:** No distribution is calculated, and energy given to the material changes total and relative energy together.

### D-04: Relative-time model

**Claim (verbatim).** "each outgoing electron subsequently interacts with collective excitations present in the superconducting state of the material ... broadening the measured distribution of the energy difference between the electrons." (Results, p.5; SI V, Eqs. (35)-(40))

**Internal evidence.** Recomputed Eq. (40) at resonance from Eq. (37): integral = 2Γ/(Γ^2 + E-^2), squared gives 4Γ^2/(Γ^2+E-^2)^2, which agrees; FWHM = 2Γ sqrt(sqrt(2)-1) = 1.29 Γ. The energy exchanged with the mode enters S(Q, E+ - Ω), so E+ is not unaffected a priori. SI V itself says Γ_d is phenomenological.

**Standard practice.** Model not compared with data.

**Strongest reading.** A delayed interaction of one electron introduces an E- dependence with width of order Γ_d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI V Eqs. (35), (37), (40)
- **Would settle it:** Evaluate Eq. (35) for a specific mode and show E+ and E- profiles against temperature.
- **Summary:** The kernel gives an E- width set by a phenomenological damping rate, under stated approximations, without a temperature dependence or an E+ prediction.

### D-05: Why the width would grow on cooling

**Claim (verbatim).** "As the condensate amplitude strengthens on cooling, it can overcome the suppression of the thermal excitation of these modes, producing the larger anti-diagonal linewidth observed at low temperature." (Results, p.5)

**Internal evidence.** SI V says the softening of a mode cannot be inferred without its spectrum.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p.5
- **Would settle it:** An estimate of the mode spectral weight and coupling against temperature.
- **Summary:** Offered without calculation; it is worded as a possibility and rests on the unestablished trend.

### D-06: Simulated peak

**Claim (verbatim).** "the simulated condensate contribution from electrons emitted from paired states near the Fermi surface produces a pronounced peak centered at E1 = E2 = 0" (Introduction, p.2; Fig. 1b; SI I)

**Internal evidence.** SI I computes momentum pairs with k1 = -k2; Eq. (3) has one kinetic energy 2ε_k, and the broadening of Eq. (5) acts on momenta. How a two-dimensional (E1, E2) map follows is not described; Γ, γ_sum, γ_diff and V are not given.

**Literature.** [33] supports a peak at zero excess energy [C-004].

**Standard practice.** Not reproducible.

**Strongest reading.** A condensate peak at zero total energy is predicted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. (3)-(5); C-004
- **Would settle it:** State Γ, γ, V, and how E1 and E2 are obtained independently.
- **Summary:** Theory places a condensate peak at zero excess energy, but the plotted two-energy distribution depends on an imposed k1 = -k2 and unstated broadening parameters.

### D-07: Why the peak sits at zero

**Claim (verbatim).** "in double photoemission the photon removes both electrons from a Cooper pair simultaneously which does not break the Cooper pair and thus does not cost any binding energy" (Results, p.4)

**Internal evidence.** Zero excess energy follows because the final state has no quasiparticles.

**Literature.** [22] describes the term as "the breaking of a single Cooper pair" [C-007]; [33] as breaking and creation of a pair [C-004].

**Strongest reading.** Emitting a whole pair costs no gap energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; C-007; C-004
- **Would settle it:** Reword: removing a whole pair leaves no quasiparticle behind, so the cost is 2μ rather than 2μ + 2Δ.
- **Summary:** The zero-energy conclusion matches theory; "does not break the Cooper pair" differs from the cited literature, which describes the term as arising from one pair.

### D-08: Citation of reference 10

**Claim (verbatim).** "resolving the energies of both electrons could provide access to the interactions and excitations of the material that influence the pair-emission process [10]." (Introduction, p.1-2)

**Literature.** [10] measures in-situ spatial correlations in a two-dimensional attractive Fermi gas [C-006].

**Strongest reading.** The sentence is a reasonable expectation on its own.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Cite a work on two-electron photoemission, or drop [10].
- **Summary:** Reference 10 is quantum-gas microscopy of a Fermi gas; it has no photoemission and no energy resolution.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
