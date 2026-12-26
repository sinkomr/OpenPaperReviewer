# Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: blinding and randomization within C-CONTROLS 2 (no group comparison in which it would act), and calibration of P-values (none used).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | p. 13 |
| P-2 | Can the analysis be rewritten from the description? | C-AVAILABILITY | SI 2-6 |
| P-3 | Does each derived quantity carry a propagated uncertainty? | C-UNCERTAINTY | Tables 1, 2; Figs. 3, 4 |
| P-4 | Are radius, temperature and rheometer calibrations described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control that tests the inversion against a known material or regime? | C-CONTROLS | Figs. 1H, 2F, 4 |
| P-6 | Are alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-7 | Are processing steps (edge fit, PCHIP, fit window) described and tested? | C-PROCESSING | SI 4-6 |
| P-8 | Do features survive other processing choices? | C-PROCESSING | Table 2 |
| P-9 | Is evidence proportionate, and is each headline supported by two methods? | C-EVIDENCE | abstract |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, Discussion |
| P-11 | Does any value lie beyond established limits? | C-EVIDENCE | Table 1, Fig. 3, Table 2 |
| P-12 | Are values and samples consistent between text, figures, tables and SI? | C-CONSISTENCY | throughout |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables 1, 2, SI Table 2 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Is n stated and adequate, and is the representative case chosen by a stated rule? | C-STATISTICS | Methods |
| P-16 | Is the averaging suited to the spread of the data? | C-STATISTICS | Table 1, Table 2 |

Techniques that matter: (a) inertial-cavitation inverse fitting, (b) oscillatory rheometry with time-temperature superposition, (c) quasi-static diffusion and elasticity analysis of a shrinking inclusion. Ad hoc items were written for all three.

| Item | Question | Source and benchmark | Where |
|---|---|---|---|
| P-17 | Is each fitted relaxation time within the range the sampling resolves? | ad hoc; unverified judgement (Nyquist argument) | Table 2 |
| P-18 | Are the initial pressure and equilibrium radius of the bubble model physically justified and their uncertainty propagated? | ad hoc; Mancia et al. 2021 [C-012] | SI 2.5 |
| P-19 | Do master curves agree with the direct sweep at the reference temperature, and with the fitted model? | ad hoc; unverified judgement (standard TTS practice) | Fig. 4, SI Fig. 9 |
| P-20 | Are the branches from separate experiments checked by a forward simulation of both? | ad hoc; unverified judgement | Fig. 4 |
| P-21 | Is the fitted diffusivity compared with an independent sorption measurement? | ad hoc; Harley et al. 2012 [C-003] | Table 1 |
| P-22 | Is the spherical elasticity formula applied only below the surface instability? | ad hoc; Milner et al. 2017 [C-002] | Eq. S37 |

## Part B: Reference triage

References of the main text are numbered as printed; SI references are written S1-S17.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 40 Bruning 2019 | nearest prior experiment | introduction | matches | none found | high |
| 39 Milner 2017 | diffusivity, constants, creasing | results, SI 2.4 | matches | none found | high |
| 41 Harley 2012 | diffusivity and solubility | results, SI | matches | none found | high |
| 43 Magaletti 2021 | pressure limits | Fig. 3 | registry lookup of a mistyped suffix failed; 10.1038/s41598-021-99863-z found in Europe PMC | none found | high |
| 44 Zheng 1991 | pressure data | Fig. 3 | matches | none found | high |
| 45 Herbert 2006 | pressure data | Fig. 3 | matches | none found | high |
| 31 Estrada 2018 | model basis | SI 2 | matches | none found | high |
| 42 Cai 2010 | creasing theory | results | matches | none found | medium |
| 38 Duan 2012 | metastability in EIC | introduction | matches | none found | medium |
| 52 Varner 2024 | PDMS preparation | methods | matches | none found | medium |
| 32 Yang 2020, 33 Mancia 2021 | high-rate methods | introduction | match | none found | low |
| 54 Wang 2026 (IMRFit) | edge-fit and fitting tool | methods | matches (arXiv:2610.32119) | none found | medium |

Background, low priority, not checked (no identifier in the reference list): 1-19, 21-30, 34-37, 46-51, 53, and S1-S5, S7-S10, S12, S15-S17. Reference 20 was looked up and matches.

Incomplete citations: none in the reference lists; two unresolved figure references in the SI ("Fig. ??").

Relevant work not cited: O. Vincent et al., Phys. Rev. Lett. 108, 184502 (2012) [C-007], high-speed imaging of spontaneous cavitation dynamics in water-filled hydrogel cavities under evaporative tension; T. D. Wheeler and A. D. Stroock, Nature 455, 208 (2008) [C-010], tension in water confined in a hydrogel.
