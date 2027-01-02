# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: PLD film growth with XRD; low-temperature magnetotransport with two-band analysis; DFT band topology. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fig. 4, Eq. 2, Fig. 6 |
| P-3 | Do samples, values and units agree everywhere? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be reproduced from the values given? | C-CONSISTENCY | Figs. 2-4 |
| P-5 | Do figures show what the text says, with readable axes and units? | C-CONSISTENCY | Figs. 2-6 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY | Figs. 2-4 |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS | film transport |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretation |
| P-9 | Is the tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE | topology claims |
| P-10 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | headline claims |
| P-11 | Do abstract and conclusions match results in strength? | C-EVIDENCE | abstract, conclusion |
| P-12 | Does any value lie beyond established limits or others' values? | C-EVIDENCE | rho(2 K), mobility, Berry curvature |
| P-13 | Is each processing step described? | C-PROCESSING | MR, Hall, Kohler |
| P-14 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 3-4 |
| P-15 | Do features survive changes of processing parameters? | C-PROCESSING | two-band fit |
| P-16 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-17 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | n_e/n_h, mu_e/mu_h |
| P-18 | Is the spread what the measurement should give? | C-STATISTICS | Fig. 4 |
| P-19 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2-4 |
| P-20 | Are uncertainties propagated, including model assumptions? | C-UNCERTAINTY | Fig. 4 |
| P-21 | Is instrument calibration described? | C-UNCERTAINTY | XRD, PPMS |
| P-22 | For a film on SrTiO3 grown in reducing conditions, is substrate conduction excluded (bare or annealed substrate, insulating substrate, thickness series)? | ad hoc, transport; benchmark Herranz et al. [C-003] | Figs. 2-4 |
| P-23 | Do the two-band parameters reproduce rho_xx(B) and rho_yx(B)? | ad hoc, transport; benchmark: Eqs. (4)-(6) of the paper (unverified judgement) | Fig. 4 |
| P-24 | Is a Kohler violation tested against temperature-dependent carrier density? | ad hoc, transport; benchmark Xu et al. [C-007] | Fig. 3(c) |
| P-25 | Is Berry curvature consistent with the space group and time reversal? | ad hoc, DFT; benchmark Xiao, Chang, Niu [C-004] | Fig. 6 |
| P-26 | Is the predicted octahedral rotation observed (half-order reflections)? | ad hoc, XRD (unverified judgement) | structure claims |

Core items dropped: blinding and randomisation (not meaningful for single-film transport).

## Part B: Reference triage

No reference carries a DOI or arXiv identifier in the list (ref. [64] gives a PNAS URL), so a bulk identifier lookup was not run on the paper's list.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [57] Zhang et al., Small Science | source of c consistency | III.1 | matches (year of record 2021, cited as 2022 volume) | none found | high (same material system) |
| [46] Mohanta et al. | theoretical basis | Intro | matches | none found | high |
| [47] Rosendal et al. | theoretical basis for nodal-line protection | Intro, III.4 | matches | none found | high |
| [48] Ali et al. | bulk lattice constant | III.1, Intro | matches | none found | medium |
| [63] Wang et al., WTe2 | comparison for turn-on | III.2, III.5 | matches | none found | medium |
| [72], [74] extended Kohler | basis of Kohler analysis | III.2 | matches ([72] checked) | none found | medium |
| [82] Xiao, Chang, Niu | theoretical basis of Berry-curvature reading | III.4 | matches | none found | high |
| [22] Fujioka CaIrO3, [83] Fujioka SrIrO3 | comparison (SrIrO3 analogy in III.5) | Intro, III.5 | matches | none found | medium |

Background, low priority, not checked (no identifier): [1]-[21], [23]-[45] except those above, [49]-[56], [58]-[62], [64]-[71], [73], [75]-[81], [84].

Incomplete citations: none found as placeholders. Ref. [61] gives volume and page "6, 2662", not verified.

Relevant work not cited: Okuma et al., Appl. Phys. Express 17, 093001 (2024) [C-002], SrTaO3 films grown on an insulating substrate precisely to remove interface conduction. Ref. [57] is cited, but not for its transport result.
