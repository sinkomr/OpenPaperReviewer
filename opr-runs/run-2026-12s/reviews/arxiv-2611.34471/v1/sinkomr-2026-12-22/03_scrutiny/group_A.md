# Phase 3: Group A: Model and method

### A-01: Am2m modelled as Amam hoppings plus staggered potential

**Check.** Eq. (2) implements the approximation as described and the paper labels it a first approximation. ΔCO/U is varied in Fig. 3(a,e), so its effect is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, Eq. (2)
- **Summary:** A stated modelling approximation, implemented as written.

### A-02: Full multiorbital Raman vertex

**Claim (verbatim).** "The Raman vertices are evaluated directly from the momentum derivatives of the full multiorbital tight-binding Hamiltonian in the orbital basis, rather than approximated by single-band trigonometric form factors." (Sec. III, p.5)

**Internal evidence.** Eq. (6) and (C6) define a matrix γμη. Eq. (D3) writes the density with γμμ only, and Eq. (D5) carries δμη. Figs. 2(c,d) and 6 show diagonal elements only.

**Literature.** No outside source needed.

**Alternatives.** The δμη may be a notational slip; nothing in the paper decides this.

**Standard practice.** A reader needs to know which matrix entered Fig. 3 (P-2).

**Strongest reading.** Derivatives of the tight-binding Hamiltonian were used; whether interorbital elements enter is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Eqs. (D3), (D5); Fig. 6
- **Would settle it:** Show the vertex matrix used in the code, including the interorbital elements, or state that they are dropped.
- **Summary:** Appendix D keeps only orbital-diagonal vertex elements, unlike the general Eq. (6).

### A-03: Response includes all bubble and ladder diagrams

**Claim (verbatim).** "the full mean-field response function, with all infinite series of response-function diagrams, given the mean-field solution, is composed dressed bubble and ladder diagrams" (App. D, p.14, after Eq. (D23))

**Internal evidence.** Eq. (D23) reduces χ to −Tr[GΓGΓ] with the mean-field G, and Eqs. (D24)-(D37) evaluate that one loop with the bare vertex of Eq. (D5). The auxiliary fields are fixed at their saddle point before differentiating with respect to the source (D22-D23), so their response to the source, which generates the ladder and RPA series, is absent.

**Literature.** Devereaux and Hackl treat final-state interactions as a separate step beyond the bare response and note their effect can be substantial [C-009].

**Alternatives.** Vertex corrections could be small in B1g and B2g for some parameters; the paper does not show it.

**Standard practice.** P-14 is not met.

**Strongest reading.** The computed quantity is the non-interacting-quasiparticle (bare bubble) response of the mean-field bands. Peak positions and intensities have not been tested against final-state interactions, which in an ordered state with U of order the bandwidth scale can move them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (D23)-(D37); C-009
- **Would settle it:** Compute the RPA (ladder and bubble-chain) vertex corrections in the ordered state and compare peak positions.
- **Summary:** Only the single bubble with mean-field propagators is derived; no ladder or RPA series appears.

### A-04: Channel labels follow the experimental convention

**Check.** He et al. define x and y along Ni-O-Ni bonds, with B1g probing X/Y points and B2g the diagonals [C-001]. The paper builds B2g from crystallographic-axis combinations, rotated 45° from Ni-O-Ni, and its B1g vertex peaks along the 2-Ni Γ-M direction, which matches that convention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. C; C-001
- **Summary:** The rotated-axes combinations map onto the Ni-O-Ni convention of the experiment.

### A-05: Pressure through crystal-field splitting

**Check.** The statement is phrased as an expectation and the spectra shown stay at or below 1.4 GPa. The method follows the authors' earlier calculation [C-005]; its quantitative range was not re-derived here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-005
- **Summary:** A hedged statement of the range of validity; calculations stop at 1.4 GPa.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
