# Review of "Contrasting Crystal-Field and Dipolar Anisotropies in the Triangular Antiferromagnet NaBaEr(BO3)2"

| | |
|---|---|
| Paper | arXiv:2610.28041v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the structure, bulk properties, crystal-field spectrum and magnetic order of NaBaEr(BO3)2, and argues that dipolar interactions put the ordered moments in the ab plane although the single ion prefers the c axis. The R-3 structure, the Kramers doublet about 4 meV below the next level, a transition near 0.1 K, a large in-plane ordered component and the dipolar preference for in-plane over c-axis ferromagnetic layers all stand. Three things need narrowing. The order is not simple A-type: the stated wavevector implies an up-up-down-down sequence of layers, and Bragg intensities cannot fix the angle between the two Er sublattices. The "pronounced" easy-axis anisotropy is moderate and is absent from the 1.8 K low-field susceptibility. The dipolar explanation is plausible but not shown to determine the ground state, because exchange is not estimated. The most important single point is the first: the text's description of the stacking does not match its own wavevector and Fig. 4e.

**In plain language.** The material's tiny magnets order only very close to absolute zero, lying mostly flat in the layers. The measurements support that. They do not settle how two interleaved sets of layers are oriented relative to each other, and neighbouring layers cannot all point opposite ways as described. The explanation offered, magnetic forces between the tiny magnets, is reasonable but other forces have not been ruled out.

## 2. What the paper establishes

- R-3 fits the neutron powder data much better than R-3m, with rotations of about 0.4 and 8 degrees that follow from the refined oxygen positions (A-01, A-02).
- A Kramers ground doublet separated by about 4 meV, from flat modes with magnetic Q and temperature dependence (C-01, C-03, C-06).
- A transition near 0.10 K seen in both heat capacity and Bragg intensity (B-04, D-01).
- An ordered moment with a large in-plane component, suppressed by about 20 mT (D-02, D-04, D-07, D-08).
- A dipolar energy scale comparable to TN, and, for ferromagnetic layers, a preference for in-plane moments whatever the stacking; this review recomputed the lattice sums (E-01, E-02, E-06). Additional annealing by this review also supports in-plane ferromagnetic layers as the classical dipole-only state at the measured g values.
- The prior result of no order down to 0.35 K is quoted as its source's abstract gives it (E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stacking is not simple A-type, and the sublattice angle is undetermined (D-03)

With k = (0,0,3/2), layers of the same Er sublattice (c/3 apart) are antiparallel. Er1 and Er2 layers alternate every c/6, so a collinear structure runs ++−−, as Fig. 4e draws; antiparallel neighbours throughout would give peaks at integer L. The paper's formula F = 3f[M2 - i e^(-in pi) M1] (p. 7) also gives I proportional to |M1|^2 + |M2|^2 for real moments, and this holds at every magnetic position of this k. Any angle between the Er1 and Er2 moments, and any split between them, fits equally. The authors can reply that each sublattice is A-type by itself and that Fig. 4e is a "minimal model"; the abstract and text do not say so. The dipolar result is unaffected. To resolve: describe the order as ferromagnetic layers with each sublattice alternating, and state the undetermined angle.

#### I-2: The easy-axis anisotropy is moderate and not uniform in the data (C-04, B-01)

At 1.8 K, chi_ab (about 2.9) exceeds chi_c (about 2.73 emu/mol/Oe); the paper's own Curie-Weiss parameters give a crossover at 1.9 K. High-field intercepts give a c/ab ratio of 1.54. The Table II parameters give g_c/g_ab of 1.46 and 1.20 on the two sites (this review's calculation). The paper's 1.8-5 K Curie-Weiss moments (ratio 1.41) keep c as the single-ion axis, with the crossing due to interactions in theta, but that ratio too is moderate. The earlier study's abstract calls the compound nearly isotropic [C-001]. A moderate c-axis single-ion anisotropy remains supported. The Table II values come from a non-unique fit that misses some data. To resolve: independent g tensors and susceptibility below 1.8 K.

#### I-3: Dipoles are consistent with the order but not shown to determine it (E-04, E-05)

Only two orientations of one pattern were compared, and exchange is not estimated. This review's sums show competing c-axis states close in energy (Luttinger-Tisza bound -0.0858 K against -0.0848 K for in-plane ferromagnetic layers; best Ising state found -0.067 K), though the in-plane state still comes out lowest among classical configurations tried. "Relatively weak exchange" has no quantitative support. To resolve: an exchange estimate and a ground-state search with both interactions.

## 4. Minor and cosmetic points

- At 1.8 K the in-plane susceptibility exceeds the c-axis one, contrary to the wording "down to 1.8 K" (B-01; see I-2).
- The Table II crystal-field solution has no level at the observed 63 meV mode (nearest 52 and 69 meV) and gives about 0.14 muB against 0.22 measured in-plane at 2 K and 500 Oe. The paper calls the set representative and underconstrained; the 4 meV gap and the anisotropy conclusion rest on data, not on this set (C-05).
- R-3m displacement parameters are asserted, not shown (A-03).
- Saturated moments lack uncertainty and depend on the linear subtraction (B-02).
- theta_CW mixes dipolar, Van Vleck and demagnetization terms (B-03).
- Entropy is integrated from about 0.055 K; adding the missing part would give roughly 1.1 to 1.35 R ln 2 (B-05).
- Lower-Ei spectra are not shown (C-02).
- The level scheme does not contain the level used to explain the 45 meV mode (C-07).
- Larger g_c/g_ab (above about 1.7) would favour c-axis stripes, so "stronger anisotropy favours in-plane" holds only for ferromagnetic layers (E-03).
- The Mc threshold comes from a peak intensity, not background noise (D-05).
- The moment fit lacks scale-factor and R-factor details; L = 10.5 is about 3 sigma off (D-06).
- No data or code availability statement (Topic 7).

## 6. References

[27] supports the 0.35 K statement (abstract) and also reports near isotropy, which the paper does not mention. [56] (arXiv version) supports the in-plane ferromagnetic dipole-only state [C-003]. [55] could not be read; its statements on stripe competition were checked only against this review's own lattice sums.

## 7. Methods

Sound: joint two-bank refinement; heat capacity and diffraction agreeing on TN; temperature and field tracking of the magnetic peak; correct selection-rule argument; lattice sums that recompute. Gaps: demagnetization and Van Vleck handling; nuclear and low-temperature terms in the entropy; crystal-field fit quality; limits of what the diffraction determines; configurations not compared in the dipolar analysis.

## 8. What would settle the open questions

Smallest set for the Major points:
1. Restate the magnetic structure as what k fixes, and test the sublattice angle with a probe other than unpolarized Bragg intensities.
2. Independent g values and chi(T) below 1.8 K.
3. An exchange estimate with a combined ground-state search.

Also: a crystal-field refit including the 63 meV level, R-3m parameters, low-Ei spectra, entropy extrapolation, magnetic scale factor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: R-3 over R-3m | established |
| B-04: transition at 0.10 K | established |
| C-03: doublet isolated by 4 meV | established |
| C-04: pronounced easy-axis anisotropy | established in part |
| D-03: A-type order | established in part |
| D-04: moments predominantly in ab | established |
| E-01: dipolar scale comparable to TN | established |
| E-02: dipoles favour in-plane for this stacking | established |
| E-04: contrasting anisotropies determine the ground state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | R-3 preferred over R-3m | 2 | Supported | none | High |
| A-02 | Rotation angles | 2 | Supported | none | High |
| A-03 | R-3m failure mode | 1 | Partially Supported | Minor | Medium |
| B-01 | c as easy axis in susceptibility | 1 | Partially Supported | Minor | High |
| B-02 | Saturated moments | 2 | Partially Supported | Minor | Medium |
| B-03 | Sign of theta_CW | 1 | Partially Supported | Minor | Low |
| B-04 | Transition at 0.10 K | 2 | Supported | none | High |
| B-05 | Entropy approaches R ln 2 | 1 | Partially Supported | Minor | Medium |
| C-01 | Observed excitations | 1 | Supported | none | High |
| C-02 | Nothing below 4 meV | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Doublet isolated by about 4 meV | 1 | Supported | none | High |
| C-04 | Pronounced easy-axis anisotropy | 2 | Partially Supported | Major | Medium |
| C-05 | CEF fit | 2 | Partially Supported | Minor | High |
| C-06 | Magnetic CEF origin | 1 | Supported | none | Medium |
| C-07 | Higher levels | 1 | Partially Supported | Minor | Medium |
| D-01 | Magnetic reflections | 2 | Supported | none | High |
| D-02 | Moments not purely along c | 1 | Supported | none | High |
| D-03 | A-type order | 2 | Partially Supported | Major | High |
| D-04 | In-plane moment | 2 | Supported | none | Medium |
| D-05 | Bound on Mc | 2 | Partially Supported | Minor | Low |
| D-06 | Ordered moment 0.9 muB | 2 | Partially Supported | Minor | Medium |
| D-07 | Field suppression | 2 | Supported | none | Medium |
| D-08 | Field-polarized state | 1 | Supported | none | Medium |
| E-01 | Dipolar scale | 1 | Supported | none | High |
| E-02 | Dipoles favour in-plane for the observed pattern | 2 | Supported | none | High |
| E-03 | Anisotropy strengthens in-plane preference | 2 | Partially Supported | Minor | High |
| E-04 | Dipoles account for the ground state | 2 | Partially Supported | Major | Medium |
| E-05 | Weak exchange | 2 | Unsupported | Major | Medium |
| E-06 | Dipole-only ferromagnetism | 1 | Supported | none | High |
| E-07 | Prior work to 0.35 K | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guo, Kong, Cava 2019 [27] | abstract | confirmed |
| C-002 | Rastelli et al. 2003 [55] | metadata | unverified |
| C-003 | Johnston 2016 [56] (arXiv version) | full text | confirmed |

## Appendix C: Limits of this review

- Raw data were not available; values read from plots carry about 2-10 percent uncertainty.
- [55] was not read; [27] only as an abstract; [56] was read in its arXiv version; other references were not opened.
- The review's crystal-field and dipolar calculations were written for this review and are described in 05_methods.md; the scripts are not part of this folder. Phase 7 repeated them with separate code (see 07_verification.md).
- Inelastic neutron intensities were not recalculated.
- The size of the nuclear heat capacity was not verified.
- The bound on Mc could not be recomputed (no scale factor or calculated intensities).
- Ad hoc checklist items P-23 to P-26 rest on this review's judgement, with no benchmark source.
