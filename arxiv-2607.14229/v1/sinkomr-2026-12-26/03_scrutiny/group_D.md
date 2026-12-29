# Phase 3, group D: Resonator probe, realization and outlook

### D-01: Doubling from unequal couplings

**Claim (verbatim).** "the doubling arises from differing resonator couplings among the waffle minima, specifically in the four-minima region." (Results, p. 6)

**Internal evidence.** Fig. 5b matches the pattern and scale of Fig. 5a; Fig. S6 shows two coupling classes among the four wells.

**Literature.** Standard dispersive readout.

**Alternatives.** Two-level defects would not follow the four-well range in both resonator branches.

**Standard practice.** P-5: the two-well region serves as a comparison where one line is expected and seen.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. S6
- **Summary:** The harmonic calculation reproduces where the doublets appear and where a single line remains.

### D-02: Restoration of symmetry observed at CGS

**Claim (verbatim).** "We additionally use the superconducting cavity to externally induce symmetry breaking, observing a restoration of symmetry at the CGS point where ground states differ only by a Z3 phase." (Abstract, p. 1)

**Internal evidence.** Fig. 5a: the doublet closes by about B = −28 µT and is single at −28.7 µT. The merging cannot be resolved more finely than the line width, roughly 0.5–1 MHz in the plot.

**Literature.** None needed.

**Alternatives.** Splittings also shrink as waffle–resonator detuning grows; the data alone cannot separate that from exact degeneracy. Fig. 5b shows the model's doublet closing at flux 1/3.

**Standard practice.** P-11: no line fits or residual splitting bound are given; this is good to have.

**Strongest reading.** The doublet becomes unresolvable at the CGS field, as a symmetric circuit predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The resonator doublet visibly merges toward the computed CGS field, within the linewidth of the data.

### D-03: Restoration is a signature of the star Hamiltonian

**Claim (verbatim).** "Thus, the restoration of degeneracy at Φ = −Φ0 /3 is a key signature of the star Hamiltonian Eq. 2." (Results, p. 6)

**Internal evidence.** The merging concerns resonator pulls computed from single-well normal modes (harmonic approximation).

**Literature.** None needed.

**Alternatives.** Equal couplings follow from the wells being related by phase shifts that leave θ1 unchanged; no term of Eq. 2 enters the calculation.

**Authors' reply.** The preceding sentences (p. 6) explain the merging as a consequence of the gauge phases being Z3 clock variables, the variables of Eq. 2. The sentence is in neither abstract nor Discussion; the restoration itself (D-02) stands. Re-rated Minor: a rewording leaves every conclusion standing.

**Standard practice.** P-5, P-7: observing A = 1 configurations at an energy 3J higher, or the A-sector of the wells, would test Eq. 2.

**Strongest reading.** The merging is a consistency check of the Z3 symmetry at flux 1/3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eq. 2
- **Would settle it:** A measurement sensitive to the energy or value of A.
- **Summary:** Merging is consistent with the symmetry of the potential; it does not measure the star energy J or the A-dependence of Eq. 2.

### D-04: CGS faithfully realized

**Claim (verbatim).** "These results demonstrate that the required Z3 CGS can be faithfully realized in a superconducting circuit, establishing the waffle as a building block for quantum spin liquids" (Introduction, p. 2; repeated in Discussion, p. 6)

**Internal evidence.** The Discussion says "exact combinatorial gauge symmetry". Capacitance symmetry is simulated to 6%; junction equality is not measured; the fine structure of 30–110 MHz shows splittings that the paper attributes partly to imperfections.

**Literature.** An optimized process gives 1.8% critical-current spread within a chip [C-005].

**Alternatives.** The review's harmonic estimate: random junction spread of 0.1%, 0.3% and 1% splits the six well depths at flux 1/3 by a median 0.22, 0.62 and 2.2 GHz, against computed ground tunneling of a few MHz and kBT ≈ 1 GHz. Assumption: independent Gaussian spread in EJ, classical well depths.

**Authors' reply.** Four and two line families are seen, and the Fig. 4a lines span 0.11 GHz. If these are the wells, mode frequencies differ by no more than that, which by the same estimate suggests junction spread of about 1% or less. That is a loose bound: at 1% the well depths still differ by about 2 GHz. The paper draws no bound, and the Discussion says "exact", so the finding stands.

**Standard practice.** P-12, P-13: no junction data, so the degeneracy claimed for the device is not bounded near the tunneling scale.

**Strongest reading.** The device follows the CGS model approximately enough to reproduce its four/two-well crossing; how degenerate the six wells are is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S2, Figs. 3–5; C-005
- **Would settle it:** Junction resistance statistics, and a spectroscopic bound on the well offsets.
- **Summary:** An approximately symmetric circuit is shown; the paper bounds no residual asymmetry, and percent-level junction spread would split the six wells by gigahertz.

### D-05: Spectrum gives direct evidence for the landscape

**Claim (verbatim).** "The observed flux-dependent eigenmode spectrum provides direct evidence for the predicted landscape of V ." (Discussion, p. 6)

**Internal evidence.** Figs. 3 and 5 agree in structure with calculations from Eq. 1.

**Literature.** None needed.

**Alternatives.** The evidence is model comparison rather than imaging of wells; symmetry precision is judged in D-04.

**Standard practice.** P-7: spectroscopy and resonator pull are two probes of one device.

**Strongest reading.** The multi-well landscape of Eq. 1 is strongly supported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5
- **Summary:** Line positions, dome, crossing and resonator doublets follow the predicted landscape; the evidence is by comparison with a model.

### D-06: Second device and Rabi oscillations

**Check.** Fig. S7a shows a faint dome similar to Fig. 3c. Fig. S7b is at B = +16 µT, in the one-well range, with an unlabelled signal axis. Replication of fine structure or symmetry restoration is not shown (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Would settle it:** Show the Fig. 4 and Fig. 5 measurements for the second device.
- **Summary:** Fig. S7 shows a faint dome and Rabi oscillations away from CGS; fine structure and resonator doublets are not shown for device two.

### D-07: Tiling waffles gives a Z3 quantum double

**Claim (verbatim).** "The natural next step is to build devices deep in the quantum regime and tile many such waffles into a honeycomb lattice, where the interplay of inter-vertex couplings and charge fluctuations should give rise to the fully interacting Z3 quantum double" (Discussion, p. 6)

**Internal evidence.** A = e^{±i2π/3} in every ground state (A-03), so each vertex keeps a two-fold choice. The paper does not mention dimerization.

**Literature.** Ref [15]: the sign of the star potential is inverted, giving a massive degeneracy in non-zero flux sectors, lifted by a capacitance dimerization that yields Z3 order [C-002].

**Alternatives.** The phrase "inter-vertex couplings" may be intended to cover this; it does not state the condition.

**Authors' reply.** The sentence is a hedged outlook ("should"), names inter-vertex couplings, and p. 2 requires an "appropriately connected lattice" citing [15]. No result of the paper depends on it. Re-rated Minor: adding the dimerization condition leaves every conclusion standing.

**Standard practice.** P-8, P-13.

**Strongest reading.** A honeycomb array with the dimerized capacitances of ref [15] is predicted to give a Z3 topological phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** State the inverted star term and the dimerization condition.
- **Summary:** Ref [15] shows the star term here is inverted and leaves a massive degeneracy unless capacitances are also dimerized, which the paper does not say.

### D-08: Work initiates a program on lattice gauge theory

**Claim (verbatim).** "This work initiates a general program exploring lattice gauge theories [17–19] using the toolbox of circuit quantum electrodynamics." (Abstract, p. 1)

**Internal evidence.** Refs [17–19] are theory on CGS.

**Literature.** Wang et al. studied emergent Z2 gauge invariance in a 10-transmon superconducting circuit [C-004].

**Alternatives.** "General program" may mean the CGS-based program.

**Standard practice.** P-8.

**Strongest reading.** The work begins an experimental CGS-based program in circuit QED.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Say that the program is CGS-based and cite earlier circuit experiments.
- **Summary:** Superconducting circuits were already used experimentally to study lattice gauge invariance; the new element is the CGS crossbar route.

### D-09: The device is a nonplanar qubit

**Check.** Spectroscopy establishes a nonplanar circuit with flux-tunable spectrum. The only coherent control shown is a Rabi trace on the second device away from CGS; no qubit states, T1 or T2 are given. Not marked headline: no conclusion depends on qubit operation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7b
- **Would settle it:** Define the qubit states and report coherence.
- **Summary:** A nonplanar multi-mode circuit is shown; no qubit subspace or coherence is characterized at the symmetric point.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
