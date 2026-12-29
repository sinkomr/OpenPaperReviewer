# Phase 5: Methods deep-dive

## Topic 1: Consistency of noise, pulse templates and resolutions

**What the paper does.** Fig. 5 shows templates and noise power spectra; Table 1 gives resolutions.

**What standard practice requires.** For optimal filtering, σ⁻² is proportional to the integral of |s(f)|²/N(f), with s the template per unit energy and N the noise power. Published spectra and templates should reproduce the ratios of resolutions. The expression is textbook judgement; [36] was not opened.

**Assessment.** Gap. Method of this check: templates and spectra digitised from a 600 dpi render; 25 kHz × 8192-sample grid inferred from the 3 Hz first bin and about 328 ms record (assumption); narrow lines suppressed by taking the lower envelope; each template normalised to unit height. Absolute units are arbitrary, so only ratios are used.

| Ratio of σ | From Fig. 5, if eV²/Hz | From Table 1 |
|---|---|---|
| Au / Cu | 0.75 | 2.82 |
| Au / (Al/Au) | 26 | 12.4 |
| Cu / (Al/Au) | 35 | 4.4 |

Halving or doubling the digitised rise times changes each σ by about 15 %, far less than the disagreement. So the spectra cannot be energy-referred spectra of the data behind Table 1, or the analysis differs from optimal filtering on them. If instead the axis (V²/Hz) is right, the ratios need signal heights per keV (implied relative to Au: Cu about 3.8 times, Al/Au about 0.47 times), which the paper does not give, and the noise levels of different detectors cannot be compared.

**Claims affected.** F-01, F-02, F-03, F-04, E-05.

**What would close it.** Calibrated noise spectra and templates actually used, signal height per keV, and the baseline amplitude distributions.

## Topic 2: Energy calibration and line shapes

**What the paper does.** Calibrates on the 5.89 keV line (p. 9) and quotes fitted widths.

**What standard practice requires.** A stated fit model and range, the fit drawn on the data, and a statement on linearity down to the energies of the resolution. [9] (C-001) used a truncated fit with heater information.

**Assessment.** Gap. Quoted widths for Au and Al/Au do not match Fig. 6 (E-02). No fit, linearity or saturation treatment is shown. Calibration uncertainty is absent from ±0.3 eV.

**Claims affected.** E-02, E-05, E-06.

**What would close it.** Fits overlaid on Fig. 6; a second calibration point or heater pulses.

## Topic 3: Comparison design and replication

**What the paper does.** One assembly per collector (§4.2); one island and one undescribed bridge detector (§4.1).

**What standard practice requires.** One variable changed, operating conditions stated, and replicates or swaps to separate device scatter from the design effect.

**Assessment.** Gap. No Tc, bias, bath temperature or run information. Collector material changes together with area, thickness and layout. The Au assembly (267 eV) is three times worse than earlier Au-collector results (89 eV cited; 87.8 eV in C-001). Component designs held in common are a sound starting point.

**Claims affected.** B-03, B-04, D-01, F-03, F-04, F-05.

**What would close it.** Operating-point table; same TES chip moved between collectors; several devices.

## Topic 4: Thermal interpretation

**What the paper does.** Explains pulse shapes and resolution by C, coupling and diffusion.

**What standard practice requires.** A lumped thermal model or order-of-magnitude estimates with units.

**Assessment.** Gap: no estimate anywhere; Table 1's heat capacities fit about 18-20 mK, but the Al/Au entry needs 0.17 mm² of Au rather than the printed 0.13 mm² (D-02); the diffusion timescale estimate disfavours D-07; the cited source does not give the Cu/Au ordering (D-05). Pulse-shape fitting is deferred to later work.

**Claims affected.** B-04, C-03, D-02, D-04, D-05, D-07, F-05.

**What would close it.** Thermal-model fits with C and G listed.

## Topic 5: Data availability and documentation

**What the paper does.** No data or code statement; procedure referred to [9].

**What standard practice requires.** Data or a statement of access; settings sufficient to repeat.

**Assessment.** Gap: exposure, record counts, cuts and baseline counts are not stated. The reference to [9] for the resolution procedure is sound (checked, C-001).

**Claims affected.** E-05, E-06.

**What would close it.** Release of triggered and empty-baseline records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5 |
| P-3 | Uncertainties and origin | departs | E-05; Topic 2 |
| P-4 | Calibration described | departs | Topic 2 |
| P-5 | Single-variable control | departs | D-01; Topic 3 |
| P-6 | Blinding or fixed analysis | not applicable | hardware comparison |
| P-7 | Alternatives tested | departs | Topics 3, 4 |
| P-8 | Unprocessed data shown | departs | E-05 |
| P-9 | Robust to processing | not enough detail to tell | Topic 2 |
| P-10 | Proportionate evidence | departs | F-04 |
| P-11 | Conclusions match results | departs | B-05, F-05 |
| P-12 | Values beyond limits | complies | E-05 is far above the best direct-TES values |
| P-13 | Same samples and values | complies | text, table and conclusion agree on resolutions |
| P-14 | Numbers recompute | departs | D-02 |
| P-15 | Figures match text and units | departs | E-02, F-02, Topic 1 |
| P-16 | Separate data | not enough detail to tell | Fig. 3 island trace resembles Fig. 5 Au pc; probably the same detector, not stated |
| P-17 | Number of devices | departs | Topic 3 |
| P-18 | Effect sizes, choices, scatter | not enough detail to tell | Topic 5 |
| P-19 | Resolution ratios against Fig. 5 | departs | Topic 1 |
| P-20 | Resolution definition | not enough detail to tell | E-05 |
| P-21 | Noise stability and reconstruction | departs | E-05 |
| P-22 | Operating point and Tc | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
