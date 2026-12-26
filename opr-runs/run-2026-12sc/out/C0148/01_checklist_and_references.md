# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is every item the text relies on present? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values carry uncertainties whose origin is stated and that allow for correlated samples? | C-UNCERTAINTY | slope, r, roll-off, r_c |
| P-3 | Is there a control or null that separates the proposed cause from others (e.g. spectroscopy during excursions with and without dephasing)? | C-CONTROLS | Secs. III, IV |
| P-4 | Are exclusion, background and fit choices stated, and do conclusions survive changing them? | C-PROCESSING | outliers, ReLU fit, peak fits |
| P-5 | Is the evidence in proportion to each claim (number of events, qubits, datasets)? | C-EVIDENCE | causal claims |
| P-6 | Do text, captions, tables and figures agree? | C-CONSISTENCY | whole paper |
| P-7 | Are statistical tests and counts appropriate for autocorrelated time series? | C-STATISTICS | Sec. II, App. C, D |
| P-8 | CPMG noise spectroscopy: are relaxation and pulse errors removed, the filter approximation valid, and the Gaussian-stationary assumption checked? | ad hoc (Bylander et al. [30]; Bland et al. [14]) | Fig. 3, App. E, F |
| P-9 | Thermal-photon noise: is the excess compared with the readout linewidth of the same qubit and with a thermal-photon model? | ad hoc (Bland et al. [14]) | Sec. III |
| P-10 | TLS spectroscopy: is an excursion attributed to a TLS only when a resonance is tracked in frequency and time, with fitted coupling and linewidth? | ad hoc (Klimov et al. [20]; Carroll et al. [17]) | Sec. IV |
| P-11 | TLS-induced dephasing: is the mechanism (longitudinal coupling or interaction with a thermal fluctuator) and its size established? | ad hoc (Schlör et al. [21]; Müller et al. [24]) | Secs. III, IV |
| P-12 | Is the location of a TLS inferred from a measurement that constrains position (field tuning, participation)? | ad hoc (Lisenfeld et al. [47]) | Sec. IV |

No core card was dropped. Ad hoc items were written for CPMG noise spectroscopy, AC-Stark TLS spectroscopy and TLS physics.

## Part B: Reference triage

The reference list gives no DOIs. Identifiers below were found in this run and checked with the record lookup.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] | basis of devices; thermal-photon noise outside excursions; Ta-on-Si performance | pp. 1, 2, 3, 6, 8 | matches | none found | high |
| [21] | dephasing from TLS; prior T1-dephasing correlation | pp. 1, 3, 4 | matches | none found | high |
| [17] | AC-Stark method; TLS diffusion | pp. 1, 3, 4, 16 | matches | none found | high |
| [24] | non-Gaussian noise implies few fluctuators | pp. 1, 4 | matches | none found | medium |
| [47] | location of strongly coupled TLS | p. 6 | checked against arXiv:2511.05365 | none found | high |
| [18] | prior fluctuation studies | pp. 1, 3, 4 | matches | publisher correction (doi:10.1038/s41534-019-0178-3) | medium |
| [20] | TLS diffusion | pp. 1, 3, 4 | matches | none found | medium |
| [43] | photon noise causes dephasing only | p. 4 | matches | none found | low |

Background, low priority: [19], [29], [33], [39] records match. [1]-[13], [15], [16], [22], [23], [25]-[28], [30]-[32], [34]-[38], [40]-[42], [44]-[46], [48]-[52] have no identifier in the paper and were not checked.

Incomplete citations: none seen; [40] is given with a DOI fragment in place of a page. Relevant uncited work: none named.
