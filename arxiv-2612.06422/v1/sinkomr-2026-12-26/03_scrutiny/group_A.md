# Group A: Model and mechanism

### A-01: sector velocities

**Check.** E = s_Y k_x − s_X k_y follows from Eqs. (1)–(3); its gradient is (s_Y, −s_X). Recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows directly from Eq. (4).

### A-02: mixed anomaly of the Hermitian model

**Check.** [34], read as arXiv:2304.03301v2 [C-008], describes linearly dispersing modes of commuting pseudospins with a mixed spin–charge 't Hooft anomaly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work states the mixed anomaly for commuting-spin locking terms.

### A-03: imaginary mass isolates one patch

**Check.** With m(k) = 2 − cos k_x − cos k_y, Im E = γm selects one momentum (M for γ > 0 under e^{−iEt}), consistent with Fig. 1(a) and with the construction in [22] [C-003]. The sentence names Γ as an example; Eq. (6) with γ > 0 selects M, which the text then explains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard non-Hermitian construction, correctly applied.

### A-04: no nonreciprocal hopping needed

**Check.** σ_y^T = −σ_y and sin k is odd, so H(k) = H^T(−k). Each spin sector taken alone has one-way hopping (at γ = 1 exactly one-way), as Sec. V says; the node-basis circuit is reciprocal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The Hamiltonian is symmetric in the node basis; nonreciprocity appears only within a sector.

### A-05: four sectors to four corners

**Claim (verbatim).** "The four simultaneous eigenvalues (sX , sY ) are, therefore, mapped to four distinct corners of the sample." (Sec. II, p. 3)

**Internal evidence.** Eq. (7) gives velocity (−s_Y, s_X) at M, four different diagonals. Fig. S3 shows time evolution to the top-left and bottom-right corners for (+,+) and (−,−). The other two sectors differ only in the signs, so the same argument applies. Recomputed: at γ = 1 the (+,+) open-boundary operator couples each cell only to its +x and −y neighbours, and e^{−iHt} with renormalization does converge on the corner cell.

**Literature.** Opposite-end localization of two sectors of a reciprocal model is established in one dimension [C-002].

**Alternatives.** Not an experimental statement.

**Standard practice.** A simulation of the two sectors not built (s_X ≠ s_Y) would be optional.

**Strongest reading.** As written, for the model's time evolution. The experiment realizes only two of the four sectors, which the paper states. What the driven circuit shows is judged in C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (7), Fig. S3
- **Summary:** Correct for the model's time evolution; only two sectors are built.

### A-06: charge-like excitation gives an extremal spin dipole

**Claim (verbatim).** "an excitation built from a linear combination of excitations having definite spin, but where the net spin vanishes, results in a spin-resolved corner localization, and hence produces an extremal spin dipole moment" (Sec. II, p. 4)

**Internal evidence.** No simulation of the normalized dynamics of such a state is shown for an off-centre start. Recomputed for the 4×4 open lattice at γ = 1: the (+,+) part of a local state grows as t^{n+m} over n!m!, with n, m the distances to its corner, so the two sectors grow at different polynomial rates unless the two corners are equally far from the start. From cell (column 2, row 2 from the top) the (+,+) weight fraction is 0.02 at t = 5 and below 10^-3 at t = 20: the normalized state ends in one corner. From a cell equidistant from both corners it stays 0.50. (`t` in units of the hopping.)

**Literature.** [36] treats dipole-conserving skin effects [C-009]; it does not address this case.

**Alternatives.** Not experimental. A driven steady state does keep both sectors with equal source weight (Fig. 4(c)); that is a different quantity from the long-time normalized state.

**Standard practice.** State the initial position, or show the normalized dynamics (P-6).

**Strongest reading.** For a start cell equidistant from the two target corners, such as the centre in Fig. 1(d), a charge-like state splits equally between them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (6), Sec. II
- **Would settle it:** Plot the normalized time evolution of an off-centre charge-like state.
- **Summary:** In long-time normalized dynamics an off-centre charge-like state collapses into one corner; equal splitting needs an equidistant start.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
