# Phase 3: Group E, Magic state

### E-01: Magic state weakly dispersive

**Claim (verbatim).** "At the selected electrostatic condition (U1 ≈ −0.679 eV, next ≈ 4.73 × 1013 cm−2 ), a new band with strong near-surface character remains weakly dispersive over a substantial momentum range." (Results, p. 2)

**Internal evidence.** Recomputation gives every layer potential of Note 1 to 0.013 meV and the same flat branch. Changing the momentum cutoff or sampling moves energies by about 0.01 eV.

**Literature.** None needed.

**Alternatives.** Flatness depends on the assumed ε⊥ = 2: with 3 or 4 the smallest W(Q = 0.05 Å^-1) found in a density scan rises from 6 to 10 or 15 meV.

**Standard practice.** Convergence checked here (P-27).

**Strongest reading.** A property of the stated model. It has not been measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Note 1, Fig. 1g
- **Summary:** Independently recomputed; U1 and the potential profile reproduce.

### E-02: Crossover momentum and bandwidth

**Claim (verbatim).** "For the selected 17-layer state at next = 4.73 × 1013 cm−2 , qc ≈ 0.051 Å−1 and Wc ≈ 8.2 meV." (Results, p. 3)

**Internal evidence.** Recomputed with 13 rays and 611 nodes: q_c = 0.05132 Å^-1, W_c = 8.218 meV, 7943 of 7943 points tracked. The paper states these are calculated, not measured.

**Literature.** None needed.

**Alternatives.** The value is read where the envelope starts to rise steeply, so it is sensitive to the fit; model parameters carry no uncertainty (P-4).

**Standard practice.** Table S1 gives a grid check.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Table S1
- **Summary:** Recomputed: q_c = 0.0513, W_c = 8.22 meV.

### E-03: Selection of the magic state

**Claim (verbatim).** "The magic state is selected on the basis of a small band-width over a finite momentum interval within the primary magic region of the self-consistent tuning trajectory." (Results, p. 3)

**Internal evidence.** Neither the objective nor the 'primary magic region' is defined or plotted. In a recomputed scan, W(Q = 0.05 Å^-1) is 44 meV at n = 2.1, 6 meV at 4.45 to 4.73, 12 meV at 5.0 and 28 meV at 6.0 (x10^13 cm^-2).

**Literature.** None needed.

**Alternatives.** A q_c-based W_c alone is small at several densities (2.8 meV at 6.0, with q_c = 0.031), so the choice of objective matters.

**Standard practice.** State the selection rule (P-22).

**Strongest reading.** A state near 4.73 is flat over 0.05 Å^-1; the flat window is roughly 4.4 to 5.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 3, Note 3
- **Would settle it:** Show the objective against density and define the region.
- **Summary:** Objective and region are undefined; the flat window is narrow and unstated.

### E-04: Layer redistribution

**Check.** Recomputed at q = 0: mean layer index 1.728, top-three-layer weight 0.9995. Fig. 3b shows the stated trend.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Recomputed mean layer 1.728; top-three weight 0.9995.

### E-05: Band-centred DOS peak

**Check.** Fig. 3d shows the peak; it follows from E-01 and E-02. The paper states it is not a Fermi-level DOS. Not recomputed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Follows from the narrow band; not recomputed.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
