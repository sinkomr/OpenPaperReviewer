# Checklist and reference triage

## Part A: Checklist

Techniques: polarisation-resolved reflection SHG against a reference; thickness-dependent SHG with an interference model; ellipsometry and AFM; DFT second-order response. Ad hoc items are written for SHG quantification, the interference model and DFT.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, and is the supplementary material present? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY | model, DFT |
| P-3 | Do values and samples agree between abstract, text, figures and captions? | C-CONSISTENCY | all |
| P-4 | Can the derived numbers be recomputed? | C-CONSISTENCY | Eq. 1, fits |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-7 | Is there a control where the effect should be absent or known? | C-CONTROLS | GaAs, substrate |
| P-8 | Were fit ranges and selections fixed before seeing data? | C-CONTROLS | 10 nm split |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | sub-10 nm |
| P-10 | Does evidence match the size of each claim, and are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Do two independent methods support each headline claim? | C-EVIDENCE | χ, surface |
| P-12 | Do any values lie beyond established limits or best reported values? | C-EVIDENCE | χ, DFT |
| P-13 | Is every processing step described and robust? | C-PROCESSING | ratios, maps, fits |
| P-14 | Is the number of samples and unit of replication stated? | C-STATISTICS | flakes, crystals |
| P-15 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | controls, fits |
| P-16 | Does scatter fit the stated uncertainties? | C-STATISTICS | Fig. 2a |
| P-17 | Are uncertainties stated, propagated and calibrations described? | C-UNCERTAINTY | χ, ratios, fit values |
| P-18 | Is the reference χ(2) value's own uncertainty and wavelength convention carried through? | ad hoc (SHG); benchmark: Bergfeld and Daum, PRL 90, 036801 | Eq. 1 |
| P-19 | Is the detected light shown to be SHG (quadratic power law, spectrum)? | ad hoc (SHG); unverified judgement | Fig. 1c |
| P-20 | Does the interference model reduce to the semi-infinite formula with the same susceptibility? | ad hoc (model); benchmark: Bloembergen and Pershan 1962 (unverified beyond record) | Eq. 1, Fig. 2a |
| P-21 | Are comparisons between materials made with the same tensor convention and wavelength? | ad hoc (SHG); unverified judgement | 3R-MoS2 comparison |
| P-22 | For DFT slabs, is the effective thickness defined, and does the excess over bulk scale as a surface term should? | ad hoc (DFT); unverified judgement | Fig. 4, Eq. 9 |
| P-23 | Are DFT magnetic state, functional corrections and convergence stated? | ad hoc (DFT); unverified judgement | Methods |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the DOIs found for these entries; all 13 matched and none carried a notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [42] Wagoner 1998 | source of the 3R-MoS2 benchmark number | p. 2 | matches | high |
| [43] Bergfeld and Daum 2003 | the reference χ(2) on which 460 pm/V rests | p. 2 | matches | high |
| [41] Susner 2024 | structure, space group, band gap, DFT comparison | pp. 2, 5 | matches | high |
| [39] Tang 2016 | prior interference modelling, GaSe | pp. 2–5 | matches | medium |
| [40] Deckoff-Jones 2016 | the surface-bulk model the paper reinterprets | pp. 2, 4, 5 | matches | high |
| [31] Shi 2017 | the same, 3R-MoS2 | pp. 2, 4, 5 | matches | high |
| [33] Jie 2015, [35] Hao 2019 | few-layer suppression in other materials | p. 5 | matches | medium |
| [44], [45], [52] | theoretical and computational basis | pp. 3, 7 | matches | medium |
| [37], [38] | TMPC examples | p. 2 | matches | low |

Background, low priority, not checked (no identifier given in the paper): [1]–[30], [32], [34], [36], [46]–[51].

**Incomplete citations:** [14] gives a title and URL only, with no authors, journal or year.

**Relevant work not cited:** none named. A search for earlier SHG studies of AgCrP2Se6 found none.
