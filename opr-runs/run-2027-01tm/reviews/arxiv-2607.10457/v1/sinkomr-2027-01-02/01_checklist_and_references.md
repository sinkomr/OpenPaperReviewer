# 01 Checklist and reference triage

## A. Checklist

Techniques behind the headline: X-ray diffraction and electron microscopy (structure), electrical transport, magnetometry, CD spectroscopy, DFT topology. Ad hoc items written for transport, CD, diffraction symmetry, magnetometry. DFT is covered by core cards.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis (fits, normalisation) described to repeat? | C-AVAILABILITY, C-PROCESSING | 2, 4 |
| P-3 | Do quoted values carry uncertainties? | C-UNCERTAINTY | Ea, spacings, gap |
| P-4 | Are instruments calibrated and units sound? | C-UNCERTAINTY | χ, CD |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | CD, SC loss, insulation |
| P-6 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS | insulator, CD, DSC |
| P-7 | Independent lines of evidence for each headline? | C-EVIDENCE | decoupling, gap, TI |
| P-8 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Values beyond established limits? | C-EVIDENCE | χ |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | spacing, composition |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | TGA, d spacings, Ea |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Raman, R(T) |
| P-13 | Do separate measurements show separate data? | C-CONSISTENCY | R(T), χ panels |
| P-14 | Number of independent samples stated? | C-STATISTICS | all |
| P-15 | Is scatter consistent with the measurement? | C-STATISTICS | spectra |
| P-16 | Does an activation gap rest on a stated linear Arrhenius range, with resistivity and a low-temperature check? | ad hoc (benchmark: Mott and hopping alternatives; unverified judgement) | Fig. 4a, ED 3a |
| P-17 | Is chiroptical signal separated from scattering and linear-anisotropy artefacts (sample rotation, LD, scattering measurement, g-factor)? | ad hoc; benchmarks arXiv:2605.28458, arXiv:2604.24653 | Fig. 6 |
| P-18 | Can the reported space group be fixed by the reflection conditions used? | ad hoc; unverified judgement (International Tables not reachable) | Fig. 3 |
| P-19 | Is the shielding susceptibility within the perfect-diamagnet bound, with demagnetisation stated? | ad hoc; textbook magnetostatics, unverified judgement | Fig. 4b |

No core card was dropped.

## B. Reference triage

DOIs used for record checks were supplied by the reviewer from memory where the paper prints none; a lookup that returned a different work means the reviewer's identifier was wrong, not the paper's entry ([19], [24], [36]: not checked). [18], [40], [41]: the identifier had no registry record: not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] Qian 2014 | source of predicted gap and topology; comparison | intro, 2.3, 2.4 | matches | none reported | high |
| [9] Lai 2021 | cited for stability; reports monolayer properties | intro, methods | matches | none reported | high |
| [10] Liu 2024 | sole support for Raman red-shift expectation (with [28]) | 2.1 | matches | none reported | high |
| [16] Zhang 2023 | support for insulating monolayer ground state (with [5]) | 2.3, 2.4 | matches | none reported | high |
| [34] Song 2023 | support for SC in restacked monolayer films | 2.3 | matches | none reported | high |
| [12] Xu 2023 | interlayer coupling in 2M-WS2 | intro | matches | none reported | medium |
| [23] Bian 2022 | prior amine intercalation of MoS2; σ-donation context | intro, 2.5 | matches | none reported | medium |
| [17] Hossain 2025 | SC in thin 2M-WS2 | intro | matches | none reported | medium |
| [14] Fang 2019 | 2M-WS2 structure and SC | intro | matches | none reported | low |
| [32], [33], [42]-[45] | chiroptical analogies | 2.5 | matches where checked | none reported | low |

Background, low priority: [1]-[4], [6]-[8], [11], [13], [15], [19]-[22], [24]-[31], [35]-[41], [46]-[68]. Records checked for [6]-[8], [15], [20], [21], [26] (match); the rest not checked.

Incomplete citations: none found in the text. Entries [22], [29] print "???" for a place name (cosmetic).

Work a reader would expect: none added beyond what the paper already cites; the relevant monolayer result is its own [9].
