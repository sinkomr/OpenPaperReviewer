# Checklist and reference triage

## A. Checklist

Techniques behind the headline: low-temperature VNA transmission spectroscopy of a magnon-photon hybrid (ad hoc items P-13 to P-17); mumax3 simulation (supporting only; no separate items).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 5 |
| P-2 | Do quoted quantities carry uncertainties? | C-UNCERTAINTY | g, gamma, C, fr, Q |
| P-3 | Are uncertainties and calibrations propagated? | C-UNCERTAINTY | Eq. (1) |
| P-4 | Is there a control where the effect is absent? | C-CONTROLS | bare resonator, 90 deg |
| P-5 | Are ordinary alternatives tested, not only argued? | C-CONTROLS | +/-25 deg, g increase |
| P-6 | Is every step from raw data to quoted value described? | C-PROCESSING | g extraction |
| P-7 | Do features survive processing choices? | C-PROCESSING | fits |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, title |
| P-9 | Are the same values used everywhere, and do they recompute? | C-CONSISTENCY | g, C, fields |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-11 | Are separate panels separate data? | C-CONSISTENCY | Figs. 3, 4 |
| P-12 | Are device numbers and data selection stated? | C-STATISTICS | devices |
| P-13 | Is the magnon linewidth measured under the conditions of the experiment, with its width convention stated? | ad hoc; benchmark C-002 | p. 2 |
| P-14 | Is the strong-coupling criterion g > kappa, gamma applied with consistent half widths? | ad hoc; benchmark C-008 | p. 2 |
| P-15 | Are g and the linewidths obtained by fitting the data to an input-output model? | ad hoc; benchmark C-002 | pp. 2-4 |
| P-16 | For two ensembles on one mode, is the sqrt(sum of g^2) enhancement tested? | ad hoc; benchmark C-004 | p. 3 |
| P-17 | Is the angle dependence compared with the geometric coupling factor and shape anisotropy? | ad hoc; benchmark C-002 | Fig. 3 |

Core items dropped: blinding and randomization (physical sweep measurement).

## B. Reference triage

Record check by identifier lookup (scripts/verify_citations.py); identifiers were supplied by the reviewer because the list mostly gives none.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [3] Zhang 2014 | strong-coupling background | p. 1 | matches | medium (criterion) |
| [11] Li 2019 | basis of the device design | pp. 1-2 | matches | high |
| [12] Hou and Liu 2019 | resonator design | p. 1 | matches | medium |
| [20] Zhang 2015 | dark-mode analogue, comparison | pp. 1, 4 | matches | high |
| [21] Li 2022 | prior two-resonator work | p. 1 | matches | medium |
| [22] Song 2025 | prior two-resonator work | p. 1 | matches | medium |
| [23] Pishehvar 2025 | prior bias-coil experiment | p. 1 | matches | medium |
| [25] Aharoni 1998 | justifies shortened simulation | Fig. 1 caption | matches | medium |
| [28], [29] | cooperativity formula | Eq. (1) | [28] is [15]; matches | low |

Background, low priority, records matching: [1], [2], [4]-[10], [13]-[18], [24], [26], [27], [29]. [19] not checked (the paper gives no identifier, and the DOI the reviewer tried belongs to another work, so it was dropped). No notices were reported by the lookup.

Incomplete citations: none; [28] repeats [15]. No specific uncited work is named as required; [11] already reports the single-stripe coupling, its angle dependence and its linewidth for a closely similar device.
