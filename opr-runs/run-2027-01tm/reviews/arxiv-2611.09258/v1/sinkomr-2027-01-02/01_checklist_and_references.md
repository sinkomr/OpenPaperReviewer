# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: ARPES, magnetotransport (Hall, MR, second harmonic), DFT. Ad hoc items written for ARPES and nonreciprocal transport; DFT items for topology. Core-card item C-CONTROLS 2 (blinding) is dropped as not applicable.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | data statement |
| P-2 | Do quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | all values |
| P-3 | Is there a control where the effect should vanish (B∥p, I→0, B→0)? | C-CONTROLS | Figs. 2e, 3 |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | mechanism |
| P-5 | Is every processing step described and robust? | C-PROCESSING | second derivative, fits, ΔR, ΔMR |
| P-6 | Is the evidence proportionate to the claim? | C-EVIDENCE | title claim |
| P-7 | Is more than one independent measurement behind each headline claim? | C-EVIDENCE | headline |
| P-8 | Do any values lie beyond established limits? | C-EVIDENCE | resistances, mobilities |
| P-9 | Do the same quantities agree across text, figures and SI? | C-CONSISTENCY | all |
| P-10 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | RRR, two-band parameters |
| P-11 | Do figures show what the text says, with correct axes? | C-CONSISTENCY | all figures |
| P-12 | Is the number of devices/samples stated? | C-STATISTICS | transport |
| P-13 | Rashba pair: are the two branches degenerate at the time-reversal-invariant momentum and offset in k? Benchmark: Manchon et al., doi:10.1038/nmat4360 | ad hoc (ARPES) | Fig. 1g |
| P-14 | Hourglass: is the neck-and-double-splitting connectivity resolved along the predicted path (e.g. S–R)? Benchmark: Li et al., doi:10.1103/PhysRevB.97.045131; Sato et al., doi:10.1103/PhysRevB.98.121111 | ad hoc (ARPES) | Fig. 1 |
| P-15 | Is spin polarization measured (spin-resolved ARPES) if claimed from experiment? Benchmark: Wan et al., doi:10.1103/PhysRevB.103.165107 | ad hoc (ARPES) | p. 8 |
| P-16 | Is the second-harmonic signal shown linear in I and B with the angle dependence of the proposed polar axis, and thermal (Nernst) and misalignment terms excluded? Benchmark: He et al., doi:10.1038/s41467-019-09208-8; Avci et al., arXiv:1806.05305 | ad hoc (nonreciprocal transport) | Figs. 2, 3 |
| P-17 | Is a claimed topological surface state tied to an invariant or identified against the bulk projection? | ad hoc (DFT); unverified judgement (no benchmark source opened) | Fig. 4g |

## Part B: Reference triage

Records were checked with `verify_citations.py` on 35 entries (33 of the paper's 35 main references with DOIs, two SI references). Refs. 1 and 17 were looked up separately; ref. 11 is a book chapter without an identifier (not checked). No retraction or correction notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 28 Ta3GeTe6 ARPES (APL 2024) | prior work on the same compound; basis of novelty gap | p. 4 | mismatch: record's first author is X. Ma; the paper lists "M. Xiang, …" | high |
| 32 | cited for Eq. (1) (Onsager relation) | p. 11 | matches | high |
| 35 | cited for R_2ω formula | p. 13 | matches | high |
| 29 LaSbTe | cited that non-saturating MR is not semiclassical | p. 9 | matches | high |
| 19 Ta3SiTe6 ARPES | comparison for nodal line | p. 8 | matches | high |
| 15, 17, 18 | M3XTe6 topology background and support | pp. 3–4 | 15: printed title is "rsc.li/nanoscale" instead of the article title; 17 (looked up in Phase 4 search), 18 match | medium |
| 30, 31 | two-band method; carrier-density comparison | p. 9 | matches | medium |
| 22–27, 33, 34 | unidirectional MR background | pp. 4, 12, 14 | 25: first-author name form differs (Duy Khang), same work | medium |
| SI 1 Rikken & Wyder | not cited in main text; origin of the B×I form | SI list | matches | medium |

Background, low priority (records match unless noted): 1 (printed title "Graphene calling" for DOI 10.1038/nmat1849, whose title is "The rise of graphene"), 2–10, 11 (not checked), 12–14, 16, 20, 21, SI 2–6.

Incomplete or mis-assigned citations: ref. 15 title field; SI references [1]–[5] are numbered separately from the main list. Relevant uncited work: Li et al., Phys. Rev. B 97, 045131 (2018), which predicts the hourglass Dirac loop and nodal lines in the isostructural X3SiTe6 family, the natural theoretical reference for the hourglass label.
