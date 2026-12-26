# Review of "Gapless helical edge states without symmetry protection in acoustic metamaterials"

| | |
|---|---|
| Paper | arXiv:2612.05660v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a bilayer acoustic honeycomb lattice in which an SU(2) flux moves the two edge-state branches of each zigzag edge into separate momentum ranges, and it measures bulk bands, edge dispersions, edge pseudospin and two perturbation tests. The measured bulk valleys and edge branches follow the full-wave simulations, and a tight-binding check reproduces the gapped-to-gapless change with the flux phase on the clean zigzag edge. The claims that go further do not hold as written. The edge states are not gapless independently of symmetry and boundary: translation along the edge is needed, and in the paper's own model a bearded edge is not gapless and a strong enough uniform potential on the zigzag edge opens a gap. The robustness tests are weak, single and short. An earlier acoustic experiment that the paper cites had already reported gapless helical boundary states without symmetry constraints.

**In plain language.** The authors made a plastic structure that guides sound along its edges in two opposite directions, and their measurements of those edge waves match their computer simulations. They say the two directions cannot interfere, so the waves are robust. That is true only for some shapes of edge, and for gentle or very regular imperfections. The broader claim of solving an open problem goes beyond what is shown.

## 2. What the paper establishes

- The structure has four bulk valleys and a bulk gap between about 4.32 and 4.49 kHz, in agreement with simulation (C-02, C-04).
- Each zigzag edge carries two counter-propagating branches in separate momentum ranges with opposite measured pseudospin, together crossing the bulk gap within the resolution of the data (D-01, D-02, D-03, D-04).
- In the tight-binding model at θ = π/2: four spin-polarized valleys, spin-Chern number 2 in the C+ − C− convention, momentum-separated edge branches, and a gapless clean zigzag edge that is gapped at θ = 0 and π/4 (B-01, B-03 to B-08).
- Under one disorder pattern, transmission along about 7 cells changes by a few percent (E-03, E-04).
- Background statements on classical helical edges and on momentum-separated channels are in line with what was checked (A-01, A-02).

Comparing each measured map with full-wave simulation of the same structure, and measuring both zigzag edges, are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Without symmetry protection" holds only for some boundaries and perturbations (B-09, B-10, C-05, D-05)

Momentum separation blocks mixing only while momentum along the edge is conserved, so translation symmetry is required, as the type-II quantum spin Hall proposal the paper cites states itself [C-002]. Disorder breaks it: the paper's own reference on valley-Hall waveguides reports strong backscattering between momentum-separated modes [C-005]. Even with translation kept, the edge can be gapped. In the model of Eq. (1), removing the outermost site of the zigzag edge (a bearded edge) leaves an edge band within |E| < 0.06 |t0| that never reaches the bulk bands, with no edge state from there to the bulk gap edges at ±0.20 |t0|. On the zigzag edge, with a potential V on the outermost row, the widest interval without an edge state (bulk gap 0.40 |t0|) is at most 0.012 for |V| ≤ |t0|, 0.09 at 1.5 |t0| and 0.15 at 2 |t0| (reviewer calculations, code in 05_methods.md). The spin-Chern number is the same at θ = 0, where the zigzag edge is gapped, so bulk topology does not supply gaplessness [C-001, C-004]. What holds: gapless without Kramers degeneracy for the clean zigzag edge (and the armchair edge the paper shows, not recomputed here) and for moderate zigzag edge potentials. Stating this scope, with spectra for several terminations and strong potentials, would resolve it.

#### I-2: Robustness is tested weakly, and its cause is not isolated (E-01, E-05, E-06)

Fig. 5(b),(c) each show measured intensity for only one of the two branches. The perturbation is a uniform plug row that, from the paper's simulated lines, moves the edge states by 0.03 to 0.06 kHz of a 0.17 kHz gap; in the model this is about five to ten times weaker than what opens a gap on the zigzag edge. The text places the plugs on the upper edge only, but the simulated lower-edge lines move nearly as much as the upper ones, which needs explaining. The disorder test is one pattern over about 7 cells with no control. In the model, disorder confined to one layer flips the pseudospin and backscatters: with a half-width of 0.14 |t0| (a rough equivalent of ±4 mm) the mean one-edge transmission is 0.81 to 0.86 over 7 cells and 0.35 to 0.51 over 40. The short-length measurement is therefore expected whether or not the edge is protected over long distances. What would resolve it: both branches measured, ensembles of disorder over several lengths, and the same test on the control sample.

#### I-3: The experiment does not carry the whole mechanism (F-01, C-03)

Main-text data are at θ = π/2 only, and the bulk "spin-polarized" valleys are intensity maps whose red and blue labels are simulated positions. What would resolve it: the control beside the main result, and measured pseudospin at the four valleys.

#### I-4: Novelty and "open problem" statements (A-03, A-04, F-02)

The paper cites Deng et al. (2020) only inside groups of references, one of them as attempts after which weak disorder and defects still open the edge gap. That work reported a bilayer acoustic spin-Chern insulator with measured boundary states that are gapless and helical, saying its setup frees it from "symmetry constraints", with counter-propagating branches at opposite momenta; it also noted that gaplessness depends on boundary microstructure [C-001]. The present work is a different lattice design within a known approach. A direct comparison stating what is new would resolve this.

## 4. Minor and cosmetic points

- The mapping of tube geometry to the couplings of Eq. (1) is in the missing supplement; no fitted tight-binding parameters are given (C-01).
- Armchair-edge measurements are only in Supplemental S5 (D-06).
- Extensions to 3D topological insulators and other wave systems are stated without analysis (F-03, F-04).
- Valleys at θ = 0 are not spin-degenerate in Eq. (1), contrary to p.3, Fig. 1(a) and Fig. 2(b): at the band edges (±0.119 |t0|) the next levels are at ±0.603 |t0|, because the s_x term, t1 cos(k·a2) s_x, splits spin. The gap-to-gapless change with θ is unaffected; the description, or Eq. (1), needs correction (B-02, Contradicted).
- The control without the gauge field is only in Supplemental S6, which is not supplied; it belongs in the main text (E-02).
- State the spin-Chern convention (B-05).
- Fig. 2 caption gives parameters for (c)-(e) only; "AM" and "PC" both name the sample; "gauge filed", "remains challenge" (05_methods.md, Topic 5).
- No uncertainties, instrument settings, map processing or pseudospin extraction are given (05_methods.md, Topic 2).

## 6. References

[34] fits the group it is cited in but bears against the open-problem and resolution statements. [57] supports its use and states the translation-symmetry condition. [74] supports the invariant. [45] and [66] support their sentences. Only the abstract of [75] was read; it covers the frequency shift caused by coupling waveguides, not the sign control [C-007]. Yang et al. (2011), not cited, reports a small edge gap in a time-reversal-broken quantum spin Hall ribbon with nonzero spin-Chern numbers [C-004].

## 7. Methods

Simulation and measurement are compared throughout and agree. The model analysis reproduces for the zigzag edge but has no potential study and no termination beyond zigzag and armchair. The acoustic measurements lack a description of settings, processing and pseudospin extraction. The perturbation tests lack ensembles, length dependence and a control in the main text. Supplement, data and code are not available.

## 8. What would settle the open questions

Smallest set for the Major issues: items 1 to 3, 5 and 6.

1. Edge spectra for several zigzag, armchair and bearded terminations and strong edge potentials of both signs (simulation).
2. Transmission against length over many short-range, one-layer disorder patterns, on both the θ = π/2 and θ = 0 samples.
3. Both branches measured under the edge potential, with the plugged cavities specified.
4. A θ = 0 bulk plot with spin character, or a corrected Fig. 1(a) and Fig. 2(b).
5. Measured bulk pseudospin at the four valleys.
6. A stated comparison with [34] and [57].
7. The supplement, raw pressure data and fitted coupling parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: realization remains an open problem | established in part |
| A-04: novel mechanism beyond symmetry constraint | established in part |
| B-08: increasing θ takes edges from gapped to gapless | established for the zigzag edge |
| B-09: robustly gapless without symmetry protection | established in part |
| B-10: symmetry-free, distinct class | established in part |
| C-03: bulk spin-polarized valleys observed | established in part |
| D-04: gapless helical edge states observed | established |
| E-01: gapless under edge potential | established in part |
| E-05: intrinsic robustness | established in part |
| F-01: experiment validates the mechanism | established in part |
| F-02: resolves a fundamental question | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Classical helical edges are fragile | 1 | Supported | none | Medium |
| A-02 | Momentum-separated channels in altermagnets | 1 | Supported | none | Medium |
| A-03 | Realization is open | 2 | Partially Supported | Major | Medium |
| A-04 | Novel mechanism beyond symmetry constraint | 3 | Partially Supported | Major | Medium |
| B-01 | Spin-orbit and Zeeman after rotation | 1 | Supported | none | High |
| B-02 | Spin-degenerate valleys at theta = 0 | 2 | Contradicted | Minor | High |
| B-03 | Four valleys | 1 | Supported | none | High |
| B-04 | Valleys spin-polarized | 1 | Supported | none | Medium |
| B-05 | Spin-Chern number 2 | 1 | Supported | none | High |
| B-06 | Existence of helical edge states | 2 | Supported | none | Medium |
| B-07 | Branches separated in momentum | 1 | Supported | none | High |
| B-08 | Theta drives gapped to gapless | 2 | Supported | none | Medium |
| B-09 | Robustly gapless without symmetry protection | 3 | Partially Supported | Major | High |
| B-10 | Symmetry-free new class | 3 | Partially Supported | Major | Medium |
| C-01 | Tubes implement the couplings | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Four maxima at valley positions | 1 | Supported | none | High |
| C-03 | Bulk spin-polarized valleys observed | 2 | Partially Supported | Major | High |
| C-04 | Bulk gap | 1 | Supported | none | High |
| C-05 | Bulk-edge correspondence gives gapless states | 2 | Partially Supported | Major | High |
| D-01 | Counter-propagating pair on each edge | 2 | Supported | none | High |
| D-02 | Branches separated in momentum | 2 | Supported | none | High |
| D-03 | Opposite spin polarization | 2 | Supported | none | Medium |
| D-04 | Gapless helical edge states observed | 2 | Supported | none | Medium |
| D-05 | Isolation forbids inter-branch scattering | 3 | Partially Supported | Major | High |
| D-06 | Armchair edge results | 2 | Cannot Evaluate | Minor | High |
| E-01 | Gapless under edge potential | 3 | Partially Supported | Major | High |
| E-02 | Control without gauge field | 2 | Cannot Evaluate | Minor | High |
| E-03 | Propagation barely affected | 1 | Supported | none | Medium |
| E-04 | Peaks remain in the gap | 1 | Supported | none | High |
| E-05 | Intrinsic robustness | 3 | Partially Supported | Major | High |
| E-06 | Robustness caused by momentum separation | 3 | Unsupported | Major | Medium |
| F-01 | Experiment validates the mechanism | 3 | Partially Supported | Major | High |
| F-02 | Resolves a fundamental question | 3 | Partially Supported | Major | Medium |
| F-03 | Extension to 3D | 2 | Unsupported | Minor | High |
| F-04 | Applicable to other wave systems | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deng et al. 2020 [34] | full_text (arXiv) | confirmed |
| C-002 | Feng et al. [57] | full_text (arXiv) | confirmed |
| C-003 | Prodan 2009 [74] | full_text (arXiv) | confirmed |
| C-004 | Yang et al. 2011 | full_text (arXiv) | confirmed |
| C-005 | Rosiek et al. 2023 [45] | full_text (arXiv) | confirmed |
| C-006 | Bermudez et al. 2010 [66] | full_text (arXiv) | confirmed |
| C-007 | Chen et al. 2020 [75] | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Material S1-S6 was not available; nothing is concluded about what it shows.
- Only the abstract of [75] was read. [68] was not opened and no verdict rests on it. Other background references were not read.
- Sources other than [75] were read as arXiv preprints, not published versions.
- The reviewer calculations use a tight-binding model, not a full-wave acoustic model, and contain no loss. Mapping plug heights to on-site potentials is a rough linear estimate. The armchair ribbon was not recomputed. The bearded-edge result is for the tight-binding model, not the printed structure.
- No raw data were available; frequencies were read from figures.
