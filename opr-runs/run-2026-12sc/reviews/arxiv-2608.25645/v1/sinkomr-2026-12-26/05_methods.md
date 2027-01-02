# Methods

## Topic 1: Noise referencing in phase-sensitive mode

**What the paper does.** Defines T_Q = 144 mK in Eq. 11 and Eq. 12 (pp. 5-6); for phase-sensitive mode it takes the vacuum as ħω/4 = 72 mK (p. 4, Fig. 3c).

**What standard practice requires.** Phase-sensitive noise is referred to the quadrature (coherent-tone) gain against a 1/4-photon vacuum [C-003, C-005, C-006].

**Assessment.** The referencing is standard and the values follow from the data and the loss model. The gap is one of presentation: Eqs. 11-12 are not restated for this mode and the Eq. 12 inputs are not given. A broadband hot-load calibration in this mode would read twice these temperatures, so the definition matters when comparing methods.

**Claims affected.** B-03 (A-04, D-03, D-04, D-06 examined; they stand).

**What would close it.** State the definition and inputs for each mode.

## Topic 2: Absolute calibration

**What the paper does.** Mixing-chamber Y-factor with 0.5 K and 1 K loads, about 10 K system noise, ±1 dB (p. 5).

**What standard practice requires.** An uncertainty budget propagated to results, ideally with a calibrated source at the reference plane [C-006].

**Assessment.** Gap. Y is only about 1.048. ±1 dB (about ±25%) exceeds the quoted ±13-15%. The method has the merit of being done with the amplifiers off, which keeps them out of the heated-load measurement.

**Claims affected.** B-02, B-05, D-01, D-03, D-04.

**What would close it.** Publish the Y data and budget; use a shot-noise or variable-temperature source near the sample.

## Topic 3: SNR-improvement method

**What the paper does.** T_N from ΔSNR and gain (Eq. 12), then T_S from Eq. 11.

**What standard practice requires.** Definitions of every input and of ΔSNR measurement.

**Assessment.** Mostly sound for PP: the result (200 mK) agrees with the loss model (207 mK). Gaps: T_S is misdefined in the text; bandwidth and tone settings are not given; T_S,TWPA is 0.75, 0.9 and about 1.05 K in different places; Ref. 7 does not show Eq. 12.

**Claims affected.** B-03, B-04, B-09, B-10, C-04.

**What would close it.** Give a worked budget with inputs for both modes.

## Topic 4: Consistency of data with the loss model

**What the paper does.** γ/κ = 0.22 from a circle fit; Eqs. 6 and 10.

**What standard practice requires.** Comparison of measured added noise with prediction and quantum limit [C-001].

**Assessment.** Sound in outcome: PP 207 mK predicted against 200 measured; PS 16 mK (tone-referred) against 17. The text does not make this comparison, and the fit is not shown.

**Claims affected.** B-07, D-02, D-03, E-02.

**What would close it.** Show the fit and overlay predictions on Fig. 3b.

## Topic 5: Data availability and scope

**What the paper does.** No data or code statement; one device pair; no error-bar method.

**What standard practice requires.** Deposited traces and analysis, stated uncertainty method.

**Assessment.** Gap. No raw spectra, no repeat cool-downs, no account of how error bands were obtained. Phase sweeps (Fig. 2c,d) behave as expected and are a good internal check of phase control.

**Claims affected.** B-05, B-06, E-07.

**What would close it.** Deposit the spectra and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | B-03; Topic 3 |
| P-3 | Uncertainty and origin | departs | B-02; Topic 2 |
| P-4 | Calibration propagated | departs | B-02 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Reference state | complies | C-04; Topic 3 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested | not applicable | D-04; Topic 1 |
| P-9 | Processing described | not enough detail to tell | Topic 3 |
| P-10 | Unprocessed data shown | departs | Topic 5 |
| P-11 | Evidence for unusual value | complies | D-04 |
| P-12 | Second method | departs | Topic 2 |
| P-13 | Conclusions match results | departs | E-03, E-07 |
| P-14 | Same definitions everywhere | departs | B-03, B-10 |
| P-15 | Numbers recomputable | departs | B-03 |
| P-16 | Figures match text | departs | B-08, B-10 |
| P-17 | Repetitions stated | departs | Topic 5 |
| P-18 | Scatter plausible | complies | Figs. 2-3; Topic 4 |
| P-19 | PS source referencing | complies | Topic 1 |
| P-20 | Idler in calibration | not applicable | B-02; amplifiers off |
| P-21 | Loss-model comparison | complies | Topic 4 |
| P-22 | One convention in comparisons | departs | E-05, E-06 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later revised Topic 1 and the verdicts of A-04, D-03, D-04 and D-06.
