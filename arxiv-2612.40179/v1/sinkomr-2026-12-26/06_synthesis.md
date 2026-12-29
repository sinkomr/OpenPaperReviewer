# Review of "Electrostatic magic for flat-band regeneration in rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2612.40179, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on potassium-dosed rhombohedral graphene and calculations showing that a surface electrostatic potential creates a new nearly flat band from interlayer-dimer states. The calculation of that state holds up: this review rebuilt it and reproduced the printed potential profile, the 8.2 meV bandwidth and the minimal-model cancellation. The calculated and measured band energies follow the same trend, with the differences the paper mentions. The link to experiment stops short of flatness: no dispersion of the new band is measured, and its assignment rests on the model. The high-density "Gen2" flat band at the stated density disappears when the momentum integration is extended to cover the occupied states. The density axis of Fig. 2d is not the one the Methods describe.

**In plain language.** Adding potassium to the surface of a stack of graphene layers changes how its electrons move, and the measurements show a new feature appearing. The authors' computer model explains how a very flat band could form. But the experiment does not show that the new feature is flat, and one extra prediction at very high doping comes from a calculation that leaves out some of the electrons.

## 2. What the paper establishes

- A film grown by a reported route (A-01) was measured while dosed with potassium. The native surface state turns into a steeply dispersing band (B-01), a separate feature appears near the Fermi level (B-02), the two move by different amounts, which rules out a rigid shift (B-05), and all three tracked energies move to higher binding energy (B-07). Intensities follow layer character qualitatively (B-06). Raw intensity is shown beside curvature.
- The calculations reproduce the ordering and trend of the three energies, with quantitative differences that the paper states (C-03).
- Within the stated model, detuning redistributes the dimer orbital weight (D-04) and the upper dimer's quadratic dispersion nearly cancels between surface and bulk terms, while the lower dimer's terms add (D-01, D-02, D-03).
- The full self-consistent model at 4.73×10^13 cm^-2 has a weakly dispersive, near-surface band (E-01) with q_c ≈ 0.051 Å^-1 and W_c ≈ 8.2 meV (E-02), layer redistribution with momentum (E-04) and a band-centred DOS peak (E-05).
- Among the selected states, flatness improves with layer number (F-01) and sensitivity to the far surface falls (F-02).
- The ideal model's cancellation extends to deeper dimers (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The new band's flatness and identity are not established by the data (B-03, C-01, C-04, C-05)

No EDC or MDC fit, bandwidth or momentum range is given for the emergent feature. It is a short segment at E_F at one dose and a faint spot at -0.2 to -0.27 eV at higher doses (Fig. 2a, b). The 8.2 meV figure is computed, as the paper says, and is below the 20 meV resolution. The assignment to the upper dimer state is plausible: the model has a second-layer branch crossing E_F in the right range. But at matched k_F that branch lies 0.07 to 0.14 eV above the measured feature (lower dimer branch: 0.14 to 0.23 eV), and no independent handle on orbital character is used. Alternatives are not discussed: a correlation- or flavour-split surface band pinned near E_F, seen in bulk rhombohedral graphite [C-001]; other thickness regions; other interior states. Surface–dimer hybridized flat bands under surface dosing have been reported in heptalayer graphene [C-003], which favours the general mechanism. Qualitative agreement between model and data stands.

**Resolve by:** fitted E(k) with uncertainties at several doses, and an independent handle on orbital character.

#### I-2: The route claim goes beyond what was measured (G-01, G-02)

The abstract says electrostatic reconstruction is demonstrated and established as a route to flat-band engineering. The flat state is calculated; no ARPES dose is identified with the magic density, and no measured flatness is shown. What is supported is a model-based proposal with compatible spectroscopic signs. A preprint dated two weeks earlier [C-003] reports related dosing-induced flat bands and is not cited; it may be independent concurrent work.

**Resolve by:** a measured dispersion at the magic density.

#### I-3: The self-consistent Gen2 state is a momentum-cutoff artefact (F-03)

Note 1 integrates charge out to |q| = 0.18 Å^-1. Fig. S2 shows the surface-layer band still occupied beyond 0.2 Å^-1 at 12.83×10^13 cm^-2 and above. With the paper's cutoff the review reproduces U1 = -1.885 eV and a 1.8 meV-wide Gen2 branch at 14×10^13 cm^-2. With cutoffs of 0.24 to 0.45 Å^-1, U1 is -1.23 to -1.24 eV; at 0.35 the branch is 24 meV wide (over q_y < 0.05 Å^-1) and 46 meV above E_F. Up to 24×10^13 the converged model does not reach U1 = -1.88 eV. The Gen2 branch still narrows, more weakly, to about 12 meV near 18×10^13. A second implementation by the review gives the same result. The ideal-model cancellation (F-04) and the 4.73 magic state are unaffected.

**Resolve by:** repeating Fig. S2 with a cutoff that encloses all occupied states.

## 4. Minor and cosmetic points

- A-02 (minor): the 17-layer thickness of the measured film is not characterized here; the cited growth paper [C-002] warns of local variation.
- A-03 and C-02 (minor): the "equivalent density" is not the transferred density that the Methods describe. The model points of Fig. 2d sit at k_F²/π of the surface-derived band: the point at 1.15×10^13 cm^-2 has the energies of the Fig. S2 spectrum labelled 0.74, and so on (the neutral point, at 0.5, does not fit). The data labels agree with the same measure within reading error. Model and data therefore share a k_F-based axis, and the comparison stands, but these densities should not be read as the n_next used elsewhere: on this inference the panel labelled 4.45 corresponds to n_next near 5.1, not 4.45, against the magic value 4.73. The lines in Fig. 2d are undescribed and are not the model, and the Fig. 2c panels are not at the densities of the ARPES panels above them. No k_F values or uncertainties are given.

![Fig. 2d with the recomputed model on a Fermi-surface density axis](figures/fig2d_redrawn.png)

*Compare the open circles (calculated points as published) with the lines (the paper's model, recomputed by this review and plotted against k_F²/π): the doped points lie on the lines. The filled circles (measured) lie below them. Point values read from Fig. 2d of Zhong et al., arXiv:2612.40179v1; redrawn, with the recomputed curves added and the published lines omitted.*

- B-04 (minor): a shift is visible at high dose, a change of dispersion is not.
- D-05 (minor): [C-001] attributes its band splitting to flavour symmetry breaking or correlations, not to electrostatic control of orbital sectors.
- E-03 (minor): the selection objective and "primary magic region" are undefined. In a recomputed scan the flat window is narrow (about 4.4 to 5.0×10^13) and degrades for larger ε⊥.
- G-03 (minor): 4.73×10^13 cm^-2 corresponds to D/ε0 ≈ 8.6 V/nm, far beyond ordinary solid-dielectric gating.
- The densities and potentials of the N = 4–16 states are not listed.

## 6. References

[14] supports the reported observation but not the orbital-sector reading (supports in part). [23] supports the growth route, not the thickness of this film (supports in part). The other reference records checked match; [8] and [11] have published corrections that do not bear on this paper.

## 7. Methods

Sound: the Hamiltonian, parameters and magic-state numbers are complete enough to reproduce exactly; raw ARPES intensity is shown. Gaps: no quantitative ARPES analysis; the equivalent density is misdescribed, with no density or k_F table; no cutoff convergence at high density; undefined state selection; no thickness characterization; data and code only on request.

## 8. What would settle the open questions

1. Fit E(k) of the emergent feature at each dose, with uncertainties. Part of the smallest set.
2. Measure at the magic density with higher resolution and test orbital character. Part of the smallest set.
3. Recompute Fig. S2 with a converged cutoff. Part of the smallest set.
4. State how the equivalent density is computed; tabulate k_F, n_eq and n_next.
5. Characterize the thickness of the measured film.

There are no Critical findings; items 1 to 3 would address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: the native band becomes more dispersive | established |
| B-03: a new low-dispersion band appears | established in part |
| C-01: calculations reproduce the evolution | established in part |
| C-04: the feature is the upper dimer state | established in part |
| C-05: combined agreement supports the identification | established in part |
| D-01: surface and bulk coefficients nearly cancel | established (model) |
| D-03: competing kinetic processes flatten the band | established (model) |
| E-01: magic state weakly dispersive | established (model) |
| E-02: q_c and W_c | established (model) |
| E-04: layer redistribution | established (model) |
| E-05: band-centred DOS peak | established (model) |
| F-01: thickness trend | established (model) |
| G-01: a distinct route is demonstrated | established in part |
| G-02: a route to flat-band engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth method | 1 | Supported | — | High |
| A-02 | Thickness of the measured film | 2 | Partially Supported | Minor | Medium |
| A-03 | Density from Fermi wavevector | 2 | Partially Supported | Minor | Medium |
| B-01 | Native band becomes dispersive | 2 | Supported | — | Medium |
| B-02 | A new feature appears | 2 | Supported | — | Medium |
| B-03 | The new band is low-dispersion | 2 | Partially Supported | Major | Medium |
| B-04 | Further evolution at higher doping | 1 | Partially Supported | Minor | Medium |
| B-05 | Not a rigid shift | 2 | Supported | — | High |
| B-06 | Intensity follows layer character | 1 | Supported | — | Medium |
| B-07 | All three branches move down | 1 | Supported | — | High |
| C-01 | Calculations reproduce the evolution | 2 | Partially Supported | Major | Medium |
| C-02 | Theory points in Fig. 2d | 2 | Partially Supported | Minor | Medium |
| C-03 | Ordering reproduced, differences remain | 2 | Supported | — | Medium |
| C-04 | Emergent feature is d1+ | 2 | Partially Supported | Major | Medium |
| C-05 | Combined agreement supports identification | 2 | Partially Supported | Major | Medium |
| D-01 | Upper-branch coefficients | 2 | Supported | — | High |
| D-02 | Lower branch adds | 1 | Supported | — | High |
| D-03 | Mechanism of flattening | 2 | Supported | — | High |
| D-04 | Orbital reorganization | 1 | Supported | — | High |
| D-05 | Reading of the bulk-graphite result | 2 | Partially Supported | Minor | High |
| E-01 | Magic state weakly dispersive | 2 | Supported | — | High |
| E-02 | Crossover momentum and bandwidth | 2 | Supported | — | High |
| E-03 | Selection of the magic state | 2 | Partially Supported | Minor | High |
| E-04 | Layer redistribution | 1 | Supported | — | High |
| E-05 | Band-centred DOS peak | 1 | Supported | — | Medium |
| F-01 | Thickness trend | 2 | Supported | — | Medium |
| F-02 | Remote boundary | 2 | Supported | — | Medium |
| F-03 | Second-generation flat band | 2 | Contradicted | Major | High |
| F-04 | Higher generations in the ideal model | 2 | Supported | — | High |
| G-01 | A distinct route is demonstrated | 3 | Partially Supported | Major | Medium |
| G-02 | Route to flat-band engineering | 3 | Partially Supported | Major | Medium |
| G-03 | Gates could do the same | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., PNAS 121, e2410714121 (read as arXiv:2411.07906v1) | full_text | confirmed |
| C-002 | Zhong et al., arXiv:2607.29022 | full_text | confirmed |
| C-003 | Peng et al., arXiv:2612.17551 | full_text | confirmed |

## Appendix C: Limits of this review

- [C-001] was read as its preprint.
- That Fig. 2d's density is k_F²/π is the review's inference from a numerical match; the paper gives no formula.
- The other references of the paper were checked as records only, or not at all ([4], [7], [19], [20]).
- The N = 4–16 states, the DOS of Fig. 3d and Fig. 4d were not recomputed.
- The recomputation is the reviewer's own implementation; the radial quadrature rule is not specified in the paper. Its code, including the second implementation used in verification, is not part of this folder; Methods topic 2 gives the specification.
- Values read from figures carry reading uncertainty; the k_F readings are rough (± about 0.008 Å^-1).
- The hBN breakdown figure behind G-03 is recalled, not verified; [C-003] states only that surface dosing exceeds gating limits.
- No raw data were available.
- No human has checked this review.
