# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: circuit-QED Ramsey readout of photon number (ac-Stark metrology); heterodyne detection with a linear (HEMT) amplifier; microwave photon-number calibration. Ad hoc items are written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (d_IQ, thresholds, figure of merit)? | C-AVAILABILITY | pp. 5, 19, 20 |
| P-3 | Do headline values carry uncertainties? | C-UNCERTAINTY | thresholds, W/√Hz |
| P-4 | Are calibration uncertainties carried into n_w? | C-UNCERTAINTY | App. A |
| P-5 | Is each calibration described and checked? | C-UNCERTAINTY | App. A, Fig. 7 |
| P-6 | Is there a control with the claimed effect absent (no circuit, or circuit detuned) at matched conditions? | C-CONTROLS | Fig. 11 |
| P-7 | Are analysis choices protected against expectation? | C-CONTROLS | thresholds |
| P-8 | Are ordinary alternatives (linear interference, leakage of the tone, drift) tested? | C-CONTROLS | Secs. III-V |
| P-9 | Is every processing step described (background subtraction, ten-largest-distances statistic)? | C-PROCESSING | Figs. 2a, 3c |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 3c, 12, 13 |
| P-11 | Do thresholds survive other reasonable criteria? | C-PROCESSING | Figs. 3c, 4a |
| P-12 | Is evidence for the tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE | Sec. V |
| P-13 | Is there a second independent line of evidence for headline claims? | C-EVIDENCE | protocols A and B |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. VII |
| P-15 | Do values lie beyond established limits? | C-EVIDENCE | thresholds, n_q |
| P-16 | Are values and conditions the same everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | K_aq, fits, W/√Hz |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3-5 |
| P-19 | Do panels offered as separate measurements show different data? | C-CONSISTENCY | Figs. 3c, 12a, 12b |
| P-20 | Is the number of repetitions and independent samples stated? | C-STATISTICS | protocols A, B |
| P-21 | Are effect sizes given relative to noise, not only thresholds? | C-STATISTICS | thresholds |
| P-22 | Are analysis choices (criterion, averaging time, exclusions) disclosed? | C-STATISTICS | App. C |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 3c, 4a, 5b |
| P-24 | Is sensitivity compared with the quantum limit of a phase-preserving linear receiver for the same integration time and mode? | ad hoc; Caves, Phys. Rev. D 26, 1817 (1982) as restated in arXiv:1208.5174 [C-010] | Sec. V |
| P-25 | Is detection declared at a stated signal-to-noise against the measured scatter of the noise floor? | ad hoc; Lamoreaux et al., Phys. Rev. D 88, 035020 (2013) [C-009] | Figs. 3c, 4a, 5b |
| P-26 | Is the intracavity photon number calibrated in situ, for example from the ac-Stark shift? | ad hoc; Schuster et al., Phys. Rev. Lett. 94, 123602 (2005) [C-011] | App. A |
| P-27 | Is the cross-Kerr shift per photon consistent with the self-Kerr, coupling and detuning? | ad hoc; Ref. [24] relation χ = −2K g²/Δ² [C-002] | p. 3 |
| P-28 | Are claims for searches of weak cosmic signals limited by the signal's coherence time? | ad hoc; Lamoreaux et al. (2013) [C-009] | pp. 2, 7 |

## Part B: reference triage

Record checks were run with `verify_citations.py` on records looked up by DOI or arXiv id (the paper prints no identifiers).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Chang 2022 | theoretical basis of the Kerr-interferometry idea | pp. 1, 7 | matches | none found | high |
| [24] Théry 2024 | device, K, field resilience | pp. 1, 3, 7, 9 | matches | none found | high |
| [28] Günzler 2025 | grAl above 1 T | p. 7 | matches (10.1038/s41467-025-65528-y) | none found | medium |
| [29] Zapata 2024 | field-resilient amplification | p. 7 | matches | none found | medium |
| [31] Cottet and Kontos, unpublished | wide-band range; protocol theory | pp. 4, 6, 7 | not found (unpublished) | not checked | high |
| [32] Balembois 2024 | sensitivity benchmark | p. 6 | matches | none found | high |
| [33] Dixit 2021 | sensitivity benchmark, TWPA, field constraint | pp. 6, 7 | matches | none found | high |
| [25] Maleeva 2018 | self-Kerr formula | p. 3 | matches | none found | medium |
| [35] Cottet 2020 | dephasing analogy | p. 7 | matches | none found | medium |

Other references, background and low priority: [1], [2], [3], [5]-[9], [11]-[23], [26], [27], [30], [34], [36]-[40]. Mismatches among those: [10] as printed ("P. Sikivie, Physics Lett. 289, 2105 (1983)") does not match the haloscope paper, Phys. Rev. Lett. 51, 1415 (1983); [30] repeats [3]; [1] is dated 2015 and its arXiv record 2014 (preprint year, not an error); [39] is printed under an individual first author and registered under a collaboration. [2], [5]-[9], [16], [18], [23], [36] were not checked.

- **Incomplete or placeholder citations:** [31] is "unpublished".
- **Relevant work not cited:** Lamoreaux et al., Phys. Rev. D 88, 035020 (2013), which compares linear and photon-counting detection for axion searches and states the quantum limit the paper's claim would need to beat [C-009].
