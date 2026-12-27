# Phase 3: Group A, Framework and method

### A-01: IS alone cannot assign an arc

**Claim (verbatim).** "an arc alone cannot reveal whether the underlying process is associated with recombination or transport."

**Internal evidence.** SI S1 and Fig. 1g,h give two circuits with identical IS. With the SI values both span Z = 2.5 to 12.5 Ω cm² with R = 10 Ω cm², C = 1 µF cm⁻² (recomputed; agrees).

**Literature.** The abstracts read for refs 24 [C-001] and 28 [C-005] are consistent with circuit ambiguity in IS.

**Alternatives.** IS measured against bias, intensity or thickness can also constrain assignments; the claim is about a single spectrum ("an arc alone"), so this does not contradict it.

**Standard practice.** Demonstration by explicit equivalent circuits is adequate (P-7).

**Strongest reading.** As written, for one spectrum at one steady state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; SI S1
- **Summary:** Two explicit circuits give the same impedance.

### A-02: Z = W/Q

**Check.** Follows from linear response at open circuit: j = V/Z − qQφ with j = 0 gives W = ZQ. Numerically consistent with the DC limits of Figs 2 and 3 (e.g. 9.9/0.51 ≈ 19.4 Ω cm², matching the IS limit).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear-response identity, checked against the figures.

### A-03: Series transport is invisible to IMVS

**Claim (verbatim).** "The IMVS response (Figure 1e) is therefore set only by photogeneration and recombination, and is unaffected by the transport resistance, its associated accumulation, and 𝑅𝑆 ."

**Internal evidence.** Exact for circuit 1h: with no terminal current the series branch carries no current. Fig. 1e shows W = 1.6 Ω cm² = aη·Rrec (0.8 × 2; agrees).

**Literature.** Consistent with the framework of ref. 24, read at abstract level [C-001].

**Alternatives.** A barrier that sits between the generation site and a recombination site (for example interfacial recombination on the contact side of a transport layer) would show in IMVS. The paper excludes this by definition: "A transport-type response refers here to a limitation confined to the series extraction path" (p. 11).

**Standard practice.** Stated assumption; a distributed model would test its reach (P-11).

**Strongest reading.** True for transport defined as a lumped element in series with the extraction path.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.1, p. 9 and p. 11; SI S1
- **Summary:** Exact within the circuit, under the stated definition of transport.

### A-04: The joint fit fixes element positions

**Claim (verbatim).** "This methodology allows a global fit of the three techniques, which fixes the position of each circuit element relative to the photogenerated current. This excludes many equivalent circuit geometries that IS alone cannot distinguish"

**Internal evidence.** IMPS and IMVS do separate series from parallel placement (Fig. 1). No alternative topology is fitted to any of the three devices, and no identifiability or goodness-of-fit analysis is given. By Eq. (1) only two of the three spectra are independent, so the third adds a consistency check and no new constraint.

**Literature.** The abstract of ref. 24 says joint analysis "greatly reduces the sample space of possible equivalent circuits" [C-001], which is narrower than fixing each position.

**Alternatives.** Other placements (an element across RS, between two internal nodes, or a split of the ion branch) were not tried; nothing in the paper excludes them.

**Standard practice.** A fit of competing topologies with residuals (P-11).

**Strongest reading.** The joint data restrict the admissible topologies, and separate series from parallel placement within the one-node family tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1-2; C-001
- **Would settle it:** Fit each dataset with the alternative placements and compare residuals.
- **Summary:** Narrows the circuit family; uniqueness is not shown.

### A-05: Earlier work fitted only IS

**Claim (verbatim).** "Bou et al. later measured IS, IMPS, and IMVS together on PSCs, but fitted only the IS spectra with an equivalent circuit"

**Internal evidence.** Citation only.

**Literature.** The abstract of ref. 29 [C-004] confirms IS, IMPS and IMVS on perovskite cells with an equivalent circuit and "spectral correlation of the three techniques"; it does not say which spectra were fitted. The full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Reading the full text would settle it.

**Strongest reading.** The first half (all three measured on PSCs) is confirmed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** Read the fitting section of Bou et al.
- **Summary:** Which spectra were fitted could not be checked.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
