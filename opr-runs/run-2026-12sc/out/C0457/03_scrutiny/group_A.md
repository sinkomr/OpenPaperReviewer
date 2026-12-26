# Phase 3, group A: Circuit and design

### A-01: Connectivities so far planar

**Claim (verbatim).** "Despite the many permutations of circuit geometry that have been explored [8–13], Josephson connectivities have so far been planar, making them effectively low-dimensional." (Opening paragraph (abstract), p. 1)

**Internal evidence.** The Introduction (p. 2) says "Similar crossbar arrays were studied earlier using transport measurements" [29,30], which conflicts with the sentence.

**Literature.** Shea and Tinkham [C-001] measured arrays of two perpendicular sets of 9 and 18 superconducting wires with a junction at every crossing, that is K9,9 and K18,18, which are non-planar graphs.

**Alternatives.** The authors may mean qubit or circuit-QED circuits. The sentence does not say so.

**Standard practice.** A priority statement should name its scope (P-8).

**Strongest reading.** The sentence follows one on circuit QED and speaks of the circuit geometries of qubit refs [8–13], and p. 2 itself reports the earlier crossbar arrays. Read so, it says that circuit-QED qubit circuits have been planar, which refs [8–13] are consistent with (no search here establishes it). Only the unqualified wording is wrong. No result depends on it, so it is not marked headline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, refs [29,30]; C-001
- **Would settle it:** Reword to the circuit-QED or qubit scope, with a search supporting it.
- **Summary:** Holds only for circuit-QED qubit circuits; transport crossbar arrays of 9×9 and 18×18 wires, which the paper cites, were already non-planar.

### A-02: 3×3 crossbar gives tunable Z3 CGS

**Claim (verbatim).** "Here we show that a non-planar qubit – a 3 × 3 crossbar Josephson array – gives rise to flux-tunable Z3 combinatorial gauge symmetry (CGS)" (Abstract; Circuit concept, p. 2)

**Internal evidence.** Eqs. S9–S11 give the generators. The review minimized Eq. 1 with Eq. S3 and EJ = 68 GHz: at Φ/Φ0 = −1/3 there are six minima of equal depth with identical normal modes (5.930, 6.043, 10.271, 10.475, 13.964 GHz), and four, two and one minima at −0.32, −0.38 and −0.18.

**Literature.** Ref [15] gives the same construction and states that the symmetry is exact at any coupling strength [C-002].

**Alternatives.** None for the model statement.

**Standard practice.** P-13: the symmetry is a property of the ideal circuit; how well the device meets the conditions is judged in C-04 and D-04.

**Strongest reading.** The ideal 3×3 crossbar has the stated symmetry at flux 1/3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eq. S9; C-002
- **Summary:** For equal junctions and a matter-symmetric capacitance matrix, the symmetry at flux 1/3 follows; the review's own minimization finds six identical wells.

### A-03: Star-product rule and effective Hamiltonian

**Check.** Recomputed from Eq. 1 at flux 1/3: V = −3EJ for Z3 configurations with A = 1 and −3√3 EJ for A = e^{±i2π/3}; the difference 3(√3−1)EJ equals the 3J of Eq. 2. The ground space therefore holds both A = e^{i2π/3} and A = e^{−i2π/3}; see D-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 1c
- **Summary:** Recomputed: the A=1 states cost 3(√3−1)EJ more than the A≠1 states, which matches J=(√3−1)EJ.

### A-04: Symmetry survives quantum fluctuations if C is symmetric

**Check.** Ref [15] states that the construction holds for any strength of the coupling constants [C-002]; ref [14] introduces the symmetry for spin models [C-006]. The statement assumes the equal junctions and the flux of 1/3 given just before it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-006
- **Summary:** Ref [15] states the non-perturbative exactness; with the junctions equal, as the paper assumes, a matter-permutation-invariant C preserves it.

### A-05: Capacitance symmetry to 6%

**Check.** Recomputed from Eq. S2: gauge–matter entries −25.38 to −27.00 fF (largest 5.9% from 25.5), matter–matter −48.40 to −50.50 fF (3%), matter diagonal 203.10 to 212.18 fF (2.4% from 208). This is a simulation of the design, not a measurement of the device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S2
- **Summary:** The largest departure in the simulated matrix from the symmetrized values is about 6%.

### A-06: Potential to enable spin-liquid behavior

**Claim (verbatim).** "potentially enabling spin-liquid behavior when networked into a lattice [14, 15]" (Abstract, p. 1)

**Internal evidence.** Not tested experimentally; the wording is "potentially".

**Literature.** Ref [15] obtains Z3 topological order in a lattice of waffles with dimerized gauge-wire capacitances [C-002]. The condition is not mentioned in the paper (see D-07).

**Alternatives.** Not applicable to a hedged forward statement.

**Standard practice.** P-8: conditions should be stated where the lattice claim is made (D-07).

**Strongest reading.** With the additional capacitance pattern of ref [15], a lattice of waffles is predicted to host Z3 topological order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** As a hedged statement it matches ref [15], which obtains a Z3 quantum double once capacitances are also dimerized.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
