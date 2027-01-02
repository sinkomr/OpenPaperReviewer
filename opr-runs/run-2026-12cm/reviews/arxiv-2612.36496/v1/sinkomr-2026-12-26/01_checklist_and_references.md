# Phase 1: Checklist and reference triage

## A. Checklist

Ad hoc items were written for: (i) cross-section STEM polytype identification, (ii) low-temperature PL assignment, (iii) MBE growth on vicinal substrates. Raman, XRD, SEM and AFM are covered by the core items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis details available? | C-AVAILABILITY | p. 10 |
| P-2 | Do the quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | pp. 3-8 |
| P-3 | Is there a control in which each effect should be absent? | C-CONTROLS | Figs. 1, 3, 4 |
| P-4 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | pp. 5-9 |
| P-5 | Are processing steps (PL integration, peak separation, fits) described? | C-PROCESSING | Fig. 4 |
| P-6 | Does more than one independent measurement support each headline claim, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Does any value lie beyond established values without comment? | C-EVIDENCE | p. 8 |
| P-8 | Are samples and values the same everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says, with separate panels holding separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-10 | Are the number of films, lamellae, fields and runs stated, and examples' selection disclosed? | C-STATISTICS | Figs. 1, 2, 4 |
| P-11 | Are polytype fractions drawn from several areas and many layers, with counts? (benchmark: Hilse et al. 2025, three areas and stated fractions, C-001) | ad hoc (STEM) | Fig. 2 |
| P-12 | Is the same STEM analysis applied to the comparison (on-axis) film grown under the same conditions? (C-001) | ad hoc (STEM) | p. 5 |
| P-13 | Is the emission energy compared with the measured low-temperature free-exciton energy of the material? (benchmark: Shubina et al. 2019, C-002) | ad hoc (PL) | Fig. 4a |
| P-14 | Is the power-law exponent read against the excitonic range and its limits? (benchmark: Schmidt et al. 1992, C-003) | ad hoc (PL) | Fig. 4b |
| P-15 | Is a thermal activation energy compared with the accepted exciton binding energy? (benchmark: Camassel et al. 1978, C-004) | ad hoc (PL) | Fig. 4c |
| P-16 | Is the role of miscut on rotational domains placed against prior vicinal-substrate work and checked by an in-plane method? (benchmark: Onomitsu et al. 2025, C-005) | ad hoc (MBE) | p. 4 |

Dropped: blinding and randomization within C-CONTROLS (not applicable to this growth study). Raw-data availability is folded into P-1.

## B. Reference triage

Record checks were run with `verify_citations.py` on the references that carry weight.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] Hilse et al. | sole support for the on-axis polytype comparison | pp. 2, 5 | matches (doi:10.1038/s41699-025-00535-7) | none reported by the lookup | high |
| [28] Wojnar et al. | growth conditions; earlier InSe on GaAs(111)B | pp. 2, 3 | matches (doi:10.1002/adom.202500738) | none reported | high |
| [21] Balakrishnan et al. 2018 | Raman assignment (with [35]) | p. 5 | matches (doi:10.1088/2053-1583/aac479) | none reported | medium |
| [35] Osiekowicz et al. | Raman assignment | p. 5 | matches (doi:10.1038/s41598-020-79411-x) | none reported | medium |
| [38] Han et al. | XRD indexing | p. 6 | matches (doi:10.1002/smll.201400104) | none reported | medium |

Background, low priority: [7] (matches), [9] (matches), [12] (matches), [17] (matches), [20] (matches); [1]-[6], [8], [10], [11], [13]-[16], [18], [19], [22]-[26], [29]-[34], [36], [37] carry no identifier in the paper and were not checked. Visible by inspection: [19] and [31] are the same work (Ohtsuka et al., Jpn. J. Appl. Phys. 40, 509 (2001)), and its title, printed under [19], concerns γ-In2Se3 although [19] sits in a list of InSe growth works (p. 2). [1], [14], [15], [23], [36] lack page or article numbers.

Incomplete citations: the comparison of E_A with "the exciton binding energy reported for bulk InSe" (p. 8) has no reference.

Relevant work not cited: Onomitsu, Hibino, Yamamoto and Kumakura, "Vicinal GaAs(111)B substrates suppress rotational domains in InSe van der Waals epitaxy", Jpn. J. Appl. Phys. 64, 065506 (2025) (C-005): the same material on the same kind of substrate, addressing domain suppression by vicinality.
