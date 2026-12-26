# Checklist and reference triage

## Part A: Checklist
Techniques: oscillatory rheology (SAOS, LAOS), steady and creep flow curves, µPIV velocimetry, DLS/SAXS, constitutive modelling. Ad hoc items are written for flow-curve/velocimetry, LAOS and modelling. No card was dropped.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Are measured and fitted values given with uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Are there controls that isolate the claimed cause? | C-CONTROLS | Figs. 3–5 |
| P-4 | Are processing steps (fits, rescaling, band slopes) stated and justified? | C-PROCESSING | §II.C, Fig. 5E |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-6 | Do values agree between text, figures, methods and supplement? | C-CONSISTENCY | whole paper |
| P-7 | Are repeats and sample sizes given? | C-STATISTICS | all measurements |
| P-8 | Is banding shown by velocimetry at several rates, in steady state, with band rates and fractions consistent with a lever rule? | ad hoc (Divoux et al. 2016, C-001) | §III.E |
| P-9 | Are wall slip and homogeneity checked over the rate range claimed? | ad hoc (C-001) | Fig. 5 |
| P-10 | Is two-step yielding identified from stress or G″ signatures of both steps? | ad hoc (Pham 2008, C-011; Koumakis 2011, C-012) | Fig. 4 |
| P-11 | Is the model solved without uncontrolled approximations, and compared with the data? | ad hoc (Michel et al. 2001, C-009) | §III.F |

## Part B: Reference triage
Record check run on 67 references with Crossref DOIs (verify_citations.py): 63 match; mismatches in [14] (first-author form "Chaleshtari" vs record "Abbasian Chaleshtari"), [23] ("Hadom" vs "Hadorn"), [29] (no year given), [66] (given 1993; record 1996). [10] is cited as pages 283–330; the record gives 283–305. [39] has no title or identifier ("preprint 2026"); an arXiv author search finds arXiv:2611.26150. [40] (book) not checked. No notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [30] | basis for "static attraction flows homogeneously" | Intro, Concl. | matches | high |
| [32] | same | Intro, Concl. | matches | high |
| [31] | banding below jamming | Intro | matches | medium |
| [33] | simulation comparison | Intro | matches | medium |
| [39] | dynamic attraction gives inhomogeneous flow | Intro | incomplete | high |
| [48] | 1 kBT per CH2 | §III.C | matches | high |
| [50] | theory of LVE | §III.C | matches | high |
| [55] | banding review | §III.E | matches | high |
| [61] | yield stress fluids and critical rate | §III.E | matches | medium |
| [65] (and [63,64]) | model basis | §III.F | matches | medium |
| [56] | master curves in micelles | §III.E | matches | medium |
| [52], [53] | two-step yielding | §III.D | matches | medium |

Background, low priority: [1]–[9], [11]–[29], [34]–[38], [40]–[47], [49], [51], [54], [57]–[60], [62], [64], [66]–[69] (only the mismatches above).

Incomplete or odd citations: [39] incomplete; "[3030]" typo (p. 4); [38] is a thesis cited for unpublished preliminary results.

Relevant uncited work: Spenley, Cates and McLeish [56] is cited, but its predicted limiting stress 0.67 G0 is not compared with the paper's 0.7 G+; no other omission is asserted.
