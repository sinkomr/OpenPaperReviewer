# Checklist and reference triage

## Part A: Checklist

Techniques: resonance Raman spectroscopy and mapping; polarized Raman; overtone analysis; model conversion to BLA; PL; DGU/AFM. Ad hoc items written for resonance Raman, the BLA conversion, and confinement synthesis.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties including systematics? | C-UNCERTAINTY | 1875 cm−1, BLA, PL limit |
| P-3 | Is the frequency calibration and resolution stated? | C-UNCERTAINTY | Raman |
| P-4 | Are there controls without BNNTs or without precursor? | C-CONTROLS | synthesis |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | near-ideal claims |
| P-6 | Are fitting, background and selection steps described? | C-PROCESSING | Figs. 3, 4, S.9 |
| P-7 | Is evidence in proportion to tier-3 claims, with independent methods? | C-EVIDENCE | headline claims |
| P-8 | Do text, tables and figures agree? | C-CONSISTENCY | Figs. 4, S.7; Tables |
| P-9 | What is the independent unit among the 245, and how many samples? | C-STATISTICS | Fig. 4a |
| P-10 | Are distribution widths compared with the same statistic and selection? | C-STATISTICS | Fig. 4a |
| P-11 | Is the distribution checked at more than one excitation energy, given resonance widths of order 0.1 eV [C-003]? | ad hoc (resonance Raman) | Fig. 4a |
| P-12 | Is a universal-trend test able to distinguish perturbed from unperturbed chains [C-001]? | ad hoc (overtones) | Fig. 4c |
| P-13 | Is the model conversion to BLA tested against the gap it assumes [C-004]? | ad hoc (BLA) | SI S.5 |
| P-14 | Is encapsulation shown by a location-sensitive method (e.g. TEM) or by controls? Unverified judgement. | ad hoc (confinement synthesis) | Fig. 2 |

All core cards apply; none dropped.

## Part B: Reference triage

Record check: the 62 list entries with a DOI were run through `verify_citations.py`: 61 matched, 1 lookup failed (ref. 59, HTTP 429; not checked). One notice was reported: ref. 14 carries a 2023 correction (doi:10.1039/d3cp90191b), which could not be opened (seen in the Phase 7 re-run). Ref. 59 matched in that re-run. Entries without a DOI (e.g. ref. 23) not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [36] Lechner 2025 | sole basis of the anharmonicity test | p. 5, Fig. 4c | matches | high |
| [34] Martinati 2022 | frequency-gap relation behind gap and BLA | p. 6, SI S.5 | matches | high |
| [14] Ramberger 2021 | free and confined BLA benchmark | pp. 5-6, Table S.4 | matches | high |
| [16] Mostaani 2016 | free-chain BLA benchmark | p. 6, Table S.4 | matches | high |
| [15] Romanin 2021 | free and "screened" benchmark | p. 6, Table S.4 | matches | high |
| [7] Tschannen 2020 | cross-section statement | p. 2 | matches | medium |
| [6] Milani 2009 | Hückel model | SI S.5 | matches | medium (not read; model reproduced numerically from the SI equations) |
| [18], [24] molecular series | bounds and extrapolations | p. 5, Fig. 4b | matches | medium (not read) |
| [60] Heeg 2018 | cos^4 and resonance | p. 4 | matches | medium (not read) |
| [61] Zirzlmeier 2020 | dark-state energies | p. 7 | matches | medium (not read) |

All other references: background, low priority; no record mismatch reported.

- Incomplete citations: the carbyne@CNT distribution of Fig. 4a has no reference or methods description.
- Uncited relevant work: none named.
