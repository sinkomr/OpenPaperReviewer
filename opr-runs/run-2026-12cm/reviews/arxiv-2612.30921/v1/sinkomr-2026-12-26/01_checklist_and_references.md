# Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Items dropped: C-CONTROLS 2 (blinding/randomization) does not plainly apply to a spectroscopy sweep.

Ad hoc items were written for two techniques: bound-state (binding-energy) spectroscopy near a Feshbach resonance, and coupled-channel modelling of near-threshold levels. Loss spectroscopy got none.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Can code and analysis be reconstructed? | C-AVAILABILITY 2 | p. 3, 8 |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | δμ, B0, FWHM, a |
| P-4 | Are uncertainties carried into derived quantities and model assumptions? | C-UNCERTAINTY 2 | k, a, 136/143 G |
| P-5 | Are field and energy calibrations described? | C-UNCERTAINTY 3 | p. 2 |
| P-6 | Is there a comparison where the effect should be absent or different? | C-CONTROLS 1 | halo vs other branches |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS 3 | H1, H5, H6 |
| P-8 | Is every processing step described? | C-PROCESSING 1 | energies, resampling |
| P-9 | Are unprocessed data shown or available? | C-PROCESSING 2 | modulation spectra |
| P-10 | Do features survive other processing choices? | C-PROCESSING 3 | calibration point, cuts |
| P-11 | Is the evidence proportionate to tier-2/3 claims? | C-EVIDENCE 1, 2 | H1–H6 |
| P-12 | Do conclusions match results, no stronger? | C-EVIDENCE 3 | abstract, p. 4 |
| P-13 | Do values exceed established limits? | C-EVIDENCE 4 | all |
| P-14 | Are values and samples consistent everywhere? | C-CONSISTENCY 1 | whole paper |
| P-15 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | δμ, C6(B), RMS |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 2 |
| P-18 | Are independent points and their number stated? | C-STATISTICS 1 | 43 points, 8 windows |
| P-19 | Are effect sizes and intervals used? | C-STATISTICS 2 | Fig. 3 |
| P-20 | Are exclusion rules disclosed? | C-STATISTICS 3 | crossings, red crosses |
| P-21 | Does the scatter fit the quoted uncertainty? | C-STATISTICS 4 | linear fit, RMS |
| P-22 | Is "halo" supported by |E| small against E_vdW, or a large against ā? | ad hoc: Chin et al., Rev. Mod. Phys. 82, 1225 (2010) | H1 |
| P-23 | Is a background scattering length separated from the resonance term a(B) = a_bg(1 − Δ/(B − B0))? | ad hoc: Chin et al. (2010) | H6 |
| P-24 | Are measured energies compared with earlier binding-energy data on the same resonance? | ad hoc: Lucioni et al., Phys. Rev. A 97, 060701 (2018) | H2, H3 |
| P-25 | Is the fitted short-range parameter unique, and is the branch choice stated? | ad hoc: Karam et al., arXiv:2612.30919 | H5 |
| P-26 | Is basis convergence shown for every parameter family used? | ad hoc: Karam et al., arXiv:2612.30919 | p. 4 |

## Part B: Reference triage

Record check by `verify_citations.py` on the DOIs and identifiers embedded in the PDF's hyperlinks (47 entries).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] Karam et al. 2026 | basis of the model; source of C6 values, ratio 4.2, convergence, second state | p. 1–5, End Matter | matches arXiv:2612.30919; printed as "2612.XXXXX" | none found | high |
| [36] Lucioni et al. 2018 | source of the 22 G feature and of 220 a0 | p. 2, 4 | matches | none found | high |
| [32] Chin et al. 2010 | halo concept, single-channel relation | p. 1, 4 | matches | none found | high |
| [24] Li et al. 2017 | source of k ≃ 0.63 | p. 3, 4 | matches | none found | high |
| [19] Veschambre et al. 2026 | method of the spectroscopy | p. 2 | matches | none found | medium |
| [17] Maier et al. 2015 (PRX) | large anisotropy | p. 3, 4 | matches | none found | medium |
| [13], [14] Kotochigova & Petrov 2011; Petrov et al. 2012 | anisotropy range | p. 1 | matches | none found | medium |
| [22] Lecomte et al. 2025 | 136 a0 | p. 4 | matches | none found | medium |
| [49] Tang et al. 2015 | 122 a0 | p. 4 | matches | none found | medium |
| [50] Böttcher et al. 2019 | 140 a0 | p. 4 | matches | none found | medium |
| [34] Patscheider et al. 2022 | field-varying a in Er | p. 3 | matches | none found | medium |
| [33] Maier et al. 2015 (PRA) | halo states in 164Dy | p. 1–3 | matches | none found | medium |

Background, low priority: [1]–[12], [15], [16], [18], [20], [23], [25]–[29], [35], [37]–[39], [41]–[50] not listed above. All records match except **[45]**: the DOI and page given (PRA 62, 022505) belong to a different article; the cited title is PRA 62, 022504, whose record lists three authors, without Kosloff. [7] and [8] carry a correction notice on their records; no claim leans on either.

- **Placeholders:** [30] "arXiv:2612.XXXXX"; [51] "Article in preparation (2027)".
- **Relevant work not cited:** none named beyond what [36] itself contains and the paper does not discuss (its binding energies and δμ for the 22 G state).
