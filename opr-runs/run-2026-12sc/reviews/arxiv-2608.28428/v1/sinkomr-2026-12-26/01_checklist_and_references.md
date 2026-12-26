# Phase 1: Checklist and reference triage

Techniques: microwave reflectometry of a resonator; power-shift (Kerr) extraction; parametric-gain extraction of g3; Andreev-bound-state modelling; gate/flux control. Ad hoc items were written for the first three and the model.

## Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole |
| P-2 | Do reported quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Figs. 2, 3, S4, S5, Tabs. S1, S2 |
| P-3 | Is the power calibration described and its effect propagated? | C-UNCERTAINTY | Secs. main, D |
| P-4 | Is there a control where the nonlinearity should be absent? | C-CONTROLS | Fig. S4b |
| P-5 | Are ordinary alternatives to 3WM gain tested? | C-CONTROLS | Fig. 1f, S5 |
| P-6 | Are processing and fitting steps described, and robust? | C-PROCESSING | Secs. C–F |
| P-7 | Do the headline statements match specific results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree between text, figures, tables and equations? | C-CONSISTENCY | whole |
| P-9 | Do separately measured panels show separate data? | C-CONSISTENCY | Figs. 2, 3, S7 |
| P-10 | How many devices or cooldowns support each result? | C-STATISTICS | methods |
| P-11 | Does the photon-number and pump-photon formula follow input–output theory, in consistent units? (benchmark: Aspelmeyer et al., Rev. Mod. Phys. 86, 1391) | ad hoc | S2, S6 |
| P-12 | Does the Kerr convention match between Eq. 3, the fit and the quoted values? (benchmark: Sivak et al., Phys. Rev. Applied 11, 054060) | ad hoc | Eq. 3, S3 |
| P-13 | Does the gain formula used to get g3 include the signal detuning and internal loss correctly? (benchmark: Sivak et al.) | ad hoc | S4, S5 |
| P-14 | Is amplifier gain referenced to the incident signal, and is bandwidth consistent with gain–bandwidth limits? (benchmark: derivation from Sivak et al. Eq. 6) | ad hoc | Sec. E |

No core card was dropped. C-EVIDENCE item on tier-3 claims does not apply (no tier-3 claim).

## Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [21] Park 2020 | basis of Eq. 1 | p.3 | matches | high |
| [22] Metzger 2021 | basis of Eq. 1, effective use | p.3 | matches | high |
| [32] Schrade & Fatemi 2024 | basis of Eqs. 2, 3; "only discussed theoretically" | p.1, 5 | matches | high |
| [33] Tosi 2024 | dispersive Kerr term; prior experiments | p.1, 5 | matches | high |
| Supp [6] = Sivak 2019 | gain formula (S5) | p.13 | matches | high |
| Supp [7] = Aspelmeyer 2014 | pump photon number (S6) | p.13 | matches | high |
| [38] = Supp [1] Cools 2025 | n̄ formula (S2), attenuation | p.3, 12 | matches (doi:10.1088/1361-6463/added5) | high |
| [39] Abay 2014 | short-junction validity | p.3 | matches | medium |
| [35] Hao 2024, [34] Phan 2023, [36] Rousset-Zenou 2025 | prior Al-InAs paramps (4WM) | p.1 | matches | medium |
| Supp [5] Frattini thesis | Eq. S3 | p.13 | not checked (thesis) | low |

Background, low priority (records not looked up individually; none has a claim resting on it): [1]–[20], [23]–[31], [37], [40]–[45], Supp [2], [3], [4], [8], [9].

Notices: none seen on the sources opened. Incomplete citations: Supp [2] is "SPI rack website" with no address.

Relevant uncited work: none identified that a reader would require.
