# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: pulsed-field extraction magnetometry, critical-end-point identification, pulsed-field magnetotransport with Hall decomposition, Shubnikov-de Haas analysis, Fermi-liquid exponent fitting. Ad hoc items cover the last four and magnetometry.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available, or the analysis described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry stated uncertainties, carried into derived values? | C-UNCERTAINTY | endpoint T and H, MR, F, β, ρ^A |
| P-3 | Is calibration of M, ρ and temperature described? | C-UNCERTAINTY | methods |
| P-4 | Is there a control where each effect should be absent, and are ordinary alternatives measured? | C-CONTROLS | ρ^A, ξ, β |
| P-5 | Is every processing step described and robust to reasonable choices? | C-PROCESSING | FFT windows, background, fits |
| P-6 | Does evidence match the size of each tier-3 claim? | C-EVIDENCE | novelty, topology, fluctuations |
| P-7 | Do values agree between abstract, text, figures, appendix and listing? | C-CONSISTENCY | whole paper |
| P-8 | Do quoted derived numbers follow from their inputs? | C-CONSISTENCY | S, carrier density, MR, β |
| P-9 | Is the number of samples and devices stated? | C-STATISTICS | methods |
| P-10 | Does each phase boundary have a stated criterion, up/down sweeps and hysteresis? | ad hoc (unverified judgement) | Figs. 1, 2, 7 |
| P-11 | Is the sample temperature during the pulse controlled or bounded (magnetocaloric, eddy currents)? | ad hoc (unverified judgement) | Figs. 1 to 6 |
| P-12 | Is the Hall anomaly analysed as a conductivity, separating the ρxx step from σxy? | ad hoc; tensor inversion, paper Eq. 9 | Figs. 3 to 5, 8 |
| P-13 | Are the Landau-index convention, spin factor and 3D phase offset justified before a Berry phase is read off? | ad hoc; Fominykh et al., arXiv:2601.09560 [C-008]; Xiang et al., arXiv:1501.03240 [C-009] | Fig. 6, Table II |
| P-14 | Is a Fermi-liquid exponent fitted in a low-temperature window with magnetoresistance separated? | ad hoc (unverified judgement) | Fig. 3c |

No core card was dropped. The protection-against-expectation item (blinding, randomization) does not apply to this kind of measurement.

## Part B: Reference triage

Record checks were run on the entries with identifiers found for this review (refs. 1, 2, 6, 7, 20-26, 29, 37, 38, 41); all matched, with no retraction or correction reported. The Crossref record for ref. 30 is doi:10.1016/j.jallcom.2005.04.087 (pages 169-172).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 26 | theoretical basis; predicted endpoint | p. 2-4, Appendix | matches | high |
| 30 | prior high-field magnetization; never cited in the text | list only | matches (DOI above) | high |
| 20 | sole support for the 4.2 K, 55 T comparison | p. 4 | matches | high |
| 23 | source for ρ^A form and prior AHE | p. 5-7 | matches | high |
| 24, 25 | support for quantum-critical scaling and fluctuation statements | p. 4, 9 | match | medium |
| 37 | comparison for fluctuations; negative MR | p. 4, 9 | matches | medium |
| 21, 22 | transport background | p. 2, 4 | match | low |

Other references (1-19, 27-29, 31-36, 38-41) are background or method, low priority.

Citation problems seen in the reference list and text:

- [5], [9], [14] are one paper; [8] and [19] are one paper; [16] and [24] are one paper.
- [26] gives the first author as "N. L" (the record reads the family name "L" too, so this is as deposited).
- [30], [31], [32] appear in the list with no citation found in the text.
- [12] (Syozi 1951, kagome lattice statistics) is cited for magnetic orders and spin textures of RMn6Sn6.

Relevant work not used where a reader would expect it: ref. 30 for the earlier observation of the 45 T transition (stated by ref. 26) [C-001]; Demkó et al., Phys. Rev. Lett. 101, 037206 (2008) [C-002], for a field-induced critical end point at higher temperature.
