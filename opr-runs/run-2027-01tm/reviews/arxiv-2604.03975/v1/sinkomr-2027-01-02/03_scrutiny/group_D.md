# Group D: Electronic-structure calculation and topology

### D-01: PT symmetry and trivial state

**Claim (verbatim).** "the system preserves the combined symmetry of time reversal (T) and space inversion (P), i.e., PT symmetry, guaranteeing at least two-fold degeneracy in each energy band and resulting in topologically trivial state" (p. 4, Fig. 2a,b)

**Internal evidence.** Fig. 2a,b show degenerate bands. Figure captions call panel (b) the canted state, which conflicts with the text.

**Literature.** The abstract of [8] [C-002] states that the AFM state is topologically trivial.

**Alternatives.** PT-symmetric Dirac semimetals exist (recalled).

**Standard practice.** P-14.

**Strongest reading.** Bands are doubly degenerate; triviality rests on the calculation of [8].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-002
- **Would settle it:** State the calculation or invariant that shows triviality.
- **Summary:** PT symmetry gives the double degeneracy; it does not by itself make a metal topologically trivial.

### D-02: Canting lifts degeneracy

**Check.** Symmetry allows the splitting and the calculation at 45 degrees shows it. The DFT settings are not given, which limits repetition but not this qualitative result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Canting breaks PT and Fig. 2c shows split bands.

### D-03: Weyl points and Lifshitz transition

**Claim (verbatim).** "This phenomenon leads to the emergence of additional Weyl points and a Lifshitz transition, as illustrated in Fig. 2d, consistent with previous reports[8]" (p. 4, Fig. 2d)

**Internal evidence.** No crossing is resolvable in Fig. 2d, no chirality is given and no Fermi surface is shown, so neither the Weyl points nor a Lifshitz transition can be checked. The marked point lies about 0.11 eV below the Fermi level.

**Literature.** The abstract of [8] [C-002] reports that a field above about 20 T, which aligns all spins, causes band splitting and then the topological and Lifshitz transitions. The paper's fields stop at 13.5 T.

**Alternatives.** Split bands without a new node.

**Standard practice.** P-14, P-20.

**Strongest reading.** The calculation may contain band crossings in the canted state; the paper does not show them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-002
- **Would settle it:** Node positions and energies with chiralities as a function of tilt, and Fermi surfaces before and after the claimed Lifshitz transition.
- **Summary:** Fig. 2d shows an arrow on nearly coincident lines; no crossing, chirality or Fermi-surface change is shown, and [8] places the transition above about 20 T.

### D-04: Maximum of dOmega_xy/dE

**Check.** Fig. 2e peaks at about 123 Å²/eV at −0.13 eV. The plotted quantity is the energy derivative, although the sentence opens with the curvature itself. At 0 eV the value is about −20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Matches Fig. 2e as a calculated value; it is located 0.13 eV from the Fermi level.

### D-05: Growth of dOmega/dE reveals transition

**Claim (verbatim).** "The continuous enhancement of dΩxy/dE during the field-driven rotation of magnetic moments from the ab-plane to the c-direction reveals a magnetic-field-induced topological transition and the emergence of additional Weyl points" (p. 4, Fig. 2f)

**Internal evidence.** Fig. 2f has four points, 0 to 45 degrees, all at μ = −0.13 eV, and stops at 45 degrees, not at the c-axis (90 degrees) the sentence names.

**Literature.** Berry curvature arises from any avoided crossing of split bands [C-006].

**Alternatives.** Growth of exchange splitting with tilt raises the curvature without a topological change.

**Standard practice.** P-20.

**Strongest reading.** The calculated derivative at −0.13 eV grows with tilt up to 45 degrees.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** A node count or topological invariant as a function of tilt.
- **Summary:** A Berry-curvature derivative growing with tilt shows neither a topological transition nor new nodes, and it is evaluated 0.13 eV below the Fermi level.

### D-06: SdH Berry phase confirms curvature

**Claim (verbatim).** "The non-zero Berry curvature is confirmed by Shubnikov-de Haas (SdH) oscillations, which exhibit a π Berry phase upon entering the FM state with non-trivial band topology[8]." (p. 4)

**Internal evidence.** The paper shows no quantum-oscillation analysis of its own.

**Literature.** The abstract of [8] [C-002] does not mention a Berry phase. It places the topological state above about 20 T.

**Alternatives.** An SdH phase intercept is sensitive to spin splitting and multiple frequencies (recalled).

**Standard practice.** P-11.

**Strongest reading.** Earlier work reports a field-induced Weyl state at high field.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The SdH analysis of [8] with its field range, or an equivalent analysis on these crystals.
- **Summary:** The full text of [8] was not reachable, and the FM state it refers to lies above the fields used here.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-05
- Registry changes made in this phase: none
