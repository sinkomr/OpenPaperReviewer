# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: SLDV vibration measurement with 2D-DFT dispersion; topological-invariant analysis of a linear lattice; qualitative manual mechanism test. Ad hoc items are written for the first two and the third.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Fig. 6 available? | C-AVAILABILITY 1 | Fig. 6 |
| P-2 | Is the analysis reproducible from the paper (parameters, code)? | C-AVAILABILITY 2 | Methods |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | RMSE, 160.1 rad/s |
| P-4 | Is model input (stiffness, mass, geometry) calibrated and carried through? | C-UNCERTAINTY 2, 3 | Fig. 6D,E |
| P-5 | Is there a control where the effect should be absent (δθ = 0, no wall)? | C-CONTROLS 1 | §2.6 |
| P-6 | Were alternatives to the headline interpretation tested? | C-CONTROLS 3 | Fig. 6F |
| P-7 | Is every processing step described (windowing, normalization, interpolation)? | C-PROCESSING 1 | Fig. 6D–F |
| P-8 | Are unprocessed data shown? | C-PROCESSING 2 | Fig. 6 |
| P-9 | Is evidence proportionate to the tier-3 shared-transition claim? | C-EVIDENCE 1 | §2.3 |
| P-10 | Do conclusions match results? | C-EVIDENCE 3 | Abstract, §3 |
| P-11 | Same specimen and values everywhere? | C-CONSISTENCY 1 | 19 cells, 39 nodes, 160.1 |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY 2 | RMSE, bar stiffness, Hz–rad/s |
| P-13 | Do figures and equations show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3, S15; Eqs. 9, 14, 34 |
| P-14 | Is the number of repeats stated? | C-STATISTICS 1 | §2.6 |
| P-15 | Do measured spectra resolve the predicted modes within the drive band? | ad hoc, SLDV (benchmark: Ma et al., PRL 121, 094301, excitation designed to the target modes) | Fig. 6D,E |
| P-16 | Is a gap state identified by frequency inside the gap and compared with the finite-chain prediction? | ad hoc, SLDV/topology (same benchmark) | Fig. 6D,F |
| P-17 | Is each invariant defined under the symmetry that quantizes and protects it? | ad hoc, topology (benchmark: Hattori and Yamaguchi, arXiv:2310.14204) | Eq. 3 |
| P-18 | Is a floppy-mode observation distinguished from the zero mode Maxwell counting guarantees? | ad hoc, mechanisms (benchmark: Kane and Lubensky, arXiv:1308.0554) | §2.6 |

C-CONTROLS 2 (blinding) and C-EVIDENCE 4 (values beyond established limits) and C-STATISTICS 2–4 and C-CONSISTENCY 4 (duplicate data) do not apply to a single-specimen wave demonstration with no statistical test or quoted record value and were dropped.

## B. Reference triage

Record lookup by `scripts/verify_citations.py` on 23 references with identifiers: 21 matched on the first pass; [4] and [21] hit a rate limit and their DOIs resolved on a direct Crossref request. [9] (Lubensky et al., Rep. Prog. Phys. 2015) carries a correction notice (doi:10.1088/0034-4885/78/10/109501); it is background only (citation C-008).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [8] Kane, Lubensky | theoretical basis of n | §1 | matches | high |
| [29] Mochizuki et al. | cited for projected winding without chiral symmetry | §1 p. 4 | matches | high |
| [30] Wang, Hao | basis of projected winding | §1 p. 4 | matches | high |
| [21] Ma et al. | lifting of floppy modes; prior work | §1, §2.5, §3 | matches | medium |
| [22] Sun, Mao; [23] Zhang et al. | same | §1, §2.5, §3 | matches | medium |
| [24] Danawe et al. | finite-frequency Maxwell modes | §1, §3 | matches | medium |
| [10] Mao, Lubensky | rotor chain | §1, §2.1 | matches | medium |
| [25]–[28] | Zak phase descriptors | §1 | matches where checked | low |

Other references (background, low priority): [1]–[7], [9], [11]–[20], [31]–[43]; none found mismatched among those looked up; those not looked up are not checked.

Incomplete citations: none in the reference list; the text points to "Supplementary Text S10" and "Appendix F", which do not exist.

Relevant work not cited: M. J. Rice and E. J. Mele, Phys. Rev. Lett. 49, 1455 (1982), the standard model of an SSH chain with staggered on-site terms, which is the form of the paper's Eq. 17. It is named in the sources opened here (arXiv:2310.14204) and was not itself opened (citation C-009).
