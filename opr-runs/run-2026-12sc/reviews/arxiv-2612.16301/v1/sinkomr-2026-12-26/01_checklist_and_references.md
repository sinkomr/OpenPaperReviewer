# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SHG polarimetry, SS-PFM/PFM writing, iDPC-STEM (ad hoc items written for these three); transport with tip poling (covered by core cards and P-12); EDS/EELS and DFT (core cards only).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is there a control where each effect should be absent (bare KTO, non-polar oxide substrate)? | C-CONTROLS | SHG, PFM, poling |
| P-4 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | PFM, resistance |
| P-5 | Is processing from raw data to plotted value described? | C-PROCESSING | SHG, PFM, STEM |
| P-6 | Is each tier-3 claim backed by evidence in proportion, from independent lines? | C-EVIDENCE | headline claims |
| P-7 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Discussion |
| P-8 | Do samples and values agree everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Do separately presented measurements show separate data, and is reused data declared? | C-CONSISTENCY | Figs. 3, 4, 5 |
| P-10 | Are numbers of independent samples and locations stated? | C-STATISTICS | whole paper |
| P-11 | SHG: is the signal allowed by the assigned point group and geometry, with surface, substrate and interface terms separated? | ad hoc (Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011), doi:10.1111/j.1551-2916.2011.04740.x) | Fig. 1e–i |
| P-12 | PFM: are electrochemical, electrostatic and charge-injection responses separated from piezoresponse (off-field loops, retention, reference sample, amplitude calibration)? | ad hoc (Gruverman, Alexe and Meier, Nat. Commun. 10, 1661 (2019), doi:10.1038/s41467-019-09650-8) | Figs. 2, 3 |
| P-13 | STEM: are displacements quantified with precision, sampling and noise floor, with projection geometry stated? | ad hoc (unverified judgement) | Figs. 4, 5 |

P-11 also rests on the symmetry algebra written out in claim B-05, not only on the cited review.

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all 44 references with identifiers (results in the table below and in Phase 7).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 34 | Same group's earlier (111) study; prior result, and overlap with present data | Introduction p. 4 | high |
| 35 | Gating evidence for (111) ferroelectricity below 50 K | Introduction p. 4 | medium |
| 25–29 | Orientation dependence of superconductivity | pp. 3, 5 | medium |
| 28, 30, 31, 44 | Pairing mechanism via polar modes | pp. 3, 4, 12 | medium |
| 32, 33 | Orientation-dependent coupling and polarity | p. 4 | medium |
| 36, 37 | SHG method | p. 5 | medium |
| 38–43 | PFM artefacts | pp. 6, 7 | high (38), medium |

Background, low priority: refs 1–24.

Incomplete or placeholder citations: none. Reference 44's title prints "Rasha" for "Rashba".

Relevant work not cited: none named. (The published version of ref. 34 is cited; the point is that its data are reused without saying so, see claims D-05 and F-03.)
