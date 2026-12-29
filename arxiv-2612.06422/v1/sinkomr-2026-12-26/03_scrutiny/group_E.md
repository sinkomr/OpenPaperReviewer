# Group E: Generalization and simulations

### E-01: generalized model is reciprocal

**Check.** S_a^T = −S_a, n_a^T = n_a, sine odd and cosine even give H(k) = H^T(−k); S4 and S5 list the branches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Symmetry follows from the stated parity of each term.

### E-02: drift as a vector sum

**Check.** Differentiating Eq. (9) at d_a·k = π gives Σ s_a λ_a d_a. Recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (10) follows from Eq. (9).

### E-03: superposed weights are preserved

**Check.** From the central cell of an inversion-symmetric sample the two chains are mirror images, so their norms grow equally. Fig. S5 shows the simulated case. The statement applies to the central source only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds by inversion symmetry for the central source.

### E-04: line features go to their corners (simulation)

**Check.** Sector spin values and velocities recomputed; a solve of the 16×16 sector problems with the stated parameters puts H up-right and V up-left. The response is largest at the driven cell and falls to about 0.2 of it at the corner.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directions reproduced by independent calculation.

### E-05: design principle for demultiplexers

**Claim (verbatim).** "we extend the CSR model to an arbitrary number of mutually commuting internal degrees of freedom with independently prescribed routing directions, establishing a design principle for reciprocal non-Hermitian demultiplexers" (Abstract)

**Internal evidence.** Eqs. (9)–(10); a six-channel time-evolution simulation (Figs. 5(b), S4, S5); a branch table for a passive circuit (S51–S54). The paper does not solve that circuit.

**Literature.** none needed.

**Alternatives.** Recomputed: all twelve channel states of the S4 circuit (current source at the centre, grounded boundary, λ = 0.985 γ). The voltage is 0.992 of the source value at the last cell towards the intended edge and below 10⁻¹² of it towards the opposite edge. The outputs are therefore separated. The profile is flat along the path, unlike the edge accumulation of Fig. 5(b), which belongs to the renormalized time evolution. Losses in real inductors would add attenuation.

**Standard practice.** Show the solve of the proposed circuit, with losses (P-6).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (9)–(10), Fig. 5(b), SM S4
- **Summary:** The model sets a direction per channel, and a solve of the S4 circuit delivers each to its own edge, without edge accumulation.

### E-06: pattern recognition "using a passive circuit"

**Claim (verbatim).** "demonstrating its application to pattern recognition using a passive circuit." (Abstract)

**Internal evidence.** Figs. 5(c,d) and S6 are simulations of a passive circuit design. Sec. I says "we propose and simulate", and the caption of Fig. 5 and SM S5 say the same; no such circuit was built. Components are ideal; D− never appears in an input. S5 implements P⊥ only on the uniform mode, which it says is the only part outside the features for line images; Eq. (12) uses the full complement (25 of 49 pixel dimensions), so the two differ for other inputs.

**Literature.** none cited.

**Alternatives.** not applicable.

**Standard practice.** Tolerance and loss study, decision rule and error rate (P-6).

**Strongest reading.** A demonstration in simulation. The abstract should say "simulated".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. I, Fig. 5 caption, SM S5
- **Summary:** Demonstrated in ideal-component simulation, as the body states; the abstract's wording omits "simulated".

### E-07: "reliably performs" pattern recognition

**Check.** Three noise-free two-line inputs are shown, with no perturbed inputs, component spread, decision rule or error rate, so reliability is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** Error rate under input noise and component tolerances.
- **Summary:** No test of reliability is reported.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
