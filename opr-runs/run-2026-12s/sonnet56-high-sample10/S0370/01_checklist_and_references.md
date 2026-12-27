# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: powder XRD with Rietveld refinement; dc magnetometry (χ(T), M(H), Arrott); ac susceptibility and magnetic relaxation (glassy-dynamics analysis); heat capacity; DFT with disorder cells and exchange mapping. Ad hoc items were written for all five. EDX and SEM play no headline role.

### Core cards

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available, and is that stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (ac fits, Jij, Curie-Weiss) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | pp. 3, 6-9 |
| P-3 | Do reported quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY 1-2 | Table I, pp. 6-9 |
| P-4 | Is instrument calibration and sample mass or shape given? | C-UNCERTAINTY 3 | p. 3 |
| P-5 | Is there a control or reference in which the claimed effect should be absent? | C-CONTROLS 1 | ac, relaxation, disorder |
| P-6 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | pp. 6-10 |
| P-7 | Are steps of data processing visible, including offsets and fit ranges? | C-PROCESSING 1-3 | Figs. 4, 5, 7 |
| P-8 | Is each tier-2 claim supported by evidence in proportion, and by more than one method? | C-EVIDENCE 1-2 | headline claims |
| P-9 | Does every abstract and conclusion statement trace to a result, no more strongly? | C-EVIDENCE 3 | abstract, §IV |
| P-10 | Does any value lie beyond a physical limit without comment? | C-EVIDENCE 4 | Figs. 4-7 |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-12 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Table I, pp. 6-10 |
| P-13 | Do figures show what the text says, with correct axes and units? | C-CONSISTENCY 3 | all figures |
| P-14 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 7, 8 |
| P-15 | Are sample numbers and repeat measurements stated? | C-STATISTICS 1 | §II |
| P-16 | Are effect sizes given with uncertainties? Is scatter consistent with them? | C-STATISTICS 2, 4 | Figs. 5, 6 |
| P-17 | Are analysis choices (Tf criterion, Tg, fit windows) disclosed? | C-STATISTICS 3 | pp. 7-9 |

Dropped: blinding and randomisation (C-CONTROLS 2), which do not apply to a single-compound materials study.

### Ad hoc items

| Id | Question | Source and benchmark | Where |
|---|---|---|---|
| P-18 | Does χ′ show a cusp at Tf, and are the frequency curves merged well above it, as for a freezing transition? | ad hoc; Topping & Blundell, J. Phys.: Condens. Matter (review; arXiv:2203.00989) | Fig. 5(a) |
| P-19 | Are the Vogel-Fulcher and critical-slowing-down fits done with the stated functional forms, giving T0 < Tf and exponents in the accepted range? | ad hoc; Topping & Blundell eq. 61; Gupta et al. (arXiv:2305.03093), who give zν = 4-12 for spin glasses | Fig. 5(c,d) |
| P-20 | Is domain-wall or other ferromagnetic dynamics excluded as the source of the χ″ peak below TC? | ad hoc; Topping & Blundell | §III.D |
| P-21 | Is the relaxation protocol consistent with the direction and size of the measured M(t)? | ad hoc; logic and demagnetisation bound | §III.E |
| P-22 | Do χ(T), M(H), relaxation and Arrott data agree on the magnetisation scale and on TC? | ad hoc; logic (unit conversion) | Figs. 4, 6, 7 |
| P-23 | Does the Rietveld analysis report agreement factors and refined site occupancies that discriminate the disorder type? | ad hoc; practice in Gupta et al. (occupancies from neutron refinement) | §III.A |
| P-24 | Does the disorder cell represent random occupation (e.g. SQS or CPA), with energies compared? | ad hoc; Zunger et al., Phys. Rev. Lett. 65, 353 (1990) | §III.B |
| P-25 | Is the ordered-cell moment consistent with the Slater-Pauling rule M = NV − 24? | ad hoc; rule as stated by Gupta et al. | Table S2 |
| P-26 | Is the lattice fit physically admissible (Debye heat capacity bounded by 3nR)? | ad hoc; mathematical property of the Debye function | Fig. 4(d) |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 57 entries: 53 matched, [15] and [47] were flagged, [40] has no identifier, and the DOI I transcribed from the PDF link for [56] was truncated. By hand: [15] is a diacritic mismatch in the first author (matches); [47] is the 2014 e-book record of the 1993 book (matches the work); [56] resolves as doi:10.1016/0378-4363(84)90159-1 in a Crossref title search. [40] is printed as "T. Moriya et al." for what is catalogued as a single-author book (not checked). No correction or retraction was reported by the script for any record it found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] Gupta 2023, FeRuMnGa | Comparison values (Table I); disorder comparison; series trend | §I, III.E, III.G, Table I | matches | high |
| [9] Panda 2026, FeRuMnSi | Comparison values; series trend; atomic arrangement | §I, III.A, III.G, Table I | matches | high |
| [47] Mydosh 1993 | S ranges for glass classification | §III.D | matches the work | high |
| [51]-[54] | zν′ and τ0 ranges for spin and cluster glass | §III.D | match | medium |
| [55], [56] | Vogel-Fulcher interpretation; Tholence criterion | §III.D | match ([56] by title) | medium |
| [5] Bainsla & Suresh | Source of Mn and Ge atomic radii | §III.G | matches | medium |
| [20] Varaprasad 2010 | Ga for Ge increases ordering | §III.G | matches | medium |
| [27] Joyce 1967 | Total-energy mapping to Heisenberg model | §III.B.2 | matches | medium |
| [25] He 2021, TB2J | Method basis for Jij | §II | matches | low |
| [57] Banerjee 1964 | Order-of-transition criterion | §III.F | matches | low |

Background, low priority (records match): [1]-[4], [6]-[8], [10], [11], [13]-[19], [21]-[24], [26], [28]-[39], [41]-[46], [48]-[50].

Incomplete or placeholder citations: none found. [40] gives no identifier.

Relevant work not cited: none that a conclusion depends on. Souletie & Tholence (1985), Phys. Rev. B 32, 516, compares the Vogel-Fulcher and power-law forms the paper uses and would help a reader; only its record was confirmed.
