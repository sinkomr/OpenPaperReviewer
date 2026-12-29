# 01 Checklist and reference triage

## Part A: checklist

All seven core cards apply. Techniques: CVD growth, SEM-EDS, ToF-SIMS, AFM, Raman (incl. angle-resolved polarized), low-temperature PL, KPFM, two-terminal/back-gated transport, DFT phonons. Ad hoc items are written for EDS, polarized Raman, disorder Raman, FET transport and DFT phonons.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper (no statement) |
| P-2 | Do headline quantities carry uncertainties that include sample-to-sample and systematic terms? | C-UNCERTAINTY | Figs. 1e, 5, 8 |
| P-3 | Is there a comparison where the effect should be absent (V-free CVD MoS2; reference in each measurement)? | C-CONTROLS | Raman, PL, maps, transport |
| P-4 | Is each processing step described and are windows/backgrounds robust? | C-PROCESSING | SI S2, S3 |
| P-5 | Does the evidence match the strength of the wording ("strong evidence", "increasingly pronounced")? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do values agree between text, figures, captions and SI? | C-CONSISTENCY | all |
| P-7 | How many flakes/devices per result, and how were representatives chosen? | C-STATISTICS | Figs. 2-8 |
| P-8 | Is the Mo Lα / S Kα overlap deconvolution and the low-voltage V K quantification described? | ad hoc (Newbury & Ritchie, doi:10.1007/s10853-014-8685-2) | Fig. 1e |
| P-9 | Are polarization artefacts (waveplate retardance, drift, 0°/180° repeat, isotropic reference) excluded before assigning anisotropy? | ad hoc (Liu et al. 2024, doi:10.1021/acs.jpcc.4c07013) | Figs. 3, 4 |
| P-10 | Are peak frequencies from fits that separate overlapping components? | ad hoc (unverified judgement) | Fig. 2a |
| P-11 | Is disorder judged from LA(M) intensity relative to first-order bands? | ad hoc (Mignuzzi et al., doi:10.1103/PhysRevB.91.195411) | Fig. 2a |
| P-12 | Are gate leakage, hysteresis and several devices reported? | ad hoc (Cheng et al., arXiv:2203.16759) | Fig. 8, S8, S9 |
| P-13 | Are end-member (x = 0, 1) calculations given to calibrate the alloy phonon results? | ad hoc (unverified judgement) | Fig. 2b,c |

## Part B: reference triage

Record check: DOIs were run through verify_citations.py (30 records: 29 match; ref 6 differs only in year, record 2025 vs cited 2026, vol. 10). No correction or retraction notice was reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 Zou 2021 | V1 assignment; V concentration range | p.2, p.4 | matches | high |
| 5 Zheng 2023 | V2, V3 peaks; acceptor V; B-exciton share | p.4, 7, 11 | matches | high |
| 9 Miao 2024 | morphology mechanism | p.2, p.13 | matches | high |
| 14 Li 2019 | VS2 Raman frequencies | p.4 | matches | high |
| 13 Wang 2021 | VS2 Raman frequencies | p.4 | not checked (no DOI given) | high |
| 22 Liu 2024 | polarization extinction in set-up | p.6 | matches | high |
| 12 Mignuzzi 2015 | LA(M) disorder band | p.3 | matches | medium |
| 4 Li 2021, 7 Huang 2026 | PL suppression with V | p.7 | match | medium |
| 15 Lee 2010 | size of thickness shifts | p.4 | matches | medium |

Background, low priority: 1, 2, 6, 8, 10, 11, 16-21, 23-42. Records without DOI (13, 16, 17, 20, 23, 26, 28, 29, 32, 34, 40, 41) were not checked, except 16 (found, doi:10.1039/d4qm00494a).

Placeholder citations: none seen.

Uncited work a reader would expect: none named.
