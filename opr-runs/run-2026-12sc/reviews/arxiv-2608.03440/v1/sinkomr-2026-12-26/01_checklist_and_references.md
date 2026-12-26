# Checklist and reference triage

## Part A: checklist

Techniques that matter to the headline: two-tone and fast single-tone spectroscopy of a pumped Kerr resonator; Allan-deviation noise analysis with a power-law decomposition; numerical simulation of the linearized cavity. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the results available and located? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code or a repeatable description given? | C-AVAILABILITY 2 | SM |
| P-3 | Same samples, conditions and values everywhere? | C-CONSISTENCY 1 | pp.3-4, 13-19 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table I, Figs. 3, 12, 13 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3, 12, 13 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2, 3, 11 (Fig. 11 states it replots Fig. 2) |
| P-7 | Is there a control where suppression should be absent (same pump power, no lock; linear reference resonator)? | C-CONTROLS 1 | Fig. 3 |
| P-8 | Are ordinary alternatives for each interpretation measured? | C-CONTROLS 3 | pp.3-4 |
| P-9 | Do independent measurements support headline claims? | C-EVIDENCE 2 | Figs. 2, 3 |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-11 | Every processing step described? | C-PROCESSING 1 | SM VIII, XI, XIII |
| P-12 | Raw data shown for headline results? | C-PROCESSING 2 | Fig. 3 |
| P-13 | Robust to processing choices? | C-PROCESSING 3 | fits |
| P-14 | Number of independent records stated and enough for the longest tau? | C-STATISTICS 1 | Fig. 3 |
| P-15 | Effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 3, Table I |
| P-16 | Choices (operating point, tau range) disclosed? | C-STATISTICS 3 | Fig. 3 |
| P-17 | Scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-18 | Uncertainties stated and propagated? | C-UNCERTAINTY 1-2 | K_c, std, Table I |
| P-19 | Calibration (line attenuation, pump power) described? | C-UNCERTAINTY 3 | SM VII, XI |
| P-20 | Is the instrumental/fit noise contribution to the frequency record measured separately, and long records used, before a floor is identified? | ad hoc, Allan analysis; benchmark Burnett et al. 2013 [C-002] | Fig. 3c |
| P-21 | Are independent noise processes combined as variances in the model fit? | ad hoc, noise decomposition; unverified judgement (follows from linearity of Eq. 18 of the paper in S(f)) | Fig. 13 |
| P-22 | Are periodic (vibration, cryocooler) lines looked for before a power-law decomposition? | ad hoc, noise decomposition; unverified judgement | Fig. 3 |
| P-23 | Is the mode linewidth above bifurcation compared with the linearized theory, which gives the signal mode the cavity linewidth away from the level-attraction region? | ad hoc, Kerr spectroscopy; benchmark Fani Sani et al. [C-001] | Fig. 2c |
| P-24 | Is the simulation run at the measured operating point and compared with data? | ad hoc, simulation; unverified judgement | SM XII |

Dropped: C-CONTROLS 2 (blinding, randomization: not meaningful for this instrument measurement), C-EVIDENCE 1 (no tier-3 claim), C-EVIDENCE 4 (no value beyond an established limit identified).

## Part B: reference triage

| Ref | Role | Cited for | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Fani Sani et al. 2021 | theoretical basis (Bogoliubov modes, Eqs. 3, 9) | pp.2, 3, 14 | matches | none reported | high |
| [26] Burnett et al. 2013 | support for Brownian noise "commonly observed" | p.4 | matches | none reported | medium |
| [12] van Soest et al. 2023 | flip-chip platform, active locking comparison | pp.1-2 | matches | none reported | low |
| [23] Yamaji et al. 2022 | support for Eq. 3 modes | p.2 | matches | none reported | low |
| [11] Brock et al. 2020; [14] Kanhirathingal et al. 2022 | background and prior feedback | p.1 | matches | none reported | low |

Background, low priority: all other references. Records of [2], [10], [13], [15], [17], [19], [20], [21], [24], [25], [59], [64], [67] match by DOI. The rest were not checked (no identifier printed). [2] and [60] are the same work listed twice; [20] prints a DOI in place of a page number.

Placeholder citations: none found.

Relevant work not cited: passive self-stabilization of a driven resonator through its intensity-dependent resonance shift is established for optical microcavities (Carmon, Yang, Vahala 2004 [C-003], thermal nonlinearity). A reader would expect it as the closest analogue of "Kerr locking".
