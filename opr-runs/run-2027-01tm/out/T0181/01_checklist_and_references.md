# Phase 1: Checklist and reference triage

Techniques behind the headline: polarization-resolved (QWP, HWP) and angle-resolved photocurrent measurements; thickness series; symmetry-based decomposition. Ad hoc items written for photocurrent measurements. No core card dropped.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p. 9 |
| P-2 | Are uncertainties given and propagated; is the intensity normalization calibrated? | C-UNCERTAINTY | Figs. 2-7 |
| P-3 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | all |
| P-4 | Are ordinary alternatives (thermoelectric, contacts, misalignment, surface photogalvanic) tested by measurement? | C-CONTROLS | pp. 2, 4-8 |
| P-5 | Is every processing step (normalization, fits) described? | C-PROCESSING | Figs. 2-7 |
| P-6 | Is the evidence strong enough for the tier-3 claims, and do conclusions match results? | C-EVIDENCE | Abstract, IV |
| P-7 | Do samples and values agree across figures, text and captions; do separate panels show separate data? | C-CONSISTENCY | all |
| P-8 | Number of devices and films; scatter and repeatability | C-STATISTICS | Fig. 5c |
| P-9 | Do the angular forms and polarization channels obey the symmetry of the film and geometry (transverse current: only sin2a and sin4a terms)? Benchmark: Xie and Nagaosa, arXiv:2502.21002; Mikheev et al., Sci. Rep. 8, 8644 (2018) | ad hoc | Eq. (1), Figs. 2-4 |
| P-10 | Is the photothermoelectric current, including its modulation by polarization-dependent absorption, separated (position dependence, absorptivity)? Benchmark: McIver et al., Nat. Nanotechnol. 7, 96 (2012) | ad hoc | pp. 2, 4 |
| P-11 | Does the response vary with waveplate angle only at harmonics that a second-order response allows? Benchmark: McIver et al. (QWP form); Mikheev et al. (azimuth dependence) | ad hoc | Figs. 2, 4-7 |
| P-12 | Is the current linear in optical power, and is the normalized signal independent of power? Benchmark: McIver et al. (current linear in intensity) | ad hoc | Fig. 5 |
| P-13 | Are the films characterized (phase, orientation, thickness, conductivity) so that symmetry arguments apply? Benchmark: unverified judgement | ad hoc | p. 2 |

## Part B: Reference triage

The paper gives no DOIs. Records were looked up with identifiers found by the reviewer and checked with `verify_citations.py` (2027-01-02); two identifiers first guessed wrongly ([12], [27]) were corrected by a title search, after which all looked-up records match the paper's entries. No retraction or correction notice was reported by the script.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Xie and Nagaosa 2025 | theoretical basis for C, L1, L2 forms | pp. 2, 5, 6 | matches | none found | high |
| [21] Shi et al. 2021 | basis of photon-drag shift current | p. 2 | matches | none found | high |
| [23] Yang et al. 2023 | PdTe Fermi arcs, surface inversion breaking | p. 4 | matches | none found | high |
| [24] Chapai et al. 2023 | same | p. 4 | matches | none found | high |
| [25] McIver et al. 2012 | CPGE form and plane-of-incidence test | p. 4 | matches | none found | high |
| [30] Gurevich and Laiho 1993 | SPGE, sin(theta) | pp. 5, 6 | matches | none found | medium |
| [31] Mikheev et al. 2018 | SPGE, sin(theta) | pp. 5, 6 | matches | none found | medium |
| [32] Cheng et al. 2023 | photon-drag comparison | p. 8 | matches | none found | medium |
| [33] Ma et al. 2019 | contrast case | p. 8 | matches | none found | low |
| [14] Wang et al. 2023 | Cd3As2 surface-state HDPC | pp. 1, 4, 5 | matches | none found | medium |
| [12] Liang et al. 2022 | Cd3As2 strain CPGE, thickness trend | pp. 1, 5 | matches (doi:10.1039/d1nr05812f) | none found | medium |

Background (low): [3], [7], [8], [10], [11], [13], [19], [20], [26], [27], [28], [29] (records match); [1], [2], [4]-[6], [9], [15]-[18] not checked.

Placeholder or incomplete citations: none in the text. Text cross-references that are wrong: "Fig.2(a)" for the setup (Fig. 1), "Fig.2(b,c)" and "Fig.2(d,e)" (panels are a-d), "Eq. (2)" which is never displayed with a number.

Relevant work not cited: none named.
