# Checklist and reference triage

## Part A: Checklist

Core cards (questions abbreviated):

- P-1 (C-AVAILABILITY 1): are the data behind the main results available? Whole paper.
- P-2 (C-AVAILABILITY 2): is the fitting and analysis reproducible? Sec. 4.1, S2, S4.
- P-3 (C-CONSISTENCY 1): same samples, durations and values everywhere? Abstract, Secs. 2, 3, 5.
- P-4 (C-CONSISTENCY 2): do quoted numbers recompute from the figures? Sec. 3, 4, Table 1.
- P-5 (C-CONSISTENCY 3): do figures show what the text says? All figures.
- P-6 (C-CONSISTENCY 4): do separate measurements show separate data? Figs. 3a and S2 (same curves; S2 is the fit example), Figs. 4-6.
- P-7 (C-CONTROLS 1): control in which the effect is absent? H2 response; degradation.
- P-8 (C-CONTROLS 3): alternatives tested by measurement? Mechanism, degradation causes.
- P-9 (C-EVIDENCE 2): independent lines of evidence for headline claims?
- P-10 (C-EVIDENCE 3): conclusions no stronger than results?
- P-11 (C-EVIDENCE 4): values beyond established limits?
- P-12 (C-PROCESSING 1): processing steps described (logistic fit, diode fit)?
- P-13 (C-PROCESSING 2): unprocessed data shown?
- P-14 (C-PROCESSING 3): results robust to fit model and bounds?
- P-15 (C-STATISTICS 1): number of independent devices stated?
- P-16 (C-STATISTICS 2): effect sizes with uncertainties?
- P-17 (C-STATISTICS 3): selection of shown devices and cycles disclosed?
- P-18 (C-STATISTICS 4): scatter consistent with the measurement?
- P-19 (C-UNCERTAINTY 1): uncertainty on reported quantities?
- P-20 (C-UNCERTAINTY 2): uncertainty carried into derived quantities (ΔφB, Rs, sensitivity)?
- P-21 (C-UNCERTAINTY 3): calibration of MFCs, temperature, SMU?

Dropped: C-CONTROLS 2 (blinding; instrumented time series with no scoring by a person) and C-EVIDENCE 1 (no tier-3 claim).

Techniques: long-term gas-sensor testing, diode parameter extraction, TOF-SIMS depth profiling, STEM/EDS. Ad hoc items written for the first three. No benchmark source was opened for them, so each is **unverified judgement**.

- P-22 (ad hoc, unverified judgement): is the response tested for recovery, response time, order of concentrations, and interferents (O2, H2O)? Secs. 2.2, 3.
- P-23 (ad hoc, unverified judgement): are J0, n, Rs, Rsh and residuals reported, and are J0 and n decorrelated (temperature dependence)? Sec. 4.1.
- P-24 (ad hoc, unverified judgement): does the SIMS comparison use a matched reference (same growth, thickness) with the dynamic range stated? Sec. 4.2.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 44 | prior Cr2O3:Mg reliability, Mg/MgO mechanism, PF leakage | Intro, 4.1, S2, 5 | matches (published: APL 124, 153504; cited as arXiv) | high |
| 26, 27 | SAW limit above 550 C | Intro | matches | medium (checked against an outside review) |
| 48 | NiGa2O4 formation | 3.1 | matches | medium |
| 28-31 | YSZ sensor window | Intro | matches | low (not resolved) |
| 51 | contact annealing of Pt/Ga2O3 | 3.2 | matches | medium (abstract) |
| 53 | fitting method | 4.1 | matches by identifier; the printed title reads "Hydrogen and Temperature Sensors", the record "diode sensors" | medium |
| 52 | fitting method | 4.1 | matches | low |
| 54, 55 | Richardson constant | 4.1 | matches | low (A* cancels in ΔφB) |
| 56 | Pt/Ni catalyst | S5 | matches | low |

Background, low priority, checked by DOI with `verify_citations.py`: 1-3, 5-11, 13, 15, 17-23, 25, 29, 30, 32-35, 37-43, 45-47 all match. Ref 20 carries an erratum (doi:10.1016/j.pmatsci.2014.10.001); no claim depends on it. Refs 4, 12, 14, 16, 24, 36, 49, 50 were not checked (no identifier extracted). Refs 49 and 50 give incomplete or odd records as printed ("MRS BULLETIN. 2004;975", "(No Title). 1980").

Incomplete citations in the text: "Fig.SX" (p. 5); "(Callahan et al., 2023)" and "(Callahan et al., 2024)" in S2 are in a different citation style from the rest.
