# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: anomalous Hall transport and its analysis; AMR/PHE; XRD/structure; DC magnetometry; DFT/Wannier Berry-curvature calculation. Ad hoc items are written for the first, second, third and fifth; magnetometry is covered by P-12.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p.12, supplement |
| P-2 | Do headline quantities carry uncertainties, carried through to derived values? | C-UNCERTAINTY | Figs. 4, 7; Eq. 7 |
| P-3 | Is there a comparison in which the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | AHE, AMR/PHE |
| P-4 | Is each processing step described and robust (AHE extraction, symmetrization, fits)? | C-PROCESSING | Figs. 3, 4, 6 |
| P-5 | Is the evidence proportionate, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are the same samples and values used throughout, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-7 | Do separate figures show separate data and agree where they overlap? | C-CONSISTENCY | Figs. 3, 4, 6, 7 |
| P-8 | How many films or devices, and does scatter fit the noise? | C-STATISTICS | all |
| P-9 | Is the AHE-scaling analysis separating skew, side-jump and intrinsic terms in a way valid when magnetization or spin structure changes with T (residual resistivity treated separately)? Benchmark: Tian, Ye, Jin [C-008]. | ad hoc (AHE) | Eq. 6 |
| P-10 | Is the attribution of AHC to a spin configuration consistent with symmetry, and tested against other origins (moment, secondary phase)? Benchmark: Gurung et al. [C-002]. | ad hoc (AHE) | Sec. III.D |
| P-11 | Are AMR and PHE symmetrized, tilt-checked, and mutually consistent in amplitude and resistivity scale? Benchmark: Sharma et al. [C-001] for symmetrization and the angular forms. | ad hoc (AMR/PHE) | Sec. III.E |
| P-12 | Is phase purity and in-plane epitaxy established (φ scan), and is the magnetometry background handled? Benchmark: You et al. [C-007]. | ad hoc (XRD, magnetometry) | Figs. 1, 2 |
| P-13 | Are the calculated AHC magnitude, sign and angle dependence compared quantitatively with experiment? Unverified judgement (no single benchmark). | ad hoc (DFT) | Sec. III.D |

No core card dropped.

## Part B: Reference triage

The paper prints no DOIs. DOIs used for lookup were supplied by the reviewer and checked with verify_citations.py.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Fruchart 1977 | neutron phase diagram; spin rotation on cooling | pp.1, 4, 9 | matches | none reported | high |
| [21] Rimmler 2023 | spin-angle method and precedent | pp.1, 8, 9 | matches | none reported | high |
| [9] Gurung 2019 | Γ4g/Γ5g AHC symmetry | pp.1, 7, 8 | matches | none reported | high |
| [59] Zhou 2019 | sinusoidal angle dependence | p.8 | matches | none reported | high |
| [29] Sharma 2023 | Mn3Sn AMR/PHE comparison values | pp.2, 11 | matches | none reported | high |
| [22] You 2020 | lattice and growth comparison | pp.1, 3 | matches | none reported | medium |
| [25] Tian 2009 | scaling law | p.7 | matches | none reported | medium |
| [40] Feng 2007 | bulk lattice parameter, magnetization, resistivity | pp.3-6 | exists (10.1016/j.jallcom.2006.07.106, found by title search) | none reported | medium |
| [45] Fruchart 1978 | spin reorientation in bulk | p.4 | matches | none reported | low |
| [46] You 2022 | symmetry statement | p.4 | not separately looked up | - | low |

Records of [1], [24], [28], [64] match. Other references: background, low priority, not checked (no identifiers printed).

Incomplete citations: [36] is a placeholder ("URL will be inserted by publisher").
Uncited work: none that the review needs to name.
