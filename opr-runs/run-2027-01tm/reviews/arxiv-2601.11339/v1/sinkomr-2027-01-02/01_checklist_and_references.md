# Checklist and reference triage

## Part A: Checklist

Techniques bearing on the headline: ARPES and pump-probe ARPES, magnetotransport, DFT with parity analysis, XRD/EDX. Ad hoc items were written for ARPES/trARPES and DFT-structure matching; transport and XRD are covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and analysis described well enough to repeat? | C-AVAILABILITY | all |
| P-2 | Are processing steps and features in unprocessed form shown? | C-PROCESSING | Fig. 3 |
| P-3 | Is surface versus bulk character tested by photon-energy dependence? | ad hoc (ARPES; benchmark C-011) | Fig. 3 |
| P-4 | Is topological surface character tested by spin resolution or crossing count? | ad hoc (ARPES; benchmark C-011) | Fig. 3 |
| P-5 | Do figures, captions and text agree? | C-CONSISTENCY | all |
| P-6 | Is the number of samples stated and the scatter reasonable? | C-STATISTICS | Figs. 2, 3 |
| P-7 | Do measured and derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, summary |
| P-9 | Is the crystal and cation order used in calculation established for the sample? | ad hoc (DFT; benchmark C-002) | Figs. 1, 4 |
| P-10 | Is the calculated spectrum overlaid on data with any shift stated? | ad hoc (ARPES+DFT; benchmark C-002) | Figs. 3, 4 |
| P-11 | Is the Fermi surface mapped and its size compared with the Hall density? | ad hoc (ARPES; unverified judgement) | Fig. 3(a) |
| P-12 | In pumped data, is the energy reference checked against equilibrium? | ad hoc (trARPES; unverified judgement) | Fig. 3(c-e) |
| P-13 | Do Dirac velocities and anisotropy respect surface symmetry, with a stated fit? | ad hoc (ARPES; benchmark C-001) | Fig. 3(c-e) |

Alternative explanations and controls (C-CONTROLS) are applied claim by claim within P-3, P-4 and P-12; randomization and blinding were dropped as not applicable.

## Part B: Reference triage

Record check by identifier lookup (verify_citations.py) for [2], [18], [19], [23], [44]-[47], [55], [56]: all match; no notices reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [46] | prior prediction for this compound | Intro | high |
| [19] | sole support for carrier-type trends and antisite statement; structure | Intro, p. 2-3 | high |
| [18] | structure model for refinement | p. 2 | medium |
| [44], [45], [47] | family predictions | Intro | medium |
| [54] | lattice comparison | p. 2-3 | medium; not checked (no identifier given) |
| [23] | phase-change properties | Intro | low |
| [55], [56] | method tools | p. 2, 4 | low |
| [24] | phase-change compound reported topological | Intro | low |
| [2] | theoretical basis (parity criterion) | Intro | low |

Background, low priority, not checked (no identifier in the reference list): [1], [3]-[17], [20]-[22], [25]-[43], [48]-[53], [57], [58].

Incomplete citations: [18] has no journal, volume or year and its title is cut at "mol".

Uncited relevant work: none predating the paper that could be named from an opened source. A later preprint on the same compound (C-002) is used in the review.
