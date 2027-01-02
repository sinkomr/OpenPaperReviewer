# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: DC transport, I-V spectroscopy, specific heat, DC magnetization, two-coil mutual inductance (TCMI), equivalent-circuit (Nyquist) analysis, XRD/WDS. Ad hoc items are written for TCMI, equivalent-circuit analysis, specific-heat decomposition and I-V on SmB6. No user concerns (standard review). Dropped from the core cards: C-CONTROLS 2 (randomization and blinding) and C-STATISTICS 2 in its significance-test form do not apply to single-crystal physics measurements; no code-based image processing exists for C-CONSISTENCY 4 beyond panel comparison.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and the analysis steps available or described well enough to repeat? | C-AVAILABILITY 1-2 | whole paper |
| P-2 | Do headline quantities carry uncertainties that are propagated and that reflect model dependence? | C-UNCERTAINTY 1-2 | Teff, φs, γ, β, Tc |
| P-3 | Are calibration and geometry factors described (ρ, TCMI, circuit scaling)? | C-UNCERTAINTY 3 | Figs. 1, 4 |
| P-4 | Is there a comparison where the effect should be absent (reference sample, non-magnetic analogue, dummy load)? | C-CONTROLS 1 | TCMI, C(T), I-V |
| P-5 | Is each ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS 3 | pp. 7-9 |
| P-6 | Is every processing and fitting step described, and do results survive other reasonable choices? | C-PROCESSING 1, 3 | fits, ν0, circuits |
| P-7 | Does the strength of evidence match tier-3 claims, with independent lines of evidence? | C-EVIDENCE 1-2 | abstract claims |
| P-8 | Does each conclusion match a result in the body? | C-EVIDENCE 3 | abstract, conclusion |
| P-9 | Do values lie within established physical limits? | C-EVIDENCE 4 | ρ, CPE n, C, γ |
| P-10 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-11 | Can derived numbers be recomputed from the paper's own inputs? | C-CONSISTENCY 2 | fits, Table II |
| P-12 | Do figures show what the text says, with consistent data between panels and figures? | C-CONSISTENCY 3-4 | all figures |
| P-13 | Is the number of samples stated and is replication shown? | C-STATISTICS 1 | sI, sII |
| P-14 | Are analysis choices (fit ranges, branch splitting, circuit choice) disclosed? | C-STATISTICS 3 | pp. 4-7 |
| P-15 | Does the scatter of the data fit the stated measurement? | C-STATISTICS 4 | Figs. 2-3, SI 6(a) |
| P-16 | Is the TCMI pickup related to conductivity in a way consistent with Faraday induction and skin-depth estimates? | ad hoc; benchmark C-002 | TCMI |
| P-17 | Is each circuit element identifiable (does the fit depend on it), physically admissible, and the circuit tied to the sample's measured resistance? | ad hoc; benchmark C-010 | Figs. 4, SI 10 |
| P-18 | Is each term of the C(T) model fitted over a range where it is valid, with the Sm Einstein mode considered? | ad hoc; benchmarks C-008, C-009 | Figs. 1(c,d), SI IV |
| P-19 | Is self-heating excluded as the origin of nonlinear I-V in SmB6? | ad hoc; benchmark C-011 | Fig. 2 |

## Part B: Reference triage

Records checked with `verify_citations.py` on 31 references that have a DOI; all match. Notices: [4] has a correction (doi:10.1038/s42254-020-0234-0), [16] has a correction (doi:10.1038/s41567-020-01092-0), and the record of [49] lists a correction notice. None is a retraction or expression of concern, and no claim of this paper depends on a corrected value.

| Ref. | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [38] Ghosh 2023 | source of sI data, TCMI regimes, ν^0.5 | pp. 3-5 | matches | high |
| [37] Jash 2019 | basis of TCMI method and p interpretation | pp. 3, 6 | matches | high |
| [16] Pirie 2020 | Dirac point energy comparison | p. 5 | matches (has correction) | high |
| [55] Alexandrov 2015 | theoretical basis (Kondo breakdown) | pp. 7-8 | matches | high |
| [56] Erten 2016 | theoretical basis (screening revival) | pp. 7-8 | matches | high |
| [45] Biswas 2014 | magnetic fluctuations | p. 5, SI V | matches | high |
| [2] Dzero 2016 | capacitance, ρ saturation | pp. 2, 6 | matches | medium |
| [43] Phelan 2014 | C(T) model | p. 4 | matches | high |
| [51] Stankiewicz 2023 | CPE use | p. 6 | matches | medium |

Background, low priority (records match): [1], [4], [10], [12], [14], [18], [26], [34], [36], [40], [41], [42], [44], [46], [47], [48], [49], [50], [52], [53], [54], [5]. Not checked (no identifier looked up): [3], [6]-[9], [11], [13], [15], [17], [19]-[25], [27]-[33], [35], [39].

**Incomplete or placeholder citations:** none in the text. SI X says "see added references in main paper" and "newly added Fig. 4(e) in the revised main manuscript" (editing remnants).

**Relevant work not cited:** A. Stern et al., PRL 116, 166603 (2016) [C-011], on self-heating nonlinearity and capacitance in SmB6, bears directly on the I-V and circuit analysis. P. G. LaBarre et al. (arXiv:2111.03758) [C-009] models C(T) of SmB6 with a Sm Einstein mode, which bears on the magnetic-fluctuation attribution.
