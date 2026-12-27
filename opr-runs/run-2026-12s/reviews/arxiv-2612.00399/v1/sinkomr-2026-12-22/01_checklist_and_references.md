# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: cryogenic film deposition, SQUID noise measurement (white and 1/f), time-domain and frequency-domain transport. Ad hoc items were written for SQUID noise metrology and for thermal/bandwidth characterisation. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties and a described calibration? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control in which each effect should be absent (current state, non-NDR bias, no heating)? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are processing steps (conversion to flux noise, extraction frequency) described? | C-PROCESSING | Figs. 2, 3 |
| P-5 | Is each conclusion no stronger than its evidence, and are values beyond established limits discussed? | C-EVIDENCE | abstract, summary |
| P-6 | Do abstract, text, captions and figures give the same values? | C-CONSISTENCY | all |
| P-7 | Are sample numbers, selection and yield stated? | C-STATISTICS | Figs. 2, 3 |
| P-8 | Is the flux-to-output transfer function calibrated at the frequency where noise is quoted? Benchmark: the paper's own statement on p. 5 and Fig. 4f. | ad hoc (SQUID noise) | Figs. 2, 4 |
| P-9 | Is low-frequency noise separated into flux and critical-current parts (bias reversal, or dependence on transfer function)? Benchmark: Koch et al. 2007 and Faoro and Ioffe 2008 discuss flux versus critical-current noise. | ad hoc (SQUID noise) | Fig. 3 |
| P-10 | Are comparisons with literature made between like quantities (device type, PSD convention, temperature)? Benchmark: Bylander et al. 2011. | ad hoc (SQUID noise) | Fig. 3c |
| P-11 | Do the time-domain thermal time constant and the frequency roll-off agree? Judgement from the single-pole relation f = 1/(2πτ). | ad hoc (bandwidth), unverified judgement | Fig. 4 |
| P-12 | Is self-heating modelled or bounded against established weak-link thermal models? Benchmark: Hazra et al. 2010. | ad hoc (self-heating) | p. 4–5 |

## Part B: Reference triage

Record check by `verify_citations.py` with DOIs or arXiv ids that the reviewer supplied (the paper prints few identifiers).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 Vasyukov 2013 | prior nSOT performance; comparison points | p. 2, 4 | matches | none found | high |
| 6 Anahory 2020 | source of 42 nΦ0; fabrication protocol; shunt | p. 1–4 | matches | none found | high |
| 29 Sendelbach 2008 | literature 1 Hz value | Fig. 3c | matches | none found | high |
| 30 Bylander 2011 | literature 1 Hz value | Fig. 3c | matches | none found | high |
| 31 Anton 2013 | literature 1 Hz value | Fig. 3c | matches | none found | high |
| 32 Zakosarenko 2024 | literature 1 Hz value | Fig. 3c | not checked by script | none found | high |
| 34 Faoro and Ioffe 2008 | theoretical picture | p. 3 | matches | none found | high |
| 23 Patterson 2025, 25 Zhang 2026 | prior nSOT field sensitivities | p. 1 | matches | none found | medium |
| 39 Steinbach 2001 | basis of current-bias argument | p. 4 | matches | none found | medium |
| 40 Gubankov 1972 | heating origin | p. 5 | not checked | not checked | low |
| 28 Belevtsev 1981 | warm-up rate | p. 2 | not checked | not checked | low |
| 26, 27 | planar comparison points | Fig. 2f | 26 matches; 27 not checked | none found | low |
| 38 Finkler 2012, 41 Levenson-Falk 2016 | RCSJ model; dispersive readout | p. 4, 5 | 41 matches | none found | low |

Background, low priority: refs 1–3, 5, 7–22, 24, 33, 35–37. All checked identifiers match; ref 21 carries a correction (doi:10.1038/s41567-024-02689-5) on which no claim leans; refs 1, 2 not checked.

Incomplete citations: ref 40 lacks title-page details typical of the journal; ref 37's title carries LaTeX markup.

Relevant work not cited: Hazra, Pascal, Courtois and Gupta, Phys. Rev. B 82, 184530 (2010), arXiv:1009.2829, a thermal model of hysteresis in weak-link µ-SQUIDs; a reader would expect it where self-heating hysteresis is discussed.
