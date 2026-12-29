# Group A: Methods and data

### A-01: Reynolds number

**Check.** Recomputed: Re = 1000 kg/m³ × 2e-5 m/s × 2.5e-6 m / 1e-3 Pa s = 5e-5, below 1e-4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic holds.

### A-02: Synchronous rotation

**Check.** No step-out measurement is shown (P-18). The far-field ξ in Fig. 2b is 0.025–0.035 at all six frequencies, which a particle that had stepped out at high f would not give. The field step from 10 to 15 mT is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Constant far-field ξ from 5 to 40 Hz is consistent with synchronous rotation.

### A-03: Bead-model accuracy

**Claim (verbatim).** "It has been shown that the effect of the RPY tensor upon these spherical beads approximates well the effect of higher-order contributions upon the solid body" (Sec. II.F, p. 3)

**Internal evidence.** Asserted by citation. The paper's particle is 12 beads joined by harmonic springs; no resolution or benchmark test is shown (P-19).

**Literature.** Ref. 30 [C-006], read as arXiv:1602.02170v4, develops and tests a rigid multiblob method in which blobs are constrained to move as a rigid body with Lagrange multipliers. That is not a spring-connected assembly, and its accuracy depends on resolution and blob placement.

**Alternatives.** A 12-bead shell with soft bonds can deform and has a finite discretisation error that is not quantified.

**Standard practice.** A free-sphere or sphere-near-wall benchmark of the 12-bead model against a known result.

**Strongest reading.** Multiblob discretisations with RPY blobs can approximate rigid bodies; the accuracy of this spring-bonded, 12-bead version is not shown by the citation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.F; C-006
- **Would settle it:** A benchmark of this 12-bead model for a sphere near a wall.
- **Summary:** Cited work validates a rigid, constrained multiblob, not this spring model.

### A-04: Simulations represent the experiment

**Claim (verbatim).** "To simulate the experimental system, we used a homemade Stokesian Dynamics [27] code written in CUDA/C++." (Sec. II.F, p. 3)

**Internal evidence.** Sec. II.F gives the obstacle as twice the particle diameter and 3.2 times its height: diameter 10 µm (matches) and height 16 µm for a 5 µm particle, against 11.5 ± 0.5 µm fabricated (Sec. II.D), about 40% taller. Lubrication is omitted. The code is called Stokesian Dynamics and cites Fast Stokesian Dynamics, but what is described is Brownian dynamics with an RPY mobility. No time step, run count or box size is given. The torque is written B × m (the physical torque is m × B) and the field rotates in yz, against xz in the experiment.

**Literature.** The same geometry (h/R = 6.4, i.e. 16 µm) appears in the group's earlier preprint [C-002].

**Alternatives.** The height is central to the claimed mechanism, so a 40% difference cannot be assumed harmless.

**Standard practice.** Run the experimental height and one or two other heights; report convergence (P-19).

**Strongest reading.** A qualitative bead model of a sphere near a substrate and obstacles taller than in the experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.D and II.F; C-002
- **Would settle it:** Repeat the simulations at 11.5 µm and at several other heights.
- **Summary:** Simulated obstacles are about 16 µm high against 11.5 µm in experiment.

### A-05: Data openly available

**Claim (verbatim).** "The numerical data underlying the figures in the main text and Supplementary Information are openly available in the Zenodo repository" (Data availability, p. 8)

**Internal evidence.** The statement gives DOI 10.5281/zenodo.24563305.

**Literature.** On 2026-12-26 the DOI did not resolve: the doi.org handle API returned responseCode 100 (handle not found), doi.org returned 404 and the Zenodo record API returned "The persistent identifier is not registered" [C-009].

**Alternatives.** A draft deposit not yet published, or a typing error in the number, would give the same result and can be fixed easily.

**Standard practice.** Publish the record before or with the preprint (P-1).

**Strongest reading.** The authors state an intention to share; on the review date nothing was retrievable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability; C-009
- **Would settle it:** A resolving record containing the plotted data.
- **Summary:** The cited Zenodo DOI was not registered on the review date.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
