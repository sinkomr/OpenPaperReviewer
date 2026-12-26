# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: two-step CVD; SEM/AFM/TEM/EDX; micro-PL; optically pumped nanolaser characterisation. Ad hoc items written for lasing, cryogenic micro-PL and phase identification.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 1e, 3c, 4 |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | threshold, Q, spacings, FWHM |
| P-4 | Are fluence, spectrometer and lattice calibrations described? | C-UNCERTAINTY | methods |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | one-step growth; SiO2/Si vs Ag |
| P-6 | Are alternatives tested by measurement? | C-CONTROLS | hot carriers, phase, growth, lasing |
| P-7 | Was blinding or fixed selection used? | C-CONTROLS | image and wire selection |
| P-8 | Are processing steps described and raw data shown? | C-PROCESSING | HRTEM, FFT, integration of peaks |
| P-9 | Is evidence in proportion, with independent lines? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Are values the same everywhere, and recomputable? | C-CONSISTENCY | threshold, Q, masses |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-13 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1d/3b, 1e |
| P-14 | How many independent wires and growths? | C-STATISTICS | all |
| P-15 | Are selection rules for representative data stated? | C-STATISTICS | Figs. 1–4 |
| P-16 | Is lasing shown by threshold, linewidth collapse, polarization, and cavity-dependent mode or coherence evidence? | ad hoc (benchmark: Samuel, Namdas, Turnbull 2009; not opened, so unverified judgement) | Fig. 4 |
| P-17 | Is laser heating excluded at 78 MHz before attributing spectral shifts to carriers? | ad hoc (benchmark: Yu et al. 2011, band gap against temperature) | Fig. 4a,b |
| P-18 | Is the crystal phase identified by indexed diffraction, excluding oxidation and binary halides? | ad hoc (unverified judgement) | Figs. 1, 3c |

No core card was dropped. P-7 is of little weight here.

## Part B: Reference triage

Records checked with `scripts/verify_citations.py` on DOIs found by Crossref title search: 29 of 30 match in Phase 1, and [17] (lookup rate-limited then) matched in Phase 7 (doi:10.1021/acsami.4c05329). No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Zhu 2015 | sole support for vapor-phase CsSnX3 NW; polarization/TE mode | pp. 2, 11 | matches | high |
| [21] Peedikakkandy 2016 | number: CsSnI3 PL 1.31 eV vs CsSnI2Br | p. 4 | matches | high |
| [29] Chen 2012 | comparison: cryogenic PL of CsSnI3 | p. 10 | matches | high |
| [30] Fang 2018 | basis of hot-carrier interpretation | p. 10 | matches | high |
| [23], [24] | Ostwald ripening | p. 6 | match | medium |
| [20] Shil 2021 | two-step CVD precedent | pp. 2, 6 | matches | medium |
| [22] | halide exchange | p. 4 | matches | medium |
| [27], [28] | growth analogy and flow effect | pp. 6–7 | match | medium |

Background, low priority (records match): [1]–[16], [18], [25], [26]; [17] checked in Phase 7.

**Placeholder citations.** None; "as displayed in Supplementary" names no figure.

**Relevant work not cited.** J. Chen et al., ACS Energy Lett. 4, 1045 (2019), vapor-phase CsSnX3 (X = Br, I) NWs on mica (apparently what [19] was meant to be); M. Han et al., J. Phys. Chem. C 123, 17566 (2019), CVD CsSnX3 NW arrays on mica; C. Yu et al., J. Appl. Phys. 110, 063526 (2011), CsSnI3 band gap against temperature.
