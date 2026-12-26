# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanning tunnelling spectroscopy of a proximity gap, spin-polarized STM, tight-binding Bogoliubov-de Gennes (BdG) modelling. Ad hoc items were written for all three. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and the cited supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1-3 |
| P-3 | Are the controls and nulls that separate the mechanism from alternatives shown? | C-CONTROLS | Fig. 3, p. 7-9 |
| P-4 | Are processing steps (fits, ratios, normalisation) stated and neutral? | C-PROCESSING | Figs. 1d, 3d, 3e, 4 |
| P-5 | Is the evidence proportionate to "completely quenched" and to the causal attribution? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do text, captions, figures and cited values agree? | C-CONSISTENCY | whole paper |
| P-7 | How many islands, samples and tips support each statement? | C-STATISTICS | Figs. 2, 3 |
| P-8 | Are temperature, tip and broadening stated so that "gap filled" can be judged against resolution? (benchmark: Beck et al., arXiv:2112.11804) | ad hoc | Figs. 1d, 3 |
| P-9 | Is gap filling judged against a normal-state or field-quenched spectrum of the same spot? (benchmark: Odobesko et al., arXiv:1906.07796) | ad hoc | Fig. 3 |
| P-10 | Is the magnetic identification supported by period, symmetry and magnetic origin of the contrast? (benchmark: Kubetzka et al., arXiv:2006.12035) | ad hoc | Fig. 2 |
| P-11 | Does the model state size, broadening and self-consistency of Delta, and are results converged? (benchmark: Mascot et al., arXiv:2005.00027, for self-consistent pair-potential maps) | ad hoc | p. 7-9, Fig. 4 |

## Part B: Reference triage

Records were looked up with `verify_citations.py`, with identifiers supplied by this review because the paper's list has none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] | theory contrasted with the result | p. 2, 6 | matches | none found | high |
| [36] | cited as experiment | p. 2 | matches | none found | high |
| [38] | support for Fe/Ir as established skyrmion system | p. 2 | matches | none found | medium |
| [44] | support for the Ir lattice constant | p. 3 | matches | none found | high |
| [45] | prior gap spectra on a magnetic monolayer | p. 7 | matches | none found | high |
| [11] | prior gap spectra | p. 7 | matches | none found | medium |
| [13] | prior gap spectra | p. 7 | matches | none found | medium |
| [37] | origin of the nanoskyrmion lattice | p. 2, 5 | matches | none found | medium |
| [41] | source of the Nb gap and preparation | p. 3 | matches | none found | medium |
| [46] | prior gap spectra | p. 7 | matches (DOI 10.1021/acs.nanolett.4c01848) | none found | medium |
| [47] | prior gap spectra | p. 7 | matches (arXiv:2603.27214) | none found | medium |

Background, low priority: [1]-[10], [12], [14]-[16], [18]-[35], [42], [43], [48], [49]. Records match except [1] (no identifier, not checked) and [39], [40], [42] (the identifiers this review tried were not found, so not checked; no finding rests on them). Errata are on the records of [32] and [33]; no claim leans on them. Ref. [12] gives the issue number 7838 where the page or article number is expected, and [10] likewise gives "17, 8".

Incomplete citations: the sentence "Such a boundary-related signal has been reported ..." (p. 6) has no reference attached. No missing work is named by this review.
