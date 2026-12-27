# 01 Checklist and reference triage

## Part A: checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code obtainable? | C-AVAILABILITY | p.24 |
| P-2 | Do headline numbers carry uncertainties that include model assumptions? | C-UNCERTAINTY | Ec, Pr, STEM offsets |
| P-3 | Is there a control where switching should be absent (bare SiO2 at switching voltages, unpoled STEM region, non-ferroelectric PFM sample)? | C-CONTROLS | Figs. 1, 2 |
| P-4 | Are ordinary alternatives (leakage, trapping, ionic motion, electrostatics) tested by measurement? | C-CONTROLS | Figs. 2–5 |
| P-5 | Is each processing step described and does the result survive it (Wiener filter, column fitting, PUND subtraction, arrow scaling)? | C-PROCESSING | Figs. 1, 2 |
| P-6 | Is the evidence strong enough for tier-3 claims, from independent methods? | C-EVIDENCE | abstract |
| P-7 | Do any values exceed physical limits (charge through a series dielectric, strain)? | C-EVIDENCE | Figs. 2e, 4, S14, S20 |
| P-8 | Do figures, text and supplement agree, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-9 | What is the number of independent samples, devices and images? | C-STATISTICS | all |
| P-10 | Does the scatter fit the method, and are chosen points representative? | C-STATISTICS | S20f, Fig. 1e |
| P-11 | PUND: is the switched charge compatible with the stack's capacitance and SiO2 breakdown field, and symmetric between branches? Benchmark: electrostatics; leaky dielectrics can mimic ferroelectric responses (Filgueira e Silva et al., arXiv:2410.16084). | ad hoc (PUND) | Figs. 2, 4, S19–S21 |
| P-12 | PFM: are electrostatic, charge-injection and ionic origins of loops and domains excluded? Benchmark: Balke et al., ACS Nano 9, 6484 (2015), doi:10.1021/acsnano.5b02227. | ad hoc (PFM) | Fig. 2a, S14 |
| P-13 | STEM: are picometre offsets tested against specimen tilt, filtering and repeat images? Benchmark: unverified judgement. | ad hoc (STEM) | Fig. 1, S5–S8 |
| P-14 | DFT: is the polar structure compared with competing phases (β′, α) and tested for dynamical stability? Benchmark: unverified judgement. | ad hoc (DFT) | Fig. 1b, S9–S11 |

Ad hoc items were written for PUND/capacitor electrometry, PFM, quantitative HAADF-STEM and DFT. No core card was dropped.

## Part B: reference triage

Record checks were run with `verify_citations.py` on the 87 references with identifiers (83 match, 3 flagged, 1 not found).

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 8 | basis of FeS-FET concept and hysteresis-direction argument | pp.11, 16–17 | matches | none found | high |
| 14 | source of "β is paraelectric" | pp.3–4 | matches | none found | high |
| 18 | β′ antiferroelectric structure | pp.3–4 | matches | none found | medium |
| 19 | prior β-In2Se3 hysteresis | p.3 | matches | none found | medium |
| 20 | prior work on polar In2Se3, basis of novelty | pp.3, 5 | matches | none found | high |
| 25 | α-In2Se3 polarization used in comparison | p.7 | matches | none found | medium |
| 29 | basis of PUND and endurance protocol | pp.10–15 | matches | none found | high |
| 32 | source of k = 17, the key number in Ec | p.12 | matches | none found | high |
| 16 | κ phase not ferroelectric | p.3 | matches | none found | low |

Background (low priority): all others. Records flagged: [47] first author (a diacritic in the record), [50] year, [62] year (record 2023, cited 2024), [74] Zenodo DOI not found in the registry. [71] has no identifier (thesis, not checked). Notices on record: corrections on [1], [40], [59], [82]; none of these carries a claim of this paper alone.

Placeholder citations: none. References S1–S19 of the supplement were not record-checked (background).

Relevant work not cited: Balke et al. (2015, doi:10.1021/acsnano.5b02227), which shows that non-ferroelectric films give PFM loops and written domains like ferroelectric ones; a reader would expect it wherever PFM loops are offered as evidence.
