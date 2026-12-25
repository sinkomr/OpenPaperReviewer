# Checklist and reference triage

## Checklist

Techniques behind the headline: SiV PL spectroscopy under static and dynamic strain; resonator frequency and quality-factor measurement with dissipation-dilution modelling; interferometric displacement calibration. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Fig. 2, SI D, E, G, H |
| P-3 | Do the headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | 0.356, g, C |
| P-4 | Is each calibration (stress, displacement, depth) described? | C-UNCERTAINTY | p. 3, SI D, H |
| P-5 | Is there a control (unimplanted beam, centre SiV)? | C-CONTROLS | Q_int, g |
| P-6 | Are ordinary alternatives tested (frame convention, emitter mix)? | C-CONTROLS | Fig. 2, 3a |
| P-7 | Are unprocessed data shown and do features survive processing choices? | C-PROCESSING | Fig. 2b, 3a |
| P-8 | Is evidence proportionate to the claim; independent lines? | C-EVIDENCE | B, D |
| P-9 | Do abstract and discussion match the results? | C-EVIDENCE | B-07, C-03, D-01 |
| P-10 | Do any values exceed established or cited values? | C-EVIDENCE | Q_int, D-06, D-07 |
| P-11 | Are values consistent and recomputable? | C-CONSISTENCY | stress, energy, D_ε, s |
| P-12 | Are numbers of devices and emitters stated; is scatter as expected? | C-STATISTICS | Figs. 2b, 3b, F.1 |
| P-13 | Is the strain Hamiltonian convention (frame, sign of f) fixed and its effect on the fitted factor bounded? (benchmark: Meesala et al.) | ad hoc: SiV spectroscopy | SI H |
| P-14 | Is Δ_GS(strain) and the resulting orbital relaxation included where γ_GS enters? (benchmark: Meesala et al.) | ad hoc: SiV spectroscopy | D-02 |
| P-15 | Is Q_int compared at matched thickness and temperature? (benchmark: Huang et al. 2025) | ad hoc: dissipation dilution | A-04, A-05, D-06 |
| P-16 | Is the string formula corrected for clamp bending and drive stiffening? (benchmark: Fedorov et al. 2019) | ad hoc: dissipation dilution | B-02 |

## Reference triage

Record checks were run with `verify_citations.py` on references with a DOI or arXiv id that were looked up: [1], [6], [7], [8], [9], [10], [11], [14], [16], [18], [19], [27], [31] all match; no notice was reported on them.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Meesala 2018 | theoretical basis; literature values being revised | pp. 3, 5, 11 | matches | none reported | high |
| [9] Huang 2025 | devices; Q_int benchmark; outlook numbers | pp. 1, 3, 5, 9, 13 | matches | none reported | high |
| [18] Kuruma 2025 | source of the relaxation slope for the independent check | pp. 3, 8 | matches | none reported | high |
| [8] Fedorov 2019 | basis of dilution and clamp localization | p. 4 | matches | none reported | medium |
| [11] Sohn 2018 | literature values | pp. 1, 3 | matches | none reported | medium |
| [19] Flühmann 2019 | cited for color centers with quantum acoustic devices | pp. 4, 5 | matches | none reported | medium |
| [27] Sukachev 2017 | T2 input of outlook estimate | pp. 5, 13 | matches | none reported | low |

Background, low priority: [1], [2], [3], [4], [5], [6], [7], [12]-[17], [20]-[26], [28]-[37]; those with identifiers looked up match, the rest not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: Chin et al., arXiv:2608.11168 (2026) reports that two strain components are transposed in one set of expressions in Ref. [10]; this bears on the convention question the paper raises in SI H.
