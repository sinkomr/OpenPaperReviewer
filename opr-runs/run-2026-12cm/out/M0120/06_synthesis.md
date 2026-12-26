# Review of "Observation of Critical Entanglement in Non-Hermitian Topological Phases"

| | |
|---|---|
| Paper | arXiv:2612.29945v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds classical electrical circuits that emulate a nonreciprocal SSH chain, reconstructs the chain's Hamiltonian from voltage dynamics, and computes biorthogonal entanglement from it. The spectra, the winding-number phases, the saturation of entropy in line-gap phases, the logarithm in the point-gap phases and the pair of 0.5 entanglement eigenvalues in the W = 3/2 phase hold; recomputation from Eq. (1) reproduces them. No Critical or Major problem was found. The main caveat is that the entanglement is calculated, with a stated filling rule, from a reconstructed matrix, and that many of the plotted values depend on that rule.

**In plain language.** The authors wired a circuit that behaves like a particular model lattice and measured how its voltages evolve. From that they worked out the lattice's equations and then calculated a quantum-information quantity for an imagined set of particles filling it. The circuit matches the model well. The quantum-information result is a calculation based on the measurement, not something the circuit itself exhibits, and the paper describes its method that way.

## 2. What the paper establishes

- The circuit reproduces the model's phases and spectra at six parameter points (A-01, A-02, A-03, B-01), with the reconstruction sound under translation symmetry (A-04, A-05, B-02).
- The midgap counts of the line-gap phases (C-01, C-03, C-06) and the W = 3/2 pair (C-04), consistent with the Hermitian critical states (C-02, C-05).
- Saturating entropy in line-gap phases and a coefficient-1/3 logarithm in the point-gap model under the stated filling (D-01, D-02, D-03).
- The headline demonstration and conclusion, read as circuit emulation plus reconstruction (D-04, E-01). Because the winding number is half-integer, any one-state-per-momentum filling of a point-gap phase has a jump, so a logarithm appears whatever the choice.
- Line-gap phases are measured on the same platform and act as built-in null cases.
- Background and earlier circuit work are described correctly (E-02, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- The entanglement is computed, not measured, and the filling is one choice: for point-gap phases it is not clear which state to use [C-001]. In my recomputation, moving the jump from k = 0 to k = π (equivalent here to occupying Re E < 0) changes the W = 1/2 values at t3 = 0 from 0.247/0.753 to 0.357/0.643 and S_A(LA = 3) from 1.17 to 1.48. The 0.5 pair of the W = 3/2 phase and the asymptotic slope 1/3 survive every single-jump choice tried. A three-jump filling gives a slope near 1.0 and no pair, so these two rest on the paper's continuity rule. Saying this and showing a second choice would settle it (D-04, E-01; methods, topic 2).
- The entanglement-spectrum correspondence attributed to ref. [72] is proven there only for one construction; otherwise it rests on numerics, and the construction differs from the one used here (E-03).
- The Supplemental Material, cited for circuit parameters and data, is not available (A-06).
- No uncertainties, repeat counts, data or code statement; imaginary parts of S_A (up to about 0.06 in theory) are not mentioned (methods, topic 4).
- The fitted logarithmic coefficient is not reported (D-02; methods, topic 3).
- C0 and κ are absent, so the logarithm branch condition cannot be checked (methods, topic 1).
- Fig. 2(d) shows a board with the module count of 3 unit cells; how L = 15 and 21 are assembled is not said (methods, topic 1).
- The Fig. 3 caption describes a 1/3 reference curve and a fit; the legend identifies only the theory curves.
- Ref. [61] gives Phys. Rev. Lett. 127, 116402; that record is a different paper. The work named is J. Phys.: Condens. Matter 33, 475502 (2021) [C-007].

## 6. References

Refs. [59] and [64] support the biorthogonal method (read as preprints); [59] also notes that the usual relation breaks down in point-gap phases [C-003]. Ref. [72] supports the correspondence in part [C-001]. Refs. [70], [71] support their use [C-008, C-009]. Ref. [22] could not be read [C-010].

## 7. Methods

Reconstruction algebra and the null cases are sound (topics 1, 5). Gaps: the filling convention and its effect (topic 2), fit reporting (topic 3), uncertainties and availability (topic 4).

## 8. What would settle the open questions

1. Show ξ and S_A for more than one position of the filling jump and state which features do not depend on it. (There is no Critical or Major finding.)
2. Report fitted coefficients and uncertainties from repeated runs.
3. Excite a second unit cell to test translation symmetry.
4. Post the supplement, raw traces, C0, κ, tolerances and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: circuit realization | established |
| B-02: spectra and entanglement from dynamics | established |
| C-04: 0.5 pair only for W = 3/2 among point-gap phases | established |
| C-05: mirrors Hermitian critical states | established |
| D-01: area law in line-gap phases | established |
| D-02: logarithmic scaling in point-gap phases | established |
| D-04: experimental demonstration of critical entanglement | established |
| E-01: non-Hermiticity extends critical entanglement | established |
| E-02: Hermitian critical states share scaling, differ in spectra | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | circuit realization | 1 | Supported | none | Medium |
| A-02 | phases at t3 = 0 | 1 | Supported | none | High |
| A-03 | four phases | 1 | Supported | none | High |
| A-04 | uniform loss | 1 | Supported | none | High |
| A-05 | reconstruction | 1 | Supported | none | Medium |
| A-06 | supplement | 1 | Cannot Evaluate | Minor | High |
| B-01 | spectra agree | 2 | Supported | none | Medium |
| B-02 | properties from dynamics | 2 | Supported | none | Medium |
| C-01 | line-gap midgap modes | 1 | Supported | none | High |
| C-02 | W = 1/2 vs µ = 0 | 2 | Supported | none | High |
| C-03 | two pairs at W = 2 | 1 | Supported | none | High |
| C-04 | pair at W = 3/2 | 2 | Supported | none | High |
| C-05 | mirrors critical states | 2 | Supported | none | Medium |
| C-06 | line-gap topology | 1 | Supported | none | High |
| D-01 | area law | 1 | Supported | none | High |
| D-02 | log scaling | 2 | Supported | none | Medium |
| D-03 | same as trivial critical | 2 | Supported | none | High |
| D-04 | experimental demonstration | 2 | Supported | none | Medium |
| E-01 | conclusion | 2 | Supported | none | Medium |
| E-02 | background | 1 | Supported | none | Medium |
| E-03 | what [72] established | 1 | Partially Supported | Minor | High |
| E-04 | earlier circuit work | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ortega-Taberner and Hermanns 2023 | full_text | confirmed |
| C-002 | Ortega-Taberner et al. 2022 | full_text | confirmed |
| C-003 | Herviou et al. 2019 | full_text | confirmed |
| C-004 | Vidal et al. 2003 | full_text | confirmed |
| C-005 | Lin et al. 2024 | full_text | confirmed |
| C-007 | Guo et al. 2021 | full_text | confirmed |
| C-008 | Zou et al. 2024 | full_text | confirmed |
| C-009 | Zou et al. 2025 | abstract | confirmed |
| C-010 | Lin et al. 2026 | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material and raw data were not available.
- Refs. [22] was not read (publisher error, no open copy); ref. [23] and most background references were not opened. Several recent APS references were not looked up successfully.
- Refs. [59], [64], [72], [61] were read as preprints.
- Recomputations use Eq. (1) and the paper's stated filling rule in the reviewer's own code, which is not part of this folder; values read from plots carry about ±0.01 (Fig. 3e) and ±0.02 (Fig. 4e).
- Phase 7 (verification) was done in a fresh context.
- Figure panels were checked by eye for duplication, not by image analysis.
