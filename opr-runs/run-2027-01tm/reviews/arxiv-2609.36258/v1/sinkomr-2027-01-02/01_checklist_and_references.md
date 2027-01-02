# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magnetometry, high-field TDO quantum oscillations, DFT+U with Fermi-surface extraction. Ad hoc items were written for all three. Core cards all apply; dropped: C-CONTROLS 2 (blinding/randomisation, not meaningful here) and C-STATISTICS 2-3 in their clinical sense (no thresholds or exclusions beyond data processing).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry realistic uncertainties, carried into derived values? | C-UNCERTAINTY | pp. 5, 9, Figs. 3, 8 |
| P-3 | Are instruments calibrated (MPMS field at mT level)? | C-UNCERTAINTY | Fig. 1 |
| P-4 | Is there a control or null for the FFT features (window, background)? | C-CONTROLS | Figs. 3-5 |
| P-5 | Are alternatives to headline interpretations tested? | C-CONTROLS | Sec. III |
| P-6 | Is every processing step described? | C-PROCESSING | Figs. 3-5, 8 |
| P-7 | Do the features survive changes of processing choices? | C-PROCESSING | Figs. 3, 8 |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, Sec. IV |
| P-9 | Do values agree between text, figures and captions, and can they be recomputed? | C-CONSISTENCY | all |
| P-10 | How many crystals, and which in which figure? | C-STATISTICS | Sec. II |
| P-11 | Is each FFT window long enough (several periods, adequate 1/delta(1/H) resolution) for the frequencies quoted? (benchmark: the caution about a frequency with under two periods in [56], C-010) | ad hoc, quantum oscillations | Figs. 3-5 |
| P-12 | Is the LK mass from a fixed field window, with the fit shown to match the points? (benchmark: the window-by-window LK analysis described in [56], C-010) | ad hoc, quantum oscillations | Fig. 5 |
| P-13 | Is a magnetic easy axis from DFT obtained with spin-orbit coupling? (benchmark: C-017) | ad hoc, DFT | Sec. III.C |
| P-14 | Is a ferromagnetic ground state tested against antiferromagnetic configurations? (unverified judgement; follows from what a ground-state comparison is) | ad hoc, DFT | Sec. III.C |
| P-15 | Are demagnetization and background contributions handled for chi and M? (unverified judgement) | ad hoc, magnetometry | Figs. 1, 2 |

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py); DOIs were assigned by the reviewer, since the paper prints none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [51] Zhou et al., PRResearch 6, 043291 | Sole outside support for c-axis FM order | pp. 6, 9, 12 | matches | none found | high |
| [17] Lee, Mun | Comparison: Tc, CW, M(H) | pp. 3-6 | matches | none found | high |
| [40] Zhang et al. | Comparison: 3.71 K, CW, M(H) | pp. 3-6 | matches | none found | high |
| [39] Zeng et al. | Comparison | pp. 3-6 | matches | none found | medium |
| [38] Devi et al. | Comparison: 2.4 K | p. 5 | matches (found by search) | not checked | low |
| [56] Dhital et al. | Mass and frequency comparison | pp. 7, 9, 11 | matches | none found | medium |
| [58] Phillips et al. | Mass and frequency comparison | pp. 7, 9 | matches | none found | medium |
| [59] Shrestha et al. | Mass comparison, 9 kT | pp. 7, 9 | matches | none found | medium |
| [65] Ma et al. | Mass comparison | p. 9 | matches | none found | medium |
| [24] Peng et al. | Topological features of Gd/Ho | p. 3 | matches | none found | low |
| [25] Hu et al. | Topological features of Gd | p. 3 | matches | none found | low |
| [33] Ortiz et al. | Nb family background | p. 3 | matches | none found | low |
| [15] Pokharel et al. | Background | p. 3 | matches | none found | low |

Background, low priority, not checked (no identifier printed): [2]-[14], [16], [18]-[23], [26]-[32], [35]-[37], [41]-[50], [52]-[55], [57], [60]-[64], [66]-[74]. [1] (Wilson and Ortiz, Nat. Rev. Mater.) is printed as volume 612, page 420; the record found for DOI 10.1038/s41578-024-00677-y is Nature Reviews Materials 2024, and 612 is not a volume of that journal (cosmetic; not opened). [34] arXiv:2607.15248 opened as background.

Incomplete citations: none found in the text.

Relevant work not cited: none that changes a claim.
