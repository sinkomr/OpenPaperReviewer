# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: ARPES band mapping; resonant (Ce 4d–4f) ARPES; effective hybridization modelling; DFT. Ad hoc items were written for all four. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data, and the analysis detail, available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, with calibration (E_F, k, kz) described? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a comparison in which the effect should be absent (off-resonance near E_F, La analogue, other polarization)? | C-CONTROLS | Fig. 4 |
| P-4 | Are smoothing, second derivative and normalization described, and do features survive without them? | C-PROCESSING | Figs. 2d, 3c, 4a |
| P-5 | Is the evidence in proportion to "direct evidence" and "establish"? | C-EVIDENCE | abstract, p. 4 |
| P-6 | Do values and momenta agree between text and figures, and among figures? | C-CONSISTENCY | Figs. 2, 4 |
| P-7 | Is the number of samples and cleaves stated for each result, and do repeats agree? | C-STATISTICS | Fig. 4 |
| P-8 | Is momentum dependence of 4f weight separated from matrix-element effects? Benchmark: C-012, C-014. | ad hoc (resonant ARPES) | Figs. 3, 4 |
| P-9 | Is hybridization shown by resolved band bending, gap or temperature evolution, with fitted parameters? Benchmark: C-004. | ad hoc (resonant ARPES, model) | Figs. 3, 4 |
| P-10 | Do the model bands respect crystal symmetry and use stated parameters? | ad hoc (model) | Figs. 3e, 4b,c |
| P-11 | Are photon energy, kz and measurement temperature stated relative to the coherence and ordering temperatures? Benchmark: C-002. | ad hoc (ARPES) | Figs. 2–4 |
| P-12 | Are the calculated crossings located relative to the Kondo energy scale? Benchmark: C-001. | ad hoc (DFT) | Fig. 1, p. 5 |

## B. Reference triage

Record check for all 51 references with DOIs, by `verify_citations.py`: all match. [38] is the Supplemental Material and [52] is a book (Hewson 1993), not checked. One notice: [17] has a published correction (doi:10.1103/revmodphys.95.031002 as returned by the lookup); it is background and no claim leans on it.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [26] Young & Kane 2015 | theory basis for symmetry-protected crossings | p. 1, 2 | matches | high |
| [32] Datta et al. 2024 | comparison; prior Dirac–4f hybridization in CeAgSb2 | p. 1, 2, 5 | matches | high |
| [36] Thomas et al. 2016 | Kondo behaviour of CeAgBi2 | p. 1 | matches | high |
| [37] An et al. 2025 | Kondo behaviour | p. 1 | matches | medium |
| [35] Petrovic et al. 2003 | Kondo behaviour (one of several) | p. 1 | matches | medium (no open copy; not relied on) |
| [49] Song et al. 2021; [50] Zhao et al. 2024; [51] Song et al. 2024 | signature of c–f hybridization | p. 3 | match | medium |
| [44] Chen et al. 2017 | basis of PAM model | p. 4 | matches | medium |
| [53] Höppner et al. 2013 | comparison | p. 5 | matches | medium |
| [33] Ma et al. 2023; [34] Guo & Li 2025 | theory proposals compared against | p. 1, 5 | match | medium |
| [29] Li et al. 2021 | one of several square-net ARPES examples | p. 1 | matches | low |

Background, low priority, records match: [1]–[16], [18]–[25], [27], [28], [30], [31], [39]–[43], [45]–[48]; [17] matches with a correction notice.

Incomplete or placeholder citations: none.

Relevant work not cited:
- Saitoh et al., arXiv:1609.02387 (C-013): Ce resonant ARPES on the sister compound CeAgSb2, which reports a momentum-dependent 4f5/2 to 4f7/2 intensity ratio (at the Ce 3d–4f resonance) and weak hybridization with largely localized 4f electrons. A reader would expect it as the closest resonant-ARPES comparison.
- Kurleto et al., arXiv:2101.05761 (C-012): shows that 4f intensity at the Ce 4d–4f resonance is strongly shaped by matrix elements.
