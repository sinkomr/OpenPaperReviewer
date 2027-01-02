# Phase 1: Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for two techniques: TF-muSR penetration-depth analysis, and transport estimates of disorder (mean free path). The benchmark sources are verified in Phase 7.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 1-3 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eqs. (6)-(10) |
| P-3 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1 | abstract to conclusion |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | lambda, xi, kappa, l, Td |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3 |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1-3 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | normal-state sigma |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | gap symmetry, inhomogeneity |
| P-9 | Is evidence in proportion to the claim? | C-EVIDENCE 1 | framework claim |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | s-wave, dirty limit |
| P-11 | Do conclusions match results? | C-EVIDENCE 3 | conclusion |
| P-12 | Do values exceed established limits? | C-EVIDENCE 4 | l, k_F l |
| P-13 | Is every processing step described? | C-PROCESSING 1 | fits, subtraction |
| P-14 | Are unprocessed data shown? | C-PROCESSING 2 | spectra |
| P-15 | Do results survive other processing choices? | C-PROCESSING 3 | T model, B model |
| P-16 | Is the number of independent samples stated? | C-STATISTICS 1 | samples |
| P-17 | Are effect sizes and uncertainties used? | C-STATISTICS 2 | fits |
| P-18 | Are analysis choices disclosed? | C-STATISTICS 3 | fit ranges, exclusions |
| P-19 | Does the scatter match the errors? | C-STATISTICS 4 | Figs. 2, 3 |
| P-20 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Table I, l |
| P-21 | Are uncertainties propagated? | C-UNCERTAINTY 2 | lambda, xi |
| P-22 | Is calibration described? | C-UNCERTAINTY 3 | muSR |
| P-23 | Is sigma_s(T) compared with microscopic gap models (s-wave, nodal, dirty nodal), not only an empirical form? | ad hoc; Prozorov and Giannetta, arXiv:cond-mat/0605612 | Eqs. (5)-(7) |
| P-24 | Is the field dependence modelled with a form valid over the fitted range of b? | ad hoc; Brandt, Phys. Rev. B 68, 054506 | Eq. (9) |
| P-25 | Is the superconducting and magnetic volume fraction determined? | ad hoc; unverified judgement (standard muSR practice) | Fig. 1 |
| P-26 | Is the mean free path checked against an independent quantity such as lambda(0)? | ad hoc; dirty-limit relation in arXiv:2101.06697 | p.4 |

No core card was dropped.

## Part B: Reference triage

Records were checked by DOI lookup (scripts/verify_citations.py). No correction or retraction notice was reported on any record found.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [29] Chen et al. 2026 | basis of the high-pressure comparison and framework | p.1, p.4-5 | matches | high |
| [27] Cao et al. 2001 | sample preparation; resistivity; phase diagram | p.1-2, p.4 | matches (PRB 64, 214514) | high |
| [26] Suzuki et al. 1999 | phase diagram, resistivity | p.1, p.4 | matches | high |
| [40] Anderson 1959 | theory of anisotropy averaging | p.4 | matches | high |
| [21] Kojima et al. 2014 | nuclear fields and muon site | p.2 | matches | medium |
| [12] Burkov, [17] Yagasaki | normal-state transport | p.1 | matches | medium |
| [7] Oomi et al. 1995 | pressure/Zn resistivity similarity | p.1, p.4 | matches | medium |
| [33] Brandt 1988 | Eqs. (4), (9) | p.2-3 | matches | medium |
| [34] Gorter and Casimir 1934 | two-fluid form | p.2 | not checked (no DOI found) | medium |
| [37] Volovik 1993, [38] Nakai 2004 | field-induced quasiparticles | p.3 | [37] not checked (lookup returned a different 1996 paper); [38] matches | medium |
| [39] Hiraishi 2010, [41] Ohishi 2003 | comparison cases | p.3-4 | matches | medium |
| [32] Emery and Kivelson 1995 | MIR limit | p.1 | matches | low |

Background, low priority: [1]-[6], [8]-[11], [13]-[16], [18]-[20], [22]-[25], [28], [30], [31], [35], [36]. [28] is cited with year 2004 and the record gives 2005. [30], [31] not checked (no DOI matched).

Incomplete or placeholder citations: none.

Relevant work not cited: E. H. Brandt, Phys. Rev. B 68, 054506 (2003), which gives field-distribution widths with stated ranges of validity and replaces older interpolations used for muSR.
