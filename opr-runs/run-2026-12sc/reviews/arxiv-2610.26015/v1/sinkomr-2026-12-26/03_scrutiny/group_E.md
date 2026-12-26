# Phase 3: Group E, Model

### E-01: Model eigenstates

**Check.** E± = ε + U/2 ± E_d follows directly. The expressions for u and v as non-negative roots hold for cos(φ/2) ≥ 0; for π < φ < 2π one of them changes sign, which does not affect energies or parity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2; C-003
- **Summary:** Energies follow from a 2x2 diagonalisation and agree with the cited model.

### E-02: Correspondence with the model

**Claim (verbatim).** "their behavior is in good correspondence to a simple model considering a single-level quantum dot proximitized by a superconductor." (Abstract)

**Internal evidence.** Fig. 3 reproduces the topology of Fig. 2. Parameters are dimensionless and illustrative; no fit is shown. The large-gap limit is used although the measured states reach the gap edge. Under Eq. (1) the loop should extend over a gate range U/α, the width of the odd valley; the measured ring is about 25 mV high while the stripes of Fig. 1(b) are spaced by more than 100 mV. Asymmetric leads could shrink it; this is not examined.

**Literature.** The large-gap model is that of [C-003], whose authors note it is quantitatively limited.

**Alternatives.** A multi-level or asymmetric-lead model would also reproduce the topology.

**Standard practice.** P-13.

**Strongest reading.** Qualitative correspondence, which is what the sentence says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. 3
- **Summary:** Qualitative agreement: two crossings near π, a closed gate–phase loop and widening with field. No quantitative comparison is made.

### E-03: Coupling threshold

**Check.** Setting E_d = U/2 at ε = −U/2 gives Γ/U = 1/(2|cos(φ/2)|): 1/2 at zero, divergent at π. The text should say it holds for ε = −U/2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** At the plotted ε = -U/2 the boundary is Γ/U = 1/(2|cos(φ/2)|).

### E-04: Model loop

**Check.** The topology matches. The gate extent is not compared (see E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. 2b
- **Summary:** The model gives a closed odd region centred at π and ε = -U/2.

### E-05: Branches drawn in Fig. 4(e)

**Claim (verbatim).** "(e) The excitation energies for possible parity-changing transitions from the ground state." (Fig. 4 caption, p. 11)

**Internal evidence.** For φ < φc1 and φ > φc2 the ground state is |−⟩, so parity-changing transitions from it are |E− − E↓| and |E− − E↑| only. Fig. 4(e) also draws |E+ − E↓| there; it starts from the excited state |↓⟩. The main text lists only the green curves as additional branches, and Fig. 3(b) has the same feature.

**Literature.** Consistent with the excitation rule in [C-003].

**Alternatives.** The blue curves could be shown as excited-state transitions, which would need a population argument.

**Standard practice.** P-3.

**Strongest reading.** The orange and green curves (and blue inside the odd interval) are ground-state transitions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; paper: Fig. 4e
- **Would settle it:** Restrict the blue branches to the odd interval or label them.
- **Summary:** Outside the odd interval the plotted |E+ − E↓| branch is not a transition from the ground state.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
