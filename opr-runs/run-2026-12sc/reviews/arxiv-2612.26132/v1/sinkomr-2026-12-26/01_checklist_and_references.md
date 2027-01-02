# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: TRARPES (energy/time evolution, EDC fitting), coherent-phonon analysis, relaxation-time fitting, equilibrium laser ARPES. Ad hoc items are written for the first three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | all |
| P-2 | Do derived numbers (gap, Fc, lifetimes, frequencies) carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control in which the long-delay effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | p. 4 |
| P-4 | Are fitting, alignment and integration steps described well enough to repeat, and robust? | C-PROCESSING | Figs. 2–4, Supp. I–II |
| P-5 | Is the evidence proportional to each conclusion in abstract and summary? | C-EVIDENCE | abstract, p. 5 |
| P-6 | Are values and thresholds the same across text, figures and supplement? | C-CONSISTENCY | all |
| P-7 | Is the number of independent samples and cleaves stated? | C-STATISTICS | methods |
| P-8 | Is the energy reference under pumping (surface photovoltage, space charge) fixed independently at each delay, and are negative-delay references fluence independent? | ad hoc; benchmark: the paper's own Supp. I logic, no outside source (unverified judgement) | Fig. 3 |
| P-9 | Is a gap "closing" distinguished from loss of spectral weight or of population of one of the two features? | ad hoc; unverified judgement | Figs. 2, 3 |
| P-10 | Are electronic and lattice mechanisms of gap melting separated by timescale with sufficient resolution? | ad hoc; Hellmann 2012 [C-001] | p. 3–4 |
| P-11 | Is a long-lived state separated from lattice heating and cumulative excitation? | ad hoc; Maklar 2023 [C-006], which raises temperature so the sample relaxes between pulses | p. 4 |
| P-12 | Are fitted lifetimes well constrained by the measured delay range? | ad hoc; unverified judgement | Fig. 4(d,e) |

No core card was dropped. C-STATISTICS significance testing does not apply beyond sample size and uncertainties.

## Part B: Reference triage

Record check: all 45 references looked up with verify_citations.py; all match. Notices returned: correction notices on [1], [13], [18], [22].

| Ref | Role | Where | Record | Notice | Priority |
|---|---|---|---|---|---|
| [36] Hellmann 2012 | support for e-ph-driven CDW in bulk 1T-TaS2 | p. 4 | matches | none | high |
| [22] Almoalem 2024 | charge transfer | p. 2 | matches | correction | high |
| [29] Date 2026 | work functions, T termination | p. 2 | matches | none | high |
| [30] Nakashizu 1984 | Raman phonon frequencies | p. 3 | matches | none | medium |
| [31] Bang 2024 | Raman phonon frequencies | p. 3 | matches | none | medium |
| [32] Maklar 2023 | A1g mode assignment | p. 3 | matches | none | medium |
| [19] Stojchevska 2014 | hidden state, lifetime | pp. 1, 4 | matches | none | medium |
| [43] Vaskivskyi 2015 | heating accelerates recovery | p. 4 | matches | none | medium |
| [20] Stahl 2020 | stacking reconstruction | p. 4 | matches | none | medium |
| [21] Ma 2016 | hidden state, stacking | pp. 1, 4 | matches | none | medium |
| [25] Nayak 2023 | near-EF feature on T termination | p. 2 | matches | none | medium |

Background, low priority (all records match): [1]–[18] except those above, [23], [24], [26]–[28], [33]–[35], [37]–[42], [44], [45]. Correction notices among them: [1], [13], [18]; no claim examined here depends on the corrected content as far as the records show.

Incomplete or placeholder citations: none found. Uncited work: a source on the equilibrium low-temperature spectrum of bulk 1T-TaS2 (flat band near −0.2 eV; Wang et al. 2020 [C-011]) bears on the S10 benchmark.
