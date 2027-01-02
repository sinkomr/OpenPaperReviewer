# Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: rf reflectometry with a lumped-element resonator (items written), dc lock-in transport (no separate items), circuit simulation (covered under reflectometry).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | Sec. VIII |
| P-2 | Do derived values carry uncertainties and a stated route? | C-UNCERTAINTY | R_diss, L_spiral, C_parasitic, ΔC |
| P-3 | Are calibrations described (frequency mapping, V_rf–G, bias offset)? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | capacitive shift, CdTe loss |
| P-5 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | Sec. V |
| P-6 | Is every processing step, including offsets, described? | C-PROCESSING | Figs. 3, 4c, 8c, 8f |
| P-7 | Is each conclusion traceable to a result at the same strength? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are plotted or quoted values consistent with established limits? | C-EVIDENCE | L_spiral, capacitance, band offset |
| P-9 | Do values agree across text, figures and appendices? | C-CONSISTENCY | throughout |
| P-10 | Is the number of devices per claim stated and sufficient? | C-STATISTICS | three devices, one per function |
| P-11 | Does scatter match the stated measurement? | C-STATISTICS | Figs. 2–5 |
| P-12 | Does the circuit model reproduce measured resonance frequency, width and depth, not only a depth change? | ad hoc, reflectometry [Vigneau et al., doi:10.1063/5.0088229] | Figs. 2, 5, 7 |
| P-13 | Is sensitivity (SNR at a stated integration time, or capacitance noise) measured? | ad hoc, reflectometry [Razmadze et al., arXiv:1902.00789; Aghaee et al., arXiv:2401.09549] | Sec. III, V |
| P-14 | Is rf excitation power stated and shown not to broaden features? | ad hoc, reflectometry (unverified judgement) | Fig. 3 |
| P-15 | Is a speed comparison made at equal signal-to-noise? | ad hoc, reflectometry (unverified judgement) | Fig. 3 |
| P-16 | Is a capacitive signal separated from gate-lead and substrate capacitance? | ad hoc, reflectometry (unverified judgement) | Fig. 5e–h |

Dropped core-card items: protection against expectation (blinding, randomization) does not apply to an instrument demonstration; effect sizes against significance thresholds does not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 | support for "superior to InAs and InSb" | Sec. I | not checked by DOI (constructed DOI not in registry); arXiv:2406.11211 matches | none seen | medium |
| 23 (with 22) | source of the Majorana field range | Sec. I, IV | arXiv records found and opened | none seen | medium |
| 29 | benchmark for the ~20 dB dip | Sec. III | matches | none reported | high |
| 33 | basis for "sufficient for parity readout" | Sec. V | matches (registry lists the consortium as first author) | none reported | high |
| 34 | data deposit | Sec. VIII | opened on Zenodo | none | high |
| 20 | growth details | Appendix A | not checked | — | low |

Background, low priority: refs. 1–19, 22, 24–28, 30–32. Records with a DOI that was looked up matched for 1–7, 9–11, 16, 17, 19, 24–32 (31: title contains markup; compare by hand: same work). Ref. 15: constructed DOI not found in the registry, not checked further. Refs. 8, 12–14, 18, 20, 22, 23 not looked up by DOI. No notice was reported on any record looked up.

- Incomplete citation: ref. 18 has no volume or article number.
- Uncited work: none named.
