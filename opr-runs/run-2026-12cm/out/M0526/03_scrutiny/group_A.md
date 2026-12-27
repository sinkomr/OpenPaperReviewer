# Group A: Model and spectrum

### A-01: three gap states

**Check.** Recomputed from Eq. (1) (v=1, w=1.5, N=7): three gap states at -0.058, 0, 0.058 at eps_G=0. The right end of the 'trivial' domain also ends on a weak bond, as [C-001] notes for such chains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Diagonalising Eq. (1) gives three gap states for the 27-site chain.

### A-02: alternating affected and unaffected states

**Check.** Recomputed: 13 states of the 27-site chain do not move with eps_G and have zero weight on the DW. This is mirror symmetry about the DW; with unequal domains (13 and 19 bonds) only one state stays fixed (P-4, P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds for the mirror-symmetric ungated chain: unaffected states are odd about the DW and have a node there.

### A-03: spectral barriers

**Check.** For a tridiagonal Hamiltonian with non-zero hoppings all eigenvalues are simple, so no crossing occurs; recomputed spectra agree. The general 'levels cannot cross' wording is not true across symmetry sectors in other geometries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eigenvalues of a nearest-neighbour chain are simple, so moving levels cannot pass the fixed ones.

### A-04: trace shift accumulates at the top state

**Claim (verbatim).** "the corresponding spectral displacement must ultimately accumulate in the highest-energy bulk state for ϵG > 0 (or the lowest-energy bulk state for ϵG < 0)" (Sec. II, p. 6; Sec. V)

**Internal evidence.** The trace identity is correct: the eigenvalue shifts sum to eps_G. The claim says 'ultimately'. In that limit it follows: each other level is held between fixed levels, so its shift is bounded, while the sum grows as eps_G, so the outermost state takes it. Recomputing Eq. (1) for N=7, N_DW=1: the top state's share of eps_G is 3% at eps_G=0.1, 4% at 0.5, 13% at 1.3, 40% at 3, 77% at 10 and 92% at 30. At eps_G=1.3, the value used in Fig. 2(e), the top state moves by 0.174 while the DW gap state moves by 0.377.

**Literature.** No reference is cited. Interlacing under a single-site potential is textbook material (recalled, not relied on).

**Alternatives.** The same result is the ordinary behaviour of an impurity level at large potential; it needs no topology (see A-06, A-07).

**Standard practice.** A plot of each state's share against eps_G would show that at the plotted potentials the share is still small; a note, not a fault in the claim.

**Strongest reading.** For large |eps_G| one outer state takes most of the added potential and leaves the band; the other shifts stay bounded by the level spacing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 2a; recomputation
- **Summary:** Holds in the large-|eps_G| limit the sentence refers to; at eps_G=1.3 the top state still takes only 13% of the trace shift.

### A-05: top state becomes DW-localised

**Check.** Recomputed: E=2.638 with 34% of its weight on the DW site, matching Fig. 2(e) and the quoted E≈2.64.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At eps_G=1.3 the top state sits at E=2.64, above the band edge 2.5, and peaks on the DW.

### A-06: selective coupling of the topological state to bulk states

**Claim (verbatim).** "a local potential applied to the domain wall induces a selective coupling between a topological state and specific bulk states." (Abstract)

**Internal evidence.** Fig. 2 shows, and recomputation confirms, that states with a node on the DW do not respond. A potential on one site, V = eps_G |DW><DW|, connects every pair of states that have weight there, bulk with bulk as well as bulk with gap state. The zero-energy end state is also unaffected, so the split is by parity about the DW, not by topological against bulk character. With unequal domains (13 and 19 bonds) only one state is exactly unaffected.

**Literature.** [C-001] describes the multidomain construction; it does not bear on a selection rule.

**Alternatives.** Mirror symmetry of the single-DW chain explains the whole selection, and nothing in the paper separates it from a topological mechanism. The same parity selection occurs for a potential at the centre of a uniform chain (recomputed).

**Standard practice.** A chain without a topological DW, or with unequal domains, would be the control (P-3, P-13). Neither is shown.

**Strongest reading.** In a mirror-symmetric SSH chain, a potential on the central DW site shifts only the mirror-even states, including the even gap states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 2a,c
- **Would settle it:** The same analysis for a chain with unequal domains and for a chain without a DW.
- **Summary:** The potential mixes all states even about the DW and leaves odd ones alone; the selection is mirror parity and does not depend on topology.

### A-07: new DW states attributed to topological coupling

**Claim (verbatim).** "the appearance of these new DW states is not simply due to the repulsive potential in the DW but rather a consequence of the topological-bulk state coupling." (Sec. II, p. 10, Fig. 3)

**Internal evidence.** The argument is that the ends carry the same potential but host no detached state. An end site has one neighbour, on the weak bond v, and an interior site has two; the threshold for a state leaving the band differs. Recomputing with Eq. (1) parameters on 201 sites at eps_G=1.3: a potential on a mid-chain site of the plain dimerised chain (no DW) gives a state at E=2.83 with 47% weight on that site; a uniform chain (t=1.25) gives E=2.82, 46%. The DW site of the 27-site chain gives E=2.64, 34%. A potential on the end site alone gives no detached state at eps_G=1.3 and does at eps_G=3.

**Literature.** Impurity bound states from a single-site potential in one dimension are textbook results (recalled, not relied on).

**Alternatives.** An ordinary impurity bound state from the repulsive potential explains the observation; the paper's test does not exclude it because ends and interior sites are not equivalent.

**Standard practice.** The control is the same potential on a site with two neighbours and no topological character (P-13).

The paper's further observation that the detached states avoid the gated ends is reproduced, and is answered by the threshold above.

**Strongest reading.** Gated interior DW sites host detached states at potentials for which gated end sites do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3b; recomputation
- **Would settle it:** Spectrum with the same potential on an interior bulk site.
- **Summary:** A potential on an interior site of a chain with no DW produces the same kind of detached state, more strongly; the gated ends lack it because of an end-site threshold.

### A-08: which gap states are end states

**Claim (verbatim).** "the lower energy states within the band gap are localized in the borders while the remaining states with greater energies have maxima in the DWs." (Sec. II, p. 9, Fig. 3)

**Internal evidence.** Eq. (1) with N=20, N_DW=5, delta_GB=1, eps_G=1 (235 sites) gives seven gap states. Five, at E=0.337 to 0.340, have essentially all their weight around the DWs (25% on the DW sites themselves). Two, at E=0.446, have 98% of their weight within 19 sites of the ends. Five DWs and two ends match the multiplicities, so the lower group is the DW group. Fig. 3(a) has the same swap: its blue marker (ends in 3(b)) sits on the lower branch and its red marker (DWs) on the upper one.

**Literature.** None needed.

**Alternatives.** A different sign convention for eps_G would mirror the energies; Eq. (1) and the paper's eps_G=1 fix it.

**Standard practice.** Listing the two energies in the text would have exposed the swap (P-7).

**Strongest reading.** The gap states split into a DW group and an end group; the DW group is the lower one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3; recomputation
- **Would settle it:** The seven eigenvalues with their site weights.
- **Summary:** Diagonalisation gives the reverse: five DW states at E=0.34 and two end states at E=0.45 for eps_G=1.

### A-09: detached state robust to size

**Check.** Recomputed: the Fig. 3 chain keeps five detached states at E=2.554 (eps_G=1); for an interior site on 201 sites the bound state is converged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A single-site bound state converges as the chain grows.

### A-10: gap states reach a band, new states appear beyond it

**Check.** Figs. 2 and 3 agree with diagonalisation of Eq. (1). The behaviour is established for the gated DW; A-07 concerns its attribution to topology.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed spectra show the DW gap state tending to a band edge and one DW state leaving the far side of that band.

### A-11: sequence of localised states

**Claim (verbatim).** "the domain-wall-state spectrum evolves through a sequence of localized states that remain separated from the bulk continuum." (Abstract)

**Internal evidence.** For one DW the figures show a gap state that approaches the band edge as eps_G grows, and a state that emerges beyond the upper band (for eps_G>0). Sec. V describes exactly this: 'a transfer of the DW-state localization from the band gap to the opposite side of the bulk band'. The abstract states that the first state approaches the band asymptotically, and Sec. II that it never becomes degenerate with a bulk level.

**Literature.** No reference is cited.

**Alternatives.** 'Sequence' may mean the continuous hand-over of DW character from gap state to outer state; the text of Sec. II does not define it.

**Standard practice.** Defining 'sequence' in the abstract would help; no conclusion changes.

**Strongest reading (and the one judged).** As eps_G grows, DW-localised character is found first in a gap state and then also in a state split off beyond the band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** Read as Sec. V defines it (gap state, then a split-off state beyond the band, both outside the continuum), the statement matches diagonalisation.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06
- Registry changes made in this phase: none
