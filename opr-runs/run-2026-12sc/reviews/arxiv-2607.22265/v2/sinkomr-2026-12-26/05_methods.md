# Phase 5: Methods deep-dive

## Topic 1: Resonator fitting and Qi extraction
**What the paper does.** Notch resonators, Qc (1.5–5)e5 by design, Qi from fits whose model is not given (§4, Fig. 9b).
**What standard practice requires.** A stated fit model, measured Qc and fit quality; Qc within reach of Qi [C-004].
**Assessment.** Gap. Qi of 1e6–7e6 means Qi/Qc of 2–50. The inset fit dips to about −2.8 dB, which implies Qi/Qc ≈ 0.4, on a trace with about ±0.5 dB scatter. The measurement chain is described as reflection with a circulator while S21 of a feedline is plotted.
**Claims affected.** C-02, D-11.
**What would close it.** Model, per-resonator Qc and Qi with uncertainties, raw traces of the quoted resonator.

## Topic 2: TLS and non-TLS decomposition
**What the paper does.** Eq. 2 from low and high power.
**What standard practice requires.** Saturation demonstrated or a TLS-model fit [C-004].
**Assessment.** Gap. One power sweep is shown. The Fig. 9(c) inset conflicts with Fig. 8, is about 4 to 6 times the bar segments, and the stacked bars are not explained in the caption.
**Claims affected.** D-01, D-02, D-04, D-06.
**What would close it.** A table of Qlp, Qhp and frequency for all resonators.

## Topic 3: Controls, confounds and replication
**What the paper does.** One chip per temperature and etch; eight resonators per chip.
**What standard practice requires.** Replicate chips and one variable at a time.
**Assessment.** Gap. Etch depth varies with profile; chip pressure changes more than roughness; unetched and anisotropic chips were sonicated, Tropic chips not (§4); no added magnetic shield. The declared reuse of the 300 °C unetched box in Fig. 8 is sound, as is the use of eight resonators per chip and box plots showing outliers.
**Claims affected.** C-07, C-08, C-09, D-08, D-09.
**What would close it.** Replicate chips, matched-depth etches, same cleaning for all.

## Topic 4: Film characterization
**What the paper does.** AFM grain and roughness, STEM-EDS.
**What standard practice requires.** Crystallographic grain mapping; nanometre-resolution chemistry for interface oxides [C-003].
**Assessment.** The coarsening and roughening trends are clear and well displayed. Gap: 20 nm EDS resolution; AFM size by maximum dimension; no Tc or resistivity.
**Claims affected.** A-02, A-04, D-07.
**What would close it.** EBSD, STEM-EELS, transport data.

## Topic 5: Cryogenic setup and photon number
**What the paper does.** About 116 dB input attenuation, IR filtering, 10 mK.
**Assessment.** Sound as a description of the attenuation chain; no in-situ photon calibration and no added magnetic shielding, both of which the reader should know.
**Claims affected.** C-10.
**What would close it.** Line calibration; a shielded cooldown.

## Topic 6: Data availability and supplement
**What the paper does.** Data on request; Notes S1–S5 cited.
**Assessment.** Gap. None of the notes is in the arXiv record, so etch recipes, full data, the depth control and the decomposition details cannot be checked.
**Claims affected.** B-05, C-08.
**What would close it.** Deposit the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis reproducible | departs | Topics 1, 2 |
| P-3 | uncertainties | departs | Topics 2, 4; B-03 |
| P-4 | calibration | not enough detail to tell | Topic 5 |
| P-5 | controls | departs | B-07, C-08 |
| P-6 | protection against expectation | not enough detail to tell | no statement of blinding or exclusion |
| P-7 | alternatives tested | departs | Topic 3 |
| P-8 | processing described | departs | Topic 1 |
| P-9 | evidence in proportion | departs | B-04, D-08, E-08 |
| P-10 | consistency of values | departs | A-03, C-04, C-05, D-04, D-06 |
| P-11 | figures show the text | departs | B-03, D-04; Fig. 10 caption |
| P-12 | sample sizes and selection | departs | C-02, C-03 |
| P-13 | Qc matching, fit quality | departs | Topic 1 |
| P-14 | saturation shown | departs | Topic 2 |
| P-15 | shielding reported | complies (reported; no extra shield) | Topic 5 |
| P-16 | filling factor | departs | C-09, D-10 |
| P-17 | grain measurement | departs | A-02 |
| P-18 | chemistry resolution | departs | A-04 |

## Effect on verdicts

No verdict changed.
