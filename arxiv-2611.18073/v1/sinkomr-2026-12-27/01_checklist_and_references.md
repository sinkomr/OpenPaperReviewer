# Phase 1: Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: inelastic neutron scattering on a mosaic; DFT+U exchange mapping and (D)DMRG spin dynamics.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the INS data and analysis code available? | C-AVAILABILITY | Data statement |
| P-2 | Do quoted values carry uncertainties and calibration? | C-UNCERTAINTY | energies, widths, couplings |
| P-3 | Is there a comparison where broadening should be absent? | C-CONTROLS | 4-meV feature |
| P-4 | Is each processing step (integration, background) described? | C-PROCESSING | Figs. 2, 3, S2, S4 |
| P-5 | Do features survive other integration widths? | C-PROCESSING | Figs. 2, 3, S2 |
| P-6 | Are headline interpretations tested against ordinary alternatives? | C-EVIDENCE | spinon attribution |
| P-7 | Do abstract and conclusions match body results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree across text, tables, captions, supplement? | C-CONSISTENCY | couplings, T1, eta |
| P-9 | Can derived numbers be reproduced from the inputs? | C-CONSISTENCY | Tables I, S3 |
| P-10 | Are linewidths compared with the instrumental resolution? (unverified judgement) | ad hoc, INS | "sharp", "broad" |
| P-11 | Is the data compared with a harmonic spin-wave calculation and magnon-decay kinematics? Benchmark: Zhitomirsky and Chernyshev, arXiv:1205.5278 | ad hoc, INS/theory | 4-meV feature |
| P-12 | Are continuum claims checked against H integration? Benchmark: the paper's own Sec. S2; Zhang et al. [5] | ad hoc, INS | Br comparison |
| P-13 | Are (D)DMRG finite-size and broadening effects bounded? (unverified judgement) | ad hoc, DMRG | Fig. 4c, S8 |

Statistics card: sample counting and significance testing do not apply to a single mosaic; its scatter and selection questions are folded into P-4, P-5. Controls card blinding question dropped.

## B. Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 5 Zhang 2020 | comparison; prior spinon claim | intro, p.4, S2 | matches | none seen | high |
| 6 Chakkingal 2024 | ground state, structure | p.1-2, S4 | matches | none seen | high |
| 7 Wulferding 2025 | Raman comparison | p.1, p.4, p.5, S3 | matches | none seen | high |
| 20 Bera 2017 | resemblance to 1D spinon continua | p.4, p.5 | matches | none seen | high |
| 21 Schulz, 23 Raczkowski | theoretical basis of confinement | p.5 | matches | none seen | medium |
| 8 Niwata 2026 | confirms ground state | p.1 | matches | none seen | medium |
| 24 Oh, 25 Park | magnon-breakdown analogy | p.5 | matches | none seen | medium |

Background (low), records matched by DOI/arXiv lookup: 1, 2, 14, 15, 22, 31. Reference list gives no identifiers for most entries; DOIs used here were supplied by the reviewer. 3, 4, 9-13, 16-19, 27-30: not checked. 26 (ISIS data DOI): not resolvable through the lookup used, not checked.

Incomplete citations: none seen.

Relevant work not cited: M. E. Zhitomirsky and A. L. Chernyshev, "Colloquium: Spontaneous magnon decays" (arXiv:1205.5278): the paper invokes magnon breakdown in a noncollinear magnet, and this is the standard account of its non-spinon origin.
