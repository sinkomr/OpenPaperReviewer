# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY | Figs. 1-4, 7 |
| P-2 | Is code available or the calculation reproducible from the text? | C-AVAILABILITY | Methods |
| P-3 | Do values and statements agree across text, figures, captions and conclusions? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | p.7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3, 7 |
| P-6 | Is there a null comparison (no SDW, no ΔCO) where the effect should vanish? | C-CONTROLS | Fig. 3 |
| P-7 | Are ordinary alternatives (two-magnon, phonons, screening, vertex effects) tested? | C-CONTROLS | p.7 |
| P-8 | Is the strength of evidence matched to tier-3 claims? | C-EVIDENCE | abstract |
| P-9 | Does each conclusion correspond to a result in the body? | C-EVIDENCE | Sec. IV |
| P-10 | Are numerical settings that shape spectra (broadening, mesh) stated? | C-PROCESSING | App. D |
| P-11 | Do the features survive changes of those settings? | C-PROCESSING | Fig. 3 |
| P-12 | Are uncertainties or parameter sensitivities given for derived ratios? | C-UNCERTAINTY | Mx2/Mz2, ω/TSDW |
| P-13 | Are the Raman vertices for different channels built from polarization unit vectors with a common normalization? (benchmark: Devereaux and Hackl [C-009]) | ad hoc (Raman theory) | App. C |
| P-14 | Are final-state (vertex) corrections and collective modes included or their neglect stated? (benchmark: [C-009]) | ad hoc (Raman theory) | App. D |
| P-15 | Is a claimed peak-to-order-parameter relation shown to hold across all parameters varied? (benchmark: unverified judgement) | ad hoc (density-wave spectroscopy) | Fig. 3 |
| P-16 | Is the mean-field momentum mesh shown converged? (benchmark: Braz et al. 2026 [C-005]) | ad hoc (Hartree-Fock) | App. A |
| P-17 | Is comparison with experiment made in common units with the experimental values quoted? (benchmark: unverified judgement) | ad hoc (Raman comparison) | p.7 |

Techniques with ad hoc items: electronic Raman theory, unrestricted Hartree-Fock. Dropped core items: C-CONTROLS blinding/randomization, C-STATISTICS (all items; deterministic calculation, no sampling).

## Part B: Reference triage

Records were looked up with verify_citations.py (DOIs taken from the PDF link annotations and arXiv identifiers). All 59 references that carry an identifier were found or are books/classic items without one; no retraction or correction notice was reported. The tool flagged year differences for [14] and [21] (online year against volume year), which are not errors.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [26] He et al. | experimental Raman benchmark; source of the Mx2/Mz2 estimate | pp.1, 7 | matches | high |
| [27] Gim et al. | alternative interpretation; support for dz2 predominance | pp.1, 7 | matches | high |
| [28] Zhou et al. | pressure-dependent experiment | pp.1, 7 | matches | high |
| [29] Zhang et al. | support for the B1g ω/TSDW value; structure | pp.2, 7 | matches | high |
| [38] Braz et al. | basis of the model and Hartree-Fock | pp.2-4, 7 | matches | high |
| [39] Khasanov et al. | μSR support | pp.3 | matches | medium |
| [40] Khasanov et al. | μSR/isotope support | p.3 | matches | medium |
| [41] Au-Yeung et al. | ARPES consistency | p.5 | matches | medium |
| [35] Yashima et al. | NQR consistency | p.3 | matches | medium |
| [45] Xie et al. | neutron support for dz2 exchange | p.7 | matches | medium |
| [48] Gupta et al. | RIXS support | p.7 | matches | medium |
| [5] Devereaux and Hackl | screening, Raman theory | p.5 | matches | medium |

Background, low priority: [1-4], [6-25], [30-34], [36], [37], [42-44], [46], [47], [49-59].

- Incomplete or placeholder citations: "Ref. [our paper]" (p.13, App. D).
- Relevant uncited work: none named.
