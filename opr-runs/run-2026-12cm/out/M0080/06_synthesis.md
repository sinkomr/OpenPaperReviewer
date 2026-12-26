# Review of "Squeezed matter-wave diffraction from a correlated quantum grating"

| | |
|---|---|
| Paper | arXiv:2612.35646v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pulsing a running-wave pump across a cavity whose mode is near vacuum, and finding atom pairs in four recoil modes whose number difference along the pump is well below shot noise while the difference along the cavity stays at shot noise. The central measurement holds: the vertical fluctuations are below shot noise even without noise subtraction, the horizontal channel is a good built-in control, and seeding the cavity removes the correlations. No claim fails that the headline rests on. The most important correction concerns reach: the squeezing excludes an external classical grating but does not by itself show that the mediating field is nonclassical. A smaller one concerns how the regime is described: the unseeded dynamics is not predominantly phase imprinting, since the paper's own solution without recoil motion gives quadratic growth and several times fewer atoms than measured. No conclusion depends on that sentence.

**In plain language.** Laser light crossing a nearly empty mirror cavity makes pairs of ultracold atoms fly off in opposite directions, and the paper shows convincingly that the two sides receive almost equal numbers. Calling the light pattern itself proven to be quantum goes a step beyond what was measured. One sentence on how the process works also needs adjusting: the atoms' small motion during the pulse matters a great deal.

## 2. What the paper establishes

- A model with zero mean potential and periodic covariance, and why one optical mode cannot give it (A-01, A-02).
- Cavity loss is small beside the coherent coupling (B-01), the detuning is far larger than before (B-03), and the atom-scale and detection-noise figures recompute (C-01, C-02).
- Pair correlations that differ sharply between the pump and cavity directions (A-03, C-04, C-05).
- Sub-shot-noise number differences without noise subtraction, 3.3 dB (C-06, C-08), and 8.2 dB after subtraction in the best bin (C-07; see section 4).
- Low intracavity photon number (D-02, D-03), a symmetry argument for vanishing mean fields (D-04), and an indirect bound on any coherent field (D-05).
- A crossover under seeding seen in growth, statistics and squeezing (E-01, E-02, E-04, E-05, E-08, E-09, E-10).
- The overall picture of diffraction into pairs from a vacuum lattice, within the stated model (F-01, F-02, F-04).

Methods done well: raw and corrected squeezing are both shown; the horizontal difference checks the shot-noise reference on the same images; pump, seed and detector efficiency are calibrated and recompute.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Squeezing and the nonclassicality of the grating (C-10)

The squeezing shows a nonclassical atomic state and rules out a prescribed classical potential acting on independent atoms. In the far-detuned limit the same Hamiltonian is an atom–atom interaction (Eq. M10), and number-squeezed pairs also arise from contact collisions with no optical grating (C-006, C-007). The paper's own comparison, with a classically fluctuating grating (p.4), is met for an external potential; the first half of the sentence claims more. No property of the light field's quantum state is measured beyond its low photon number. Ref. [40] treats single-particle scattering from a static random potential and contains no quantum–classical test (C-002). **What would resolve it:** restate the claim as excluding an external classical grating, or measure a field observable (output quadratures, or their correlation with the atomic pairs).

## 4. Minor and cosmetic points

- B-02: "self-organization … suppressed by the large cavity detuning". By the paper's values |χ| = 2π×158 kHz against an instability threshold of ω/2 = 2π×3.8 kHz, a factor of about 40; what avoids an ordered state is the short pulse.
- B-05: the grating does not act "predominantly through operator-valued phase imprinting before appreciable atomic motion occurs" (p.2). Atoms move about 70 nm in 8 µs (ωt ≈ 0.38), but the gain depends on their recoil phase. Without the kinetic term the paper's solution (Sec. I D–E) gives N = 2χ²t²: about 130–170 atoms at 8 µs, against about 680–1,150 from the full solution (calibrated and fitted couplings) and about 1,060 (Fig. 4a) to 1,406 (Table M1) measured. The relevant product is λt ≈ 2.5. The paper's analysis keeps the kinetic term, so no result changes (Sec. I D–E).
- B-04: state what is new relative to [35], which reports vacuum-seeded pair production in the same pump–cavity geometry (C-001).
- C-03: only the total-number distribution is shown, not per mode.
- C-09: the secondary-diffraction model is compared through a wide band; its predicted shot-by-shot covariance is not tested.
- D-01: five low-count bins cannot show exponential photon growth.
- E-03: ε runs from about 0.1 to 0.97 and drops to 0.83 at the strongest seed.
- E-06: no measured point below χs/χ = 1 shows degradation; the statement rests on the theory curve.
- E-07: the "early signature" rests on one seed value.
- F-03: the cavity state is nearly, not exactly, preserved (about 2.6 photons leak per pulse on average).

Notes that change no verdict:

- The detuning is about 5–9 times that of the tabulated runs of [35] (C-001); "an order of magnitude" (p.2) is loose but fair, and quoting both values would be clearer.
- The abstract's 8.2 dB is the best of 16 bins; the 1,200–1,600 window gives 7.4 dB. Both agree within errors. Saying "up to" and adding the noise-variance and atom-scale terms to the error bar would be clearer.
- "Without technical-noise subtraction" (3.3 dB) still includes regression removal of imaging background.
- Unseeded populations below 3 µs exceed the model by a few tens of atoms; this offset is not discussed.
- At strong seeding σ_N/N̄ = 0.18 is six times the Poisson value and about twice the theory curve.
- The data are promised but not yet deposited.

## 6. References

[35] supports the thermal-statistics and prior-geometry points in part (earlier experiment, not this run). [40] supports only an example of a classical random grating. [34] and [37] support their background uses in part. [22], [23], [42], [43] support the analogous uses; they were read as arXiv versions and only for those points. The other references were checked, where a DOI was looked up, for their records only.

## 7. Methods

Atom-scale calibration is sound and checked in situ by the horizontal channel. Background regression plus noise subtraction is shown with raw values, but lacks held-out validation and an error term. Shots per bin are not stated. Cavity photons are counted, not phase-resolved. The model algebra that was checked is consistent; its regime description is not (B-05, B-02). Data are not yet available.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A field-quadrature or field–atom correlation measurement, or a narrower wording (I-1).
2. The ω = 0 prediction against Fig. 4a, and λt and |χ|/(ω/2) stated (B-05, B-02).
3. Seed points between χs/χ = 0.3 and 1 (E-06, E-07).
4. Held-out validation of the background regression and shots per bin (C-07).
5. Shot-by-shot covariance of ΔN_V with N+2k − N−2k (C-09).
6. Per-mode population histograms (C-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: zero mean, periodic covariance, pair diffraction | established |
| A-03: anisotropy imprinted on number differences | established |
| C-04: vertical fluctuations below shot noise | established |
| C-05: cavity-axis fluctuations at shot noise | established |
| C-07: 8.2 dB after noise subtraction | established |
| C-08: 3.3 dB without noise subtraction | established |
| D-05: near vacuum, no coherent amplitude | established |
| E-09: seeding drives the crossover | established |
| E-10: crossover seen in three diagnostics | established |
| F-01: diffraction from an undetermined quantum grating | established |
| F-02: realisation with cavity vacuum and pump | established |
| F-04: source of squeezed matter waves | established |

'Established' for D-05 and F-01 is at medium confidence and rests partly on the model.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | zero mean, periodic covariance | 2 | Supported | none | High |
| A-02 | single mode cannot | 1 | Supported | none | High |
| A-03 | anisotropy of the correlations | 2 | Supported | none | High |
| B-01 | dissipation and heating suppressed | 1 | Supported | none | Medium |
| B-02 | self-organization suppressed | 2 | Partially Supported | Minor | Medium |
| B-03 | order of magnitude | 1 | Supported | none | Medium |
| B-04 | unexplored coherent regime | 2 | Partially Supported | Minor | Medium |
| B-05 | phase-imprinting regime | 2 | Contradicted | Minor | Medium |
| C-01 | atom-scale systematic | 1 | Supported | none | High |
| C-02 | detection noise | 2 | Supported | none | Medium |
| C-03 | thermal mode populations | 2 | Partially Supported | Minor | Medium |
| C-04 | vertical fluctuations below shot noise | 2 | Supported | none | High |
| C-05 | horizontal at shot noise | 1 | Supported | none | High |
| C-06 | raw-window squeezing | 2 | Supported | none | High |
| C-07 | 8.2 dB | 2 | Supported | none | Medium |
| C-08 | 3.3 dB without subtraction | 2 | Supported | none | High |
| C-09 | secondary diffraction | 2 | Partially Supported | Minor | Medium |
| C-10 | nonclassical grating | 2 | Partially Supported | Major | Medium |
| D-01 | exponential growth of photons | 2 | Partially Supported | Minor | Medium |
| D-02 | photon numbers | 2 | Supported | none | Medium |
| D-03 | comparison with model | 1 | Supported | none | Medium |
| D-04 | phase symmetry | 1 | Supported | none | High |
| D-05 | near vacuum, no coherent amplitude | 2 | Supported | none | Medium |
| E-01 | exponential unseeded growth | 1 | Supported | none | Medium |
| E-02 | power law | 1 | Supported | none | Medium |
| E-03 | epsilon 0 to 1 | 2 | Partially Supported | Minor | High |
| E-04 | statistics towards Poissonian | 2 | Supported | none | Medium |
| E-05 | squeezing lost | 2 | Supported | none | High |
| E-06 | degradation below unity | 2 | Unsupported | Minor | High |
| E-07 | early signature | 2 | Partially Supported | Minor | Medium |
| E-08 | sensitivity to weak seeds | 2 | Supported | none | Medium |
| E-09 | seed drives crossover | 2 | Supported | none | Medium |
| E-10 | three diagnostics | 2 | Supported | none | High |
| F-01 | diffraction from an undetermined grating | 2 | Supported | none | Medium |
| F-02 | apparatus | 1 | Supported | none | High |
| F-03 | double slit preserved | 2 | Partially Supported | Minor | Medium |
| F-04 | squeezed source outlook | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Finger et al., Spin- and momentum-correlated atom pairs mediated by photon exchange and seeded by vacuum fluctuations, Phys. Rev. Lett. 132, 093402 (2024) | full_text | confirmed |
| C-002 | D. Kim and E. J. Heller, Bragg scattering from a random potential, Phys. Rev. Lett. 128, 200402 (2022) | full_text | confirmed |
| C-003 | K. Baumann et al., Dicke quantum phase transition with a superfluid gas in an optical cavity, Nature 464, 1301 (2010) | full_text | confirmed |
| C-004 | G. P. Greve et al., Entanglement-enhanced matter-wave interferometry in a high-finesse cavity, Nature 610, 472 (2022) | full_text | confirmed |
| C-005 | B. Gadway et al., Analysis of Kapitza-Dirac diffraction patterns beyond the Raman-Nath regime, Opt. Express 17, 19173 (2009) | full_text | confirmed |
| C-006 | J.-C. Jaskula et al., Sub-Poissonian number differences in four-wave mixing of matter waves, Phys. Rev. Lett. 105, 190402 (2010) | full_text | confirmed |
| C-007 | R. Bücker et al., Twin-atom beams, Nat. Phys. 7, 608 (2011) | full_text | confirmed |
| C-008 | B. Evrard et al., Coherent seeding of the dynamics of a spinor Bose-Einstein condensate: from quantum to classical behavior, Phys. Rev. A 103, L031302 (2021) | full_text | corrected |
| C-009 | C. Klempt et al., Parametric amplification of vacuum fluctuations in a spinor condensate, Phys. Rev. Lett. 104, 195303 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- Cited sources were read as arXiv versions, not published versions.
- The paper's other references were checked for their record only or not at all; no statement of this review relies on their content.
- No shot-level data or code were available; values read from figures carry the reading uncertainty of the plots.
- The model estimates here use the paper's three-mode, undepleted-pump solution and its quoted parameters.
- That a classical-mediator (truncated Wigner) treatment would also give the squeezing is the reviewer's judgement; it was not simulated.
- The search for related prior work was brief and does not establish novelty either way.
