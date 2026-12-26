# Phase 1: Checklist and references

## Part A: Checklist

Techniques: two-tone and single-tone circuit-QED spectroscopy (ad hoc items), electrostatic simulation (ad hoc), NN-VMC (ad hoc), harmonic normal-mode theory.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Are values and samples consistent everywhere? | C-CONSISTENCY | text, figures, supplement |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | period, J, occupations, spectra |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–5, S5 |
| P-5 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | CGS signatures |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | multiplet counting, doublet merging |
| P-7 | Is evidence in proportion to the claim, with independent lines? | C-EVIDENCE | headline claims |
| P-8 | Do conclusions match specific results? | C-EVIDENCE | abstract, discussion |
| P-9 | Are processing steps (contrast scaling, peak extraction) described? | C-PROCESSING | Fig. 3 |
| P-10 | Is the number of devices stated and replication shown? | C-STATISTICS | second device |
| P-11 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | EJ, C, flux, frequencies |
| P-12 | Are the Josephson energies and their spread measured, since CGS needs equal junctions? | ad hoc (benchmark: Kreikebaum et al., arXiv:1909.09165) | device |
| P-13 | Are the symmetry conditions of the construction (flux 1/3, matter-permutation-invariant C, uniform EJ) checked? | ad hoc (benchmark: ref [15], arXiv:2101.01720) | device, lattice claims |
| P-14 | Is the variational spectrum checked against an independent solver and its excited states shown converged? | ad hoc (benchmark: ref [16], arXiv:2308.16848, for the method; the check itself is reviewer judgement) | NN-VMC |

Dropped: the "protection against expectation" and "effect sizes versus thresholds" items (no sampling or significance tests).

## Part B: Reference triage

Record check: all 34 references were looked up with verify_citations.py; all 34 match; no correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [14] Chamon, Green, Yang 2020 | theoretical basis of CGS | p. 1, 3 | matches | high |
| [15] Yang, Green, Yu, Chamon 2021 | theoretical basis of the device and lattice | p. 1–3 | matches | high |
| [16] Pfau et al. 2024 | basis of the NN-VMC method | p. 1, 3, S6 | matches | medium |
| [30] Shea, Tinkham 1997 | prior crossbar arrays; limitation of transport | p. 2 | matches | high |
| [29] Sohn et al. 1993 | prior crossbar arrays | p. 2 | matches | medium |

Background (all match, low priority): [1]–[13], [17]–[28], [31]–[34].

No placeholder citations. Uncited work a reader might expect: experimental gauge-invariance studies in superconducting circuits, e.g. Wang et al., arXiv:2111.05048, bearing on the sentence "This work initiates a general program …".
