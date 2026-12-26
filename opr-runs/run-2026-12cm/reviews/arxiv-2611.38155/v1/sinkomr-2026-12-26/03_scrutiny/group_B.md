# Phase 3: Group B, Disorder analysis and simulation

### B-01: Simulated disorder ranking

**Claim (verbatim).** "the cloud at EPc of the topological PT lattice stays the narrowest, and its response stays the highest" (p.9, Fig. 4)

**Internal evidence.** Fig. 4 and S6.2. Disorder is applied to gain resistances only, with amplitude exp(-10 d/8) from node 17. S6.2 reports a standard deviation of Re λ 0.72 times the dimer's.

**Alternatives.** The ranking can come from the chosen profile. Using the Re weights of the 32-node model (node 17: -0.278, node 32: +0.803, others ≤ 0.053) and independent gain fluctuations, the lattice/dimer ratio of the rms of Re λ is 0.72 at α = 10 (reproducing the paper), 1.03 at α = 5, 1.37 at α = 2 and 1.71 for independent disorder of equal size on all gain nodes (a common change of all gain elements moves both circuits equally, S11.5). With only nodes 17 and 32, the lattice is worse when node 32 fluctuates more than 0.52 times as much as node 17.

S6.2 itself gives 0.54 for node 17 alone and names node 32.

**Standard practice.** The variation of κ or cg differs between models (p.23), chosen by the authors; no reactive node disorder is simulated (P-4).

**Strongest reading.** For gain disorder confined essentially to node 17, the lattice has the narrowest cloud.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, S6.1, S11.5
- **Would settle it:** Repeat Fig. 4 with uniform and measured gain-disorder profiles and with reactive disorder.
- **Summary:** Holds for gain-only disorder decaying fast from node 17; with node 32 fluctuating comparably, the lattice is broader than the dimer.

### B-02: Disorder profile matches measurement

**Claim (verbatim).** "we used α = 10, comparable to that of the measured profile" (S6.1, p.43; S4.2)

**Internal evidence.** Fig. S6a (drive at node 16) peaks at node 17 and does not include node 32. Fig. S6b (drive at node 17) gives node 32 about 0.068 V² and node 17 about 0.018 V² (read ± 0.002), a ratio near 3.8 in power. α = 10 implies an amplitude of 0.29 on node 32.

**Alternatives.** S4.2 explains S6b by the stiff source holding node 17. That is possible but not tested, and it would equally affect node 16 in S6a. The plotted quantity is the variance of node voltage, which follows the mode shape and drive as well as the local gain noise.

**Standard practice.** A measured gain-noise profile would need each converter's admittance fluctuation, not node voltages (P-16).

**Strongest reading.** Voltage fluctuations are concentrated within a few nodes of the coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6, S4.2, S6.1
- **Would settle it:** Measure the fluctuation of each gain converter's admittance, or of node 17 and node 32 under one common drive elsewhere.
- **Summary:** The gain-side measurement (Fig. S6b) has its largest fluctuation on node 32, not node 17; voltage fluctuation is not gain fluctuation.

### B-03: Gapless lattice broadens more

**Check.** Table S1 gives 1.11 (closed form) and 1.10 (full Laplacian). This is a calculation; no gapless circuit was built (see E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1, S11.4
- **Summary:** Table S1 gives 1.10-1.11 from closed form and full Laplacian; model only.

### B-04: Band gap suppresses gain broadening

**Claim (verbatim).** "Through its characteristic EP structure, the topological band gap suppresses linewidth broadening induced by dynamical gain fluctuations, diverting their effects into resonance-frequency shifts" (Abstract)

**Internal evidence.** A-04 and A-06 stand: on node 17, |η| falls to about 0.25-0.28 against 0.5. S11.5 states that node 32, a gain node across c2, has real weight +0.80, and that a reactive perturbation grows as 1/ε.

**Alternatives.** Recomputed with the 32-node model at the paper's simulation operating points: independent gain noise of equal size on all gain nodes gives rms Re λ 1.71 times the dimer's. The imaginary part of the node-17 weight is 4.19 against 1.88 for the dimer, so capacitive noise at the coupling node (the varactors and the −κ converters are there) broadens the lattice line about 2.2 times more; with equal independent reactive noise on all nodes, 2.4 times. A real part of 0.28 against an imaginary part of 4.2 also means the frequency moves far more than the width changes.

**Standard practice.** No measurement varies gain noise or compares linewidths (P-15).

**Strongest reading.** In the linear model, the gap reduces the linewidth response to a real admittance fluctuation at node 17 by about half relative to the dimer. The abstract's "dynamical gain fluctuations" is not restricted to that node. S6.2 and S11.5 state the neighbour and reactive terms; the abstract and discussion do not carry them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S6.2, S11.5 (Eq. (S103) and 'Scope')
- **Would settle it:** Inject calibrated noise into single converters (nodes 17, 32) and varactors and measure linewidth and frequency shift for lattice and dimer.
- **Summary:** True in the model for a gain fluctuation at node 17; node 32 carries weight +0.80 and reactive noise enters about twice as strongly as in the dimer.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
