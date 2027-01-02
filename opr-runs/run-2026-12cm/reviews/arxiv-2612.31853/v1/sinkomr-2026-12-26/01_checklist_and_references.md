# Checklist and reference triage

## Part A: checklist

Techniques behind the headline: STM atom manipulation; STS spectra and conductance maps with Cu normalization; tight-binding and CLS modelling. Ad hoc items were written for the last two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo, including supplementary items? | C-AVAILABILITY | p. 4-10 |
| P-3 | Do hopping values, energies and widths carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | p. 8 |
| P-4 | Is there a control where the CLS or vacancy signature should be absent? | C-CONTROLS | Figs. 2-4 |
| P-5 | Was any protection against expectation used in choosing energies or maps? | C-CONTROLS | Figs. 2-4 |
| P-6 | Are alternatives to the CLS reading tested by measurement or calculation? | C-CONTROLS | Figs. 2, 4 |
| P-7 | Is every processing step (normalization, subtraction, colour scaling) described? | C-PROCESSING | Figs. 2-4 |
| P-8 | Are unprocessed data shown and features robust to processing? | C-PROCESSING | Figs. 2-4 |
| P-9 | Is each conclusion backed by a result no weaker than it, by independent evidence? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do any values exceed established limits? | C-EVIDENCE | p. 8 |
| P-11 | Do values, samples and figures agree everywhere, and can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-12 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3, 4 |
| P-13 | Is the number of lattices and sites stated, with scatter in keeping with it? | C-STATISTICS | Figs. 2f, 3j-l |
| P-14 | Are dI/dV spectra normalized to clean Cu and compared with a model at site level? (benchmark: Kempkes et al. [25], preprint) | ad hoc, STS on artificial lattices | p. 4 |
| P-15 | Are measured maps compared with calculated maps at the same energies, including dispersive ones? (benchmark: [25]) | ad hoc, STS | Figs. 2, 3 |
| P-16 | Does the lattice model include NNN hopping and orbital overlap where CO/Cu(111) lattices need them? (benchmark: [25]) | ad hoc, modelling | p. 8 |
| P-17 | Is the calculated LDOS built from orthonormal eigenstates of the finite lattice? (benchmark: definition of LDOS; Bergman et al. [3] for counting of CLSs) | ad hoc, modelling | Eqs. 2, 3; Fig. 4 |

Dropped: none.

## Part B: reference triage

Record check: DOIs for references 1-3, 5-7, 10-16, 18-27, 29-36 were looked up with verify_citations.py on 2026-12-26. All match except [27], where the DOI the reviewer supplied resolves to another paper; the paper prints no DOI, so [27] is recorded as not checked. References 8, 17 and 28 were confirmed by a Crossref title search. [4], [9] not confirmed (rate limit for [4], no hit for [9]): not checked. [37-41] not checked (no DOI; cited nowhere in the main text). Notice found: [22] carries a correction (doi:10.1038/s41567-021-01265-5); it is background only.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] Bergman 2008 | theoretical basis of the CLS construction | p. 2, 6 | matches | high |
| [25] Kempkes 2019 | background on atom manipulation; closest prior CO/Cu(111) kagome-type lattice | p. 4 | matches | high |
| [24] Gomes 2012 | basis of method (CO as scatterer) | p. 4 | matches | medium |
| [29] Tersoff and Hamann 1985 | basis of LDOS comparison | p. 6 | matches | medium |
| [19] Chen 2023 | support for "spatial localization" in materials | p. 2 | matches | medium |
| [18] Li 2018 | same | p. 2 | matches | medium |
| [21] Yin 2024 | same | p. 2 | matches | medium |
| [20] Multer 2023 | same | p. 2 | matches | low |

Background, low priority: [1], [2], [4-17] except as above, [22], [23], [26-28], [30-36].

Incomplete or placeholder citations: none. Listed but not cited in the main text: [37-41].

Relevant work not cited: S. Li, W.-X. Qiu, J.-H. Gao, "Designing artificial two dimensional electron lattice on metal surface: a Kagome-like lattice as an example", Nanoscale 8, 12747 (2016), a theoretical proposal of a CO/Cu(111) kagome lattice, which a reader would expect beside the design used here (abstract read).
