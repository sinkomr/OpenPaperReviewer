# Phase 3: Group D, two-dimensional lattice

### D-01: Simulated S3 windings

**Check.** The reviewer's own integration on the deposited simulated matrix gives ±0.979-0.980 on a coarse grid and ±0.9925-0.9927 on a finer one with the same signs, and 0.000 for the two controls, converging towards ±1 [C-013]. These are simulation results, as the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4C; C-013
- **Summary:** Independently reproduced to within grid error.

### D-02: Simulated quadrant weights

**Check.** The deposit's selected matrix and code state these weights; the reviewer read the code but did not recompute them [C-013]. Simulation only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-013
- **Summary:** Consistent with D-01; not recomputed.

### D-03: Experiment against simulation, lattice

**Check.** Recomputed: 0.9605 and 0.9865; per sublattice 0.960/0.964 (real) and 0.996/0.976 (momentum) [C-013]. Cosine similarity of non-negative maps is lenient.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4D,E; C-013
- **Summary:** Recomputed values agree.

### D-04: Four modes in 4D phase space

**Claim (verbatim).** "these results confirm that four modes of opposite chiralities coexist at one real-space point while remaining separated and topologically distinct in four-dimensional phase space" (p. 10)

**Internal evidence.** The simulation establishes the four windings (D-01). The measurement drives the four central cavities and displays only receivers of the same chirality as the source. In the deposited fields those receivers carry 50-59 % of the response power; the rest is on the other sublattice [C-013]. The sublattice label in Fig. 4D,E is therefore chosen, not measured, no phase-space quantity is reconstructed and the four resonances are not resolved spectrally. The momentum patterns do differ as predicted: A weight at (0,0) and the zone corners, B weight at the zone edges.

**Alternatives.** Some sublattice dependence of momentum maps follows from the lattice couplings alone; no control lattice was measured.

**Standard practice.** P-4, P-7.

**Strongest reading.** Simulation shows four distinct modes; the measured same-chirality intensities are consistent with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9-10; C-013
- **Would settle it:** A measured 100 × 100 response matrix (or enough of it) to evaluate the windings and chirality.
- **Summary:** Established by simulation; the experiment is consistent but does not test chirality or topology.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
