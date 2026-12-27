# Phase 1: Checklist and reference triage

Techniques: polarized and temperature-dependent Raman, transport, tunneling spectroscopy, DFT, mean-field plus self-consistent harmonic phase-fluctuation theory. Ad hoc items written for Raman, tunneling and the phase-fluctuation theory.

## Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis reproducible from the description? | C-AVAILABILITY | SVI, SV |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | S1-S3, Tc, Tg |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | Q_CDW, q0, Fig. 3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, SV |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | bilayer, doped |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretations |
| P-8 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | claims on excitons, phason |
| P-9 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | Tg, Tc |
| P-10 | Do abstract statements match body results? | C-EVIDENCE | abstract, discussion |
| P-11 | Is every processing step described? | C-PROCESSING | dI/dV subtraction, fits |
| P-12 | Are raw data shown? | C-PROCESSING | dI/dV before subtraction |
| P-13 | Is sample number and unit of replication stated? | C-STATISTICS | all |
| P-14 | Are effects given with uncertainties? | C-UNCERTAINTY | Tg, Tc, 38 meV, M1 shifts |
| P-15 | Is a gap scale extracted from tunneling by a stated model or criterion? (benchmark: companion measurement, C-001; unverified judgement otherwise) | ad hoc, tunneling | SIII, SV(c) |
| P-16 | Is a collective-mode assignment discriminated from amplitude and folded modes by symmetry, T dependence and disorder? (benchmark: Raman studies of CDW amplitude modes, unverified judgement) | ad hoc, Raman | M1 |
| P-17 | Does the fluctuation theory respect the known physics of a two-dimensional phase with p-fold anisotropy? (benchmark: Jose et al. 1977, C-006) | ad hoc, theory | Eqs. (4)-(9) |

No core card dropped entirely. The image-duplication item applies only weakly (no images reused).

## Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [40] Qiu et al., arXiv:2611.07302 | STM 80 K claim; tunneling device | p.2 | matches | high |
| [19] Cheng et al., PRL 135, 166201 | 5b unidirectional modulation | p.2 | matches (found by search) | high |
| [21] Wei et al., PRB 112, L060503 | 5b modulation | p.2 | preprint found (arXiv:2308.11101) | high |
| [38] Yang et al., PRL 137, 206001 | q maximizes pairing and minimizes energy | p.2, SI | preprint found (arXiv:2606.01785) | medium |
| [36] Hui and Jiang | how preformed excitons would manifest | p.1 | preprint found (arXiv:2602.02643) | medium |
| [31] Charpentier et al. | pseudogap analogy | p.1 | matches | low |
| [62] Wang et al., Nanoscale 9, 13910 | annealing increases disorder | SVI | matches | medium |
| [43]-[47] pinning and CDW reviews | theory basis | p.2-3 | matches | low |

Other references: [1]-[18], [22]-[30], [32]-[35], [37], [39], [41], [42], [48]-[58], [60]-[61]: background, low priority; records with DOIs looked up matched; the rest not checked. No correction or retraction was reported by the lookup for any checked record. No placeholder citations. [59] in the main text is a footnote carrying a theoretical statement; SI numbering differs, so SI "[59]" is Qiu et al.

Relevant work not cited: Song et al., Nat. Commun. 14, 1116 (2023), monolayer 1T-ZrTe2, which reports a preformed-exciton gas above the CDW transition (C-005); Jose et al., Phys. Rev. B 16, 1217 (1977), on the planar model with crystalline anisotropy fields (C-006).
