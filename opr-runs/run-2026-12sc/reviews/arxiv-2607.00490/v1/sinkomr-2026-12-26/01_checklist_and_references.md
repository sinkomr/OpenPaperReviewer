# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 (blinding/randomization, not applicable to a model-validation chip) and C-STATISTICS 2-3 as significance-test items (no statistical tests are used).

Techniques with ad hoc items: conformal-mapping and coupled-line modelling; cryogenic notch-resonator measurement; flip-chip spacing metrology and kinetic inductance.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 10-12 and Table II available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the model given completely enough to reimplement and reproduce Table II? | C-AVAILABILITY 2 | Sec. II |
| P-3 | Do f_r, Q_c, h_s carry uncertainties? | C-UNCERTAINTY 1 | Secs. III-IV |
| P-4 | Are h_s, ε_r, λ uncertainties carried into predictions? | C-UNCERTAINTY 2 | Figs. 11-12 |
| P-5 | Is there a comparison that isolates the model's own error from other effects? | C-CONTROLS 1 | Sec. IV |
| P-6 | Are alternative causes of model-measurement differences tested? | C-CONTROLS 3 | Sec. IV |
| P-7 | Is the fit procedure and raw data shown? | C-PROCESSING 1-2 | Fig. 10 |
| P-8 | Does each conclusion match a result in scope and strength? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-9 | Do independent lines support headline claims? | C-EVIDENCE 2 | Secs. III-IV |
| P-10 | Are values consistent across text, table and figures, and recomputable? | C-CONSISTENCY 1-3 | whole paper |
| P-11 | How many chips, cooldowns, resonators? | C-STATISTICS 1 | Sec. IV |
| P-12 | Do the analytic CPW formulas reduce to the established limits (normalisation of Z, ε_r factor)? Benchmark: Göppl et al., arXiv:0807.4094 | ad hoc | Sec. II |
| P-13 | Are even and odd phase velocities treated, when they differ, in the coupled-line network? Benchmark: Besedin and Menushenkov, arXiv:1710.01998 (states the equal-velocity condition) | ad hoc | Eq. (2) |
| P-14 | Is the notch fit done with a complex coupling Q (asymmetry)? Benchmark: Probst et al., arXiv:1410.3365; Khalil et al., arXiv:1108.3117 | ad hoc | Eq. (38) |
| P-15 | Is inter-chip spacing and tilt measured and used per resonator? Benchmark: Norris et al., arXiv:2307.00046 | ad hoc | Fig. 12 |
| P-16 | Is kinetic inductance included before comparing with cryogenic data? Benchmark: Li et al., arXiv:2305.05502 | ad hoc | Sec. IV |

## Part B: Reference triage

All 32 records were looked up by DOI (found through a Crossref title search) with `verify_citations.py`: all match, no notices reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Norris 2024 | fabrication process; tolerance comparison | Secs. IV, IV-B | matches | high |
| [14] Besedin 2018 | prior planar model; novelty | Sec. I | matches | high |
| [15] Li 2023 | prior flip-chip method; novelty and benchmark | Secs. I, III-B | matches | high |
| [17] Jensen 2007 | basis of Eq. (2) | Sec. II-A | matches | high |
| [18]-[22] Veyres, Cheng, Cheng and Robertson, Wang and Okoro, Bedair and Wolff | basis of conformal-mapping formulas | Sec. II | match | medium |
| [23] Krupka 2006 | value of ε_r | Sec. III | matches | medium |
| [24] Probst 2015 | fit function | Secs. III-B, IV-B | matches | medium |
| [27] Lei 2020 | indium bump size | Sec. III-B | matches | low |
| [29] Khalil 2012 | asymmetry factor | Sec. IV-B | matches | low |
| [31] Gubin 2005, [32] Pinto 2018 | penetration depth | Sec. IV-B | match | medium |

Background, low priority, records match: [1]-[6], [8]-[13], [16], [25], [26], [28], [30].

Incomplete or placeholder citations: none. Relevant uncited work: none that a finding depends on.
