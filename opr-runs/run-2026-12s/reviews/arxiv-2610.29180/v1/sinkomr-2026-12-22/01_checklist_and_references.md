# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: powder XRD with Rietveld refinement (ad hoc items written), SQUID magnetometry (ad hoc), relaxation calorimetry (none), arc-melt synthesis (ad hoc).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary files available? | C-AVAILABILITY | whole |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | refinement, FWHM |
| P-3 | Are uncertainties given and propagated? | C-UNCERTAINTY | Tv, a(T), PF, slope |
| P-4 | Is instrument calibration or resolution established? | C-UNCERTAINTY | FWHM |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | peak widths, non-transition reflections |
| P-6 | Are ordinary alternatives to the interpretation tested by measurement? | C-CONTROLS | phase separation |
| P-7 | Are processing steps described and robust to choices? | C-PROCESSING | two-phase fits |
| P-8 | Is evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | ground state |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | slope, extrapolation, alpha, pressure |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 7, 8, 9 |
| P-13 | Sample number and replication stated? | C-STATISTICS | all |
| P-14 | Is scatter in keeping with stated errors? | C-STATISTICS | Figs. 5, 7, 9, 10 |
| P-15 | Is a two-phase Rietveld model justified against a one-phase model with anisotropic broadening, with fit indices and parameter uncertainties for each temperature? | ad hoc: reviewer judgement; McCusker et al. (1999) [C-006] covers profile refinement and R values; Toby (2006) [C-007] | Figs. 6, 8 |
| P-16 | Are two components separated by more than the line width allows them to be resolved? | ad hoc, unverified judgement | Fig. 8, Ge2.5% |
| P-17 | Is the actual composition (Si/Pd, Ge content) measured? | ad hoc: Kliemt et al. [C-002]; Peters et al. [C-001] | samples |
| P-18 | Is the low-temperature magnetization compared quantitatively with the model named, and impurity contributions bounded? | ad hoc, unverified judgement | Fig. 3 |

Core items dropped: blinding and randomization; image duplication beyond comparing panels; null-hypothesis significance testing.

## B. Reference triage

No reference in the list carries a DOI or arXiv identifier. Identifiers for the references the argument leans on were located in this run and looked up with `verify_citations.py`.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Peters 2023 | comparison for Tv and structure | p. 4, 6, 8 | matches (doi:10.1103/PhysRevMaterials.7.064405) | none found | high |
| [1] Sampathkumaran 1981 | background, prior broadening | p. 1, 8 | matches (doi:10.1088/0022-3719/14/9/006) | none found | medium |
| [13] Mimura 2011 | a(T) comparison | p. 12 | not checked | not checked | medium (values read second hand in [22]) |
| [18] Mitsuda 1999 | comparison for Tv | p. 6 | not checked | not checked | medium |
| [36] Holmes and Schieber 1966 | cited for prior peak broadening | p. 8 | title concerns Eu3O4 and EuGd2O4 magnetic ordering, not EuPd2Si2 | not checked | medium |
| [37] (merged entry) | Debye temperature | p. 10 | mismatch: two works run together | not checked | medium |
| [38] Croft 1982 | prior lattice contraction | p. 11 | matches (doi:10.1103/PhysRevLett.48.826); duplicate of [2] | none found | medium |
| [25] Barrera 2005 | basis of eq. 2 | p. 11, also SmS range | matches (doi:10.1088/0953-8984/17/4/R03) | none found | low |

Background, low priority: [2]-[12], [14]-[17], [19]-[21], [23], [24], [26]-[35]. [23], [24] records match; [9] lookup timed out; [10] arXiv record matches except year (preprint 2023, journal 2024); [11] lookup rate-limited, opened directly. Others not checked.

Incomplete or wrong entries: [35] "[url]" placeholder; [15] duplicates [14]; [38] duplicates [2]; [19] and [37] run together.

Uncited relevant work: K. Kliemt et al., arXiv:2203.05136, on the Pd-Si ratio in EuPd2Si2 and the absence of peak broadening in Czochralski crystals [C-002]. A reader would expect it because it addresses the same broadening.
