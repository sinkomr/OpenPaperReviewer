# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: DFT/VCA/supercell Berry-curvature calculations (ad hoc items written); anomalous Hall transport in thin films (ad hoc); film composition and structure (XRD, XRR, SQUID) (ad hoc).
Dropped: C-CONTROLS item 2 (blinding; not applicable to these measurements and calculations). C-EVIDENCE item 1 has no tier-3 claim to apply to.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Are code and analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Sec. II |
| P-4 | Are uncertainties propagated into derived AHC? | C-UNCERTAINTY | Fig. 5d |
| P-5 | Are composition and thickness calibrations described? | C-UNCERTAINTY | Sec. II.D |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 5 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. II.D |
| P-8 | Is every processing step described? | C-PROCESSING | Fig. 5 |
| P-9 | Is unprocessed data shown? | C-PROCESSING | Fig. 5b |
| P-10 | Do features survive other analysis choices (hotspot, eta)? | C-PROCESSING | Sec. II.B |
| P-11 | Does more than one kind of evidence support each headline claim? | C-EVIDENCE | abstract |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. III |
| P-13 | Does any value lie far beyond established ones without comment? | C-EVIDENCE | Fig. 2d |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-17 | Are separately presented measurements separate (including from earlier reports)? | C-CONSISTENCY | Fig. 5, ref. 29 |
| P-18 | Number of independent samples stated? | C-STATISTICS | Sec. II.D |
| P-19 | Are effect sizes and selection of representative samples disclosed? | C-STATISTICS | Sec. II.D |
| P-20 | Does scatter fit the measurement? | C-STATISTICS | Fig. 5c,d |
| P-21 | Is Berry-curvature k-sampling converged, with adaptive refinement? | ad hoc; benchmark Tsirkin, npj Comput. Mater. 7, 33 (2021) | Methods |
| P-22 | Is VCA checked against explicit alloy cells? | ad hoc; benchmark Bellaiche and Vanderbilt, PRB 61, 7877 (2000) | Fig. 4 |
| P-23 | Are rho_xx and the conversion to sigma_xy shown? | ad hoc; benchmark Nagaosa et al., RMP 82, 1539 (2010) | Fig. 5d |
| P-24 | Is the film composition measured, including Mn excess? | ad hoc; benchmark Chen et al., Nat. Commun. 12, 572 (2021) | Sec. II.D |
| P-25 | Is there X-ray contrast for XRR to see the multilayer? | ad hoc; unverified judgement plus a calculation | p. 15 |

## Part B: Reference triage

Record checks by identifier lookup (verify_citations.py) unless stated.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 29 | prior experimental result; source of the 184.8 value | Intro | matches (arXiv:2107.00959) | none | high |
| 14 | support for the 1 % Mn statement | Intro | matches | none | high |
| 19 | basis: hotspots below E_F | Intro | matches | none | medium |
| 15 | IT stability window; suppression below 275 K | Intro, II.D | matches | none | medium |
| 24 | Cr versus Fe doping | Intro | matches | none | medium |
| 28 | contrast with Fe/electron doping | II.B | matches | none | medium |
| 17 | IT/helical/glass phases | Intro, II.D | matches | none | medium |
| 20 | Eq. (6) basis; Intro | Methods | matches | none | low |

Background, low priority (record matched by Crossref bibliographic search): 1, 6, 13, 30, 38. Background, not checked: 2-5, 7-12, 16, 18, 21-23, 25-27, 31-37, 39-47 (no identifier printed).

Incomplete citations: ref. 32 has a placeholder, "[URL will be inserted by publisher]". Ref. 47 repeats ref. 16.

Relevant work not cited: none identified that this review could name and check.
