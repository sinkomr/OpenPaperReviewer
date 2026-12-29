# Checklist and reference triage

## A. Checklist

Techniques behind the headline: cavity-assisted extinction spectroscopy with a vibrating open cavity, Lorentzian dip fitting, and cQED parameter extraction. Ad hoc items were written for the first and third. No core item was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is code or analysis detail enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Do quoted numbers recompute? | C-CONSISTENCY 2 | Figs. 3, 4b, S5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, S3, S4 |
| P-7 | Is there a comparison where the effect is absent? | C-CONTROLS 1 | dips |
| P-8 | Protection against expectation? | C-CONTROLS 2 | fits, data selection |
| P-9 | Alternatives tested by measurement? | C-CONTROLS 3 | mode-volume trend |
| P-10 | Evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | none is tier 3 |
| P-11 | Independent lines of evidence? | C-EVIDENCE 2 | g values |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | Abstract, Discussion |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | extinction, linewidths |
| P-14 | Every processing step described? | C-PROCESSING 1 | reference, fits |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 2a, S3a |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | 2 meV window |
| P-17 | Sample size and unit of replication stated? | C-STATISTICS 1 | one dot, 33 spectra |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | linewidths, g |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | spectra included |
| P-20 | Scatter consistent with noise? | C-STATISTICS 4 | Figs. 3, S5 |
| P-21 | Uncertainties stated? | C-UNCERTAINTY 1 | g, a, C |
| P-22 | Uncertainties carried through? | C-UNCERTAINTY 2 | g |
| P-23 | Calibrations described? | C-UNCERTAINTY 3 | kappa, V, resolution |
| P-24 | Is the probe shown to be below saturation (power check)? | ad hoc, benchmark C-005 | 80 nW probe |
| P-25 | Is the dependence of both kappa and V on mode order carried into the predicted extinction? | ad hoc, benchmark C-001 | Fig. 3, Fig. 4b |
| P-26 | Is the instrument response stated and accounted for in dip widths and depths? | ad hoc, benchmark C-001 | Figs. 2, S5 |

## B. Reference triage

Records were checked by DOI lookup (verify_citations.py) for refs 1-7, 11-13, 18-27, and by Crossref search for 8-10 and 14-17; all exist and match as cited. Ref. [18] was first looked up with a wrong DOI supplied by the reviewer; the Crossref record 10.1021/acs.nanolett.3c00793 matches the entry. No retraction was reported for any record looked up.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 17 | source of the dot, the 250 ueV linewidth, the emission g values, V | throughout | matches | high |
| 19 | theoretical basis (input-output) | Results, Methods | matches | medium |
| 20 | basis for phenomenological pure dephasing | Results, Methods | matches | medium |
| 18 | orthogonal-dipole description | Results | matches | medium |
| 10 | quantum yield up to 80% | Introduction | matches | medium |
| 12 | 50% indistinguishability | Introduction | matches | medium |
| 6, 7, 8, 9 | near-unity extinction | Introduction | matches | medium |
| 2, 3, 4 | ~10% free-space extinction | Introduction | matches | medium |
| 24, 25 | oscillator strength grows with size | Discussion | matches | medium |
| 26 | phonon dephasing | Discussion | matches | medium |

Background, low priority: 1, 5, 11, 13, 14, 15, 16, 21, 22, 23, 27.

Incomplete citations: ref. [9] is listed as "In the press"; Crossref now gives PRX Quantum 7, 043055.

Uncited work a reader might expect: Kukura et al., Nano Letters 9, 926 (2009), a direct (non-resonant, room-temperature) extinction measurement of single colloidal quantum dots [C-017]. It does not overturn the paper's qualified priority statement.
