# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: thin-film XRD; magnetotransport (MR anisotropy, Hall, two-band analysis, derivative analysis); DFT/Wannier band topology. Ad hoc items written for all but XRD.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 11 |
| P-2 | Do reported quantities carry uncertainties and a stated way of obtaining them? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Are instrument geometry, thickness and contacts described so that ρ can be checked? | C-UNCERTAINTY | p. 2, 10 |
| P-4 | Is there a control in which the claimed effect should be absent, and is it shown? | C-CONTROLS | bare SNO, substrate |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 5-8 |
| P-6 | Is each processing step (symmetrisation, differentiation, smoothing, fitting) described, and do features survive other choices? | C-PROCESSING | Fig. 3 |
| P-7 | Is the evidence proportional to the tier-3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-8 | Do quoted values lie within established or previously reported ranges? | C-EVIDENCE | ρ0, µ |
| P-9 | Do values agree between text, figures and equations, and can derived numbers be recomputed? | C-CONSISTENCY | pp. 3-10 |
| P-10 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-11 | Is parallel conduction through a reduced SrTiO3 substrate excluded (e.g. same-condition control, annealing, KTaO3 or LSAT reference)? | ad hoc; Herranz et al., PRL 98, 216803 (2007), arXiv:0704.2523 | p. 2, Fig. 2 |
| P-12 | For negative longitudinal MR: are current jetting and field misalignment excluded (contact layouts, angle dependence)? | ad hoc; dos Reis et al., arXiv:1606.03389; Arnold et al., arXiv:1506.06577 | Fig. 4 |
| P-13 | Does a multi-band fit reproduce σxx and σxy together before its parameters are quoted? | ad hoc; unverified judgement | Fig. 2e,f |
| P-14 | Is a Weyl node shown by a topological charge, with the node count allowed by the symmetry? | ad hoc; Armitage, Mele, Vishwanath, Rev. Mod. Phys. 90, 015001 (2018), arXiv:1705.01111 | Fig. 5 |
| P-15 | Does the computed cell represent the strain state and interface of the sample? | ad hoc; unverified judgement | p. 8 |

No core-card item was dropped; blinding (C-CONTROLS 2) does not apply.

## Part B: Reference triage

The printed list gives no DOIs. Records of references the argument leans on were checked by opening the work (open copy) or marked not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 51 Ok et al., Sci. Adv. 2021 | prior SNO/STO topology, carrier values, quantum-limit comparison | pp. 2, 5, 6 | matches (arXiv:2108.08408) | high |
| 58 Oka et al., PRB 2015 | source of "consistent with earlier findings" for ρ0 and A; SNO on "LSAT" conventional | pp. 2, 4 | matches (arXiv:1512.03588); cited PRB entry lacks volume/page | high |
| 81 Zhang et al., PRB 104, L161404 (2021) | guiding-centre linear MR; consistent fit values | pp. 5, 6 | matches (OSTI accepted manuscript) | high |
| 6 Armitage et al., RMP 2018 | chiral anomaly and Weyl theory | p. 7 | matches (arXiv:1705.01111) | medium |
| 14 Ong & Liang 2021 | Eq. (5), negative MR as hallmark | p. 7 | not checked | medium |
| 21, 84, 85 | negative MR precedents | p. 8 | not checked | medium |
| 55, 57, 93/56 | SNO strain and topology theory/ARPES | pp. 2, 10 | not checked | medium |
| 70-75 | upturn / reentrant behaviour | p. 4 | not checked | medium |
| 76-80 | linear MR mechanisms | p. 4-5 | not checked | low |
| 82, 83 | derivative analysis of AHE | p. 6 | not checked | medium |
| 86 Huang et al. PRX 2015 | -B^2 term | p. 8 | not checked | low |

Other references (1-5, 7-13, 15-20, 22-50, 52-54, 59-69, 87-92, 94-96): background or method, low priority, not checked.

Duplicate entries in the list: 45 = 88; 56 = 93; 62 = 87; 65 = 92; 12 and 74 are the same article (PNAS 115, 10570).

Relevant uncited work: Herranz et al., PRL 98, 216803 (2007) (oxides grown on SrTiO3 at low oxygen pressure give high-mobility substrate conduction); dos Reis et al., arXiv:1606.03389 and Arnold et al., arXiv:1506.06577 (current jetting and negative longitudinal MR without a chiral anomaly). A reader would expect both because the paper's sample and main evidence are exactly the cases these address. No placeholder citations.
