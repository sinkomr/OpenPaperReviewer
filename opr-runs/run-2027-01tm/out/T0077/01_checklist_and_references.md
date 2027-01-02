# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply):
- P-1 (C-AVAILABILITY): are data and code available? (all)
- P-2 (C-UNCERTAINTY): do refined angles, moments, exchange constants and critical fields carry uncertainties and calibration? (pp. 5–7)
- P-3 (C-CONTROLS): are there null/reference measurements (off-resonance XMCD, empty coil, nuclear reference peak) and do they come out null? (Figs. 4, 5)
- P-4 (C-CONTROLS): are alternatives tested (twins, competing structures)? (pp. 5–8)
- P-5 (C-PROCESSING): twin correction, SNP corrections, pulsed-field integration described? (pp. 2–4)
- P-6 (C-EVIDENCE): are conclusions no stronger than results? (abstract, p. 9)
- P-7 (C-EVIDENCE): independent lines of evidence for headline claims?
- P-8 (C-CONSISTENCY): same values and statements across text, figures, captions?
- P-9 (C-STATISTICS): fit quality, number of reflections, crystals measured.

Techniques: SNP, unpolarized neutron diffraction, pulsed-field XMCD, pulsed-field magnetometry, classical mean-field modelling. Ad hoc items (benchmarks marked):
- P-10 (ad hoc, SNP): are magnetic-domain and twin fractions refined and reported, and is the goodness of fit given? Benchmark: Wilde et al., PRB 106, 024420, reports twin populations 60(1)/40(1)% and GOF per phase for this compound (read as arXiv:2204.00761v2).
- P-11 (ad hoc, XMCD): does a null at the Mn edge come with a quantified sensitivity and a field direction/temperature matching each claim? Unverified judgement.
- P-12 (ad hoc, pulsed M): are sample-temperature changes during the pulse (magnetocaloric effect) checked? Unverified judgement.
- P-13 (ad hoc, modelling): does the stated Hamiltonian have the claimed ground state (symmetry and degeneracy), and are S, z, g and the fit procedure given? Benchmark: logic; checked by direct minimization.

## Part B: Reference triage

Identifiers for the records were supplied by this review (the paper prints none in its text); checked with `verify_citations.py` on 2027-01-02.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Wilde 2022 | main comparison; source of angles | pp. 2, 5, 9 | matches | none | high |
| [11] Soh 2019 | prior structure; lattice parameters | pp. 1–2 | matches | publisher correction, 8 Mar 2021 (content not opened) | high |
| [12] Gong 2020 | prior structure; 41° angle | pp. 2, 5 | matches | none | high |
| [15] Zhang 2022 | prior structure; Mn moment | pp. 2, 4 | matches | none | medium |
| [9] Yi 2017 | growth method, composition, spin flop | pp. 2–5 | matches | none | medium |
| [13] Sun 2021 | spin flop interpretation | p. 5 | matches | none | medium |
| [18] Yin 2024 | sample-dependence background | pp. 1–2 | matches | none | low |

Background, low priority: [1]–[8], [10], [14], [17], [19]–[24]. [17] Zhao 2023 carries a publisher correction (20 Apr 2023; content not opened). [22] matches. [10] was not checked: the DOI tried by this review was not in the registry, which says nothing about the paper's citation. [2]–[8], [19]–[21], [23], [24] not checked.

**Incomplete or duplicated citations:** none placeholder. [1] and [5] are the same article; [3] and [7] are the same article.

**Uncited work:** none named.
