# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: ARPES (polarization, photon-energy, temperature dependence), DFT, magnetometry/heat capacity. Ad hoc items are written for ARPES and DFT. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper, SI [38] |
| P-2 | Do momenta, energies and radii carry uncertainties? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is there a control where the effect should be absent, and are alternatives tested? | C-CONTROLS | Figs. 3–5 |
| P-4 | Are normalisation, symmetrisation and background steps stated? | C-PROCESSING | Figs. 2–5 |
| P-5 | Is each headline claim backed by evidence in proportion? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures and calculations agree with one another? | C-CONSISTENCY | Secs. III.A–E |
| P-7 | Number of crystals/cleaves, and reproducibility? | C-STATISTICS | Methods |
| P-8 | Is parity-based orbital assignment restricted to momenta in the mirror plane? (benchmark: Damascelli et al., Rev. Mod. Phys. 75, 473 (2003), C-009) | ad hoc, ARPES polarization | Fig. 5 |
| P-9 | Are k_z values assigned to photon energies with a stated inner potential? (benchmark: Damascelli et al., C-009) | ad hoc, ARPES photon-energy dependence | Fig. 3 |
| P-10 | Is a "Dirac" assignment backed by a resolved crossing or a fitted linear dispersion in the occupied states? (unverified judgement) | ad hoc, ARPES | abstract, III.B |
| P-11 | Does a "higher-order" vHS claim show a vanishing Hessian determinant or power-law DOS? (benchmark: Yuan, Isobe, Fu, Nat. Commun. 10, 5769 (2019), C-008) | ad hoc, ARPES/DFT vHS | III.C |
| P-12 | Is the DFT chemical-potential shift justified, and are its consequences for topology carried through? (unverified judgement) | ad hoc, DFT | III.A |

## Part B: Reference triage
Records checked by DOI/arXiv lookup with `verify_citations.py`.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [29] Gazzah et al., arXiv:2605.16242 | basis of magnetic structure and AFM calculation | Intro, Fig. 1a, III.A | matches | none found | high |
| [42] Soh et al., arXiv:2605.19347 | related work on the same compound | Note added | matches | none found | high |
| [39] Hossain et al., Nat. Commun. 16, 3998 | support for the vHS band evolution | III.C | found by title (10.1038/s41467-025-58024-w) | none found | high |
| [40] Hu et al., Nat. Commun. 13, 2220 | definition of higher-order vHS | III.C | matches | none found | high |
| [36] Moser, J. Electron Spectrosc. 214, 29 | selection rules | III.B–E | matches | none found | medium |
| [27] Jin et al., PRB 104, 165424 | magnetic topological phases | Intro | matches | none found | medium |
| [26] Laha et al., PRB 103, L241112 | AFM Dirac semimetal proposal | Intro | matches | none found | medium |
| [9] Sprague et al., PRMater. 8, 054411 | weak 4f coupling argument | III.D | matches | none found | medium |
| [41] Louat et al., PRB 100, 205135 | selection rules | III.E | matches | none found | low |
| [35] Yang et al., PRB 92, 165120 | C3-protected Dirac points | III.A | matches | none found | low |
| [28] Liu et al., PRB 111, L121113 | introduction | Intro | matches | none found | low |

Background, low priority: refs [1–8], [10–25], [30–34], [37]. Of these, [19] and [20] were looked up: the cited titles read "EuCd2P2" while the records are about **EuCd2As2** (title mismatch). The others were not checked (no identifier in the reference list).

Incomplete citations: [38] (Supplementary Information) has "URL will be inserted by publisher".

Relevant uncited work: none named. [42] is cited but its ARPES results are not mentioned.
