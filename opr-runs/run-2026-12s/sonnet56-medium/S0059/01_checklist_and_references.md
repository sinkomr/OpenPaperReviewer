# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: in-plane angle-dependent MR (SMR/OMR) with decomposition; XRR; STEM-EELS and GPA; Fuchs–Sondheimer current-shunting estimate. Ad hoc items were written for MR, EELS and the shunting estimate. Dropped core items: C-CONTROLS 2 (blinding; instrumental thickness series), C-STATISTICS 2 (no threshold tests).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the decomposition code or procedure described? | C-AVAILABILITY 2 | Fig. 3 |
| P-3 | Do reported quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY 1–3 | Fig. 3, SI values |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | interface origin |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | mechanism |
| P-6 | Is processing described, raw data shown, and robust? | C-PROCESSING 1–3 | Fig. 3, GPA |
| P-7 | Is evidence in proportion to each tier-3 claim? | C-EVIDENCE 1, 2 | E, F |
| P-8 | Does each conclusion match a result? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-9 | Does any value exceed established limits? | C-EVIDENCE 4 | ρ, MR ratios |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY 1 | S.I.2, Fig. 3 |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | SI, Fig. 3 |
| P-12 | Do figures show what the text says; are panels independent? | C-CONSISTENCY 3, 4 | Figs. 2, S1 |
| P-13 | Sample numbers, replication, selection disclosed, scatter sensible? | C-STATISTICS 1, 3, 4 | all |
| P-14 | Is non-magnetic MR (e.g. Hanle, ordinary MR in the metal) separated from the magnetic signal by field dependence or a non-magnetic control? Benchmark: Vélez et al., PRL 116, 016603 (2016) [C-007] | ad hoc | sinusoidal term |
| P-15 | Is a metal spacer used to test where the angular momentum is generated, with the spacer's transmission considered? Benchmark: Nakayama et al., PRL 110, 206601 (2013) [C-006] | ad hoc | thickness series |
| P-16 | Is interface bonding shown by a chemically sensitive probe (near-edge spectra, XPS/XAS)? Unverified judgement | ad hoc | Cu–O claim |
| P-17 | Is the current split anchored to measured resistances of the devices? Unverified judgement | ad hoc | S.I.3 |

## Part B: reference triage

Record checks: scripts/verify_citations.py on 38 of 39 entries (identifiers found by bibliographic search): all match. [37] (CRC handbook) not checked. Notice: [29] carries a publisher correction (Crossref, dated 2021-03-10) whose content was not read.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] | basis of the comparison and of the OMR interpretation | pp. 3–10 | matches | none found | high |
| [22] | theoretical basis (Cu–O at CoO/Cu) | pp. 4, 9, 10 | matches | none found | high |
| [36] | cited for absence of CuO at Cu/Pt | p. 10 | matches | none found | high |
| [17] | no large orbital current in pure Cu | pp. 3, 9 | matches | none found | high |
| [16] | OREE at interfaces | p. 3 | matches | none found | medium |
| [29] | spin-flop field; CoO/Pt comparison | p. 6 | matches | correction | medium |
| [34],[35],[37]–[39] | resistivity model inputs | p. 18 | match ([37] not checked) | none found | medium |

Background, low priority (records match): [1]–[15], [18]–[20], [23]–[28], [30]–[33].

Incomplete citations: none seen. [23]–[24] and [3]–[6] support background statements.

Relevant work not cited: Nakayama et al. 2013 [C-006] and Vélez et al. 2016 [C-007], the standard references for separating spin Hall MR through a spacer and from non-magnetic MR of similar angular form.
